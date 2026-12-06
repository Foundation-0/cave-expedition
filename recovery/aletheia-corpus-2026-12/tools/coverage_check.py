import re,sys,os
W='$WORK/work'
def nrm(s): return re.sub(r'\s+','',s)
for f in sorted(os.listdir(W+'/findings2')):
    if not f.startswith('orphans_'): continue
    pack=open(f'{W}/packs/{f}').read(); out=open(f'{W}/findings2/{f}').read()
    labels=re.findall(r'=================== (.+?) \| \d+ orphan',pack)
    o=nrm(out)
    def key(l):
        m=re.match(r'board #(\d+)',l)
        if m: return ['#'+m.group(1)]
        m=re.match(r'(\S+) reasoning step (\d+)',l)
        return ['step'+m.group(2)] if m else [nrm(l)[:30]]
    miss=[l for l in labels if not any(k in o for k in key(l))]
    forms=[x for x in re.findall(r'\$([^$\n]{12,200})\$',pack)]
    hit=sum(1 for x in forms if nrm(x)[:25] in o)
    ents=len(re.findall(r'^### E',out,re.M)); tiers={t:len(re.findall(r'tier:\s*\**'+t,out)) for t in 'ABC'}
    print(f, 'blocks',len(labels),'missing',len(miss),'entries',ents,tiers,'formula-coverage',f'{hit}/{len(forms)}', 'size',len(out)//1000,'KB')
    if miss and '-v' in sys.argv: print('   missing:',miss[:15])
