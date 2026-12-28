import json,re,sys,random,glob,collections
from fnmatch import fnmatch
from pathlib import Path
HERE=Path(__file__).parent
from quotes import *
from shapes import S,ATTR,PIECES
R=random.Random(7)
CV={'t':['terse'],'c':['chatty'],'f':['formal'],'b':['blunt'],'a':['anxious'],'w':['warm'],'e':['second_language']}
AV={'w':['warm'],'b':['brisk'],'s':['scripted'],'x':['expert'],'y':['weary'],'f':['formal']}
NUM={"it's":"they're","It's":"They're","it":"they","It":"They","does":"do","Does":"Do","is":"are","Is":"Are","has":"have","Has":"Have","doesn't":"don't","Doesn't":"Don't","isn't":"aren't","was":"were","this":"these","This":"These","weighs":"weigh","comes":"come","works":"work","fits":"fit","runs":"run","looks":"look","its":"their","one":"ones","fastens":"fasten","needs":"need","takes":"take","makes":"make","goes":"go","feels":"feel"}
PRE=re.compile(r"(?<!It )(?<!it )\b(is|are|does|do|has|have|was|were|Is|Are|Does|Do|What's|How's)\s+(?:the|my|this|your)?\s*\{item\}")
POST=re.compile(r"(?<!for the )(?<!of the )(?<!on the )(?<!with the )\{item\} (is|are|does|do|has|have|was|were|doesn't|isn't)\b")
NOTS={l.split('|',1)[0]:l.rstrip('\n').split('|',1)[1] for l in open(HERE/'advice_not.txt')}
def nots(p):
    bad=NOTS.get(p['id'])
    for b in p['br']:
        if bad and b['re']: b['re']=wrap(p['id'],b['re'])
def wrap(i,r):
    if i not in NOTS: return r
    return rf"^(?!(?:{NOTS[i].replace('^','')})|.*(?:{NOTS[i].replace('^','(?!)')}))(?=.*?(?:{r}))"
def variants(text):
    if not re.search(r"<[^>]+>",text):
        m=PRE.search(text) or POST.search(text)
        if not m: return [(None,text)]
        w=m[1]; pl={"What's":"What are","How's":"How are"}.get(w) or NUM.get(w) or {'have':'have'}.get(w)
        if w in ('are','Are','do','Do','have','were'): return [('pl',text)]
        return [('sg',text),('pl',text[:m.start(1)]+pl+text[m.end(1):])] if pl else [('sg',text)]
    def f(k):
        def g(m):
            a=m[1]
            if '|' in a: return a.split('|')[k]
            return a if k==0 else NUM[a]
        return re.sub(r"<([^>]+)>",g,text)
    return [('sg',f(0)),('pl',f(1))]
def tidy(t):
    t=re.sub(r"\s+"," ",t).strip()
    # sentence starts
    return t
def cap(t):
    return t
def parse(path):
    alias={};pairs=[];p=None;br=None
    for n,l in enumerate(open(path,encoding='utf-8'),1):
        l=l.rstrip('\n')
        if not l.strip() or l.startswith('#'): continue
        if l[0]==':' : k,v=l[1:].split('=',1);alias[k.strip()]=[x.strip() for x in v.split('|')];continue
        if l[0]=='@':
            f=[x.strip() for x in l[1:].split(';')]
            subs=[]
            for s in f[0].split('|'):
                s=s.strip();subs+=alias.get(s,[s])
            p=dict(subs=list(dict.fromkeys(subs)),id=f[1],when=(f[2] if len(f)>2 else 'pre'),q=[],br=[],fit=None,iff=None,no=None,skip=[],back=[],rep=[]);pairs.append(p);br=None;continue
        try:
            if l.startswith('fit:'): p['fit']=[x.strip().lower() for x in l[4:].split('|')]
            elif l.startswith('if:'): p['iff']=l[3:].strip()
            elif l.startswith('skip:'): p['skip']=l[5:].split()
            elif l.startswith('no:'): p['no']=l[3:].strip()
            elif l.startswith('??'): p['q'].append((False,)+code(l[2:]))
            elif l[0]=='?': p['q'].append((True,)+code(l[1:]))
            elif l.startswith('<<'): k,r=l[2:].strip().split(' ',1);p['rep'].append((k,)+code(r))
            elif l[0]=='<' : p['back'].append(code(l[1:]))
            elif l[0]=='=': br=dict(re=l[1:].strip(),silent=None,a=[],q=[]);p['br'].append(br)
            elif l[0]=='-': br=dict(re=None,silent=l[1:].strip(),a=[],q=[]);p['br'].append(br)
            elif l[0]=='*': br['q'].append(l[1:].strip())
            elif l[0]=='>':
                r=l[1:]
                key=None
                m=re.match(r"(\w+)>",r)
                if m: key=m[1];r=r[m.end():]
                if br is None: br=dict(re=None,silent=None,a=[],q=[]);p['br'].append(br)
                br['a'].append((key,)+code(r))
            else: raise ValueError
        except Exception as e: raise SystemExit(f"{path}:{n}: {l!r} {e!r}")
    for p in pairs:
        nots(p)
        if NOTFIT.get(p['id']): p['no']='|'.join([*([p['no']] if p['no'] else []),'^(?:'+'|'.join(NOTFIT[p['id']])+')'])
    return pairs
