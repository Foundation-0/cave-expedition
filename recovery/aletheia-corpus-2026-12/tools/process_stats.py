import json, os, re, collections, statistics as st
C='$WORK/corpus/tree'
W='$WORK/work'
D=W+'/distill/agents'
out={}
rows=[json.loads(l) for l in open(C+'/swarm/board.jsonl')]
mem=json.load(open(C+'/swarm/members.json'))['members']
core=set(os.listdir(C+'/transcripts'))
# ---- 1. worker accounting
posts=collections.defaultdict(list)
for r in rows: posts[r['agent']].append(r)
briefs=[r for r in rows if r.get('kind')=='brief']
briefed=collections.Counter()
for r in briefs:
    for m in re.findall(r'@([A-Za-z0-9_.-]+)',r['text'][:300]): briefed[m]+=1
workers=[n for n in mem if n not in core]
never_posted=[n for n in workers if n not in posts]
done_rx=re.compile(r'\[done\]|\[DONE\]|\bdone\b',re.I)
no_done=[n for n in workers if n in posts and not any(done_rx.search(p['text'][:400]) for p in posts[n])]
one_post=[n for n in workers if len(posts.get(n,[]))==1]
out['workers']={'members_total':len(mem),'with_transcript':len(core),'ephemeral':len(workers),
 'ephemeral_never_posted':len(never_posted),'ephemeral_posted_no_done':len(no_done),'ephemeral_exactly_one_post':len(one_post),
 'briefs_on_board':len(briefs),'models':collections.Counter(m.get('model') for m in mem.values())}
out['never_posted_names']=sorted(never_posted)
out['no_done_names']=sorted(no_done)
# chars written by ephemeral vs core on board
out['board_chars']={'core':sum(len(r['text']) for r in rows if r['agent'] in core),'ephemeral':sum(len(r['text']) for r in rows if r['agent'] not in core)}
# ---- 2. vocabulary shares
HYG=re.compile(r'\b(mutat\w*|BoolOp|tamper\w*|symlink\w*|TOCTOU|0o600|PYC=0|CRLF|sha-?256|SHA256|digest\w*|audit-check|safety-scan|parity|bare `?assert|R5\b|hardening|hardened|fuzz\w*|bypass\w*|manifest|leak\w*|redact\w*|merge-tree|CI\b|GREEN|lint\w*|CodeQL|DCO|rebase\w*|force-push|head_sha|commit|PR ?#\d+|#\d+ (?:merged|open)|receipt\w*)\b',re.I)
SCI=re.compile(r'(\\frac|\\sqrt|\\sum|\\int|\\lambda|\\sigma|\\rho|\\det|\\operatorname|\\mathbb|\\le\b|\\ge\b|\\succeq|theorem|lemma|corollary|conjecture|proof|eigen\w*|lattice|manifold|entropy|Hamiltonian|Laplacian|Schur|polynomial|cohomolog\w*|holonomy|curvature|spectr\w*|quantiz\w*|perplexity|counterexample|falsif\w*|hypothes\w*)',re.I)
HEX=re.compile(r'\b[0-9a-f]{7,64}\b'); CNT=re.compile(r'\b\d+/\d+\b')
def shares(t):
    w=max(1,len(t.split()))
    return {'hyg_per_kw':round(1000*len(HYG.findall(t))/w,1),'sci_per_kw':round(1000*len(SCI.findall(t))/w,1),'hex_per_kw':round(1000*len(HEX.findall(t))/w,1),'nofn_per_kw':round(1000*len(CNT.findall(t))/w,1),'latex_per_kw':round(1000*t.count('$')/2/w,1),'words':w}
