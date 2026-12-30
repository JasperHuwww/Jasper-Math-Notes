# Three nearby square multiples in a progression

Local draft, 2026-12-27. This strengthens the integer result in [the variance transfer](lsplus-transfer.md) using the same [finite lift](lsplus-fibres.md). An independent local AI review checked §§1–6, including the denominator-one case in (12). No formal verification. All exponents written as terminating decimals are exact.

**Theorem III.** For fixed $1\le s<2$ and $0\le r\le(\log N)^{s+o(1)}$,
$$
\operatorname{LS}_+^r(G_N)\ \ge\ N^{0.401(2-s)-o(1)} .
$$
In particular at $\lfloor\log N\rfloor$ rounds the lower exponent improves from $0.4$ to $0.401$. This is a lower bound for a maximization relaxation.

## 1. The only range needing a new estimate

Use $X=N^{0.599}$, $H=N/X=N^{0.401}$. For odd $d\le H$ and $B=2^\ell X/d$, $\ell\ge0$, let
$$
F_{d,B}(c)=\#\{B<b\le2B,\ (b,d)=1,\ 1\le v\le 2N/B^2,\
                           b^2v\equiv c\bmod d^2\}.
$$
Ignore empty ranges. We claim that all but $o(N)$ integers $1\le i\le N$ simultaneously satisfy
$$ F_{d,B}(2i)\le X/d\qquad (d\le H,\ B\text{ as above}). \tag{1}$$
The mean is $O(N/(Bd^2))=o(X/d)$. By [transfer (2)](lsplus-transfer.md), the fraction violating (1) at given $d,B$ is at most
$$ N^{o(1)}(N/B+N/d)/X^2. $$
Here the residue $2i$ occurs at most $2N/d^2$ times. Summing $N/d$ costs $N^{-0.198+o(1)}$. For $d\le N^{0.398}$ the $N/B$ term sums to $O(N^{1+2(0.398)-3(0.599)+o(1)})=N^{-0.001+o(1)}$. For $B>N^{0.204}$ the sum is $\le N^{1+0.401-0.204-2(0.599)+o(1)}=N^{-0.001+o(1)}$. We are left with
$$
N^{0.398}<d\le N^{0.401},\qquad N^{0.198}\le B\le N^{0.204}. \tag{2}
$$

## 2. Short triples forced by an exceptional class

Every term of $F$ gives $1\le n=b^2v\le8N$ in one class modulo $d^2$. Multiplicity at any $n$ is at most $\tau(n)=N^{o(1)}$. If (1) fails, the class contains at least $N^{0.198-o(1)}$ distinct such $n$, at positions in an interval of length $\le 1+8N/d^2$. More precisely their number $R$ satisfies
$$ (1+8N/d^2)/R \ll N^{o(1)}H/d\le N^{0.003+o(1)} . $$
Divide the interval of positions into pieces containing at most $\lfloor N^{0.004}\rfloor$ consecutive positions. The number of pieces is $o(R)$. Group the numbers in each piece into disjoint triples, losing at most two per piece. Each exceptional $(d,c)$ therefore produces $N^{0.198-o(1)}$ tuples
$$
(d,n,h,g,b_1,b_2,b_3),\quad 1\le n\le8N,\quad 1\le h<g\le N^{0.004},\quad
 N^{0.198}<b_j\le2N^{0.204},
$$
satisfying
$$
(b_1 b_2 b_3,d)=1,\qquad
 b_1^2\mid n,\quad b_2^2\mid n+h d^2,\quad b_3^2\mid n+g d^2. \tag{3}
$$
Only **one** offending block per $(d,c)$ is needed. The tuple remembers $c=n\bmod d^2$, so different exceptional classes cannot charge the same tuple. We next show the total number of tuples is $\le N^{0.993+o(1)}$.

## 3. CRT reduction and a quadratic sum

Fix $h,g,b_1,b_2,b_3$. A necessary condition for (3) is
$$
(b_1^2,b_2^2)\mid h,\qquad (b_1^2,b_3^2)\mid g,\qquad
(b_2^2,b_3^2)\mid g-h ,
$$
since $d$ is coprime to every $b_j$. Discard incompatible tuples. By generalized CRT take $K$ with residues $0,-h,-g$ modulo $b_1^2,b_2^2,b_3^2$ respectively and put $M=\operatorname{lcm}(b_1^2,b_2^2,b_3^2)$. The product divided by all three pairwise gcds is at most the lcm, by prime valuations. Thus
$$ N^{1.176}\le M\le 64N^{1.224}. $$
For each $d$ at most one $n$ works since $n\equiv K d^2\bmod M$. A necessary condition is
$$ \|K d^2/M\|\le8N/M. \tag{4}$$
Here $\|\cdot\|$ denotes distance to the nearest integer. Use dyadic intervals $D\le d<2D$ intersecting (2), so $N^{0.398}/2\le D\le N^{0.401}$. We may take the whole interval in upper bounds. Set
$$
J=\lfloor N^{0.028}\rfloor,\qquad Q=\lfloor D^2 N^{-0.056}\rfloor.
$$
Write $e(x)=\exp(2\pi\mathrm i x)$. Since $JN/M=o(1)$, the indicator of (4) is at most
$4J^{-2}|\sum_{j=1}^J e(jK d^2/M)|^2$. Expanding and summing bounds the count by
$$
O\left(D/J+\max_{1\le f\le J}
       \left|\sum_{D\le d<2D}e(fK d^2/M)\right|\right). \tag{5}
