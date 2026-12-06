import json,sys
s=sys.argv[1].lower(); m=int(sys.argv[2]) if len(sys.argv)>2 else 40; k=0
for l in open('$WORK/corpus/tree/swarm/board.jsonl'):
    r=json.loads(l); t=(r.get('text') or ''); i=t.lower().find(s)
    if i>=0:
        k+=1
        if k<=m: print(r.get('seq'),str(r.get('time'))[:16],r.get('agent'),'|',t[max(0,i-60):i+100].replace('\n',' '))
print('total',k)
