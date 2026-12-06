import subprocess,os,pickle,glob,sys
R='$WORK/refs'
idx={}  # blob sha -> set of (repo, kind)   kind: main / branch / pr
def run(args,cwd):
    return subprocess.run(args,cwd=cwd,capture_output=True,text=True).stdout
repos=sorted(glob.glob(R+'/*.git'))+['~/cave-expedition/.git']
for g in repos:
    name=os.path.basename(g)[:-4] if g.endswith('.git') and not g.endswith('/.git') else 'Foundation-0_cave-expedition'
    refs=run(['git','for-each-ref','--format=%(refname)'],g).split()
    head=run(['git','symbolic-ref','-q','HEAD'],g).strip()
    for r in refs:
        if r.startswith('refs/remotes/origin/HEAD'): continue
        base=r.split('/')[-1]
        if 'pull' in r or '/pr/' in r: kind='pr'
        elif base in('main','master'): kind='main'
        else: kind='branch'
        out=run(['git','ls-tree','-r',r],g)
        for line in out.splitlines():
            try:
                meta,path=line.split('\t',1); sha=meta.split()[2]
            except: continue
            idx.setdefault(sha,set()).add((name,kind))
    print(name,len(refs),len(idx),file=sys.stderr)
pickle.dump(idx,open('$WORK/work/blobindex.pkl','wb'))
print(len(idx))
