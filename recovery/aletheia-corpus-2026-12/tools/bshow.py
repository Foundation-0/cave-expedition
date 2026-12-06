import json,sys
n=int(sys.argv[1]); c=int(sys.argv[2]) if len(sys.argv)>2 else 3000
for l in open('$WORK/corpus/tree/swarm/board.jsonl'):
    r=json.loads(l)
    if r.get('seq')==n: print(r.get('seq'),r.get('time'),r.get('agent')); print((r.get('text') or '')[:c]); break
