"""Rewrite the future (per customer after own as_of; per product after month start) and see whether any request changes."""
from common import *
import sys,random,copy; sys.path.insert(0,W)
from pathlib import Path
from gd2.shop import store as st, view
mode=sys.argv[1]
names=list(st.FIELDS); path=Path(W+'/data/store')
tab={n:st._read(path,n) for n in names}
base=st.make_store(copy.deepcopy(tab) if 0 else tab,None,path/'photos')
rng=random.Random(5)
O={o['order_id']:o for o in tab['orders']}
ends={}
if mode=='cust':
    sh=list(tab['checkouts']); rng.shuffle(sh)
    for c in sh: ends[c['customer_id']]=(c['as_of'],c)   # one of their test orders, at random
    for p in tab['past']:
        o=O[p['order_id']]
        if o['customer_id'] not in ends: ends[o['customer_id']]=(o['ordered_at'],st.past_checkout(base,(p['order_id'],p['line_id'])))
else:
    T=sys.argv[2]
    import itertools
    todo=[c for c in tab['checkouts'] if c['as_of'][:7]==T]+[st.past_checkout(base,k) for k in base.past if O[k[0]]['ordered_at'][:7]==T]
    for o in tab['orders']: ends[o['customer_id']]=(T+'-01T00:00:00',None)
chg=collections.Counter()
before_=lambda s,e: s<e
new=dict(tab); cust=lambda oid:O[oid]['customer_id']
END='2030-01-01'
from datetime import datetime,timedelta
def later(s,d): return (datetime.fromisoformat(s)+timedelta(days=d)).isoformat(timespec='seconds')
isp={k:('/' in v[1]['checkout_id']) if v[1] else True for k,v in ends.items()}
new['orders']=[o for o in tab['orders'] if (o['ordered_at']<ends.get(o['customer_id'],(END,))[0] or (o['ordered_at']==ends.get(o['customer_id'],(END,))[0] and isp.get(o['customer_id'],True)))]
chg['orders dropped']=len(tab['orders'])-len(new['orders']) if 'chg' in globals() else 0   # keep the past order itself
keep={o['order_id'] for o in new['orders']}
dec=base._decided; R=[]
convs=[]
for c in tab['conversations']:
    e=ends.get(c['customer_id'],(END,))[0]
    if c['order_id'] is not None and c['order_id'] not in keep: continue
    if c['started_at']>=e and mode=='cust': chg['talk dropped']+=1; continue
    if mode=='cust' and c['ended_at']>=e:
        c=dict(c); k=[m for m in c['messages'] if m['at']<e]; c['messages']=k+[dict(at=max(e,c['started_at']),text='OTHER FUTURE',photos=[],**{'from':'agent'})]; c['ended_at']=later(e,1); c['outcome']='refused'; chg['talk cut']+=1
    convs.append(c)
new['conversations']=convs
for r in tab['returns']:
    if r['order_id'] not in keep: continue
    e=ends.get(cust(r['order_id']),(END,))[0]
    if r['opened_at']>=e: chg['return dropped']+=1; continue
    r=dict(r); fin=r['returned_at'] or r['closed_at'] or dec[(r['order_id'],r['line_id'])]
    if fin>=e:
        chg['return changed']+=1
        if dec[(r['order_id'],r['line_id'])]>=e: r['reason']=rng.choice(st.RETURN_REASONS); chg['reason changed']+=1
        if r['outcome']=='refused': pass
        elif r['outcome']=='not_sent': r.update(outcome='refunded',returned_at=later(e,40),closed_at=None)
        else: r.update(outcome='not_sent',returned_at=None,closed_at=later(e,40))
    R.append(r)
new['returns']=R
new['checkouts']=tab['checkouts'] if mode=='cust' else tab['checkouts']
ok={(o['order_id'],l['line_id']) for o in new['orders'] for l in o['lines']}
new['past']=[]
if mode!='cust':
    pm=[]
    for r in tab['product_months']:
        if r['month']>=T: chg['month dropped']+=1; continue
        fut=sum(n for m,n in r['returned_by_month'].items() if m>=T)
        if fut:
            r=copy.deepcopy(r); r['returned_by_month']={m:n for m,n in r['returned_by_month'].items() if m<T}; r['units_returned']-=fut
            left=r['units_returned']; q={}
            for k,n in sorted(r['reasons'].items(),reverse=True):
                x=min(n,left); left-=x
                if x:q[k]=x
            r['reasons']=q; chg['month cut']+=1
        pm.append(r)
    new['product_months']=pm
other=st.make_store(new,None,path/'photos')
diff=collections.Counter(); n=0; ex=None
if mode=='cust': todo=[c for _,c in ends.values()]
todo=rng.sample(todo,min(len(todo),2500)); split=lambda t: re.split(r'(?m)^(?=# )',t)
for c in todo:
    n+=1
    if mode!='cust':
        a,b=view._track_record(base,c,base.product(c['line']['sku'])),view._track_record(other,c,other.product(c['line']['sku']))
        if a!=b: diff['track']+=1; ex=ex or (a,b)
        continue
    a,b=(view.readable(view.build(s,c,'messy')) for s in (base,other))
    A,B=[x for x in split(a) if not x.startswith('# Track')],[x for x in split(b) if not x.startswith('# Track')]
    for x,y in zip(A,B):
        if x!=y: diff[x[:20]]+=1; ex=ex or (c['checkout_id'],x[-800:],y[-800:])
print(mode,sys.argv[2:],'compared',n,'changes made',dict(chg),'DIFFERENT',dict(diff)); print(ex)