$$
For each $f$ choose by pigeonhole a reduced $a/q$, $1\le q\le Q$, with $|2fK/M-a/q|\le1/(qQ)$. Call the parameters exceptional if **any** such approximation has $q<N^{0.056}$ for any $f\le J$.

For all other parameters, the maximum in (5) is $\le D N^{-0.028+o(1)}$. For completeness put $\alpha=2fK/M$. Square the sum and collect differences of indices. Geometric summation bounds its square by a constant times
$$
D+\sum_{1\le v\le D+1}\min(D,1/\|v\alpha\|).
$$
The minimum is taken as $D$ at integers. Divide the sum into intervals of length at most $\lfloor q/2\rfloor$. Within each, distinct fractional parts are separated circularly by at least $1/(2q)$ since the rational spacing is at least $1/q$ and the difference error is at most $1/(2Q)$. Ordering by distance to zero bounds each block by $O(D+q\log(2q))$. Thus the squared sum is
$$ \ll (D^2/q+D+q)\log(2q)\le D^2 N^{-0.056+o(1)}, $$
as claimed. The total nonexceptional contribution to (3), summed over the dyadic intervals, is at most
$$
N^{2(0.004)+3(0.204)+0.401-0.028+o(1)}
 = N^{0.993+o(1)} . \tag{6}
$$

## 4. Counting the exceptional approximations

The essential restriction is that the numerator $K$ in (4) is prescribed by the three short offsets. For an exceptional approximation,
$$
w=2fqK-aM,\qquad |w|\le M/Q\ll N^{1.224-2(0.398)+0.056}=N^{0.484}.
$$
But $b_1^2\mid w$. Write $w=b_1^2 u$, so $|u|\ll N^{0.088}$. Reducing at the other two squares gives
$$
b_2^2\mid b_1^2u+2fqh,\qquad b_3^2\mid b_1^2u+2fqg. \tag{7}
$$
Both right sides are nonzero. Indeed $0<2fqg\le2N^{0.028+0.056+0.004}<b_1^2$ for large $N$. After fixing $h,g,b_1,u,f,q$, **both** $b_2$ and $b_3$ have only $N^{o(1)}$ choices by the divisor bound. We need not count $a$ separately since the parameters counted already determine the original tuple up to $d,n$. Thus the exceptional contribution even with every $d$ allowed is at most
$$
N^{2(0.004)+0.204+0.088+0.028+0.056+0.401+o(1)}
 =N^{0.785+o(1)}. \tag{8}
$$

By (6) and (8) the number of exceptional classes $(d,c)$ of §2 is $\le N^{0.993-0.198+o(1)}$. Each class accounts for at most $2N/d^2$ vertices $i$ with $2i\equiv c\bmod d^2$. The total exceptional fraction in (2) is therefore
$$ \le N^{0.993-0.198-2(0.398)+o(1)}=N^{-0.001+o(1)} .$$
This proves (1).

## 5. Returning to the lift

Remove the exceptional union once from $W$. Every remaining vertex has, for each $q\le H$, at most $X/q$ low supports and $O((X/q)\log^2 N)$ high witnesses from $d=qa\le H$ by (1). For $H<d\le\sqrt N$ the number of witnesses is $\le N^{o(1)} N/d^2\le N^{o(1)}X/d$ as in [transfer §3](lsplus-transfer.md). The harmonic sum over $a$ gives $A_q(i)\le N^{o(1)}X/q$. The equality tail is $\ll N/(qH)=X/q$. Apply [finite lift (4)](lsplus-fibres.md) with $XH^{s-1}/q^s$ as the envelope up to a subpower factor. This gives $N^{1-o(1)}/(XH^{s-1})=N^{0.401(2-s)-o(1)}$, as claimed. $\square$


## 6. Dyadic optimization. Exponent $9/22$

The preceding proof has generous margins on short rational approximations. A sharper argument keeps the frequency average in (5) and counts approximations at the scale of the actual quadratic sum.

**Theorem III+.** For fixed $1\le s<2$ and $0\le r\le(\log N)^{s+o(1)}$,
$$
\operatorname{LS}_+^r(G_N)\ge N^{(9/22)(2-s)-o(1)} .
$$

**Proof.** Fix $2/5<\rho<9/22$, put $H=N^\rho$, $X=N^{1-\rho}$, and take a sufficiently small fixed $\delta>0$ depending on $\rho$. We prove (1) with these new cutoffs. Split $d,B$ into dyadic ranges $[D,2D),[B_0,2B_0)$ and write
$$
x=\log_N D,\qquad z=\log_N B_0,\qquad t=\rho-x\ge0.
$$
Only $O(\log^2 N)$ boxes occur and a given $d$ has at most one $B$ in a box. Throughout this proof inequalities for exponents may absorb $O(1/\log N)$ from the endpoints. The $N/d$ part of §1 costs $N^{2\rho-1+o(1)}$ in total, and the $N/B$ part costs $N^{x+2\rho-1-z+o(1)}$ per box. Hence we can restrict to
$$
1-2\rho+t-o(1)\le z\le3\rho-1-t+\delta,\qquad
0\le t\le(5\rho-2+\delta)/2+o(1). \tag{9}
$$
In bounding the lower endpoint use $B\ge X/d$. In particular $x$ is bounded away from zero.

