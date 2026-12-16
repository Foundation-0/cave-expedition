import sys; sys.path.insert(0,'$WORK/work')
import trace as T
for line in sys.stdin:
    line=line.strip()
    if not line: continue
    terms=line.split('|')
    r=T.trace(terms)
    print(line.ljust(34)[:34],'| b',r['board_n'],'| sv',r['saved_files'],','.join(x[0][:22] for x in r['saved_top'][:2]),'| cave',r['cave_main'],'| pub',r['public_main'],','.join(x[0].split('_',1)[1][:16] for x in r['public_repos'][:3]))