byday=collections.defaultdict(str)
for r in rows: byday[r['time'][:10]]+= '\n'+r['text']
out['board_vocab_by_day']={d:shares(t) for d,t in sorted(byday.items())}
ck={}
for a in sorted(os.listdir(D)):
    p=f'{D}/{a}/CHECKPOINTS.md'
    if os.path.getsize(p)==0: continue
    t=open(p).read(); ck[a]=shares(t)
    parts=t.split('######## CHECKPOINT ')[1:]
    ck[a]['n']=len(parts); ck[a]['median_chars']=int(st.median(len(x) for x in parts))
    # early vs late
    k=max(1,len(parts)//3)
    ck[a]['first_third']=shares(''.join(parts[:k])); ck[a]['last_third']=shares(''.join(parts[-k:]))
out['checkpoint_vocab']=ck
# ---- 3. compaction retention of ids and formulas
IDRX=re.compile(r'\b(?:Track[ -]?S\d{1,3}[a-z]?|AUDIT-[A-Z0-9][A-Za-z0-9-]*|Portal[ -]?\d{1,3}|EXP-Q\d+[a-z]?|PREREG-[A-Za-z0-9-]+|OBS-[A-Za-z0-9-]+|Theorem [A-Z0-9]+)\b')
FRX=re.compile(r'\$([^$\n]{8,300}?)\$')
def nf(s): return re.sub(r'[\s{}\\]','',re.sub(r'\\(left|right|,|;|mathrm|operatorname|text|mathbf|mathbb|mathcal)\b','',s))
ret=[]
for a in sorted(os.listdir(D)):
    p=f'{D}/{a}/CHECKPOINTS.md'
    if os.path.getsize(p)==0: continue
    parts=open(p).read().split('######## CHECKPOINT ')[1:]
    for k,c in enumerate(parts, start=1):
        sp=f'{D}/{a}/seg_{k-1:03d}.md'
        if not os.path.exists(sp): continue
        seg=open(sp).read()
        # only the agent's own thinking/said/posts
        ids_b=set(IDRX.findall(seg)); ids_s=set(IDRX.findall(c))
        f_b=set(nf(x) for x in FRX.findall(seg) if re.search(r'[=<>]|\\le|\\ge|\\to',x) and len(nf(x))>=12)
        f_s=set(nf(x) for x in FRX.findall(c))
        later=''.join(parts[k:])  # later checkpoints
        f_later=set(nf(x) for x in FRX.findall(later))
        ret.append({'agent':a,'k':k,'seg_chars':len(seg),'ck_chars':len(c),'ids_before':len(ids_b),'ids_kept':len(ids_b&ids_s),
                    'f_before':len(f_b),'f_kept':len(f_b&f_s),'f_kept_any_later':len(f_b&(f_s|f_later))})
tot=collections.Counter()
for r in ret:
    for k in ('seg_chars','ck_chars','ids_before','ids_kept','f_before','f_kept','f_kept_any_later'): tot[k]+=r[k]
out['compaction_retention_total']=dict(tot); out['compactions']=len(ret)
pa=collections.defaultdict(collections.Counter)
for r in ret:
    for k in ('seg_chars','ck_chars','ids_before','ids_kept','f_before','f_kept','f_kept_any_later'): pa[r['agent']][k]+=r[k]
    pa[r['agent']]['n']+=1
out['compaction_retention_by_agent']={a:dict(v) for a,v in pa.items()}
json.dump(out,open(W+'/process_stats.json','w'),indent=1,default=str)
print(json.dumps({k:out[k] for k in ('workers','board_chars','compaction_retention_total','compactions')},default=str)[:1500])
for a,v in out['compaction_retention_by_agent'].items():
    print(a, v['n'], 'ratio seg/ck', round(v['seg_chars']/max(1,v['ck_chars']),1), 'ids kept', v['ids_kept'],'/',v['ids_before'], 'formulas kept', v['f_kept'],'/',v['f_before'],'any later',v['f_kept_any_later'])
for d,s in out['board_vocab_by_day'].items(): print(d,s)
for a,s in ck.items(): print(a, {k:v for k,v in s.items() if k not in('first_third','last_third')}, 'first',s['first_third']['sci_per_kw'],s['first_third']['hyg_per_kw'],s['first_third']['latex_per_kw'],'last',s['last_third']['sci_per_kw'],s['last_third']['hyg_per_kw'],s['last_third']['latex_per_kw'])
