"""Exact integer interval certificates for diffuse-rows §9."""
from fractions import Fraction


# All coefficients are divided by 10^7. Threshold keys are divided by 1000.
cases = {
    3: {"P": [0,717545,2061242,1196426],
        "C": {125: 1176029,150: 90845,200: 90754,225: 60448,250: 90600,300: 150842,375: 150684,425: 571321,850: 570487,900: 179955},
        "D": {750: 110576,940: 116524,960: 35439},
        "m": 425496,
        "mass": [2929222,206154,124272]},
    4: {"P": [0,1175563,2912560,689795,-891255],
        "C": {125: 1744700,150: 85010,200: 78474,225: 47949,250: 65357,300: 204893},
        "D": {750: 138162,940: 441443,960: 105181},
        "m": 595989,
        "mass": [2256134,309609,193619]},
    5: {"P": [0,527951,3075127,2832961,-1295271,-1800450],
        "C": {150: 1524310,200: 169170,225: 107732,250: 520361,300: 37903},
        "D": {800: 76657,940: 191160,960: 107997},
        "m": 262367,
        "mass": [2534760,60274,157187]},
    7: {"P": [0,216113,3122150,4975253,-1631771,-5888218,235108,2319142],
        "C": {150: 1421168,200: 232366,225: 743947},
        "D": {750: 25365,800: 21821,960: 296439},
        "m": 161201,
        "mass": [2550169,12911,118225]},
}
scale = 10**7
grid = 3200


def verify(k, case, target):
    m0,m1,m2 = case['mass']
    m, p = case['m'], case['P']
    assert len(p) == k+1 and k >= 3
    c, d = case['C'], case['D']
    assert all(0 <= a < 1000 and a*grid % 1000 == 0 and b >= 0
               for table in (c,d) for a,b in table.items())
    curvature = sum(i*(i-1)*abs(x) for i,x in enumerate(p))
    curvature += 2*(sum(c.values())+sum(d.values()))
    limits = []
    for j in range(-grid,grid+1):
        poly = sum(coeff*j**i*grid**(k-i) for i,coeff in enumerate(p))
        hinge = sum(b*(grid+j)*max(0,j-a*grid//1000) for a,b in c.items())
        hinge += sum(b*(grid-j)*max(0,-j-a*grid//1000) for a,b in d.items())
        h = hinge*grid**(k-2)
        limits.extend([
            m0*grid**k+(m-scale)*j*grid**(k-1)+poly+h,
            m1*grid**k+m*j*grid**(k-1)+poly+h,
            m2*grid**k-poly+h,
        ])
    # The linear chord differs from each polynomial by at most curvature/(8*grid^2).
    assert min(limits)*8 > curvature*grid**(k-2)
    bound = m0+m1+2*m2
    bound += sum(2*b*Fraction(1000-a,1000)**2 for a,b in c.items())
    bound += sum(4*b*Fraction(1000-a,1000)**2 for a,b in d.items())
    bound /= scale
    assert bound < Fraction(target,10000)
    print(k, 'upper bound', bound, 'checks',len(limits),
          'curvature',curvature,'scaled minimum',float(Fraction(min(limits),grid**k)))


if __name__ == '__main__':
    for degree, target in [(3,6310),(4,6222),(5,6097),(7,6057)]:
        verify(degree,cases[degree],target)
