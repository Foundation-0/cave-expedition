"""trace.py: where does a set of search terms survive?  usage: trace.py 'term1' 'term2' ...   (case-insensitive fixed strings; a hit needs ALL terms in the same file / post)
Layers: board posts, coordinator+agent reasoning (distill), saved expedition files (excluding scratch), scratch, cave-expedition main, other public mains."""
import subprocess,sys,json,os,re,collections
S='$WORK'
def files_with_all(root,terms,extra=()):
    cur=None
    for t in terms:
        cmd=['rg','-l','-i','-F','--no-messages','--max-filesize','3M','-j','2','-e',t,*extra]
        if cur is None: out=subprocess.run(cmd+[root],capture_output=True,text=True).stdout.split('\n')
        else:
            if not cur: return []
            out=[]
            L=list(cur)
            for i in range(0,len(L),400):
                out+=subprocess.run(cmd+L[i:i+400],capture_output=True,text=True).stdout.split('\n')
        cur={o for o in out if o}
    return sorted(cur or [])
_board=None
def board(terms):
    global _board
    if _board is None:
        _board=[json.loads(l) for l in open(S+'/corpus/tree/swarm/board.jsonl')]
    tl=[t.lower() for t in terms]
    return [p for p in _board if all(t in p['text'].lower() for t in tl)]
def trace(terms):
    b=board(terms)
    r=dict(terms=terms,board_n=len(b),board_first=b[0]['seq'] if b else None,board_last=b[-1]['seq'] if b else None,
           board_agents=collections.Counter(p['agent'] for p in b).most_common(4))
    r['reasoning']=len(files_with_all(S+'/work/distill/agents',terms))
    ex=files_with_all(S+'/corpus/tree/expedition',terms,('-g','!**/scratch/**'))
    r['saved_files']=len(ex); r['saved_top']=collections.Counter(f.split('/expedition/')[1].split('/')[0] for f in ex).most_common(5)
    r['scratch']=len(files_with_all(S+'/corpus/tree/expedition/scratch',terms))
    ce=files_with_all(S+'/pub/Foundation-0_cave-expedition',terms); r['cave_main']=len(ce)
    pub=files_with_all(S+'/pub',terms); r['public_main']=len(pub)
    r['public_repos']=collections.Counter(f.split('/pub/')[1].split('/')[0] for f in pub).most_common(5)
    return r
if __name__=='__main__':
    print(json.dumps(trace(sys.argv[1:]),indent=1))
