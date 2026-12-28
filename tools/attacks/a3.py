from common import *
import warnings; warnings.filterwarnings('ignore')
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from datetime import datetime
from scipy.stats import rankdata
D=lambda s:datetime.fromisoformat(s).timestamp()/86400
L={(x['order_id'],x['line_id']):x for x in rd('hidden/lines.jsonl.gz')}
people={x['person_id']:x['traits'] for x in rd('hidden/people.jsonl.gz')}
cat={x['store']['sku']:x for x in rd('source/catalogue.jsonl')}
import sys; sys.path.insert(0,W)
from gd2.shop.shopping import BULKY,UNSENT_CAUSE
def lost(k):
    l=L[k]; tr=people[l['person_id']]; p=cat[l['sku']]
    return (.012+.07*tr['indecisive']+.05*(1-tr['patience']))*min(1.5,max(.25,(45/p['store']['price'])**.4))*UNSENT_CAUSE.get(l['cause'],1)*(1.7 if p['hidden']['family'] in BULKY else 1)
R=[r for r in rd('store/returns.jsonl.gz') if r['outcome']!='refused']
O=rd('store/orders.jsonl.gz'); OC={o['order_id']:o for o in O}
q=np.array([lost((r['order_id'],r['line_id'])) for r in R]); y=np.array([r['outcome']=='not_sent' for r in R])
print('approved',len(R),'unsent',y.sum(),'expected',q.sum(),'z',(y.sum()-q.sum())/math.sqrt((q*(1-q)).sum())); b=pd.qcut(q,10); print(pd.DataFrame(dict(q=q,y=y)).groupby(b,observed=True).agg(['mean','size']).round(4))
print('AUC of true chance',f(auc(y,q)))
conv={}
for c in rd('store/conversations.jsonl.gz'):
    if c['topic_code'] in('return','exchange') and c['order_id']: conv.setdefault((c['order_id'],c['line_id']),[]).append(c)
idx=[i for i,r in enumerate(R) if r['via']!='form' and (r['order_id'],r['line_id']) in conv]
cs=[min(conv[(R[i]['order_id'],R[i]['line_id'])],key=lambda c:abs(D(c['started_at'])-D(R[i]['opened_at']))) for i in idx]
yy=y[idx];qq=q[idx]
# hide the item identity? keep raw
txt=[' '.join(('C_ ' if m['from']=='customer' else 'A_ ')+m['text'] for m in c['messages']) for c in cs]
num=np.array([[len(c['messages']),sum(len(m['text']) for m in c['messages']),sum(len(m['text']) for m in c['messages'] if m['from']=='customer'),sum(len(m['photos']) for m in c['messages']),(D(c['ended_at'])-D(c['started_at']))*24,D(c['ended_at'])%1,c['channel']=='email',c['channel']=='phone',int(c['agent_id'][1:]),D(c['started_at'])%7] for c in cs],float)
print('conv approved',len(idx),'unsent',yy.sum())
def strat(y,s,q): # AUC within deciles of q
    b=pd.qcut(q,12,labels=False); a=[(auc(y[b==k],s[b==k])[0],y[b==k].sum()) for k in range(12)]; n=sum(w for _,w in a); return sum(x*w for x,w in a)/n
import lightgbm as lgb
g=np.array([c['customer_id'] for c in cs]); rng=np.random.default_rng(0)
s1=np.zeros(len(yy));s2=np.zeros(len(yy))
for tr,te in GroupKFold(5).split(txt,yy,g):
    v=TfidfVectorizer(ngram_range=(1,2),min_df=5,max_features=60000,sublinear_tf=True); A=v.fit_transform([txt[i] for i in tr]); m=LogisticRegression(C=1,max_iter=300,class_weight='balanced').fit(A,yy[tr]); s1[te]=m.decision_function(v.transform([txt[i] for i in te]))
    m=lgb.LGBMClassifier(n_estimators=100,num_leaves=8,learning_rate=.05,verbose=-1,n_jobs=2).fit(num[tr],yy[tr]); s2[te]=m.predict_proba(num[te])[:,1]
print('text classifier AUC',f(auc(yy,s1)),'within q-strata',round(strat(yy,s1,qq),3),'| q alone on these',f(auc(yy,qq)))
print('numbers (length, photos, time, agent) AUC',f(auc(yy,s2)),'within q-strata',round(strat(yy,s2,qq),3))
for j,n in enumerate(['messages','chars','cust chars','photos','hours','end tod','email','phone','agent','weekday']): print('  ',n,f(auc(yy,num[:,j])))
print('conv outcome x unsent',pd.crosstab([c['outcome'] for c in cs],yy).to_dict())
r=pd.DataFrame(R); r['y']=y; print(pd.crosstab(r.reason,r.y,normalize='index').round(3)[True].to_dict()); print(pd.crosstab(r.via,r.y,normalize='index').round(3)[True].to_dict())
# opened_at stamp patterns
print('opened secs',f(auc(y,[D(x['opened_at'])*1440%60 for x in R])),'wait days',f(auc(y,[D(x['opened_at'])-D(OC[x['order_id']]['ordered_at']) for x in R])))
# later behaviour while open
ev=collections.defaultdict(list); tv=collections.defaultdict(list)
for o in O: ev[o['customer_id']].append(D(o['ordered_at']))
for v in conv.values(): pass
for c in rd('store/conversations.jsonl.gz'): tv[c['customer_id']].append((D(c['started_at']),c['topic_code'],c['order_id']))
rows=[]
for i,x in enumerate(R):
    k=(x['order_id'],x['line_id']); e=min([D(c['ended_at']) for c in conv.get(k,[]) if c['ended_at']>=x['opened_at'] and x['via']!='form'] or [D(x['opened_at'])])
    end=D(x['returned_at'] or x['closed_at']); cu=OC[x['order_id']]['customer_id']; rows.append((y[i],e,end,cu,k))
last=max(z for _,_,z,_,_ in rows)
for a,b in ((0,3),(3,6),(6,14),(14,25)):
    S=[z for z in rows if z[2]>z[1]+b and z[1]+b<D('2026-09-01T00:00:00')]
    n1=[sum(z[1]+a<t<=z[1]+b for t in ev[z[3]]) for z in S]; n2=[sum(z[1]+a<t<=z[1]+b for t,_,_ in tv[z[3]]) for z in S]; yy2=[z[0] for z in S]
    print('open days',a,b,'n',len(S),'unsent',sum(yy2),'P(unsent|still open)',round(np.mean(yy2),3),'later orders',f(auc(yy2,n1)),'later contacts',f(auc(yy2,n2)))
