import json,re,sys,glob,collections
from build_advice import variants,CV,AV,det,rares
ACT={'T':('customer','tell'),'Q':('customer','ask'),'R':('customer','reply'),'K':('customer','react'),'S':('agent','sorry'),'B':('agent','ask_back'),'E':('agent','seen'),'D':('agent','do')}
MOOD={'calm':['calm','confused'],'up':['annoyed','angry']}
out=[];paths=None
for f in sorted(glob.glob(str(__import__('pathlib').Path(__file__).parent / 'delivery/*.txt'))):
    for n,l in enumerate(open(f),1):
        l=l.strip()
        if not l: continue
        if l[0]=='@': paths=l[1:].split();continue
        head,text=l.split(' | ',1);toks=head.split();h=toks[0]
        m=re.match(r"([TQRKSBED])(?:\.(\w))?(?:!(\w+))?(?:@(\w+))?$",h)
        assert m,(f,n,l)
        who,act=ACT[m[1]]
        for path in paths:
            for num,x in variants(text):
                d={'who':who,'act':act,'topic':'delivery','path':path,'part':'whole','detail':det(m[2] or '',x),'text':x}
                if m[2]: d['voices']=(CV if who=='customer' else AV)[m[2]]
                if m[3]: d['moods']=MOOD[m[3]]
                if num: d['number']=num
                if m[4]: d['answers']=m[4]
                if act=='ask_back': d['asks']='reply'
                if act=='reply': d['answers']='reply'
                for t in toks[1:]:
                    if t.startswith('needs:'): k,v=t[6:].split('=');d.setdefault('needs',{})[k]=v
                    elif t.startswith('mon='): d['months']=[int(t[4:])]
                    elif '=' in t:
                        k,v=t.split('=')
                        d.setdefault('sets' if act=='tell' else 'needs',{})[k]=v
                    elif act=='ask': d['asks']=t
                    elif act=='reply': d['sets']={'reply':t}
                    else: raise SystemExit((f,n,l))
                out.append(d)
s={json.dumps(d,sort_keys=True) for d in out};assert len(s)==len(out)
rares(out,lambda d:(d['path'],d['act'],d.get('asks'),d.get('answers'),*sorted({**d.get('sets',{}),**d.get('needs',{})}.items()-{('door','none')})))
open(sys.argv[1],'w').write(''.join(json.dumps(d,ensure_ascii=False)+'\n' for d in out))
c=collections.Counter((d['path'],d['act']) for d in out)
print(len(out));
for p in dict.fromkeys(d['path'] for d in out): print(p,{a:n for (q,a),n in c.items() if q==p})
