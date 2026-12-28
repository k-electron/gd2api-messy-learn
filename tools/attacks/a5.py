from common import *
import warnings; warnings.filterwarnings('ignore')
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
d=pd.read_pickle('feat.pkl'); tw=d[d.set=='twin'].reset_index(drop=True)
a=tw[tw.clash].set_index('twin').sort_index(); b=tw[~tw.clash].set_index('twin').sort_index()
def win(x,y):
    x,y=np.asarray(x,float),np.asarray(y,float); w=np.where(x>y,1,np.where(x<y,0,.5)); se=w.std()/math.sqrt(len(w)); return 'n=%d %.3f [%.3f,%.3f] ties %.0f%%'%(len(w),w.mean(),w.mean()-1.96*se,w.mean()+1.96*se,100*(x==y).mean())
draw=rd('hidden/draw.json')[0]; print({k:len(v) for k,v in draw.items()})
for n in (600,1362):
    ix=draw['twin'][:n]; A,B=a.loc[ix],b.loc[ix]; print('first',n,'how',A.how.value_counts().to_dict(),'denied',A.denied.mean().round(3),B.denied.mean().round(3))
    for k in ('refused','photos','pers','overlap','cchars','contacts','talk_cat'): print('  ',k,win(A[k],B[k]))
m=(a.how=='photo').to_numpy(); print('PHOTO-ONLY pairs: photos in view',win(a.photos[m],b.photos[m]),'has any',win(a.photos[m]>0,b.photos[m]>0),'overlap',win(a.overlap[m],b.overlap[m]),'pers',win(a.pers[m],b.pers[m]),'talk_sub',win(a.talk_sub[m],b.talk_sub[m]),'talk_cat',win(a.talk_cat[m],b.talk_cat[m]),'refused',win(a.refused[m],b.refused[m]))
print('text pairs: photos',win(a.photos[~m],b.photos[~m]))
print('DENIED pairs refused',win(a.refused[a.denied],b.refused[a.denied]),'other',win(a.refused[~a.denied],b.refused[~a.denied]))
# text only (no product): side classifier, pairwise
def clf(sub,lab,g,name,kw=dict(ngram_range=(1,2),min_df=3,sublinear_tf=True)):
    s=np.zeros(len(sub)); X=list(sub)
    for tr,te in GroupKFold(8).split(X,lab,g):
        v=TfidfVectorizer(**kw); M=LogisticRegression(C=2,max_iter=400,class_weight='balanced').fit(v.fit_transform([X[i] for i in tr]),lab[tr]); s[te]=M.decision_function(v.transform([X[i] for i in te]))
    print(name,'AUC',f(auc(lab,s))); return s
lab=tw.clash.to_numpy(); s=clf(tw.ctext,lab,tw.twin,'twin side from customer text alone')
sa=pd.Series(s[tw.clash],index=tw.twin[tw.clash]).sort_index(); sb=pd.Series(s[~tw.clash],index=tw.twin[~tw.clash]).sort_index(); print('  pairwise',win(sa,sb)); fl=(b.near|b.ended).to_numpy(); print('  pairwise, b near/ended',win(sa[fl],sb[fl]),' silent',win(sa[~fl],sb[~fl]))
# false leads vs real: rows that are clash or near/ended
q=tw[tw.clash|tw.near|tw.ended].reset_index(drop=True); s=clf(q.ctext,q.clash.to_numpy(),q.twin,'clash vs false lead, text alone')
# kinds base rate
kind=collections.Counter(); 
for r in tw.itertuples():
    for k in filter(None,r.kinds.split(',')): kind[(k,'clash')]+=1
    if not r.clash:
        for k in filter(None,r.nm.split(',')): kind[(k,'near')]+=1
        for k in filter(None,r.en.split(',')): kind[(k,'ended')]+=1
K=sorted({k for k,_ in kind}); z=pd.DataFrame([[kind[(k,c)] for c in('clash','near','ended')] for k in K],K,['clash','near','ended']); z['pclash']=z.clash/(z.sum(axis=1)); print(z.sort_values('pclash').round(2).to_string())
kk=np.where(q.clash,q.kinds.str.split(',').str[0],np.where(q.near,q.nm.str.split(',').str[0],q.en.str.split(',').str[0])); pc=z.pclash.to_dict(); tot=z[['clash','near','ended']].sum(axis=1).to_dict()
loo=[(z.clash[k]-c)/(tot[k]-1) if tot[k]>1 else .5 for k,c in zip(kk,q.clash)]; print('kind base rate alone (leave one out): clash vs false lead AUC',f(auc(q.clash,loo)))
A,B=q[q.clash].set_index('twin'),0
# lexical patterns
ED=re.compile(r"\b(used to|no longer|not any ?more|anymore|any more|back then|at the time|since then|these days|now that|finally|healed|moved out|sold the|got rid)\b",re.I); OT=re.compile(r"\bmy (sister|brother|neighbou?r|friend|coworker|colleague|mother|mom|dad|father|aunt|uncle|cousin|son|daughter|boss|roommate)('s)?\b|sister-in-law|mother-in-law",re.I)
for nm,rx in (('"ended" words',ED),('other-person words',OT)):
    v=q.ctext.map(lambda x:len(rx.findall(x))); print(nm,'clash vs near',f(auc(q[q.clash|q.near].clash,v[q.clash|q.near])),'clash vs ended',f(auc(q[q.clash|(q.ended&~q.near)].clash,v[q.clash|(q.ended&~q.near)])))
# everyday
e=d[d.set=='everyday']; print('everyday: talks',e.contacts.mean()); 
for k in ('refused','photos','pers','overlap','cchars','contacts','talk_cat','talk_sub','rate','cat_rate','unsent'): print('  everyday',k,'vs p>median',f(auc(e.p>e.p.median(),e[k])),'vs clash',f(auc(e.clash,e[k])),'vs returned',f(auc(e.ret,e[k])))
