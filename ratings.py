"""Plackett-Luce band ratings with time decay, grade-level priors and Monte Carlo placings."""
import numpy as np
from scipy.optimize import minimize

from history import E, ENTRY_2027

GRADES = ["G1", "G2", "G3", "4A", "4B", "JUV"]
ENTRY_GRADE = {"Grade 1": "G1", "Grade 2": "G2", "Grade 3": "G3", "Grade 4A": "4A", "Grade 4B": "4B", "Juvenile": "JUV"}


def band_grades(events):
    g = {}
    for e in sorted(events, key=lambda e: e["t"]):
        for b in e["order"] + e["unplaced"]:
            g[b] = e["grade"]
    for gname, m in ENTRY_2027.items():
        for b in m.values():
            g[b] = ENTRY_GRADE[gname]
    return g


class PL:
    def __init__(self, events, t_now, half_life=1.5, prior_sd=1.0):
        self.events = events
        self.grade_of = band_grades(events)
        self.bands = sorted(self.grade_of)
        self.ix = {b: i for i, b in enumerate(self.bands)}
        self.gix = np.array([GRADES.index(self.grade_of[b]) for b in self.bands])
        self.w = np.array([e["w"] * 0.5 ** ((t_now - e["t"]) / half_life) for e in events])
        self.prior_sd = prior_sd
        self.n = len(self.bands)

    def _unpack(self, x):
        return x[:self.n], x[self.n:]

    def objective(self, x):
        s, mu = self._unpack(x)
        f = 0.0
        g = np.zeros_like(x)
        for e, w in zip(self.events, self.w):
            idx = [self.ix[b] for b in e["order"]]
            rest = [self.ix[b] for b in e["unplaced"]]
            full = idx + rest
            ex = np.exp(s[full] - s[full].max())
            # suffix sums over remaining bands at each placed position
            for k in range(len(idx)):
                pool = full[k:]
                pe = ex[k:]
                Z = pe.sum()
                f -= w * (s[idx[k]] - s[full].max() - np.log(Z))
                g[idx[k]] -= w
                g[pool] += w * pe / Z
        # hierarchical prior s ~ N(mu_grade, sd), weak prior on mu
        r = s - mu[self.gix]
        f += 0.5 * np.sum(r ** 2) / self.prior_sd ** 2 + 0.5 * np.sum(mu ** 2) / 25
        g[:self.n] += r / self.prior_sd ** 2
        np.add.at(g[self.n:], self.gix, -r / self.prior_sd ** 2)
        g[self.n:] += mu / 25
        return f, g

    def fit(self):
        x0 = np.zeros(self.n + len(GRADES))
        res = minimize(self.objective, x0, jac=True, method="L-BFGS-B")
        self.x = res.x
        self.s, self.mu = self._unpack(res.x)
        # Laplace approximation: numerical Hessian from analytic gradients
        h = 1e-4
        H = np.zeros((len(x0), len(x0)))
        for i in range(len(x0)):
            xp = res.x.copy(); xp[i] += h
            xm = res.x.copy(); xm[i] -= h
            H[i] = (self.objective(xp)[1] - self.objective(xm)[1]) / (2 * h)
        H = (H + H.T) / 2
        self.cov = np.linalg.inv(H + 1e-9 * np.eye(len(x0)))[:self.n, :self.n]
        return self

    def rating(self, b):
        return self.s[self.ix[b]]


def simulate(model, bands, n_sims=20000, season_sd=0.5, seed=0, events=("MSR", "MED")):
    """Monte Carlo finishing places. Each sim draws the band's rating (parameter uncertainty
    plus season change), then each event adds Gumbel noise (Plackett-Luce). Overall = sum
    of event places, MSR breaks ties."""
    rng = np.random.default_rng(seed)
    ii = [model.ix[b] for b in bands]
    mean = model.s[ii]
    cov = model.cov[np.ix_(ii, ii)] + season_sd ** 2 * np.eye(len(ii))
    L = np.linalg.cholesky(cov + 1e-9 * np.eye(len(ii)))
    S = mean + rng.standard_normal((n_sims, len(ii))) @ L.T
    places = np.zeros((n_sims, len(ii)))
    tiebreak = None
    for k, _ in enumerate(events):
        perf = S + rng.gumbel(size=S.shape)
        pl = (-perf).argsort(1).argsort(1) + 1
        places += pl
        if k == 0:
            tiebreak = pl
    overall = np.lexsort((tiebreak, places), axis=1) if False else None
    key = places + tiebreak / 100.0
    overall = key.argsort(1).argsort(1) + 1
    return overall
