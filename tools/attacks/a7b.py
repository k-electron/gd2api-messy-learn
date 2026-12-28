from common import *
import sys,copy,random,gc,time; sys.path.insert(0,W)
from pathlib import Path
from gd2.shop import store as st, table
T='2026-10-01T00:00:00'; path=Path(W+'/data/store'); t0=time.time()
tab={n:st._read(path,n) for n in st.FIELDS}
base=st.make_store(tab,None,path/'photos'); dec=base._decided
A=table.build(base); print('built',time.time()-t0, A.frame.shape,flush=True)
rng=np.random.default_rng(0)
cut=int(table.asked_at([T])[0]); ok=np.flatnonzero(A.at<cut); late=ok[A.at[ok]>cut-150*86400]
pick=np.unique(np.r_[rng.choice(ok,30000,False),late,ok[A.is_test[ok]]])
from gd2.shop.said import Said
ka=[A.keys[i] for i in pick]; fa=pd.concat([A.frame.iloc[pick].reset_index(drop=True),Said(base,A).columns(pick).reset_index(drop=True)],axis=1); print('said',time.time()-t0,fa.shape,(fa.filter(like='said_').notna()).mean().mean(),flush=True); del A; gc.collect()
from datetime import datetime,timedelta
later=lambda s,d:(datetime.fromisoformat(s)+timedelta(days=d)).isoformat(timespec='seconds')
new=dict(tab); new['orders']=[o for o in tab['orders'] if o['ordered_at']<T]; keep={o['order_id'] for o in new['orders']}
new['checkouts']=[c for c in tab['checkouts'] if c['as_of']<T]
R=[]; r2=random.Random(1); n=0
for r in tab['returns']:
    if r['order_id'] not in keep or r['opened_at']>=T: continue
    d=dec[(r['order_id'],r['line_id'])]; fin=r['returned_at'] or r['closed_at'] or d
    if fin>=T:
        n+=1; r=dict(r)
        if d>=T: r['reason']=r2.choice(st.RETURN_REASONS)
        if r['outcome']=='not_sent': r.update(outcome='replaced',returned_at=later(T,20),closed_at=None)
        elif r['outcome']!='refused': r.update(outcome='not_sent',returned_at=None,closed_at=later(T,20))
    R.append(r)
new['returns']=R
C=[]
for c in tab['conversations']:
    if c['started_at']>=T or (c['order_id'] and c['order_id'] not in keep): continue
    if c['ended_at']>=T: c=c|dict(outcome='escalated',ended_at=later(T,3),messages=[m for m in c['messages'] if m['at']<T] or c['messages'][:1])
    C.append(c)
new['conversations']=C; new['past']=[]
pm=[]
for r in tab['product_months']:
    if r['month']>=T[:7]: continue
    fut=sum(k for m,k in r['returned_by_month'].items() if m>=T[:7])
    if fut:
        r=copy.deepcopy(r); r['returned_by_month']={m:k for m,k in r['returned_by_month'].items() if m<T[:7]}; r['units_returned']-=fut; left=r['units_returned']; q={}
        for k,v in sorted(r['reasons'].items(),reverse=True):
            x=min(v,left); left-=x
            if x:q[k]=x
        r['reasons']=q
    pm.append(r)
new['product_months']=pm
print('cases rewritten',n)
SB=st.make_store(new,None,path/'photos'); B=table.build(SB); where=B.row_of; ix=np.array([where[k] for k in ka])
fb=pd.concat([B.frame.iloc[ix].reset_index(drop=True),Said(SB,B).columns(ix).reset_index(drop=True)],axis=1)
a,b=fa.to_numpy(),fb.to_numpy(); d=~((a==b)|(np.isnan(a)&np.isnan(b))|(np.abs(a-b)<=1e-4*(1+np.abs(a))))
print('rows',len(ka),'cols',a.shape[1],'cells differing',d.sum(),'rows',d.any(1).sum())
for j in np.argsort(-d.sum(0))[:15]:
    if d[:,j].any(): i=np.flatnonzero(d[:,j])[0]; print(fa.columns[j],d[:,j].sum(),ka[i],a[i,j],b[i,j])