def notfit():
    out=collections.defaultdict(list)
    for l in open(HERE/'advice_fit.txt',encoding='utf-8'):
        if l.strip() and l[0]!='#':
            ids,ts=l.split('|')
            for i in ids.split(): out[i]+=[re.sub(r'\\([ -])',r'\1',re.escape(t.strip())) for t in ts.split(';')]
    return {i:list(dict.fromkeys(ts)) for i,ts in out.items()}
def code(s):
    s=s.strip();m=re.match(r"(post|[a-z])\|",s)
    return (m[1],s[m.end():].strip()) if m else ('',s)
NOTFIT=notfit()
RARE=re.compile('|'.join(f'(?:{l.strip()})' for l in open(HERE/'rare.txt',encoding='utf-8') if l.strip() and l[0]!='#'),re.I)
def rares(lines,group,also=lambda d:False):
    """Marks the striking lines and sees to it that enough plain ones remain."""
    plain=collections.Counter();have=collections.Counter()
    for d in lines:
        g=group(d);have[g]+=1
        if RARE.search(d['text']) or also(d): d['rare']=True
        else: plain[g]+=1
    short=[(g,plain[g],n) for g,n in have.items() if plain[g]<min(2,n)]
    if short: raise SystemExit('too few plain lines: '+'; '.join(map(str,short)))
