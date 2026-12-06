import json, os, re, collections
C='$WORK/corpus/tree'
W='$WORK/work'; P=W+'/packs'; D=W+'/distill'
HOME='[redacted]'
def clean(s): return (s or '').replace(HOME+'/Projects/expedition/','EXP/').replace(HOME,'~')
V=re.compile(r'symlink|toctou|travers|hardlink|o_nofollow|bypass|exploit|forg(?:e|ery|ed)|inject|tamper|fuzz|payload|\bdos\b|privilege|sandbox|credential|malicious|attack|vulnerab|\bcve\b|kallsyms|chmod|fifo|race condition|sanitiz|pickle|spoof|hijack|poison|backdoor|redos|zip bomb', re.I)
HEX=re.compile(r'`?\b[0-9a-f]{12,64}\b`?')
SCI=re.compile(r'(\$|\\frac|theorem|lemma|corollary|conjecture|proof|eigen|lattice|manifold|entropy|Hamiltonian|Laplacian|Schur|polynomial|cohomolog|holonomy|curvature|spectr|quantiz|perplexity|counterexample|falsif|hypothes|identity|bound|closed form|law\b|scaling|measured|KL\b|bpw|kill|null result|refut|insight|pattern|open question|next step|idea)',re.I)
def write_split(name, blocks, cap=240_000, header=''):
    packs=[]; cur=[]; sz=0
    for b in blocks:
        if sz+len(b)>cap and cur: packs.append(cur); cur=[]; sz=0
        cur.append(b); sz+=len(b)
    if cur: packs.append(cur)
    for i,p in enumerate(packs,1):
        open(f'{P}/{name}_{i:02d}.md','w').write(f'# {header} — part {i}/{len(packs)}\n'+''.join(p))
    print(name,len(packs),sum(len(b) for b in blocks)//1000,'KB')
# --- PI directives
t=open(D+'/agents/coordinator/USER_INPUTS.md').read()
blocks=re.split(r'(?=\n\n##### turn \d+ \|)',t)
write_split('pi',[b for b in blocks if b.strip()],cap=150_000,header='PI messages (USER_INPUT turns), chronological')
# --- Kaizen + process docs
k=open(C+'/expedition/cartography/KAIZEN_CHANGELOG.md').read()
kb=re.split(r'(?=\n## )',k)
write_split('kaizen',[HEX.sub('<hash>',b) for b in kb],cap=250_000,header='KAIZEN_CHANGELOG.md (swarm retrospectives)')
docs=''
for n in ['cartography/VALUE_RECOVERY_PROBE1_TRACKS_AND_PUBLISH.md','cartography/VALUE_RECOVERY_PROBE2_USER_REQUESTS.md','cartography/VALUE_RECOVERY_PROBE3_OPEN_PRS_HEALTH.md','docs/ALETHEIA_POST_COMPACTION_RUNBOOK.md','cartography/SESSION_CHECKPOINT_2026-12-01_1547CST.md','cartography/SHARED_WORKSPACE.md','verification/PROTOCOL.md']:
    docs+=f'\n\n\n################ FILE {n}\n'+HEX.sub('<hash>',clean(open(f'{C}/expedition/{n}').read()))
open(P+'/process_docs_01.md','w').write(docs); print('process_docs',len(docs)//1000)
# --- coordinator checkpoints, every 2nd, hash-stripped
ck=open(D+'/agents/coordinator/CHECKPOINTS.md').read().split('######## CHECKPOINT ')[1:]
sel=[('\n\n\n######## CHECKPOINT '+HEX.sub('<hash>',c)) for i,c in enumerate(ck,1) if i%2==0 or i in (1,79)]
sel=[re.sub(r'\n\d+\. \[Message\][^\n]*','',c) for c in sel]
write_split('coord_ck',sel,cap=250_000,header='coordinator compaction summaries (every 2nd), hashes stripped')
# --- late board Nov27..Dec05: briefs truncated, hashes stripped, hardening-heavy paragraphs dropped
rows=[json.loads(l) for l in open(C+'/swarm/board.jsonl')]
def post_text(r,cap=None):
    t=HEX.sub('<h>',clean(r['text']))
    paras=[p for p in re.split(r'\n\s*\n',t) if len(V.findall(p))<2]
    t='\n\n'.join(paras)
    return t[:cap] if cap else t
late=[]
for r in rows:
    if r['time'][:10]>='2026-11-27':
        cap=500 if r.get('kind')=='brief' else 2600
        late.append(f"\n\n##### #{r['seq']} | {r['time']} | {r['agent']} | {r.get('kind') or 'msg'}\n{post_text(r,cap)}")
write_split('late_board',late,cap=250_000,header='board 2026-11-27..12-05 (briefs cut to 500 chars, posts to 2600)')
# --- middle-era negative/verdict posts Nov 21..26 from non-coordinator agents
NEG=re.compile(r'FALSIFIED|REFUTED|RETRACT|KILL(?:ED)?\b|null result|\bNULL\b|does not hold|did not (?:replicate|reproduce|survive)|counterexample|NEEDS_FIX|FRAGILE|PARTIAL|overclaim|no effect|worse than|regress|negative result|not confirmed|fails? to',re.I)
neg=[]
for r in rows:
    if '2026-11-20'<=r['time'][:10]<='2026-11-26' and r.get('kind')!='brief' and NEG.search(r['text']):
        t=post_text(r)
        paras=[p for p in re.split(r'\n\s*\n',t) if NEG.search(p)]
        tt='\n\n'.join(paras)[:2200]
        if len(tt)>200: neg.append(f"\n\n##### #{r['seq']} | {r['time']} | {r['agent']}\n{tt}")
write_split('neg_board',neg,cap=250_000,header='board 2026-11-20..26: paragraphs carrying negative / corrective verdicts')
# --- domain agents: science digest of checkpoints (deduped science lines)
for a in ['fractals-probe','gravity-probe','continuum-bridge','spectral-prover','bio-geometry','silicon-architect','claude-architect','peer-weaver','session-cartographer','torus-telemetry','torus-content','verifier','verifier-2','council-router']:
    cks=open(f'{D}/agents/{a}/CHECKPOINTS.md').read().split('######## CHECKPOINT ')[1:]
    seen=set(); out=[]
    for i,c in enumerate(cks,1):
        lines=[]
        for ln in c.split('\n')[1:]:
            s=ln.strip()
            if len(s)<40 or '[Message]' in s or len(V.findall(s))>=1: continue
            if not SCI.search(s): continue
            s=HEX.sub('<h>',s)
            key=re.sub(r'[\W\d]+','',s.lower())[:90]
            if key in seen: continue
            seen.add(key); lines.append(s[:1500])
        if lines: out.append(f"\n\n######## {a} checkpoint {i} ({c.split(chr(10))[0].split('|')[-1].strip()}) — new science-bearing lines\n"+'\n'.join(lines))
    write_split('ckdigest_'+a,out,cap=250_000,header=f'{a}: science-bearing lines of compaction summaries, deduplicated')
