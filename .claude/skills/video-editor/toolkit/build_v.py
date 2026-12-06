"""build_v.py <scenes module> <theme>: build one ad in the current video folder (mtlib + themes2)."""
import importlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.getcwd())
import mtlib as L
import themes2  # noqa: F401  (registers the extra styles and hooks)
from mtlib import fr

mod_name, theme = sys.argv[1], sys.argv[2]
W_ = json.load(open('work/tx/words.json', encoding='utf-8'))
WORDS = [(w['w'], w['s']) for w in W_]
VO_END = W_[-1]['e']
DUR = fr(VO_END + 1.0)
L.init(DUR, WORDS, theme)
L.ambient(0.0, DUR, 2)   # the style's background under everything: transitions never reveal black
mod = importlib.import_module(mod_name)
emph, skip = mod.build(VO_END)
skip = list(skip) + [(w['s'], w['e']) for w in W_ if w.get('skip')]
L.captions_mt([(w['w'], w['s'], w['e']) for w in W_], 0.4, emph=emph, skip=skip)
L.finish_mt(VO_END, DUR)
print('built', mod_name, theme, 'dur', DUR, 'cues', len(L.c.cues))
for t, s, g in L.c.cues:
    print(f'  cue {t:6.2f} {os.path.basename(s)} {g}')
