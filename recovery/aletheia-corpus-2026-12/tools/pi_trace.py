import re,json,sys,glob,collections
sys.path.insert(0,'$WORK/work')
import trace as T
W='$WORK/work'
B=[json.loads(l) for l in open('$WORK/corpus/tree/swarm/board.jsonl')]
T._board=B
out=[]
jobs=[]
for f in sorted(glob.glob(W+'/findings2/pi_0*.md')):
    t=open(f).read()
    sec=t.split('\n## Ideas')[1].split('\n## Directives')[0] if '\n## Ideas' in t else ''
    for blk in re.split(r'\n(?=### I)',sec):
        m=re.match(r'### (I[\d.]+[a-z]?)\s+(.*?)\s*\(weight ([HML])\)',blk)
        if not m: continue
        st=re.search(r'search terms:\s*(.+)',blk)
        terms=[x.strip(' `"*.') for x in re.split(r'[,;]',st.group(1))] if st else []
        terms=[x for x in terms if 3<=len(x)<=60][:6]
        jobs.append((m.group(1),m.group(2),m.group(3),f.split('/')[-1],terms))
def run(j):
    res=[]
    for term in j[4]:
        r=T.trace([term]); res.append(dict(term=term,board=r['board_n'],first=r['board_first'],last=r['board_last'],saved=r['saved_files'],scratch=r['scratch'],cave=r['cave_main'],public=r['public_main'],repos=[x[0] for x in r['public_repos'][:3]],top=[x[0] for x in r['saved_top'][:3]]))
    print(j[0],j[2],j[1][:50],'|',[(r['term'],r['board'],r['saved'],r['public']) for r in res],flush=True)
    return dict(id=j[0],title=j[1],weight=j[2],file=j[3],terms=res)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(6) as ex: out=list(ex.map(run,jobs))
json.dump(out,open(W+'/pi_trace.json','w'),indent=0)
