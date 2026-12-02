import numpy as np, itertools, time
from scipy.stats import spearmanr
from history import E
from ratings import PL, simulate
train=[e for e in E if e['t']<2026.15]
test=[e for e in E if e['contest']=='NZ Nationals 2026']
# actual overall 2026 orders (from the pipes|drums overall lists)
overall26={"G1":["CCS1","AD1","MAN1"],"G2":["EMM","STAC","CEL","INV1","NZP","SABRIS","TAU"],
 "G3":["CCS3","HAM","METRO","AD3","WRH","SSNZ","HB","MAN3"],
 "4A":["ROT","STACB","PAP","EDM","CANB","HOK","INV2ND","CCS4A","WRH4A","COW","SCOTSNZ"],
 "4B":["MAN4","CEL4B","MARL","SCAN","INV4B","FEIL"],
 "JUV":["STAC_JA","INV_JA","MAN_J","STAC_JB","LT","WRH_J","PAP_J","SCC","INV_JB","SCOTSNZ_J","CCS_J"]}
def evaluate(hl,psd,tau,verbose=False):
    m=PL(train,2026.2,hl,psd).fit()
    lp=[];rhos=[];hits=0;cover=0;n=0
    for g,order in overall26.items():
        bands=order if g!='4B' else order+["NSWP","WAIR","VOK","SAILS","WRH4B","HOK4B"]
        for b in bands:
            if b not in m.ix: m.ix[b]=None
        bands=[b for b in bands if m.ix.get(b) is not None]
        ov=simulate(m,bands,6000,tau,seed=1)
        exp=ov.mean(0)
        act=[order.index(b)+1 if b in order else None for b in bands]
        pl=[(b,a) for b,a in zip(bands,act) if a]
        idx=[bands.index(b) for b,_ in pl]
        rhos.append(spearmanr(exp[idx],[a for _,a in pl])[0])
        for (b,a),i in zip(pl,idx):
            p=(ov[:,i]==a).mean(); lp.append(np.log(max(p,1e-4)))
            lo,hi=np.percentile(ov[:,i],[10,90]); cover+= lo<=a<=hi; n+=1
        if verbose: print(g, "rho=%.2f"%rhos[-1], "pred order:",[bands[i] for i in np.argsort(exp)][:len(order)])
    return np.mean(lp), np.mean(rhos), cover/n, rhos
for hl,psd,tau in itertools.product((0.75,1.5,3.0),(0.7,1.5),(0.0,0.4,0.8)):
    lp,r,c,rs=evaluate(hl,psd,tau); print(f"half-life {hl:4} prior_sd {psd:3} season_sd {tau:3}: mean log p(actual place) {lp:+.3f}  mean rho {r:.3f}  80% coverage {c:.2f}  {np.round(rs,2)}",flush=True)
