import os, re, json, pickle, collections
C='$WORK/corpus/tree'; W='$WORK/work'
idx=pickle.load(open(W+'/pathindex.pkl','rb'))
ents={(e['kind'],e['id']):e for e in json.load(open(W+'/entities.json'))}
GEN={'README.md','REPORT.md','__init__.py','LICENSE','.gitignore','Makefile','requirements.txt','lakefile.lean','lakefile.toml','lean-toolchain','lake-manifest.json','Main.lean','Basic.lean','run_all.py','conftest.py','pyproject.toml','setup.py','certificate.json','config.json','manifest.json','results.json','SHA256SUMS','audit.py','verify.py','main.py','test.py','PREREG.md','AUDIT.md','summary.json','metrics.json','run.sh','train.py','eval.py','utils.py','NOTES.md','CHANGELOG.md','index.html','style.css'}
def status_dir(path):
    files=[]
    for dp,dn,fn in os.walk(path):
        for f in fn: files.append(os.path.join(dp,f))
    base=[os.path.basename(f) for f in files]
    distinct=[b for b in set(base) if b not in GEN and len(b)>8]
    hits=collections.Counter(); main=collections.Counter(); matched=0
    for b in distinct:
        if b in idx:
            matched+=1
            for (repo,kind,m) in idx[b]:
                hits[repo]+=1
                if m: main[repo]+=1
    size=sum(os.path.getsize(f) for f in files)
    reports=[os.path.basename(f) for f in files if re.search(r'REPORT|report',os.path.basename(f)) and f.endswith('.md')]
    return dict(files=len(files),kb=size//1000,distinct=len(distinct),matched=matched,repos=hits.most_common(3),on_main=main.most_common(2),reports=len(reports))
rows=[]
for d in sorted(os.listdir(C+'/expedition')):
    if not d.startswith('track-s'): continue
    m=re.match(r'track-s(\d{1,3}[a-z]?\d?)',d); tid='S'+m.group(1)
    s=status_dir(f'{C}/expedition/{d}'); e=ents.get(('track',tid),{})
    s.update(dir=d,id=tid,board_n=e.get('n',0),first=e.get('first'),last=e.get('last'),verd=e.get('verd',{}),ledgers=list((e.get('docs') or {}).keys()))
    frac=s['matched']/max(1,s['distinct'])
    s['ship']=('PUBLIC_MAIN' if s['on_main'] and frac>=0.3 else 'PUBLIC_BRANCH_OR_PR' if frac>=0.3 else 'PARTIAL' if s['matched']>0 else 'NOT_FOUND_PUBLIC')
    rows.append(s)
for sub in ('studies','standalone-projects','symbiosis'):
    for d in sorted(os.listdir(f'{C}/expedition/{sub}')):
        p=f'{C}/expedition/{sub}/{d}'
        if not os.path.isdir(p): continue
        s=status_dir(p); s.update(dir=f'{sub}/{d}',id=d,board_n=None)
        frac=s['matched']/max(1,s['distinct'])
        s['ship']=('PUBLIC_MAIN' if s['on_main'] and frac>=0.3 else 'PUBLIC_BRANCH_OR_PR' if frac>=0.3 else 'PARTIAL' if s['matched']>0 else 'NOT_FOUND_PUBLIC')
        rows.append(s)
json.dump(rows,open(W+'/track_status.json','w'),indent=0)
tr=[r for r in rows if r['dir'].startswith('track-s')]
print('tracks',len(tr),collections.Counter(r['ship'] for r in tr))
print('other',collections.Counter(r['ship'] for r in rows if not r['dir'].startswith('track-s')))
print('no report file:',len([r for r in tr if r['reports']==0]))
nf=[r for r in tr if r['ship']=='NOT_FOUND_PUBLIC']
for r in nf: print(r['id'],r['dir'][6:60],r['files'],'files',r['kb'],'KB','rep',r['reports'],'board',r['board_n'],r['first'],r['last'])
print('---partial')
for r in tr:
    if r['ship']=='PARTIAL': print(r['id'],r['dir'][6:55],f"{r['matched']}/{r['distinct']}",r['repos'][:2])
print('--- non-track not found')
for r in rows:
    if not r['dir'].startswith('track-s') and r['ship']=='NOT_FOUND_PUBLIC': print(r['dir'],r['files'],r['kb'])
