import json, numpy as np, pandas as pd
from history import E, ENTRY_2027, FEEDER_G3
from ratings import PL, simulate
HL, PSD, TAU, N = 1.5, 1.5, 0.8, 40000
m = PL(E, 2027.2, HL, PSD).fit()
# most recent result per band for context
last = {}
for e in sorted(E, key=lambda e: e['t']):
    n = len(e['order']) + len(e['unplaced'])
    for k, b in enumerate(e['order']):
        last.setdefault(b, {})[e['contest']] = (e['grade'], k + 1, n)
    for b in e['unplaced']:
        last.setdefault(b, {})[e['contest']] = (e['grade'], '7+', n)
def recent(b):
    if b not in last: return "no results in data"
    c = list(last[b])[-1]; g, p, n = last[b][c]
    return f"{c} {g}: {p} of {n}"
rows = []; sims = {}
for gname, entry in ENTRY_2027.items():
    names, ids = list(entry), list(entry.values())
    for b in ids:
        assert b in m.ix, b
    ov = simulate(m, ids, N, TAU, seed=7)
    sims[gname] = (names, ids, ov)
    n = len(ids)
    for j, (nm, b) in enumerate(zip(names, ids)):
        p = np.bincount(ov[:, j], minlength=n + 1)[1:] / N
        lo, hi = np.percentile(ov[:, j], [10, 90])
        rows.append(dict(grade=gname, band=nm, id=b, expected_place=ov[:, j].mean(), p_win=p[0], p_top3=p[:3].sum(),
                         range80=f"{int(lo)}-{int(hi)}", rating=m.rating(b), rating_sd=np.sqrt(m.cov[m.ix[b], m.ix[b]] + TAU**2),
                         most_recent=recent(b), **{f"p{k+1}": p[k] for k in range(n)}))
df = pd.DataFrame(rows)
df['rank'] = df.groupby('grade').expected_place.rank(method='first').astype(int)
df = df.sort_values(['grade', 'rank'], key=lambda s: s.map({g: i for i, g in enumerate(ENTRY_2027)}) if s.name == 'grade' else s)
df.to_csv('predictions_2027.csv', index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 40)
for g in ENTRY_2027:
    x = df[df.grade == g]
    print(f"\n== {g} ==")
    print(x[['rank', 'band', 'expected_place', 'p_win', 'p_top3', 'range80', 'rating', 'rating_sd', 'most_recent']].round(2).to_string(index=False))
# Grade 3 feeder analysis
names, ids, ov = sims["Grade 3"]
fe = [i for i, b in enumerate(ids) if b in FEEDER_G3]
aus = [i for i, b in enumerate(ids) if b in ("BBC", "BBOC", "SCOTCH")]
nzc = [i for i, b in enumerate(ids) if i not in fe and i not in aus]
win = ov.argmin(1)
g3 = {"p_feeder_wins": float(np.isin(win, fe).mean()), "p_australian_band_wins": float(np.isin(win, aus).mean()),
      "p_nz_standalone_band_wins": float(np.isin(win, nzc).mean()),
      "expected_feeder_bands_in_top3": float((ov[:, fe] <= 3).sum(1).mean()),
      "p_both_feeders_top3": float(((ov[:, fe] <= 3).sum(1) == 2).mean()),
      "p_no_feeder_in_top3": float(((ov[:, fe] <= 3).sum(1) == 0).mean())}
print("\nGrade 3:", json.dumps({k: round(v, 3) for k, v in g3.items()}))
json.dump({"settings": dict(half_life_years=HL, prior_sd=PSD, season_sd=TAU, sims=N), "grade3": g3,
           "grade_means": dict(zip(["G1","G2","G3","4A","4B","JUV"], m.mu.round(3).tolist()))}, open('summary_2027.json', 'w'), indent=1)
