from common import *
from scipy.special import expit
from scipy.stats import spearmanr,chi2_contingency
t=truth()
for s in ('everyday','past','twin'):
    g=t[t.set==s]; T=pd.DataFrame(g.terms.tolist(),index=g.index); L=T.sum(axis=1); told=np.array([bool(set(c)&set(d)) for c,d in zip(g.clash,g.told)]); clash=g.clash.str.len()>0
    ind=lambda drop: spearmanr(expit(L-sum(drop)),g.p_return).statistic
    print(s,'n',len(g),'clash told',told.sum(),'clash untold',(clash&~told).sum(),'| spearman with truth if blind to told clash',round(ind([T.clash*told]),4),'blind to all clash',round(ind([T.clash]),4),'blind to spare',round(ind([T.spare]),4),'blind to habit',round(ind([T.habit]),4),'spare rows',(T.spare>0).sum())
    var=T.var(); print('   variance share',(var/var.sum()).round(3).to_dict())
# own-order echo in crowd figures (product_months built from x.p of all orders before 2026-09-01)
Ln=pd.DataFrame(rd('hidden/lines.jsonl.gz')); O={o['order_id']:o['ordered_at'] for o in rd('store/orders.jsonl.gz')}
Ln['at']=Ln.order_id.map(O); K=Ln[(Ln['at']<'2026-09-01')|Ln['at'].isna()]
n=K.groupby('sku').p_return.agg(['size','mean']); past=t[t.set=='past'].copy(); key=Ln.set_index(['order_id','line_id']); past['sku']=[key.sku[tuple(i.split('/'))] for i in past.id]
past['n']=past.sku.map(n['size']); past['m']=past.sku.map(n['mean']); past['shift']=(past.p_return-past.m)/(past.n+25)
print('crowd: orders per product median',n['size'].median(),'min',n['size'].min(),'| echo of own true odds in units_returned rate: mean abs',abs(past['shift']).mean(),'max',abs(past['shift']).max())
# future share
at=past.id.str.split('/').str[0].map(O)
# region at opening vs last
P={p['person_id']:p for p in rd('hidden/people.jsonl.gz')}; import hashlib
A='23456789ABCDEFGHJKMNPQRSTVWXYZ'
sys.path.insert(0,W)
from gd2.shop.shopping import opaque
C={c['customer_id']:c for c in rd('store/customers.jsonl')}; mv=dif=0
for i,p in P.items():
    c=C[opaque('C',i)]; hs=p['demography']['homes']; r0=[h['region'] for h in hs if h['from']<=c['account_opened']][-1:] or [hs[0]['region']]; mv+=len({h['region'] for h in hs})>1; dif+=r0[0]!=c['region']
print('people with several regions',mv,'store region != region at opening',dif, 'of',len(P))
# agents by side
d=pd.read_pickle('feat.pkl'); tw=d[d.set=='twin']; ag=collections.Counter(); 
for r in tw.itertuples():
    for x in r.agents: ag[(x,r.clash)]+=1
M=np.array([[ag[(x,s)] for s in(True,False)] for x in sorted({x for x,_ in ag})]); print('agents x twin side p=',chi2_contingency(M)[1])
# test customers: does anything in the store reveal set (orders after as_of absent)
# text claims in approved talks
c=rd('store/conversations.jsonl.gz'); R={(r['order_id'],r['line_id']):r for r in rd('store/returns.jsonl.gz')}
rx=re.compile(r"(has been refunded|already (been )?refunded|refund (has|was|is) (been )?(issued|processed|sent)|we('ve| have) received (your|the) (return|item|parcel|package)|refund went (out|through)|I('ve| have) (just )?(refunded|issued|processed|credited)|just (refunded|credited))[^.]*",re.I)
hit=[];n=0
for x in c:
    if x['topic_code'] in('return','exchange') and x['outcome']=='approved':
        n+=1
        for m in x['messages']:
            if m['from']=='agent' and (g:=rx.search(m['text'])): hit.append((x['conversation_id'],g.group(0)[:110],R[(x['order_id'],x['line_id'])]['outcome']))
print('approved talks',n,'agent claims money already moved',len(hit),collections.Counter(h[1].lower()[:60] for h in hit).most_common(12)); print(hit[:6])
# dates in text later than last message
MON='january february march april may june july august september october november december'.split()
