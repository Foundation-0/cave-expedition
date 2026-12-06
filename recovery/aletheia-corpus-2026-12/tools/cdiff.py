import re,sys,json
base='distill/agents/coordinator/'
src=open(base+'CHECKPOINTS.md').read().split('\n')
idx=[i for i,l in enumerate(src) if l.startswith('######## CHECKPOINT')]
ck={}
for k,i in enumerate(idx):
    n=int(re.match(r'######## CHECKPOINT (\d+)',src[i]).group(1))
    j=idx[k+1] if k+1<len(idx) else len(src)
    ck[n]='\n'.join(src[i:j])
pats={
 'track':r'\bS(\d{2,3}[a-z]?)\b',
 'expq':r'\bEXP-Q\d+[a-z]?\b',
 'prereg':r'\bPREREG-[A-Z0-9][A-Z0-9-]*[A-Z0-9]\b',
 'obs':r'\b(?:W\d+-OBS-[A-Z0-9]+|OBS-[A-Z]+\d*-\d+)\b',
 'hyp':r'\bH\d{1,2}[a-z](?:-v\d)?\b',
 'cs':r'\bCS-\d+\b',
 'sop':r'\bSOP-\d+\b',
 'portal':r'\bPortal \d+\b',
 'collab':r'\bCOLLAB-[A-Z0-9-]+\b',
}
res={}
for n in range(31,53):
    seg=open(base+'seg_%03d.md'%(n-1)).read()
    prev=ck.get(n-1,'')
    out={}
    for name,p in pats.items():
        a=set(m.group(0) for m in re.finditer(p,seg))
        b=set(m.group(0) for m in re.finditer(p,ck[n]))
        pv=set(m.group(0) for m in re.finditer(p,prev))
        newly=a-pv  # introduced in this segment (not in previous checkpoint)
        dropped_new=sorted(newly-b)
        dropped_old=sorted((a&pv)-b)
        out[name]=(len(a),len(newly),dropped_new,dropped_old)
    res[n]=out
    print('== CKPT',n)
    for name,(la,ln,dn,do) in out.items():
        if name in('portal',): 
            print('  %s: seen %d new %d | new-dropped %d'%(name,la,ln,len(dn)))
        else:
            print('  %s: seen %d new %d | NEW-DROPPED(%d): %s | carried-then-dropped(%d): %s'%(name,la,ln,len(dn),' '.join(dn)[:420],len(do),' '.join(do)[:200]))