As in §2, an exceptional class in a box gives at least $N^{1-\rho-x-o(1)}$ disjoint triples with $1\le h<g\le N^{t+\delta}$. The relative vertex cost per offending class is $O(N^{-2x})$. Thus the target exponent for the **total triple count per box** is strictly less than
$$1-\rho-x+2x=1-t.$$
The CRT modulus obeys $N^{6z-3t-3\delta-o(1)}\le M\le N^{6z+o(1)}$. In particular it exceeds $8N$ for large $N$ since $6z-3t-1\ge5-12\rho+3t-o(1)>0$ for small enough $\delta$. Define
$$G=3z+\rho+2t-1.$$
The trivial triple count is at most $N^{1-t+G+2\delta+o(1)}$. If $G<-4\delta$ this suffices. Otherwise put $V=G+5\delta>0$, $J=\lfloor N^V\rfloor$. We may take $\delta$ so small that throughout (9)
$$
V<6z-3t-3\delta-1,\qquad 2V<x,\qquad 3V+t+\delta<2z. \tag{10}
$$
Indeed (9) gives $G\le10\rho-4-t+3\delta$. The three right-minus-left margins in (10) are at least
$$
5-12\rho-9\delta-o(1),\qquad 8-19\rho+t-16\delta,\qquad 10-24\rho-23\delta
$$
respectively. For the first use $3z-5t-\rho-8\delta\ge3-7\rho-2t-8\delta-o(1)$ and the bound on $t$ in (9). The choice $\delta=(9/22-\rho)/100$ suffices here and below.

Keep the following version of (5), using the first inequality of (10),
$$
\#\{d\text{ satisfying (4)}\}\ll D/J+J^{-1}\sum_{f=1}^J |S_f|,
\qquad S_f=\sum_{D\le d<2D} e(fK d^2/M). \tag{11}
$$
The diagonal and the portion $|S_f|\le D N^{-V}$ save $V$ from the trivial exponent, as needed.

For each fixed $f$, group the larger sums dyadically, writing $|S_f|\asymp D N^{-v}$ with $0\le v\le V+o(1)$, using $v=0$ at the very top. Each such sum yields a reduced $a/q$ with
$$
1\le q\le N^{2v+o(1)},\qquad
|2fqK-aM|\le (M/D^2)N^{2v+o(1)}. \tag{12}
$$
To justify the uniform little-oh here, use the pigeonhole approximation of §3 with $Q=\lfloor D^2 N^{-2v}/(\log N)^4\rfloor$. If $q=1$, (12) follows immediately from the approximation error $M/Q$. For $q\ge2$ the spacing argument of §3 applies with nonempty blocks of length $\lfloor q/2\rfloor$. In the squared-sum bound $O((D^2/q+D+q)\log(2q))$ the last two terms are $o(D^2N^{-2v})$ by (10) and the definition of $Q$. Hence $q\ll N^{2v}\log N$, proving (12).

Reduce (12) as in §4. There are at most
$N^{\max(0,4z-2x+2v)+o(1)}$ choices for the integer $u=(2fqK-aM)/b_1^2$. Both right sides of (7) are nonzero by the third inequality of (10), so $b_2,b_3$ cost only $N^{o(1)}$ after $b_1,u,q,h,g$ are specified. The factors from the offsets, $b_1$, $q$, $u$ and the magnitude of the sum give the upper exponent
$$
2t+2\delta+z+2v+\max(0,4z-2x+2v)+x-v+o(1). \tag{13}
$$
The estimate holds uniformly for each fixed $f$, so summing over $f$ cancels the factor $1/J$ in (11). The bound is increasing in $v$, so insert $v=G+5\delta$. Subtract $1-t$. Up to $o(1)$ the two branches of the maximum give
$$
4z+2\rho+4t-2+7\delta\le14\rho-6+11\delta,\qquad
14z+2\rho+10t-4+17\delta\le44\rho-18-4t+31\delta.
$$
Both are strictly negative for $\rho<9/22$ and sufficiently small $\delta$. The $O(\log N)$ bins for $v$ do not affect the power saving. This proves the claimed total for every remaining box, so (1) holds outside a single $o(N)$ union. Section 5 gives the exponent $\rho(2-s)$ for every such fixed $\rho$, proving Theorem III+ by taking the liminf and then increasing $\rho$ to $9/22$. $\square$

The new limiting box has $t=0$, $x=\rho$, $z=3\rho-1$ and $v=10\rho-4$. In this box the second branch of (13) just balances the target. Closing the full gap to $1/2$ would need additional savings or a different lifting argument. The full centred moment family from transfer §4.1 is not established.

