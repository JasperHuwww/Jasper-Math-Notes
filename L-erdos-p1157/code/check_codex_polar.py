"""Finite diagnostics for polar-pivots, polar-scales, scale-returns and polar-fibres.

All counting and word identities use integers. The SVD uses a small real
Jacobi iteration with residual checks. No asymptotic inference is tested.
"""
from collections import Counter, defaultdict
from itertools import product, permutations
from math import sqrt, atan2, cos, sin, log, exp
from random import Random

rng = Random(731914)
stat = Counter()
tol = 3e-7


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def add(x, y, a=1., b=1.):
    return [a*u+b*v for u,v in zip(x,y)]


def norm2(x):
    return dot(x,x)


def outer(x,y):
    return [a*b for a in x for b in y]


def spectral(f, h):
    # f is a row-major shadow sign divided by h.
    ft = [f[j::h] for j in range(h)]
    g = [[dot(x,y) for y in ft] for x in ft]
    vec = [[float(i==j) for j in range(h)] for i in range(h)]
    for _ in range(80*h*h):
        _, i, j = max((abs(g[i][j]),i,j) for i in range(h) for j in range(i))
        if abs(g[i][j]) < 1e-14:
            break
        t = atan2(2*g[i][j],g[i][i]-g[j][j])/2
        a, b = cos(t), sin(t)
        for w in (vec,g):
            w[i], w[j] = add(w[i],w[j],a,b),add(w[i],w[j],-b,a)
        for row in g:
            row[i],row[j] = a*row[i]+b*row[j],-b*row[i]+a*row[j]
    factors = []
    rem = f[:]
    for v in vec:
        u = [dot(f[i:i+h],v) for i in range(0,h*h,h)]
        s = sqrt(norm2(u))
        if s < 1e-9:
            continue
        u = [x/s for x in u]
        part = outer(u,v)
        for _, u0, v0, _ in factors:
            assert max(abs(dot(u,u0)),abs(dot(v,v0))) < tol
        rem = add(rem,part,1,-s)
        factors.append((s,u,v,part))
    assert norm2(rem)<1e-17 and abs(sum(s*s for s,*_ in factors)-1)<tol
    return factors


def polar(factors,h,side,rho):
    out = [0.]*(h*h)
    for (s,u,v,part),t in zip(factors,rho):
        arr = (part,outer(u,u),outer(v,v))[side]
        out = add(out,arr,1,t)
    return out


def offsets(fa,fb,w):
    vals = sorted({0.,w}|{log(s)%w for s,*_ in fa+fb})
    for a,b in zip(vals,vals[1:]):
        if b>a:
            yield (a+b)/2,(b-a)/w