WHOLE=re.compile(r"^\^?(\(\?![^P]*?\))?\(\?P<x>\.\*")
def emit(pairs,cat):
    out=[]
    for p in pairs:
        if p['id'].endswith('/size') and not re.search('weigh|heavy',p['q'][0][2]):
            for b in p['br']:
                if b['re']: b['re']=b['re'].replace('|weighs','')
        pid=p['id'];union=[b['re'] for b in p['br'] if b['re']];silent=any(not b['re'] for b in p['br'])
        base={'topic':'advice','pair':pid}
        qcommon={}
        if p['fit']: qcommon['fits']=p['fit']
        if p['no']: qcommon['unless']=p['no']
        lst=p['iff'] or (None if silent else '|'.join(f'(?:{strip(u)})' for u in union))
        full='|'.join(f'(?:{strip(u)})' for u in union)
        # a page that is silent: few wordings, so that such questions stay the smaller part
        keep=set();
        if silent and union:
            for want in ('','f','e'):
                c=[i for i,(st,v,t) in enumerate(p['q']) if v==want and st]
                if c and R.random()<(.6 if want=='' else .4): keep.add(R.choice(c))
            if not keep: keep.add(next(i for i,(st,v,t) in enumerate(p['q']) if st))
            keep|={i for i,(st,v,t) in enumerate(p['q']) if v=='post'}
        extra=[]
        if p['when']!='post':
            for want,k in (('',3),('f',1),('e',1),('c',0)):
                c=[t for st,v,t in p['q'] if v==want and st and t.endswith('?')]
                extra+=[(True,want,R.choice(c)+' '+t) for t in R.sample(TAILS[want],k) if c]
            ab=next((b['silent'] for b in p['br'] if b['silent']),None)
            the=ab and ab.startswith('the ') and ab!='the look of it'
            if ab and union and (the or re.match(r'(how|cleaning|washing|assembly|shrinking|outdoor use|ironing|filters|refills|monthly)\b',ab)):
                for want,l in ASKABOUT.items():
                    l=[t for t in l if the or re.search(r'(about|on|checking|check|look at) ABOUT',t)]
                    extra+=[(True,want,ABT(t,ab)) for t in R.sample(l,min(len(l),2 if want=='' else 1))]
                for want,l in FOLLOW.items():
                    extra+=[(False,want,ABT(t,ab)) for t in R.sample(l,3 if want=='' else 1)]
        for i,(starts,v,t) in enumerate(p['q']+extra):
            lst=p['iff'] or (full if union and i not in keep else None)
            shows=None
            if m:=re.search(r" #shows (\w+)$",t): shows=m[1];t=t[:m.start()]
            for num,x in variants(t):
                d={'who':'customer','act':'ask',**base,'part':'whole','detail':det(v,x),'text':x,'subs':p['subs'],**qcommon,'asks':pid,'starts':starts}
                if lst: d['listing']=lst
                if num: d['number']=num
                if v in CV: d['voices']=CV[v]
                if shows: d['shows']=shows
                b=None
                if v=='post' or p['when']=='post': b='yes'
                elif p['when']=='pre' or i>=len(p['q']) or re.search(r"\border|before I|\bbuy(ing)?\b|present",x): b='no'
                if b: d['needs']={'bought':b}
                out.append(d)
        for v,t in p['back']:
            for num,x in variants(t):
                d={'who':'agent','act':'ask_back',**base,'part':'whole','detail':det(v,x),'text':x,'subs':p['subs'],'asks':pid+'?'}
                if v in AV: d['voices']=AV[v]
                if num: d['number']=num
                out.append(d)
        for k,v,t in p['rep']:
            for num,x in variants(t):
                d={'who':'customer','act':'reply',**base,'part':'whole','detail':det(v,x),'text':x,'subs':p['subs'],'answers':pid+'?','sets':{'reply':k}}
                if v in CV: d['voices']=CV[v]
                if num: d['number']=num
                out.append(d)
        seen=[]
        brs=[]
        for b in p['br']:
            if b['re'] and '' in b['q'] or b['re'] and 'y' in b['q']:
                if not any(k for k,_,_ in b['a']) and not p['rep']:
                    for name,(samples,rx,ans) in S.items():
                        if any(re.search(b['re'],x,re.I) for x in samples) and name not in p['skip']:
                            brs.append(dict(re=wrap(p['id'],rx),silent=None,q=[],a=[(None,)+code(t) for t in pick_shape(ans)],shape=1,name=name))
                    if any(re.search(b['re'],e,re.I) for e in ATTRS[tuple(p['subs'])]):
                        old=b['re']
                        if not b['a']: brs.append(dict(b,re=rf"^(?![a-z_]+: )(?=.*?(?:{strip(old)}))",a=[]));b=None
                        if re.search(old,'pieces: 24',re.I): brs.append(dict(re=r"^pieces: (?P<x>\d+)$",silent=None,q=[],a=[(None,)+code(t) for t in pick_shape(PIECES)],shape=1,name='PIECES'))
                        brs.append(dict(re=rf"^(?=.*(?:{strip(old)}))[a-z_]+: (?P<x>.+)$",silent=None,q=[],a=[(None,)+code(t) for t in pick_shape(ATTR)],shape=1))
            if b: brs.append(b)
            tb=next((x for x in brs[::-1] if x['re'] and not x.get('shape') and set(x['q'])&{'','y'}),None) if b is None or b['re'] and set(b['q'])&{'','y'} else None
            if tb and not tb.get('titled'):
                T=titles_only(p,tb['re'])
                if T:
                    esc='|'.join(re.escape(t).replace('\\ ',' ').replace('\\-','-') for t in T)
                    tb['re']=f"^(?!(?:{esc})$)(?=.*?(?:{tb['re']}))";tb['titled']=1
                    brs.append(dict(re=f"^(?:{esc})$",silent=None,q=[],a=[(None,)+code(t) for t in pick_shape(TITLE)],shape=1))
        for b in brs:
            lines=[(k,v,t) for k,v,t in b['a']]
            if b['re']:
                for q in b['q']:
                    pool={'':QUOTE,'y':YES+QUOTE[:6],'n':NO+QUOTE[:4]}[q]
                    lines+=[(None,'',t) for t in R.sample(pool,3)]+[(None,'w',R.choice(WARM)),(None,'b',R.choice(BRISK))]
                    lines+=[(None,'s',R.choice(SCRIPT)),(None,'f',R.choice(FORMAL))]
                have={v for k,v,t in lines if k is None}
                if any(k is None for k,_,_ in lines) :
                    if 's' not in have: lines.append((None,'s',R.choice(SCRIPT)))
                    if 'f' not in have: lines.append((None,'f',R.choice(FORMAL)))
                    if '' not in have: lines.append((None,'',R.choice(QUOTE)))
            elif b['silent']:
                have={v for k,v,t in lines}
                ab=b['silent']
                lines+=[(None,'',ABT(t,ab)) for t in R.sample(SILENT,5)]
                if 's' not in have: lines.append((None,'s',ABT(R.choice(SILENT_S),ab)))
                if 'f' not in have: lines.append((None,'f',ABT(R.choice(SILENT_F),ab)))
            else:
                have={v for k,v,t in lines}
                if not {'','s','f'}<=have and not p['rep']: print('no s/f',pid)
            whole=b['re'] and not b.get('shape') and re.search(r"\(\?P<x>\.\*",b['re'])
            if whole: lines=[(k,v,t.replace('{x}','{detail}')) for k,v,t in lines]
            for rx,k,v,t in concluded(p,b,lines) if b['re'] else [(None,*l) for l in lines]:
                for num,x in variants(t):
                    d={'who':'agent','act':'answer',**base,'part':'whole','detail':det(v,x),'text':x,'subs':p['subs'],'answers':pid}
                    if rx: d['listing']=rx
                    if seen: d['unless']='|'.join(f'(?:{strip(u)})' for u in seen)
                    if k: d['needs']={'reply':k}
                    if v in AV: d['voices']=AV[v]
                    if num: d['number']=num
                    out.append(d)
            if b['re']: seen.append(b['re'])
    return out
