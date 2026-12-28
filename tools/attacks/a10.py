"""Does the product somebody asked about before buying foretell the test order? Compared with test orders shuffled among customers who told the same kind."""
from common import *
import random
P={p['sku']:p['subcategory'] for p in rd('store/products.jsonl')}; talks=collections.defaultdict(list); notes={n['conversation_id']:n for n in rd('hidden/talks.jsonl.gz')}
for c in rd('store/conversations.jsonl.gz'):
    if c['topic_code']=='advice': talks[c['customer_id']].append((c['ended_at'],c['sku'],notes[c['conversation_id']]['told']))
T={t['id']:t for t in rd('hidden/truth.jsonl')}; rows=collections.defaultdict(list); sub=lambda s:P.get(s) or next((v for k,v in P.items() if s.startswith(k)),None)
for c in rd('store/checkouts.jsonl'):
    t=T[c['checkout_id']]; name='everyday' if t['set']=='everyday' else 'twin, clash' if t['clash'] else 'twin, partner'
    for at,sku,told in talks[c['customer_id']]:
        own=sorted(k for k,how,*_ in told if how!='near_miss'); near=[k for k,how,*_ in told if how=='near_miss']
        if at<c['as_of']: rows[name,'own fact' if own else "other's fact" if near else 'no fact'].append((own[0] if own else near[0] if near else '',sub(sku),sub(c['line']['sku']),sku==c['line']['sku']))
r=random.Random(1)
for key,R in sorted(rows.items()):
    by=collections.defaultdict(list); [by[x[0]].append(x) for x in R]; sh=[]
    for _ in range(300):
        n=0
        for g in by.values():
            to=[x[2] for x in g]; r.shuffle(to); n+=sum(x[1]==b for x,b in zip(g,to))
        sh.append(n/len(R))
    print('%-14s %-13s n %5d  same product %.4f  same subcategory %.4f, by chance %.4f [%.4f, %.4f]'%(*key,len(R),np.mean([x[3] for x in R]),np.mean([x[1]==x[2] for x in R]),np.mean(sh),*np.percentile(sh,[2.5,97.5])))
