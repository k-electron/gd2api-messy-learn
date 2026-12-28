from common import *
from scipy.special import expit,logit
t=truth(); T=pd.DataFrame(t.terms.tolist()); T['policy']=T.policy
p=expit(T.sum(axis=1)); print('max |p - sigmoid(terms)|',abs(p-t.p_return).max())
kinds={c['id']:c for c in rd('source/circumstances.jsonl')}
cl=t.clash.map(lambda c:min(3.2,sum(kinds[k]['effect'] for k in c))); print('clash term mismatch',(abs(cl-T.clash)>1e-4).sum())
people={x['person_id']:x for x in rd('hidden/people.jsonl.gz')}
h=t.person_id.map(lambda i:people[i]['traits']['return_habit']); print('habit mismatch',(abs(2.4*(h-.4)-T.habit)>1e-4).sum())
cat={x.get('sku') or x['store']['sku']:x for x in rd('source/catalogue.jsonl')}; print(str(list(cat.values())[0])[:900])
st=t.relationship.map({'wary':.15,'annoyed':.35,'loyal':-.1}).fillna(0); print('relationship mismatch',(abs(st-T.relationship)>1e-4).sum(), t.relationship.value_counts().to_dict())
print(T.describe().T)
L=pd.DataFrame(rd('hidden/lines.jsonl.gz'))
def bins(d,what,name,p='p_return'):
    q=pd.qcut(d[p],10,duplicates='drop'); g=d.groupby(q,observed=True).agg(n=(p,'size'),p=(p,'mean'),obs=(what,'mean')); g['z']=(g.obs-g.p)/np.sqrt(g.p*(1-g.p)/g.n); print(name);print(g.round(4)); 
    s=d[p]; z=(d[what].sum()-s.sum())/math.sqrt((s*(1-s)).sum()); print('overall z %.2f'%z)
bins(L,'returned','hidden/lines')
for s in ('everyday','past','twin'): bins(t[t.set==s],'returned',s)
for n,m in (('denied-prone',L.denied.notna()|L.returned),):pass
for c in ('source','relationship'):
    g=L.groupby(c).agg(n=('p_return','size'),p=('p_return','mean'),o=('returned','mean'),v=('p_return',lambda s:(s*(1-s)).mean())); g['z']=(g.o-g.p)/np.sqrt(g.v/g.n); print(g.round(4))
g=L.assign(cl=L.clash.str.len()).groupby('cl').agg(n=('p_return','size'),p=('p_return','mean'),o=('returned','mean'),v=('p_return',lambda s:(s*(1-s)).mean())); g['z']=(g.o-g.p)/np.sqrt(g.v/g.n); print(g.round(4))
L['cat']=L.sku.str[:4]; g=L.groupby('cat').agg(n=('p_return','size'),p=('p_return','mean'),o=('returned','mean'),v=('p_return',lambda s:(s*(1-s)).mean())); g['z']=(g.o-g.p)/np.sqrt(g.v/g.n); print(g.round(4))
print('ids dup in lines',L.duplicated(['order_id','line_id']).sum())
S=L.set_index(['order_id','line_id'])
r=rd('store/returns.jsonl.gz'); bad=0
for x in r:
    y=S.loc[(x['order_id'],x['line_id'])]; bad+= not((x['outcome']=='refused')==(y.denied is not None and y.denied==y.denied) and (x['outcome']=='not_sent')==y.unsent and (x['returned_at'] is not None)==y.returned)
print('returns vs hidden mismatches',bad,len(r))
tt=t[t.set=='past']; print('past truth==lines',sum(S.loc[tuple(i.split('/'))].returned==q for i,q in zip(tt.id,tt.returned)),len(tt))
R=pd.DataFrame(r).set_index(['order_id','line_id']).returned_at; print('past truth==store returned_at',sum((R.get(tuple(i.split('/'))) is not None)==q for i,q in zip(tt.id,tt.returned)))
