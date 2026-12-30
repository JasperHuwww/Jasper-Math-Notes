exec(open("/private/tmp/claude-1429503521/s/343206985868/scratchpad/ax2/kakeya.py").read().split("for Y,e in")[0])
import sys
for Y,e in [(1000,2.2),(300,2.5),(160,2.8),(160,3.0),(80,3.33),(50,3.6)]:
    th=1/e; pred=2*th/(4*th-1)
    res=[run(Y,e,6,s) for s in (1,2)]
    x,L,k,m0,_=res[0]; m=max(r[4] for r in res)
    print(f"theta={th:.3f} (Y={Y}, x={x}, L={L}, k~{k:.0f}): optimised M/L={m/L:.2f}  predicted 2θ/(4θ-1)={pred:.2f}")
