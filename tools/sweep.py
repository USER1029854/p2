import tk,json,sys
from keccak import topic
CA="/root/.ccr/ca-bundle.crt"
APPROVAL=topic('Approval(address,address,uint256)')
def deny():
    d=set()
    for ln in open('watched_spenders.txt'):
        p=ln.split()
        if p: d.add(p[0].lower())
    return d
def latest(chain):
    if chain=='base':
        return int(json.loads(tk.rpc('base','eth_blockNumber',[]))['result'],16)
    return int(json.loads(tk.esv2(chain,{'module':'proxy','action':'eth_blockNumber'}))['result'],16)
def getlogs(chain, addr, lo, hi):
    if chain=='base':
        import urllib.request,ssl,time
        ctx=ssl.create_default_context(cafile=CA)
        url=f"https://base.blockscout.com/api?module=logs&action=getLogs&fromBlock={lo}&toBlock={hi}&address={addr}&topic0={APPROVAL}"
        for _ in range(4):
            try:
                time.sleep(0.6)
                r=json.loads(urllib.request.urlopen(url,context=ctx,timeout=40).read().decode())
                return r.get('result') if isinstance(r.get('result'),list) else []
            except Exception: time.sleep(1.0)
        return []
    r=json.loads(tk.esv2(chain,{'module':'logs','action':'getLogs','fromBlock':lo,'toBlock':hi,'address':addr,'topic0':APPROVAL}))
    return r.get('result') if isinstance(r.get('result'),list) else []
def sinks(chain, tokens, windows=10, bw=2500):
    D=deny(); L=latest(chain); agg={}
    for t in tokens:
        for w in range(windows):
            hi=L-w*bw; lo=hi-bw
            for l in getlogs(chain,t,lo,hi):
                tps=l.get('topics',[])
                if len(tps)<3 or not tps[2]: continue
                sp=('0x'+tps[2][-40:]).lower()
                if sp in D or sp=='0x'+'0'*40: continue
                a=agg.setdefault(sp,{'ev':0,'owners':set(),'toks':set()})
                a['ev']+=1; a['owners'].add(('0x'+tps[1][-40:]).lower()); a['toks'].add(t.lower())
    rows=[(s,v['ev'],len(v['owners']),len(v['toks'])) for s,v in agg.items()]
    rows.sort(key=lambda x:-x[2]); return rows,L
def resolve1(chain,a):
    cs=tk.codesize(chain,a); bal=tk.balance(chain,a); nm,prox,impl='',None,''
    if cs and cs>0 and chain in ('eth','arb'):
        r=json.loads(tk.esv2(chain,{'module':'contract','action':'getsourcecode','address':a}))
        res=r.get('result')
        if isinstance(res,list) and res:
            nm=res[0].get('ContractName') or ''; prox=res[0].get('Proxy'); impl=res[0].get('Implementation') or ''
    elif cs and cs>0 and chain=='base':
        import urllib.request,ssl
        ctx=ssl.create_default_context(cafile=CA)
        try:
            d=json.loads(urllib.request.urlopen(f"https://base.blockscout.com/api/v2/smart-contracts/{a}",context=ctx,timeout=30).read().decode())
            nm=d.get('name') or ''
            if d.get('implementations'): impl=(d['implementations'][0].get('address') or '') if isinstance(d['implementations'],list) and d['implementations'] else ''
            if d.get('proxy_type'): prox='1'
        except Exception: pass
    return dict(a=a,code=cs,bal=round(bal,3) if bal else 0,name=nm,proxy=prox,impl=impl)
if __name__=='__main__':
    chain=sys.argv[1]; toks=sys.argv[2].split(','); topn=int(sys.argv[3]) if len(sys.argv)>3 else 40
    rows,L=sinks(chain,toks)
    cands=[]
    print(f"# chain={chain} latest={L} nonfamous_spenders={len(rows)}")
    for s,ev,ow,nt in rows[:topn]:
        r=resolve1(chain,s); r.update(owners=ow,events=ev,ntok=nt)
        cands.append(r)
        tag='EOA' if not r['code'] else ('proxy' if r['proxy']=='1' else 'contract')
        print(f"  {s} own={ow:4d} ev={ev:4d} code={r['code']:6d} bal={r['bal']:>9} {tag:8s} {r['name'][:34]}")
    json.dump(cands,open(f'sinks_{chain}.json','w'),indent=0)
