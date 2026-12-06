import os, sys, time, urllib.request, csv

CATS = {
 'wedding': [35845533, 31841380, 30297186, 29865467, 17223872, 32295189, 39942323, 34995158, 39266151, 36731824, 32515227, 32047707,
             39942373, 39942375, 39942387, 39942381, 34488822, 33552019, 33551939, 37967114, 28119484, 30549100],
 'birthday': [40044788, 38473395, 20152747, 20152750, 10033473, 29480073, 36572151, 33992631, 20152745, 15304193, 40044789, 35532065],
 'corporate': [38649010, 25752085, 39680007, 16856352, 16856088, 16856351, 16856361, 8761674, 6949925, 8349235, 17471217, 8761739, 27769510, 10550102],
 'party': [36608663, 36109478, 30708867, 29997391, 34067459, 38140930, 30410602, 16856278, 28928759, 31483494],
 'decor': [38628499, 33038402, 37293015, 33038401, 37190288],
 'realestate': [41086758, 36622171, 32656347, 38512083, 27938900, 38511754, 40825499, 36622014, 33052786, 39546739],
 'hotel': [14210678, 39772679],
}
OUT = os.path.expanduser('~/editor-v1/shared/ng')
os.makedirs(OUT, exist_ok=True)
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'
rows, ok, bad = [], 0, []
for cat, ids in CATS.items():
    for k, pid in enumerate(ids, 1):
        fn = f'{cat}_{k:02d}.jpg'
        dst = os.path.join(OUT, fn)
        url = f'https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w=1500'
        if not (os.path.exists(dst) and os.path.getsize(dst) > 20000):
            try:
                req = urllib.request.Request(url, headers={'User-Agent': UA})
                data = urllib.request.urlopen(req, timeout=60).read()
                open(dst, 'wb').write(data)
                time.sleep(0.4)
            except Exception as e:
                bad.append((fn, pid, str(e)[:60]))
                continue
        ok += 1
        rows.append([cat, fn, pid, f'https://www.pexels.com/photo/{pid}/'])
w = csv.writer(open(os.path.join(OUT, 'manifest.csv'), 'w', newline='', encoding='utf8'))
w.writerow(['category', 'file', 'pexels_id', 'source_page'])
w.writerows(rows)
print('downloaded', ok, 'failed', bad)
