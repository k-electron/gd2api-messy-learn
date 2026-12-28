"""p_return from scratch: own code, own reading of the constants, from people+catalogue+orders"""
from common import *
t=truth(); T=pd.DataFrame(t.terms.tolist())
people={x['person_id']:x for x in rd('hidden/people.jsonl.gz')}
cat={x['store']['sku']:x for x in rd('source/catalogue.jsonl')}
L=pd.DataFrame(rd('hidden/lines.jsonl.gz')).set_index(['order_id','line_id'])
O={x['order_id']:x for x in rd('store/orders.jsonl.gz')}; CO={c['checkout_id']:c for c in rd('store/checkouts.jsonl')}
P={p['sku'] for p in rd('store/products.jsonl')}
ret={(r['order_id'],r['line_id']):r for r in rd('store/returns.jsonl.gz')}
import sys; sys.path.insert(0,W)
from gd2.shop import shopping as S
from gd2.shop.phrases import product_tags
NO={'book','clothing','food','shoes','textile','care','liquid'}
BULKY=S.BULKY; out=[];
for i,r in t.iterrows():
    tr=people[r.person_id]['traits']
    if r.set=='past':
        o,l=r.id.split('/'); at=O[o]['ordered_at']; ln=next(x for x in O[o]['lines'] if x['line_id']==l)
    else: at=CO[r.id]['as_of']; ln=CO[r.id]['line']
    sku='-'.join(ln['sku'].split('-')[:4]); pr=cat[sku]; hd=pr['hidden']; st=pr['store']; x=r.terms
    w={}
    for a,b in (('defect','defect'),('listing','not_as_described'),('price','price'),('gift','gift'),('impulse','regret'),('spare','spare'),('clash','clash')):
        if x[a]>0: w[b]=math.exp(x[a])-1
    if x['misfit']>0: w['misfit']=1.6*(math.exp(x['misfit'])-1)
    for a,b in (('defect',.36),('not_as_described',.17),('regret',.35),('late',.12)): w[a]=w.get(a,0)+b
    wish=1/(1+math.exp(-sum(v for k,v in x.items() if k!='policy')))
    late=.004+.018*tr['burst']+.011*tr['indecisive']
    if '11-20'<=at[5:10]<='12-25': late*=1.7
    tot=0; hyg=st['subcategory'] in S.HYGIENE and not S.NOT_SEALED.search(st['title'])
    for c,v in w.items():
        no=late+(0 if (hyg or st['subcategory'] in S.FOOD) else {'defect':.022,'not_as_described':.005}.get(c,0))
        if c not in ('defect','not_as_described','late') and not product_tags(st)&NO: no+={'Electronics':.027,'Books & Hobbies':.027,'Baby & Kids':.027,'Home & Kitchen':.0165}.get(st['category'],0)
        if c not in ('defect','not_as_described','late','spare'):
            if hyg or st['subcategory'] in S.FOOD: no+=.50
            else: no+=S.WORN.get(st['category'],0)*(2 if c=='clash' else 1)
        un=(.012+.07*tr['indecisive']+.05*(1-tr['patience']))*min(1.5,max(.25,(45/st['price'])**.4))*{'defect':.5,'not_as_described':.75,'spare':.7,'price':.7,'clash':.85,'regret':1.3,'gift':1.2,'late':1.3}.get(c,1)*(1.7 if hd['family'] in BULKY else 1)
        tot+=v*(1-no)*(1-un)
    q=wish*tot/sum(w.values()); out.append((q,wish,late))
t['q']=[a for a,_,_ in out]; t['wish']=[b for _,b,_ in out]
rat=t.p_return/t.q; print(rat.describe()); 
print('exact(<1e-4 rel):',(abs(rat-1)<1e-4).mean(),' silent factor .65:',(abs(rat-.65)<.002).mean(),' other:',((abs(rat-1)>=1e-4)&(abs(rat-.65)>.03)).mean())
odd=t[(abs(rat-1)>=1e-4)]
# customers with earlier denials?
print('off rows',len(odd), rat[odd.index].round(3).value_counts().head(8).to_dict())
# denied / unsent rates vs independent expectation on lines set 'past'
O2={o['order_id']:o['customer_id'] for o in rd('store/orders.jsonl.gz')}; ref=collections.defaultdict(list)
for k,r in ret.items():
    if r['outcome']=='refused': ref[O2[k[0]]].append(r['opened_at'])
cu=[CO[r.id]['customer_id'] if r.set!='past' else O2[r.id.split('/')[0]] for r in t.itertuples()]; at=[CO[r.id]['as_of'] if r.set!='past' else O[r.id.split('/')[0]]['ordered_at'] for r in t.itertuples()]
had=np.array([any(x<a for x in ref[c]) for c,a in zip(cu,at)]); off=(abs(rat-1)>=1e-4).to_numpy()
print('off without earlier denial',(off&~had).sum(),'| with earlier denial n',had.sum(),'silent',round((abs(rat-.65)<.03)[had].mean(),3),'sooner',round(((rat>1.0001))[had].mean(),3),'max ratio',rat.max())
