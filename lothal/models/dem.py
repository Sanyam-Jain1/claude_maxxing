# Fetch an SRTM 30 m grid around Lothal from OpenTopoData (public API, 100 pts/request, 1 req/s).
import json, time, urllib.request, sys
import numpy as np
lat0, lat1, lon0, lon1, n = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
lats = np.linspace(lat1, lat0, n); lons = np.linspace(lon0, lon1, n)
pts = [(la, lo) for la in lats for lo in lons]
out = []
for i in range(0, len(pts), 100):
    chunk = pts[i:i+100]
    q = '|'.join(f'{la:.5f},{lo:.5f}' for la, lo in chunk)
    for attempt in range(4):
        try:
            r = json.load(urllib.request.urlopen(f'https://api.opentopodata.org/v1/srtm30m?locations={q}', timeout=60))
            out += [x['elevation'] for x in r['results']]; break
        except Exception as e:
            time.sleep(3)
    else:
        out += [None]*len(chunk)
    time.sleep(1.1)
A = np.array([np.nan if v is None else v for v in out], dtype=float).reshape(n, n)
np.savez(sys.argv[6], elev=A, lats=lats, lons=lons)
print('saved', A.shape, np.nanmin(A), np.nanmax(A))
