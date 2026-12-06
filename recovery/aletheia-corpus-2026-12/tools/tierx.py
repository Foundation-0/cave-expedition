import re,glob,json,os,sys
W=os.path.dirname(os.path.abspath(__file__))
out=[]
for f in sorted(glob.glob(W+'/findings2/orphans_*.md')+glob.glob(W+'/findings2/ckdigest_*.md')+glob.glob(W+'/findings2/unshipped_tracks_01.md')+glob.glob(W+'/findings2/portals_unpursued_01.md')):
    t=open(f).read(); src=os.path.basename(f)[:-3]
    for blk in re.split(r'\n(?=### )',t):
        if not blk.startswith('### '): continue
        blk=re.split(r'\n## ',blk)[0]
        head=blk.split('\n',1)[0]
        m=re.search(r'\(tier ([ABC])',head) or re.search(r'^\s*-\s*\**tier\**\s*:\s*\**([ABC])',blk,re.M|re.I)
        if not m: continue
        idm=re.match(r'### ([A-Z]+[\d.\-–]+[a-z]?)',head)
        out.append(dict(src=src,id=idm.group(1) if idm else head[4:14],tier=m.group(1),head=head[4:].strip(),text=blk.strip()))
json.dump(out,open(W+'/tier_entries.json','w'))
import collections
c=collections.Counter((e['src'],e['tier']) for e in out)
for s in sorted(set(e['src'] for e in out)): print(s,[c[(s,x)] for x in 'ABC'])
print('total',collections.Counter(e['tier'] for e in out), sum(len(e['text']) for e in out if e['tier']=='A'))
