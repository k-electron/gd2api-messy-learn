"""future: brute-force each request (all conditions): all ISO dates > as_of; compare with truncated store; check conversations"""
from common import *
import sys,time,random; sys.path.insert(0,W)
from gd2.shop import store as st, view
S=st.load_store(__import__('pathlib').Path(W+'/data/store')); t0=time.time()
rx=re.compile(r'20\d\d-\d\d-\d\d'); bad=collections.Counter(); ex=[]
co=[(c,'test') for c in S.checkouts.values()]; pa=[(st.past_checkout(S,k),'past') for k in S.past]
random.seed(1); todo=random.sample(co,1500)+random.sample(pa,1500)
openn=collections.Counter(); n=0
for c,k in todo:
    for cond in (('messy',) if k=='past' else ('tables','messy')):
        it=view.build(S,c,cond); txt=view.readable(it); n+=1
        body=txt
        for d in rx.findall(body):
            if d>c['as_of'][:10]: bad[(k,cond)]+=1; ex.append((c['checkout_id'],d))
        for bit in ('p_return','clash:','twin','everyday','person_id','p0','hidden','T2','not_sent'):
            if bit in body.split('--- returned')[0]: openn[(k,bit)]+=1
        # own order id in body
        if k=='past' and c['checkout_id'].split('/')[0] in body: bad['own order']+=1
        if c['checkout_id'] in body: bad['own id']+=1
    if time.time()-t0>80: break
print(n,bad,ex[:5],openn)
open('sample.txt','w').write(view.readable(view.build(S,co[5][0],'messy')))
