import re, json, os, collections
C='$WORK/corpus/tree/expedition'; W='$WORK/work'
t=open(C+'/cartography/frontier_portals.md').read()
parts=re.split(r'\n(?=## )',t)
ents={(e['kind'],e['id']):e for e in json.load(open(W+'/entities.json'))}
tdirs={'S'+re.match(r'track-s(\d{1,3}[a-z]?\d?)',d).group(1) for d in os.listdir(C) if d.startswith('track-s')}
studies=set(os.listdir(C+'/studies'))
rows=[]
for p in parts:
    h=p.split('\n',1)[0]
    m=re.match(r'## (?:Portals? )?#?(P?\d{1,3}[a-z]?(?:\s*(?:\.\.|–|-|to|&|,)\s*P?\d{1,3}[a-z]?)*)\s*[—:-]',h)
    if not m and not re.match(r'## Portal',h): continue
    pid=(m.group(1) if m else h[3:20]).strip()
    tracks=set('S'+x for x in re.findall(r'(?:Track[ -]?|`)S(\d{1,3}[a-z]?\d?)\b',p))
    expq=set(re.findall(r'EXP-Q\d+[a-z]?',p))
    audits=set(re.findall(r'AUDIT-[A-Z0-9][A-Za-z0-9-]*',p))
    st=set(re.findall(r'study|studies/(\w+)',p))
    has_track=bool(tracks & tdirs)
    cand=bool(re.search(r'Candidate|Frontier\)|proposed|queued|PROPOSED|QUEUED|backlog',h+p[:600]))
    verified=bool(re.search(r'VERIFIED|PASS\b|MERGED|PROMOTE',p))
    num=re.match(r'P?(\d+)',pid); n=int(num.group(1)) if num else -1
    e=ents.get(('portal','P'+str(n)),{})
    rows.append(dict(id=pid,n=n,title=h[3:160],chars=len(p),tracks=sorted(tracks&tdirs),expq=len(expq),audits=len(audits),has_track=has_track,verified_word=verified,board_n=e.get('n',0),first=e.get('first'),last=e.get('last'),formulas=p.count('$')//2))
json.dump(rows,open(W+'/portals.json','w'))
print(len(rows)); ns=sorted(set(r['n'] for r in rows)); print('max',max(ns),'distinct',len(ns))
c=collections.Counter()
for r in rows:
    k='track' if r['has_track'] else 'audit_or_exp_only' if (r['audits'] or r['expq']) else 'written_only'
    r['class']=k; c[k]+=1
print(c)
# by number band
for lo,hi in [(1,50),(51,110),(111,200),(201,300),(301,400),(401,500)]:
    b=[r for r in rows if lo<=r['n']<=hi]
    print(lo,hi,len(b),collections.Counter(r['class'] for r in b), 'median board mentions', sorted(r['board_n'] for r in b)[len(b)//2] if b else None)
wo=[r for r in rows if r['class']=='written_only']
print('written_only with <=2 board mentions',len([r for r in wo if r['board_n']<=2]))
missing=[n for n in range(1,492) if n not in ns]; print('portal numbers with no heading:',len(missing), missing[:80])
json.dump(rows,open(W+'/portals.json','w'))
# write pack of written-only portals (truncate each to 2500 chars)
idx={p.split('\n',1)[0]:p for p in parts}
blocks=[]
for r in rows:
    if r['class']=='written_only':
        p=idx.get('## '+r['title']) or next((pp for pp in parts if pp.startswith('## '+r['title'][:80])),'')
        blocks.append('\n\n'+p[:3000])
print(sum(len(b) for b in blocks)//1000,'KB written-only')
packs=[];cur=[];sz=0
for b in blocks:
    if sz+len(b)>240000 and cur: packs.append(cur);cur=[];sz=0
    cur.append(b);sz+=len(b)
if cur: packs.append(cur)
for i,p in enumerate(packs,1): open(f'{W}/packs/portals_unpursued_{i:02d}.md','w').write(f'# Portals with no track directory, audit or experiment attached — part {i}/{len(packs)} (each cut to 3000 chars)\n'+''.join(p))
print(len(packs))
