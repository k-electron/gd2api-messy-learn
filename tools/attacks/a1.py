from common import *
from datetime import datetime
import lightgbm as lgb
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import GroupKFold
t=truth()
co=rd('store/checkouts.jsonl'); t=t.set_index('id')
pos={c['checkout_id']:i for i,c in enumerate(co)}
cust=rd('store/customers.jsonl'); cpos={c['customer_id']:i for i,c in enumerate(cust)}
C={c['customer_id']:c for c in cust}
def cv(X,y,g,kind):
    X=np.asarray(X,float); y=np.asarray(y,int); s=np.zeros(len(y))
    for tr,te in GroupKFold(5,shuffle=True,random_state=0).split(X,y,g):
        m=lgb.LGBMClassifier(n_estimators=120,learning_rate=.05,num_leaves=15,min_child_samples=30,verbose=-1,n_jobs=2) if kind=='gbm' else make_pipeline(StandardScaler(),LogisticRegression(C=.05,max_iter=500))
        m.fit(X[tr],y[tr]); s[te]=m.predict_proba(X[te])[:,1]
    return auc(y,s)
def stamp(s):
    d=datetime.fromisoformat(s); return [d.hour,d.minute,d.second,d.weekday(),d.day,(d-datetime(2025,1,1)).days,d.minute*60+d.second]
A='23456789ABCDEFGHJKMNPQRSTVWXYZ'
ids=lambda s:[A.index(c) for c in s[1:]]
rows=[]
for c in co:
    x=t.loc[c['checkout_id']]
    rows.append(dict(id=c['checkout_id'],set=x['set'],ret=x.returned,p=x.p_return,clash=len(x.clash)>0,twin=x.twin_id,
      idf=ids(c['checkout_id'])+ids(c['customer_id'])+[pos[c['checkout_id']],cpos[c['customer_id']]],
      tm=stamp(c['as_of'])))
d=pd.DataFrame(rows)
print('sorted file by id', [c['checkout_id'] for c in co]==sorted(c['checkout_id'] for c in co))
d['side']=d.clash
g=d.twin.fillna(d.id)
for fs in ('idf','tm'):
  for name,mask,y in (('everyday returned',d.set=='everyday',d.ret),('everyday p>med',d.set=='everyday',d.p>d[d.set=='everyday'].p.median()),('everyday clash',d.set=='everyday',d.clash),
                 ('twin side',d.set=='twin',d.side),('twin returned',d.set=='twin',d.ret),('twin vs everyday',d.set!='x',d.set=='twin')):
    X=np.array(d[mask][fs].tolist()); print(fs,name,'gbm',f(cv(X,y[mask],g[mask],'gbm')),'lin',f(cv(X,y[mask],g[mask],'lin')),flush=True)
# univariate twin side
tw=d[d.set=='twin']
for i,n in enumerate(['hour','minute','second','weekday','day','date','minsec']):
    v=tw.tm.str[i]; print('twin side',n,f(auc(tw.side,v)))
# past
ps=rd('store/past.jsonl'); o=rd('store/orders.jsonl.gz'); O={x['order_id']:(i,x) for i,x in enumerate(o)}
print('past ids sorted',[(x['order_id'],x['line_id']) for x in ps]==sorted((x['order_id'],x['line_id']) for x in ps),'orders sorted',[x['order_id'] for x in o]==sorted(x['order_id'] for x in o))
R=[];Y=[];P=[];G=[];cl=[]
for i,x in enumerate(ps):
    z=t.loc[x['order_id']+'/'+x['line_id']]; k,oo=O[x['order_id']]
    R.append(ids(x['order_id'])+[i,k]+stamp(oo['ordered_at'])); Y.append(z.returned);P.append(z.p_return);G.append(oo['customer_id']);cl.append(len(z.clash)>0)
R=np.array(R);P=np.array(P)
for n,y in (('returned',Y),('p>med',P>np.median(P)),('clash',cl)):
    print('past id+pos',n,f(cv(R[:,:10],y,G,'gbm'))); print('past time',n,f(cv(R[:,10:],y,G,'gbm')))
# line position in order: known? (shuffled)
L=pd.DataFrame(rd('hidden/lines.jsonl.gz')); L['n']=L.line_id.str[1:].astype(int)
sz=L.groupby('order_id').n.transform('max'); m=sz>1
print('line pos vs returned, multi',f(auc(L[m].returned,L[m].n/sz[m])),'spare',f(auc((L[m].source=='spare'),L[m].n/sz[m])))
