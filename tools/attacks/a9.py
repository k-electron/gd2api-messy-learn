from common import *
import warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,W)
from gd2.shop.shopping import opaque
d=pd.read_pickle('feat.pkl'); tw=d[d.set=='twin']; a=tw[tw.clash].set_index('twin'); b=tw[~tw.clash].set_index('twin')
def win(x,y):
    x,y=np.asarray(x,float),np.asarray(y,float); w=np.where(x>y,1,np.where(x<y,0,.5)); se=w.std()/math.sqrt(len(w)); return 'n=%d %.3f [%.3f,%.3f] ties %.0f%%'%(len(w),w.mean(),w.mean()-1.96*se,w.mean()+1.96*se,100*(x==y).mean())
draw=rd('hidden/draw.json')[0]['twin']
for n in (600,1362):
    A,B=a.loc[draw[:n]],b.loc[draw[:n]]; rule=lambda z:(z.refused>0)*1.+(z.photos>0)*1.; print('table-count rule refused>0 + photos>0, first',n,win(rule(A),rule(B)),'rule+talk_cat',win(rule(A)+(A.talk_cat>0),rule(B)+(B.talk_cat>0)))
    sil=(~B.near&~B.ended).mean(); print('  silent share',round(sil,3),'topic-spotter without understanding would score',round(sil+(1-sil)/2,3),'true p agrees',win(A.p,B.p))
# twin vs everyday recognisable
e=d[d.set!='x']; print('twin vs everyday: days since order',f(auc(e.set=='twin',-e.dso)),'orders',f(auc(e.set=='twin',e.orders)),'qty1',(tw.q==1).mean(),(d[d.set=='everyday'].q==1).mean())
co=pd.DataFrame(rd('store/checkouts.jsonl')).set_index('checkout_id'); s=d.set_index('id').set; print(co.gift_option.groupby(s).mean().to_dict(),(co.ship_to=='other').groupby(s).mean().to_dict())
# within-kind clash v near by text
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
talks=rd('hidden/talks.jsonl.gz'); conv={c['conversation_id']:c for c in rd('store/conversations.jsonl.gz')}
print('told hows',collections.Counter(x[1] for t in talks for x in t['told']))
T=truth().set_index('id'); byp=collections.defaultdict(list)
for t in talks: byp[t['person_id']].append(t)
co2=co.as_of.to_dict(); rows=[]
for r in tw.itertuples():
    ks=set(filter(None,(r.kinds or r.nm+','+r.en).split(',')));
    for t in byp[T.person_id[r.id]]:
        c=conv.get(t['conversation_id'])
        if not c or c['ended_at']>=co2[r.id]: continue
        for k,how,m in t['told']:
            if k in ks and m<len(c['messages']) : rows.append((r.id,k,how,r.clash,c['messages'][m]['text'],c['messages'][m]['from'],len(c['messages'][m]['text'])))
z=pd.DataFrame(rows,columns='id kind how clash text who n'.split()); print(z.who.value_counts().to_dict(),pd.crosstab(z.how,z.clash))
z=z[z.how.isin(['now','ended','near_miss'])].reset_index(drop=True); lab=z.clash.to_numpy()
s=np.zeros(len(z)); 
for tr,te in GroupKFold(8).split(z,lab,z.id):
    v=TfidfVectorizer(ngram_range=(1,2),min_df=2,sublinear_tf=True); M=LogisticRegression(C=2,max_iter=400,class_weight='balanced').fit(v.fit_transform(z.text[tr]),lab[tr]); s[te]=M.decision_function(v.transform(z.text[te]))
z['s']=s; print('telling message: clash vs false lead',f(auc(lab,s)))
def within(m1):
    num=den=0
    for k,g in z[m1].groupby('kind'):
        p,q=g.s[g.clash].values,g.s[~g.clash].values
        if len(p) and len(q): num+=((p[:,None]>q).sum()+.5*(p[:,None]==q).sum()); den+=len(p)*len(q)
    return round(num/den,3),int(den)
print(' within kind: vs still-true near',within(z.clash|(z.how=='now')),'vs ended',within(z.clash|(z.how=='ended')),'vs near_miss',within(z.clash|(z.how=='near_miss')))
print('length of telling message',f(auc(lab,z.n)))
# explicit recognisers over all store: ended / hearsay messages vs now messages of the same kind
rows=[]
for t in talks:
    c=conv.get(t['conversation_id'])
    if not c: continue
    for k,how,m in t['told']:
        if how!='photo' and m<len(c['messages']): rows.append((t['person_id'],k,how,c['messages'][m]['text'],c['channel'],c['topic_code'],len(c['messages'][m]['text'])))
y=pd.DataFrame(rows,columns='pid kind how text ch topic n'.split()); print(y.how.value_counts().to_dict())
for h in ('ended','near_miss'):
    q=y[y.how.isin(['now',h])]; q=pd.concat([q[q.how==h],q[(q.how=='now')&q.kind.isin(q[q.how==h].kind)].sample(4000,random_state=0)]).reset_index(drop=True); l=(q.how==h).to_numpy(); s=np.zeros(len(q))
    # leave whole kinds out: generic surface pattern
    for tr,te in GroupKFold(6).split(q,l,q.kind):
        v=TfidfVectorizer(ngram_range=(1,3),min_df=5,sublinear_tf=True); M=LogisticRegression(C=2,max_iter=300,class_weight='balanced').fit(v.fit_transform(q.text[tr]),l[tr]); s[te]=M.decision_function(v.transform(q.text[te]))
    names=np.array(v.get_feature_names_out()); print(h,'vs now, on kinds never seen',f(auc(l,s)),'length',f(auc(l,q.n)),'top',list(names[np.argsort(-M.coef_[0])[:14]]))
# open cases visible to tests
from datetime import datetime
D=lambda s:datetime.fromisoformat(s).timestamp()/86400
R=collections.defaultdict(list); O={o['order_id']:o['customer_id'] for o in rd('store/orders.jsonl.gz')}
for r in rd('store/returns.jsonl.gz'): R[O[r['order_id']]].append(r)
n14=n27=op=0
for i,c in co.iterrows():
    for r in R[c.customer_id]:
        f1=r['returned_at'] or r['closed_at']
        if f1 and r['opened_at']<c.as_of<=f1: op+=1; g=D(c.as_of)-D(r['opened_at']); n14+=g>14; n27+=g>27
print('test orders open cases',op,'older than 14d',n14,'27d',n27)
P={p['person_id']:p['demography']['homes'] for p in rd('hidden/people.jsonl.gz')}; C={c['customer_id']:c for c in rd('store/customers.jsonl')}
bad=0;future=0
for i,c in co.iterrows():
    hs=P[T.person_id[i]]; r=C[c.customer_id]['region']; now=[h['region'] for h in hs if h['from']<=c.as_of[:10]]; bad+= r!=(now or [hs[0]['region']])[-1]
for i in T.index[T.set=='past']:
    o=i.split('/')[0]; pass
print('test: region shown is one they move to only after as_of',bad)
k=0;q=0
for pid,hs in P.items():
    c=C[opaque('C',pid)]; h0=[h for h in hs if h['from']<=c['account_opened']]
    if h0: q+=1; k+=h0[-1]['region']!=c['region']
print('region not that at account opening (home then known)',k,'of',q)
L=pd.DataFrame(rd('hidden/lines.jsonl.gz')).explode('clash'); print('clash lines of narrow_stairs, old_tv, sleeping_baby',{x:int((L.clash==x).sum()) for x in('narrow_stairs','old_tv','sleeping_baby','wrist_injury','picky_cat','petite')})
