import subprocess,os,pickle,json,re,collections,sys
C='$WORK/corpus/tree'
W='$WORK/work'
idx=pickle.load(open(W+'/blobindex.pkl','rb'))
# blob shas of corpus tree come free from git
out=subprocess.run(['git','ls-tree','-r','-l','HEAD'],cwd=C,capture_output=True,text=True).stdout
rows=[]
for line in out.splitlines():
    meta,path=line.split('\t',1); mode,typ,sha,size=meta.split()
    if not path.startswith('expedition/'): continue
    rows.append((path,sha,int(size) if size!='-' else 0))
def status(sha):
    s=idx.get(sha)
    if not s: return 'ABSENT'
    kinds={k for _,k in s}
    return 'MAIN' if 'main' in kinds else 'BRANCH_OR_PR'
ext_sci=('.md','.py','.json','.tex','.lean','.txt','.csv','.c','.cu','.hpp','.sh','.rs','.v','.sv','.ipynb','.jsonl','.yaml','.yml','.toml')
tot=collections.Counter(); bytop=collections.defaultdict(collections.Counter); bytrack=collections.defaultdict(collections.Counter)
tracksz=collections.defaultdict(collections.Counter)
for path,sha,size in rows:
    st=status(sha); parts=path.split('/'); top=parts[1] if len(parts)>2 else '(root)'
    tot[st]+=1
    grp='track-s*' if top.startswith('track-s') else top
    bytop[grp][st]+=1; bytop[grp][st+'_kb']+=size//1024
    if top.startswith('track-s'):
        bytrack[top][st]+=1; tracksz[top][st]+=size
print('expedition files',len(rows),dict(tot))
for g,c in sorted(bytop.items(),key=lambda x:-sum(v for k,v in x[1].items() if not k.endswith('_kb')))[:25]:
    n=sum(v for k,v in c.items() if not k.endswith('_kb'))
    print(f'{g:38s} files {n:5d}  MAIN {c["MAIN"]:5d}  BR/PR {c["BRANCH_OR_PR"]:4d}  ABSENT {c["ABSENT"]:5d}  absentKB {c["ABSENT_kb"]}')
# per-track
res=[]
for t,c in bytrack.items():
    n=sum(c.values()); res.append(dict(dir=t,files=n,main=c['MAIN'],branch_pr=c['BRANCH_OR_PR'],absent=c['ABSENT'],absent_kb=tracksz[t]['ABSENT']//1024))
json.dump(res,open(W+'/content_survival_tracks.json','w'))
allabs=[r for r in res if r['main']==0 and r['branch_pr']==0]
nomain=[r for r in res if r['main']==0 and r['branch_pr']>0]
somemain=[r for r in res if r['main']>0 and r['absent']>0]
full=[r for r in res if r['absent']==0]
print('tracks',len(res),'no byte-identical file anywhere public',len(allabs),'only on branch/PR',len(nomain),'partly on main',len(somemain),'every file public',len(full))
json.dump([(p,s,status(sh)) for p,sh,s in rows],open(W+'/content_survival_files.json','w'))
