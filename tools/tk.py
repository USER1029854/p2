import sys, json, urllib.request, urllib.parse, ssl, time
CA="/root/.ccr/ca-bundle.crt"
ctx=ssl.create_default_context(cafile=CA)
import os
ESKEY=os.environ.get("ETHERSCAN_V2_KEY","")
BSKEY=os.environ.get("BLOCKSCOUT_KEY","")
CHAINID={'eth':1,'ethereum':1,'arb':42161,'arbitrum':42161,'base':8453,'bsc':56,'bnb':56,'binance':56}
RPC={
 'eth':'https://ethereum-rpc.publicnode.com',
 'arb':'https://arbitrum-one-rpc.publicnode.com',
 'base':'https://base-rpc.publicnode.com',
 'bsc':'https://bsc.publicnode.com',
}
BLOCKSCOUT={'eth':'https://eth.blockscout.com','base':'https://base.blockscout.com','arb':'https://arbitrum.blockscout.com'}
def _get(url,tries=3):
    for i in range(tries):
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'research/1.0'})
            return urllib.request.urlopen(req,context=ctx,timeout=40).read().decode()
        except Exception as e:
            if i==tries-1: return json.dumps({"_err":str(e)})
            time.sleep(1.5*(i+1))
def _post(url,payload,tries=3):
    data=json.dumps(payload).encode()
    for i in range(tries):
        try:
            req=urllib.request.Request(url,data=data,headers={'content-type':'application/json','User-Agent':'research/1.0'})
            return urllib.request.urlopen(req,context=ctx,timeout=40).read().decode()
        except Exception as e:
            if i==tries-1: return json.dumps({"_err":str(e)})
            time.sleep(1.5*(i+1))
def esv2(chain,params):
    cid=CHAINID[chain]; params=dict(params); params['chainid']=cid; params['apikey']=ESKEY
    url="https://api.etherscan.io/v2/api?"+urllib.parse.urlencode(params)
    for _ in range(6):
        time.sleep(0.34)
        r=_get(url)
        if 'Max calls per sec' in r or 'rate limit' in r:
            time.sleep(1.0); continue
        return r
    return r
def rpc(chain,method,params):
    return _post(RPC[chain],{"jsonrpc":"2.0","id":1,"method":method,"params":params})
def norm(a): return a.lower()
def topicaddr(a): return "0x"+"0"*24+a.lower().replace("0x","")

def creation(chain,addr):
    # returns creator, txhash, timestamp(if resolvable)
    if chain in ('eth','arb'):
        r=json.loads(esv2(chain,{'module':'contract','action':'getcontractcreation','contractaddresses':addr}))
        res=r.get('result')
        if isinstance(res,list) and res:
            row=res[0]; th=row.get('txHash'); 
            out={'creator':row.get('contractCreator'),'txHash':th,'blockNumber':row.get('blockNumber')}
            # timestamp
            if th:
                tr=json.loads(esv2(chain,{'module':'proxy','action':'eth_getTransactionByHash','txhash':th}))
                bn=tr.get('result',{}).get('blockNumber')
                if bn:
                    bl=json.loads(esv2(chain,{'module':'proxy','action':'eth_getBlockByNumber','tag':bn,'boolean':'false'}))
                    _r=bl.get('result'); ts=_r.get('timestamp') if isinstance(_r,dict) else None
                    if ts: out['ts']=int(ts,16); out['date']=time.strftime('%Y-%m-%d',time.gmtime(int(ts,16)))
            return out
        return {'_raw':r}
    if chain=='base':
        r=json.loads(_get(f"{BLOCKSCOUT['base']}/api/v2/addresses/{addr}"))
        out={'creator':r.get('creator_address_hash'),'txHash':r.get('creation_tx_hash')}
        # get tx timestamp
        if out['txHash']:
            t=json.loads(_get(f"{BLOCKSCOUT['base']}/api/v2/transactions/{out['txHash']}"))
            out['date']=(t.get('timestamp') or '')[:10]
        return out
    if chain=='bsc':
        return {'note':'BSC creation date via web/bscscan only'}
