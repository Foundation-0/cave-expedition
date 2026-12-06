import json, os, re, collections, pickle
W='$WORK/work'
C='$WORK/corpus/tree'
exp=pickle.load(open(W+'/fs_exp.pkl','rb'))
big='\x00'.join(exp[1])
# also add cave-expedition + publish skeletons + mirrors? (mirrors: grep top items later)
import importlib.util
spec=importlib.util.spec_from_file_location('f',W+'/formulas.py')
lost=json.load(open(W+'/formula_orphans.json'))
def norm(s):
    s=re.sub(r'\\(left|right|,|;|!|quad|qquad|displaystyle|bigl|bigr|Bigl|Bigr|big|Big)\b','',s)
    s=re.sub(r'\\(mathrm|operatorname|text|mathbf|mathcal|mathbb|boldsymbol|textbf|mathit)\b','',s)
    return re.sub(r'[\s{}\\]','',s)
def skel(s): return re.sub(r'[^a-z0-9=<>+\-*/^_]','',norm(s).lower())
strict=[]; fuzzy=0
for e in lost:
    sk=skel(e['f'])
    parts=[p for p in re.split(r'=|<|>',sk) if len(p)>=8]
    if not parts:
        # short sides: require whole skeleton substring
        ok = len(sk)>=10 and sk in big
    else:
        longest=max(parts,key=len)
        ok = longest in big
    if ok: fuzzy+=1
    else: strict.append(e)
print('orphans exact',len(lost),'rescued by fuzzy substring',fuzzy,'strict orphans',len(strict))
# origin split and richness
def origin(e): return 'board' if e['where'][0].startswith('board') else 'thinking'
print(collections.Counter(origin(e) for e in strict))
# who
who=collections.Counter()
for e in strict:
    w=e['where'][0].split(':'); who[w[1] if origin(e)=='board' else w[0]]+=1
print(who.most_common(25))
# rank by richness: length, has =, repeated mentions
def score(e):
    f=e['f']; return (('=' in f)*2 + ('\\frac' in f) + ('\\sum' in f or '\\int' in f) + min(len(f),160)/40 + min(e['n'],5)*0.3)
strict.sort(key=score, reverse=True)
json.dump(strict,open(W+'/formula_orphans_strict.json','w'))
with open(W+'/formula_orphans_strict.tsv','w') as f:
    for e in strict: f.write(f"{e['n']}\t{e['where'][0]}\t{e['f']}\n")
for e in strict[:40]: print(e['n'], e['where'][0], '|', e['f'][:230])
