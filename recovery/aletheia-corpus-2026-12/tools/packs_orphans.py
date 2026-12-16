import json, os, re, collections
C='$WORK/corpus/tree'
W='$WORK/work'
HOME='[redacted]'
def clean(s): return (s or '').replace(HOME+'/Projects/expedition/','EXP/').replace(HOME,'~')
V=re.compile(r'symlink|toctou|travers|hardlink|o_nofollow|bypass|exploit|forg(?:e|ery|ed)|inject|tamper|fuzz|payload|\bdos\b|privilege|sandbox|credential|malicious|attack|vulnerab|\bcve\b|kallsyms|chmod|fifo|race condition|sanitiz|pickle|spoof|hijack|poison|backdoor|redos|zip bomb', re.I)
strict=json.load(open(W+'/formula_orphans_strict.json'))
# map source -> formulas
bysrc=collections.defaultdict(list)
for e in strict:
    w=e['where'][0]
    bysrc[w.rsplit(':thinking',1)[0] if 'thinking' in w else w].append(e['f'])
rows={str(r['seq']):r for r in (json.loads(l) for l in open(C+'/swarm/board.jsonl'))}
items=[]  # (date, agent, label, text)
def para_window(text, formulas, maxlen=5000):
    # keep paragraphs that contain an orphan formula, plus one neighbour each side
    paras=re.split(r'\n\s*\n',text); keep=set()
    for i,p in enumerate(paras):
        if any(f[:40] in p for f in formulas): keep.update((i-1,i,i+1))
    sel=[paras[i] for i in sorted(keep) if 0<=i<len(paras)]
    sel=[p for p in sel if len(V.findall(p))<2]
    out='\n\n'.join(sel)
    return out[:maxlen]
need_steps=collections.defaultdict(dict)
for src,fs in bysrc.items():
    if src.startswith('board#'):
        seq=src.split(':')[0][6:]; r=rows.get(seq)
        if not r: continue
        t=para_window(clean(r['text']),fs)
        if t: items.append((r['time'],r['agent'],f"board #{seq} | {r['time']} | {r['agent']}",t,len(fs)))
    else:
        a,step,date=src.split(':')[:3]
        need_steps[a][step[4:]]=fs
for a,steps in need_steps.items():
    for l in open(f'{C}/transcripts/{a}/transcript_full.jsonl'):
        r=json.loads(l)
        if r['type']!='PLANNER_RESPONSE' or str(r['step_index']) not in steps: continue
        fs=steps[str(r['step_index'])]
        t=para_window(clean((r.get('thinking') or '')+'\n\n'+(r.get('content') or '')),fs)
        if t: items.append((r.get('created_at','').replace('T',' ')[:19],a,f"{a} reasoning step {r['step_index']} | {r.get('created_at')}",t,len(fs)))
items.sort()
print(len(items), sum(len(x[3]) for x in items)//1000,'KB')
# split to packs ~230KB chronological
packs=[]; cur=[]; sz=0
for it in items:
    if sz+len(it[3])>230_000 and cur: packs.append(cur); cur=[]; sz=0
    cur.append(it); sz+=len(it[3])
if cur: packs.append(cur)
for i,p in enumerate(packs,1):
    with open(f'{W}/packs/orphans_{i:02d}.md','w') as f:
        f.write(f"# Orphan-formula context pack {i}/{len(packs)}: {p[0][0][:16]} .. {p[-1][0][:16]}\n# Each block is the surrounding text of formulae that appear in NO file of the archive.\n")
        for (t,a,label,text,n) in p:
            f.write(f"\n\n=================== {label} | {n} orphan formula(e)\n{text}\n")
    print(i, p[0][0][:16], p[-1][0][:16], len(p), sum(len(x[3]) for x in p)//1000)