def balance(chain,addr):
    r=json.loads(rpc(chain,'eth_getBalance',[addr,'latest']))
    v=r.get('result')
    return int(v,16)/1e18 if v else None
def codesize(chain,addr):
    r=json.loads(rpc(chain,'eth_getCode',[addr,'latest']))
    v=r.get('result') or '0x'
    return (len(v)-2)//2
def storage(chain,addr,slot):
    r=json.loads(rpc(chain,'eth_getStorageAt',[addr,slot,'latest']))
    return r.get('result')
def call(chain,to,data):
    r=json.loads(rpc(chain,'eth_call',[{'to':to,'data':data},'latest']))
    return r.get('result') or r.get('error')
def approvals_to(chain,spender,fromblock='0x0',toblock='latest'):
    # ERC20 Approval(owner,spender,value): topic0, topic1=owner, topic2=spender
    APPROVAL="0xdb1bbe0be2f8f92f9f0e0a5a4c3e5c9e9f6b0d8c" # placeholder not used
    sig="0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925"
    payload={"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":fromblock,"toBlock":toblock,"topics":[sig,None,topicaddr(spender)]}]}
    return _post(RPC[chain],payload)
def source(chain,addr):
    # try Etherscan V2 first for eth/arb, then Sourcify, then blockscout
    if chain in ('eth','arb'):
        r=json.loads(esv2(chain,{'module':'contract','action':'getsourcecode','address':addr}))
        res=r.get('result')
        if isinstance(res,list) and res and res[0].get('SourceCode'):
            return res[0]
    # sourcify
    cid=CHAINID[chain]
    s=_get(f"https://sourcify.dev/server/v2/contract/{cid}/{addr}?fields=sources,abi,proxyResolution")
    return json.loads(s)

def _callstr(chain,to,sig):
    import binascii
    # keccak selector precomputed for common getters
    sels={'name()':'0x06fdde03','symbol()':'0x95d89b41','owner()':'0x8da5cb5b',
          'decimals()':'0x313ce567','totalSupply()':'0x18160ddd','implementation()':'0x5c60da1b',
          'admin()':'0xf851a440','oracle()':'0x7dc0d1d0','comptroller()':'0x5fe3b567',
          'getReserves()':'0x0902f1ac','token0()':'0x0dfe1681','token1()':'0xd21220a7','MINTER_ROLE()':'0xd5391393'}
    data=sels.get(sig)
    if not data: return None
    r=call(chain,to,data)
    return r
def _decstr(hexstr):
    if not isinstance(hexstr,str) or not hexstr.startswith('0x') or len(hexstr)<130: 
        return None
    try:
        b=bytes.fromhex(hexstr[2:])
        off=int.from_bytes(b[0:32],'big'); ln=int.from_bytes(b[32:64],'big')
        return b[64:64+ln].decode('utf8','replace')
    except: return None
def ident(chain,addr):
    out={'chain':chain,'addr':addr}
    out['codesize']=codesize(chain,addr)
    out['balance_native']=balance(chain,addr)
    nm=_decstr(_callstr(chain,addr,'name()')); sy=_decstr(_callstr(chain,addr,'symbol()'))
    if nm: out['name']=nm
    if sy: out['symbol']=sy
    ow=_callstr(chain,addr,'owner()')
    if isinstance(ow,str) and ow.startswith('0x') and len(ow)>=42 and int(ow,16)!=0: out['owner']='0x'+ow[-40:]
    impl=storage(chain,addr,'0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc')
    if impl and int(impl,16)!=0: out['eip1967_impl']='0x'+impl[-40:]
    if chain in ('eth','arb','base'):
        out['creation']=creation(chain,addr)
    return out

if __name__=='__main__':
    cmd=sys.argv[1]; args=sys.argv[2:]
    fn=globals()[cmd]
    out=fn(*args)
    if isinstance(out,(dict,list)): print(json.dumps(out)[:4000])
    else: print(out)