def pieces(fac,h,t,w):
    out = defaultdict(lambda:[0.]*(h*h))
    for s,u,v,part in fac:
        j = int((log(s)-t)//w)
        out[j] = add(out[j],part,1,s)
    return out


def move(links,h,f,adj=False):
    out = [0.]*(h*h)
    for i,j in links:
        if adj:
            i,j = j,i
        out[i] += f[j]/h
    return out


def energy(links,ra,rb,h):
    return sum(ra[i*h+p]*rb[j*h+q]
               for match in links for i,j in match for p,q in match)/h


def diagtest(fa,f,links,e,h):
    r = [s for s,*_ in fa]
    px, py = [polar(fa,h,i,r) for i in (1,2)]
    left = energy(e,px,py,h)+dot(f,move(links,h,f))
    sym = 0.
    for match in e:
        c = [[sqrt(s*t)*sum(u[i]*v[j] for i,j in match)
              for t,_,v,_ in fa] for s,u,_,_ in fa]
        sym += sum((c[i][j]+c[j][i])**2 for i in range(len(r))
                   for j in range(len(r)))/(2*h)
        assert abs(sum(c[i][i] for i in range(len(r)))-len(match)/h)<tol
    assert abs(left-sym)<tol
    assert left+tol>=2*sum(len(l)**2 for l in e)/(h**3*len(r))
    stat["polar identity"] += 1


def pairtest(fa,fb,f,g,links,e,ep,h):
    r = [s for s,*_ in fa]
    t = [s for s,*_ in fb]
    rho = [max(0,s-2*sum(t)/h) for s in r]
    x,y = polar(fa,h,1,rho),polar(fa,h,2,rho)
    u,v = polar(fb,h,1,t),polar(fb,h,2,t)
    lf = move(links,h,g)
    cost = energy(e,x,v,h)*energy(ep,u,y,h)
    assert dot(polar(fa,h,0,rho),lf)**2<=cost+tol
    stat["mixed polar"] += 1
    if not rho or sum(rho)==0:
        stat["zero tail"] += 1
    if rng.random()>.3:
        return
    lg = move(links,h,f,True)
    base = norm2(add(lf,f,1,.25))+norm2(add(lg,g,1,.25))
    for w in (1.5,8.,80.):
        d = err = 0.
        for off,prob in offsets(fa,fb,w):
            a,b = pieces(fa,h,off,w),pieces(fb,h,off,w)
            tot = dif = 0.
            for j in set(a)|set(b):
                tot += norm2(add(move(links,h,b[j]),a[j],1,.25))
                tot += norm2(add(move(links,h,a[j],True),b[j],1,.25))
                dif += abs(norm2(a[j])-norm2(b[j]))
            assert dif**2<=32*tot+tol
            d += prob*dif
            err += prob*tot
        assert err<=base+6/(exp(1)*w)+tol and d*d<=32*err+tol
        stat["offset integrals"] += 1


def group(order):
    if order!=6:
        return [[(i+j)%order for j in range(order)] for i in range(order)]
    p = list(permutations(range(3)))
    return [[p.index(tuple(x[j] for j in y)) for y in p] for x in p]


def project(g,h):
    # Symmetric subspace on distinct pairs orthogonal to unary sums.
    sums = [sum(g[i*h+j] for j in range(h) if i!=j) for i in range(h)]
    tot = sum(sums)/(2*(h-1))
    v = [(s-tot)/(h-2) for s in sums]
    out = [(g[i*h+j]-v[i]-v[j]) if i!=j else 0.
           for i,j in product(range(h),repeat=2)]
    assert max(abs(sum(out[i:i+h])) for i in range(0,h*h,h))<tol
    assert abs(dot(g,out)-norm2(out))<tol
    return out


def listcheck(fac,matches,m,h,side):
    def act(a,match):
        r = [0.]*(h*h)
        for mm in match:
            for i,j in mm:
                for k,l in mm:
                    if side==1:
                        r[j*h+l] += a[i*h+k]/h
                    else:
                        r[i*h+k] += a[j*h+l]/h
        return project(r,h)
    basis = []
    for i in range(h):
        for j in range(i):
            v = [0.]*(h*h)
            v[i*h+j] = v[j*h+i] = 2**(-.5)
            basis.append(project(v,h))
    chi = k4 = overlap = 0.
    for i in range(m):
        names = [(i,j) if side==1 else (j,i) for j in range(m)]
        vectors = [project(polar(fac[e],h,side,[s for s,*_ in fac[e]]),h) for e in names]
        overlap += sum(dot(x,y)**2 for x in vectors for y in vectors)/m**3
        for e in names:
            actions = [act(x,matches[e]) for x in basis]
            k4 += sum(dot(x,y)**2 for x in actions for y in actions)/m**2
            chi += sum(norm2(act(x,matches[e])) for x in vectors)/m**3
    assert chi**2<=overlap*k4+tol
    stat["overlap bounds"] += 1
    stat["positive overlap"] += int(chi>tol)


def test(m,h,rate):
    table = group(m)
    k = sum(table[i][j]==table[j][i] for i,j in product(range(m),repeat=2))//m
    n = m*h
    cells = list(product(range(m),repeat=2))
    t = {}
    matches, fac, signs = {}, {}, {}
    for a in cells:
        i,l = a
        pp = [rng.sample(range(h),h) for _ in range(3)]
        f = [-1/h]*(h*h)
        e = [[] for _ in range(h)]
        for x,y in product(range(h),repeat=2):
            if rng.random()>=rate:
                continue
            z = pp[2][(pp[0][x]+pp[1][y])%h]
            t[i*h+x,l*h+y] = table[i][l]*h+z
            e[z].append((x,y))
            f[x*h+y] = 1/h
        signs[a],fac[a],matches[a] = f,spectral(f,h),e
    if h>=3:
        for side in (1,2):
            listcheck(fac,matches,m,h,side)
    adj = defaultdict(list)
    p = defaultdict(set)
    q = mass = one = 0
    for a in cells:
        i,l = a
        for j in range(m):
            s = table[i][j]
            r = next(x for x in range(m) if table[x][l]==s)
            b = r,j
            p[a].add(b)
            e,ep = matches[i,j],matches[r,l]
            links = []
            for match,other in zip(e,ep):
                for x,u in match:
                    for w,y in other:
                        xy = i*h+x,l*h+y
                        wu = r*h+w,j*h+u
                        assert t[xy[0],wu[1]]==t[wu[0],xy[1]]
                        adj[xy].append(wu)
                        links.append((x*h+y,w*h+u))
                        mass += 1
                        one += (xy in t)
                        q += (xy in t and wu in t)
            if a==b:
                diagtest(fac[a],signs[a],links,e,h)
            pairtest(fac[a],fac[b],signs[a],signs[b],links,e,ep,h)
    assert sum((1-2*(xy in t))*(2*(wu in t)-1)
               for xy in adj for wu in adj[xy]) == 4*one-mass-4*q
    two = {(a,b):len(p[a]&p[b]) for a in cells for b in cells}
    assert sum(v*v for v in two.values())==k*m**4
    for a in cells:
        for b in p[a]:
            assert sum(two[a,c] for c in p[b])==m*k
            stat["name steps"] += 1
    words = Counter()
    cols = defaultdict(list)
    for x,y in t:
        cols[x].append(y)
    for x,u in product(range(n),repeat=2):
        for y,v in product(set(cols[x])&set(cols[u]),repeat=2):
            words[t[x,y],t[x,v],t[u,y],t[u,v]] += 1
    ordinary = sum(v*v for v in words.values())
    trans = sum(v*words[a,c,b,d] for (a,b,c,d),v in words.items())
    paths = {xy:Counter(uv for it in nbr for uv in adj[it])
             for xy,nbr in list(adj.items())}
    assert trans==sum(v*v for row in paths.values() for v in row.values())
    assert all(row[xy]==len(adj[xy]) for xy,row in paths.items())
    legal = {(table[x][y],table[x][v],table[u][y],table[u][v])
             for x,u,y,v in product(range(m),repeat=4)}
    both = {(a,b,c,d) for a,b,c,d in legal if (a,c,b,d) in legal}
    assert len(legal)==m**3 and len(both)==k*m*m
    stot = sum(words.values())
    si = sum(v for w,v in words.items() if tuple(x//h for x in w) in both)
    assert (ordinary-trans)*n**4 >= m*stot**2-2*m*stot*si+k*stot**2
    stat["incompatible weight"] += stot-si
    # Lower test on the squared walk after deleting its physical diagonal.
    for b in cells:
        w, tau = rng.uniform(.25,5),rng.uniform(.025,.7)
        bins = pieces(fac[b],h,rng.random()*w,w)
        tests = [[1/h]*(h*h)]
        tests.extend([x/sqrt(max(tau,norm2(row))) for x in row] for row in bins.values())
        xi = max(s for s,*_ in fac[b])
        for a in cells:
            if not two[a,b]:
                continue
            for x,y in product(range(h),repeat=2):
                start = a[0]*h+x,a[1]*h+y
                row = [0]*(h*h)
                for (u,v),count in paths.get(start,{}).items():
                    if (u//h,v//h)==b and start!=(u,v):
                        row[(u%h)*h+v%h] = count
                assert sum(dot(row,t)**2 for t in tests) <= (1+xi/sqrt(tau))*norm2(row)+tol
                stat["frame rows"] += 1
    stat["hosts"] += 1


if __name__=="__main__":
    for m in (1,2,3,4,6):
        for h in (2,3,4,5):
            for rate in (.2,.5,.75,1.):
                test(m,h,rate)
    print(sorted(stat.items()))
