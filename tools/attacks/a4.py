from common import *
import sys,warnings,pickle; warnings.filterwarnings('ignore'); sys.path.insert(0,W)
from pathlib import Path
from gd2.shop import store as st, view
from datetime import datetime
S=st.load_store(Path(W+'/data/store')); t=truth()
D=lambda s:datetime.fromisoformat(s).timestamp()/86400
PERS=re.compile(r"\b(my|our) (?!(order|package|money|refund|return|account|email|name|address|card|purchase|item|number|question|parcel|delivery|phone|last|first|problem|issue|mistake|fault|end|side|door|porch|mailbox|front)\b)\w+|\b(I'm|I am|we're|I have|I've got|we have|I live|we live|allerg|I can't|I cannot)\b",re.I)
ART=st.make_store
stop=set("a an the of for and with in to is it on this that i you we my your be or at from by as have was are not no but so if can will do just they there me".split())
tok=lambda s:{w for w in re.findall(r"[a-z]{3,}",s.lower()) if w not in stop}
rows=[]
for i,r in t[t.set!='past'].iterrows():
    c=S.checkouts[r.id]; a=c['as_of']; p=S.product(c['line']['sku']); cu=S.customers[c['customer_id']]
    f,g=view.customer_figures(S,c),view.contact_figures(S,c); talks=st.known_talks(S,c['customer_id'],a)
    ct=[' '.join(m['text'] for m in k['messages'] if m['from']=='customer') for k in talks]; at=[' '.join(m['text'] for m in k['messages'] if m['from']!='customer') for k in talks]
    lst=tok(' '.join([p['title'],*p['details'],p['subcategory'],view._attributes(p['attributes'])]))
    ts=[S.product(k['sku']) for k in talks]
    w=dict(set=r.set,twin=r.twin_id,id=r.id,p=r.p_return,ret=r.returned,clash=len(r.clash)>0,how=r.told_how,near=len(r.near_miss)>0,ended=len(r.ended)>0,denied=r.told_in_denied,
     kinds=','.join(r.clash),nm=','.join(r.near_miss),en=','.join(r.ended),
     orders=f['orders'],lines=f['all'][0],rets=f['all'][1],rate=(f['all'][1]+.6)/(f['all'][0]+4),dso=-(f['days_since_last_order'] or 0),cat_n=f['category'][0],cat_ret=f['category'][1],cat_rate=(f['category'][1]+.6)/(f['category'][0]+4),sub_n=f['subcategory'][0],sub_ret=f['subcategory'][1],same=f['same_product'][0],
     medprice=f['median_price'],hiprice=f['highest_price'],acct=D(a[:10])-D(cu['account_opened'][:10]),mkt=cu['marketing_opt_in'],
     contacts=g['contacts'],msgs=g['messages'],cmsgs=g['customer_messages'],photos=g['photos'],dsc=-(g['days_since_last_contact'] or 0),reqs=g['return_requests'],refused=g['refused'],unsent=g['not_sent'],open=g['open'],
     email=g['channels'].get('email',0),phone=g['channels'].get('phone',0),chat=g['channels'].get('chat',0),t_ret=g['topics'].get('return',0),t_adv=g['topics'].get('advice',0),t_del=g['topics'].get('delivery',0),
     r_nad=g['reasons'].get('not_as_described',0),r_cm=g['reasons'].get('changed_mind',0),r_def=g['reasons'].get('defective',0),
     cchars=sum(map(len,ct)),achars=sum(map(len,at)),maxchars=max(map(len,ct),default=0),pers=sum(len(PERS.findall(x)) for x in ct),
     talk_cat=sum(k['category']==p['category'] for k in ts),talk_sub=sum(k['subcategory']==p['subcategory'] for k in ts),talk_sub_ret=sum(k['subcategory']==p['subcategory'] and q['topic_code']=='return' for k,q in zip(ts,talks)),
     overlap=max([len(tok(x)&lst)/math.sqrt(1+len(tok(x))) for x in ct],default=0),overlap_all=len(tok(' '.join(ct))&lst),photo_only=sum(1 for k in talks for m in k['messages'] if m['photos'] and m['from']=='customer'),
     size=c['line']['size'],listing=' '.join([p['title'],*p['details']]),ctext='\n'.join(ct),sku=p['sku'],tod=D(a)%1,q=c['line']['qty'],agents=[k['agent_id'] for k in talks])
    rows.append(w)
d=pd.DataFrame(rows); d.to_pickle('feat.pkl')