STOCK={re.sub(r' ?\[[^\]]*\.(\|[^\]]*)?\]$','',code(t)[1]) for t in QUOTE+WARM+BRISK+YES+NO+SCRIPT+FORMAL+TITLE+ATTR+PIECES+[x for v in S.values() for x in v[2]]}
def load_ends():
    """advice_ends.txt: for each pair or shape, what follows from a quoted fact, by what the fact says."""
    out=[];ids=None
    for l in open(HERE/'advice_ends.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        if not l.strip() or l[0]=='#': continue
        if l.startswith('% '): out.append((l[2:].split(),blocks:=[]));cur=None
        elif l[0]=='[' and l[-1]==']': blocks.append((l[1:-1],cur:=[]))
        else:
            if cur is None: blocks.append(('.',cur:=[]))
            cur.append(code(l))
    return out
ENDS=load_ends()
def ends_for(name):
    for exact in (True,False):
        for pats,blocks in reversed(ENDS):
            if name in pats if exact else any(fnmatch(name,x) for x in pats if '*' in x): return blocks
def plain(t):
    """Conclusions read stiffly when each begins or ends the same way."""
    if t.startswith('So ') and not re.match(r'So (none|as|less|not|better|for|with|within|metal|wood)\b',t) and R.random()<.6: t=re.sub(r'^<(.)([^|>]*)\|(.)',lambda m:f'<{m[1].upper()}{m[2]}|{m[3].upper()}',t[3:]) if t[3]=='<' else t[3].upper()+t[4:]
    if 'therefore' in t and R.random()<.7: t=re.sub(r',? therefore\b','',t)
    if t.endswith(', then.') and R.random()<.6: t=t[:-7]+'.'
    return t
def concluded(p,b,lines):
    """Each quoted fact gets a conclusion that follows from it; a line that already has one stays as it is."""
    def bare(t):
        t=re.sub(r' ?\[[^\]]*\.(\|[^\]]*)?\]$','',t)
        rest=re.sub(r'^.*(\{x\}|\{detail\}|\{n\})','',re.sub(r'\[[^\]]*\]','',t)) if '{' in t else re.sub(r'^(No|Yes|Nope|Yep|Sorry)[.,] ','',t)
        return t,not re.search(r'[.?!]"? \S',rest) and (t in STOCK or len(re.sub(r'\{.*','',t))<45)
    own=[(b['re'],k,v,t) for k,v,t in lines if k or not bare(t)[1]]
    todo=[(k,v,bare(t)[0]) for k,v,t in lines if not k and bare(t)[1]]
    if not todo: return own
    blocks=ends_for('shape:'+b['name']) if b.get('name') else ends_for(p['id'])
    if not blocks: raise SystemExit('no conclusion for '+p['id'])
    facts=facts_of(p,b['re']);before=[]
    for cond,ends in blocks:
        hit=[e for e in facts if re.search(cond,e,re.I)]
        if not hit: continue
        facts=[e for e in facts if e not in hit]
        rx=b['re']
        if before or facts: rx=(rf"^(?!.*(?:{'|'.join(before)}))" if before else '^')+(rf"(?=.*?(?:{cond}))" if cond!='.' else '')+rf"(?=.*?(?:{b['re']}))"
        before.append(cond)
        by=collections.defaultdict(list)
        for v,t in ends: by[v].append(t)
        for v in by: R.shuffle(by[v])
        for v,want in (('',5),('w',1),('b',2),('s',2),('f',2)):
            have=[t for _,w,t in todo if w==v] or [t for _,w,t in todo if w=='']
            tail=by.get(v) or by['']
            if v in ('s','f') and not by.get(v): raise SystemExit(f"{p['id']} {cond}: no {v}")
            for i in range(bool(have) and min(want,max(len(have),len(tail)))): own.append((rx,None,v,have[i%len(have)].strip()+' '+plain(tail[i%len(tail)])))
    return own
def facts_of(p,rx):
    out=[]
    for s in CAT:
        t=s['title'].lower()
        if s['subcategory'] not in p['subs'] or p['fit'] and not any(x in t for x in p['fit']): continue
        out+=[e for e in s['details']+[f"{k}: {x}" for k,x in s['attributes'].items()]+[s['title']] if re.search(rx,e,re.I)]
    return list(dict.fromkeys(out))
def titles_only(p,rx):
    out=[]
    for s in CAT:
        if s['subcategory'] in p['subs'] and re.search(rx,s['title'],re.I) and not any(re.search(rx,e,re.I) for e in s['details']+[f"{k}: {x}" for k,x in s['attributes'].items()]): out.append(s['title'])
    return sorted(set(out))
def pick_shape(ans):
    by=collections.defaultdict(list)
    for t in ans: by[code(t)[0]].append(t)
    out=[]
    for v,l in by.items(): out+=R.sample(l,min(len(l),4 if v=='' else 1))
    return out
CAT=[json.loads(l)['store'] for l in open(HERE.parents[1]/'data/source/catalogue.jsonl')]
class _A(dict):
    def __missing__(self,subs):
        self[subs]=v=[f"{k}: {x}" for s in CAT if s['subcategory'] in subs for k,x in s['attributes'].items()]
        return v
ATTRS=_A()
PL=lambda ab: bool(re.fullmatch(r"(the |a |an )?[\w ,']+s( or \w+)?|[\w ]+ and [\w ]+",ab)) and not re.match(r"(how|what|which|who|whether|\w+ing)\b",ab)
def ABT(t,ab):
    if PL(ab):
        for a,b in ((" just isn't"," just aren't"),(" isn't"," aren't"),(" is what decides"," are what decide"),(" is not"," are not"),(" does not"," do not"),(" doesn't"," don't")):
            t=t.replace('ABOUT'+a,'ABOUT'+b)
    # capital at sentence start
    t=re.sub(r"(^|[.?!] )ABOUT",lambda m:m[1]+ab[0].upper()+ab[1:],t)
    return t.replace('ABOUT',ab)
def strip(r): return re.sub(r"\(\?P<\w+>","(",r)
def det(v,x):
    if v in('t','b'): return 1
    n=len(re.sub(r"\[[^\]]*\]","xxxxx",x))
    return 3 if n>95 else 2 if n>38 or v=='c' else 1
if __name__=='__main__':
    allp=[]
    for f in sorted(glob.glob(str(HERE/'advice/*.txt'))):
        allp+=parse(f)
    ids=collections.Counter(p['id'] for p in allp)
    assert max(ids.values())==1,[i for i,c in ids.items() if c>1]
    out=emit(allp,None)
    seen=set();res=[]
    for d in out:
        k=json.dumps({a:b for a,b in d.items()},sort_keys=True)
        if k in seen: continue
        seen.add(k);res.append(d)
    for d in res:
        for key in('listing','unless'):
            if key in d: re.compile(d[key],re.I)
    # a story told about half the clothes in the shop is soon told twice
    wide={p['id'] for p in allp if sum(s['subcategory'] in p['subs'] and (not p['fit'] or any(x in s['title'].lower() for x in p['fit'])) for s in CAT)>=40}
    rares(res,lambda d:(d['pair'],d['act']),lambda d:d['act']=='ask' and d['pair'] in wide and d.get('voices')==CV['c'])
    dest=sys.argv[1]
    open(dest,'w',encoding='utf-8').write(''.join(json.dumps(d,ensure_ascii=False)+'\n' for d in res))
    print(len(allp),'pairs',len(res),'lines',collections.Counter(d['act'] for d in res))
