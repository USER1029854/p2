import json,ssl,urllib.request,time,sys
CA="/root/.ccr/ca-bundle.crt"; ctx=ssl.create_default_context(cafile=CA)
import os
NR=os.environ.get("BSC_RPC_URL","")  # e.g. NodeReal/QuickNode BSC endpoint
APPROVAL="0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925"
def rpc(method,params):
    data=json.dumps({"jsonrpc":"2.0","id":1,"method":method,"params":params}).encode()
    for _ in range(4):
        try:
            req=urllib.request.Request(NR,data=data,headers={'content-type':'application/json'})
            return json.loads(urllib.request.urlopen(req,context=ctx,timeout=60).read().decode())
        except Exception as e:
            time.sleep(1.0)
    return {}
def getlogs(addr,lo,hi,depth=0):
    r=rpc("eth_getLogs",[{"fromBlock":hex(lo),"toBlock":hex(hi),"address":addr,"topics":[APPROVAL]}])
    res=r.get('result')
    if isinstance(res,list): return res
    err=(r.get('error') or {}).get('message','')
    if 'exceeds' in err and hi>lo and depth<12:
        mid=(lo+hi)//2
        return getlogs(addr,lo,mid,depth+1)+getlogs(addr,mid+1,hi,depth+1)
    return []
deny=set(l.split()[0] for l in open('bsc_deny.txt') if l.split())
excl=set(x.strip() for x in open('exclude_already.txt') if x.strip())
skip=deny|excl
TOKENS={
 'USDT':('0x55d398326f99059fF775485246999027B3197955',150,15000,60),
 'USDC':('0x8AC76a51cc950d9822D68b83fE1Ad97B32Cd580d',200,15000,60),
 'WBNB':('0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c',150,15000,60),
 'BUSD':('0xe9e7CEA3DedcA5984780Bafc599bD69ADd087D56',400,20000,50),
 'FDUSD':('0xc5f0f7b66764F6ec8C8Dff7BA683102295E16409',600,20000,45),
 'BTCB':('0x7130d2A12B9BCbFAe4f2634d864A1Ee1Ce3Ead9c',1500,30000,40),
 'ETH':('0x2170Ed0880ac9A755fd29B2688956BD959F933F8',1500,30000,40),
 'CAKE':('0x0E09FaBB73Bd3Ade0a17ECC321fD13a19e81cE82',1500,30000,40),
 'USD1':('0x8d0D000Ee44948FC98c9B98A4FA4921476f08B0d',1500,30000,40),
 'TUSD':('0x14016E85a25aeb13065688cAFB43044C2ef86784',3000,40000,30),
}
latest=int(rpc("eth_blockNumber",[])['result'],16)
agg={}
t0=time.time()
for sym,(addr,W,stride,nwin) in TOKENS.items():
    n=0
    for i in range(nwin):
        a=latest-i*stride; lo=a-W
        for l in getlogs(addr,lo,a):
            tps=l.get('topics',[])
            if len(tps)<3 or not tps[2]: continue
            sp='0x'+tps[2][-40:].lower()
            if sp in skip or sp=='0x'+'0'*40: continue
            d=agg.setdefault(sp,{'ev':0,'ow':set(),'tk':set()})
            d['ev']+=1; d['ow'].add('0x'+tps[1][-40:].lower()); d['tk'].add(sym)
        n+=1
    # incremental dump
    out=sorted(([s,v['ev'],len(v['ow']),len(v['tk'])] for s,v in agg.items()),key=lambda x:-x[2])
    json.dump(out[:400],open('bsc_sinks.json','w'))
    print(f"[{sym}] done ({n} anchors) | spenders so far={len(agg)} | {int(time.time()-t0)}s",flush=True)
out=sorted(([s,v['ev'],len(v['ow']),len(v['tk'])] for s,v in agg.items()),key=lambda x:-x[2])
json.dump(out,open('bsc_sinks.json','w'))
print(f"DONE latest={latest} total_nonfamous_spenders={len(agg)}")
print("TOP 60:")
for s,ev,ow,tk in out[:60]:
    print(f"  {s} own={ow:4d} ev={ev:5d} tokens={tk}")
