from common import *
import warnings; warnings.filterwarnings('ignore')
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import KFold
import lightgbm as lgb
d=pd.read_pickle('feat.pkl'); tw=d[d.set=='twin']; a=tw[tw.clash].set_index('twin').sort_index(); b=tw[~tw.clash].set_index('twin').sort_index(); assert (a.index==b.index).all(); n=len(a); print('pairs',n)
def win(x,y,m=None):
    x,y=np.asarray(x,float),np.asarray(y,float); 
    if m is not None: x,y=x[m],y[m]
    w=np.where(x>y,1,np.where(x<y,0,.5)); se=w.std()/math.sqrt(len(w)); return '%.3f [%.3f,%.3f] ties %.0f%%'%(w.mean(),w.mean()-1.96*se,w.mean()+1.96*se,100*(x==y).mean())
print('true p higher on clash side',win(a.p,b.p)); print('returned mean',a.ret.mean(),b.ret.mean(),'p',a.p.mean(),b.p.mean())
num=['orders','lines','rets','rate','dso','cat_n','cat_ret','cat_rate','sub_n','sub_ret','same','medprice','hiprice','acct','mkt','contacts','msgs','cmsgs','photos','dsc','reqs','refused','unsent','open','email','phone','chat','t_ret','t_adv','t_del','r_nad','r_cm','r_def','cchars','achars','maxchars','pers','talk_cat','talk_sub','talk_sub_ret','overlap','overlap_all','tod']
nm=(~b.near&~b.ended).to_numpy(); print('b without subject',nm.sum(),'b near/ended',(~nm).sum(),'photo-only a',(a.how=='photo').sum(),'text',(a.how=='text').sum())
print('%-12s %-36s %-36s %s'%('feature','all','b silent on subject','b near/ended'))
for k in num: print('%-12s %-36s %-36s %s'%(k,win(a[k],b[k]),win(a[k],b[k],nm),win(a[k],b[k],~nm)))
rng=np.random.default_rng(0)
def pairclf(cols,kind='lin',m=None):
    X=(a[cols].to_numpy(float)-b[cols].to_numpy(float)); X=np.sign(X)*np.log1p(np.abs(X)); X=X/(X.std(0)+1e-9); s=np.zeros(n)
    for tr,te in KFold(10,shuffle=True,random_state=1).split(X):
        Z=np.r_[X[tr],-X[tr]]; y=np.r_[np.ones(len(tr)),np.zeros(len(tr))]
        M=LogisticRegression(C=.1,fit_intercept=False).fit(Z,y) if kind=='lin' else lgb.LGBMClassifier(n_estimators=150,num_leaves=8,learning_rate=.04,min_child_samples=40,verbose=-1,n_jobs=2).fit(Z,y)
        s[te]=M.predict_proba(X[te])[:,1]-M.predict_proba(-X[te])[:,1]
    return win(s,-s)+' | silent '+win(s,-s,nm)
cust=['orders','lines','dso','acct','mkt','medprice','hiprice']; retn=['rets','rate','reqs','refused','unsent','open','r_nad','r_cm','r_def']; prod=['cat_n','cat_ret','cat_rate','sub_n','sub_ret','same']; cont=['contacts','msgs','cmsgs','photos','dsc','email','phone','chat','t_ret','t_adv','t_del']; amount=['cchars','achars','maxchars']; about=['talk_cat','talk_sub','talk_sub_ret']
for name,c in (('customer size/age/recency',cust),('returns general',retn),('bought in category',prod),('contacts counts',cont),('text amount',amount),('talk about same category',about),('personal words',['pers']),('overlap',['overlap','overlap_all']),('all tables no text',cust+retn+prod+cont+about),('contacts+amount+pers',cont+amount+['pers']),('everything surface',num)):
    print('%-28s lin %s'%(name,pairclf(c))); 
print('all tables gbm',pairclf(cust+retn+prod+cont+about,'gbm')); print('everything gbm',pairclf(num,'gbm'))
# price relative to comfort
print('price/median  higher',win(1/a.medprice,1/b.medprice))
