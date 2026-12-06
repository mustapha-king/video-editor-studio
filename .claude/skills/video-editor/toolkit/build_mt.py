"""build_mt.py <n>: build the motion-graphics edit for mt<n> (run inside the video folder)"""
import importlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.getcwd())
n = sys.argv[1]
import mtlib as L
from mtlib import fr

W_ = json.load(open('work/tx/words.json'))
WORDS = [(w['w'], w['s']) for w in W_]
VO_END = W_[-1]['e']
DUR = fr(VO_END + 1.0)
L.init(DUR, WORDS, {'0': 'neon', '1': 'paper', '2': 'gold'}[n])
mod = importlib.import_module(f'scenes_mt{n}')
emph, skip = mod.build(VO_END)
L.captions_mt([(w['w'], w['s'], w['e']) for w in W_], 0.4, emph=emph, skip=skip)
L.finish_mt(VO_END, DUR)
print('built mt' + n, 'dur', DUR, 'cues', len(L.c.cues))
