# Agent D: ceiling of the record form (twin projections (9) / cross probes (§3)) when every
# pair price is FREE (constraints (8),(12), cross-probes (5) and the e0 cap dropped), keeping
# only the structural constraints on alpha, beta, g, z0, y and the vertex conditions of row
# charge §3.  CAP=True adds g <= 2 min(alpha,.04), forced by the §7 price structure
# (g_j <= 2t, t = min(g_j, alpha, .04)).  [NUMERICAL EVIDENCE] grid search, floats.
B,C=.2072,.2432
def val(y,z0,g,b0,cap):
    sig=32/(4+y)**2-1; J=8*y*y/(4+y)**2
    al=(sig-g)*(1-z0)**2/2; be=sig-al
    if not (0<al<=.1 and be-al>g and 2*g<=z0*(be-al)): return None
    if cap and g>2*min(al,.04): return None
    b=.60-al; W=b+.20; a0=.6525*(1-W); l=2*a0*C; L0=a0*(C*C-.0485)
    if not (l<=b/6 and b/6-l<=.26*(W-b) and 2*a0*C*C/B<b): return None
    return (1/3-B*b+L0-al/2-b0)/(1+z0*(sig-g)+J-b0)
def search(b0,cap,ys,zs,gs):
    best=(0,None)
    for y in ys:
        for z0 in zs:
            for g in gs:
                v=val(y,z0,g,b0,cap)
                if v and v>best[0]: best=(v,(y,z0,g))
    return best
for cap in (False,True):
    for b0 in (0.0,2.867e-5):
        v,(y,z,g)=search(b0,cap,[i/100 for i in range(30,100)],[i/100 for i in range(1,100)],[i/1000 for i in range(0,301)])
        # local refinement
        v,(y,z,g)=search(b0,cap,[y+i/2000 for i in range(-20,21)],[z+i/2000 for i in range(-20,21) if 0<z+i/2000<1],[max(0,g+i/20000) for i in range(-20,21)])
        print('cap=%s b0=%g ceiling ~ %.6f at y=%.4f z0=%.4f g=%.5f'%(cap,b0,v,y,z,g))
