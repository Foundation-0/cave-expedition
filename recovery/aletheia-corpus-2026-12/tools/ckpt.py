import re,sys
src=open('distill/agents/coordinator/CHECKPOINTS.md').read().split('\n')
idx=[i for i,l in enumerate(src) if l.startswith('######## CHECKPOINT')]
want=[int(x) for x in sys.argv[1].split(',')]
secs=sys.argv[2].split(',')
cut=int(sys.argv[3])
for k,i in enumerate(idx):
    n=int(re.match(r'######## CHECKPOINT (\d+)',src[i]).group(1))
    if n not in want: continue
    j=idx[k+1] if k+1<len(idx) else len(src)
    print(src[i]); cur=''
    for l in src[i+1:j]:
        if l.startswith('# ') or l.startswith('### '):
            cur=l
            if any(s in cur for s in secs): print(l[:120])
            continue
        if any(s in cur for s in secs) and l.strip():
            print(l[:cut])
