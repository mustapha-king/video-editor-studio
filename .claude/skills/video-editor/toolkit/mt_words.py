"""mt_words.py N: transcript -> words.json with fixes"""
import json, os, re, sys
n = sys.argv[1]
M = os.path.expanduser('~/editor-v1/mt')
t = json.load(open(f'{M}/audio/tx_mt{n}.json')); W = t if isinstance(t, list) else t.get('words', t)
W = [dict(w=x['text'], s=x['start'], e=x['end']) for x in W]
RULES = {
 '0': [(['era'],['Naira']), (['sweet'],[]), (['2025'],['25']), (['resident'],['resin'])],
 '1': [(['era'],['Naira']), (['2500'],['250,000']), (['250'],['250,000']), (['semiinarian'],['10','million','Naira']), (['years'],['Naira'])],
 '2': [(['years'],['Naira']), (['was','10'],['worth','10']), (['flow'],['floor']), (['advertis'],['advertising']), (['master'],['Mastery']), (['innovation'],['renovation'])],
}[n]
DROP = {'0': [], '1': [(53.8, 57.0)], '2': []}[n]
def norm(w): return re.sub(r'[^\w]', '', w).lower()
out, i = [], 0
while i < len(W):
    if any(a <= W[i]['s'] < b for a, b in DROP): i += 1; continue
    hit = None
    for pat, rep in RULES:
        if i + len(pat) <= len(W) and all(norm(W[i+k]['w']) == pat[k] for k in range(len(pat))):
            hit = (pat, rep); break
    if hit:
        pat, rep = hit
        last = W[i+len(pat)-1]['w']; tr = re.search(r'[.,?!]+$', last); tr = tr.group(0) if tr else ''
        for k, r in enumerate(rep):
            src = W[i+min(k, len(pat)-1)]
            out.append(dict(w=r + (tr if k == len(rep)-1 else ''), s=src['s'], e=src['e']))
        i += len(pat)
    else:
        out.append(W[i]); i += 1
os.makedirs(os.path.expanduser(f'~/editor-v1/videos/mt{n}/work/tx'), exist_ok=True)
json.dump(out, open(os.path.expanduser(f'~/editor-v1/videos/mt{n}/work/tx/words.json'), 'w'), indent=1)
print(n, len(out), 'words')
