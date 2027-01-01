# Finite reduction for the rate from the request forest

[PROOF, provisional, high priority independent review] For every fixed $r>t\ge2$ the effective local coefficient of the request forest has upper limit at most two as the number of blocks grows. Its supremum is consequently a maximum over an effectively finite list. This concerns the sufficient rate of this method. The numerical size of the finite list can be very large.

Use [independent forest](independent-forest.md) throughout. Let $K$ be a tight angle component of $m$ represented blocks with $A$ member angles, $\tau$ the vertex cover number of the member graph, $\ell=r-t$, $s=\ell+1$. The independent families $I\in\mathcal I(K)$ are maximal tight subfamilies of size at least two with no member angle. Write $i=|I|$ in sums. Let $R$ be the number of external requests before any length cutoff, $H=|\mathcal I(K)|$, and $Z=R+H$. Thus
$$
          \ell\big(m(m-1)-2A\big)
           =R+\sum_I i\big(\ell(i-1)+1\big).                        \tag{1}
$$
This is a count within $K$. Ambient suppliers do not change it.

## 1. Exact growth of the unrestricted count

Take any spanning growth from a member angle. Each prefix inherits exactly the member angles on its blocks by nonmerger. Suppose we insert a block $D$ with old $t$-set $T$ and $\ell$ fresh points. Write $n$ for the prefix size before insertion and $d$ for the number of its member neighbours there.

Each previous maximal independent family $I$ either stays the same or becomes $I\cup\{D\}$, the latter exactly when $T\subseteq V(I)$. Indeed such an extension is tight and independent by persistence of independence under closure. Any tight independent family through $D$ of size at least three has tight independent remainder upon deleting $D$, and all of $T$ lies in its support by tightness and the fresh points. Extend this remainder to an old maximal family, which therefore extends by $D$. This proves the assertion, including maximality and the absence of mergers. The only other new maximal families are pairs $\{E,D\}$. Write $p$ for the number of extensions, $u$ for the sum of their sizes **before** extension, and $h$ for the number of new maximal pairs.

Let $r_D$ be the number of unrestricted requests at the new root $D$ in the extended prefix. The point partition at $D$ gives
$$
                r_D=\ell(n-d)-\ell u-p-(\ell+1)h .
$$
The change in the right hand sum of (1), excluding $R$, is $2\ell u+p+2(\ell+1)h$. The change on the left is $2\ell(n-d)$. Hence
$$
                   \boxed{\Delta R=2r_D+p,\qquad
                          \Delta Z=2r_D+p+h.}                        \tag{2}
$$
In particular individual losses of old requests need not decrease the total. The initial angle has $R=H=0$. Each maximal family starts at size two and then grows by one per extension, so
$$
                 \sum_I(i-2)\le R,\qquad \sum_I(i-1)\le Z.           \tag{3}
$$

## 2. Persistence at a fixed shorter length

Fix an integer $l\ge2$. Count only requests certified by a tight family of size at most $l$ through a member angle at the root and using the point. Keep both full exclusions as in [request forest §1](request-forest.md). Also count one per maximal $I$ admitting a tight $S\subseteq K$ through a member angle with $|S\cap I|\ge2$ and $|S\setminus I|\le l-1$. Call the sum $Z_l$. Then
$$
                      Z_l\ \text{is nondecreasing during growth}.   \tag{4}
$$
Indeed, a counted $I$ persists or extends with its old certificate. An old short request $(E,z)$ can disappear only at a new maximal pair $\{E,D\}$ with $T\setminus E=\{z\}$. To check this directly, the projection at $E$ can acquire only fresh points. An extended old independent family through $E$ also acquires only fresh points. Thus an old outside point previously requested there can become excluded only through a newly created pair. This loses at most one old request per such pair. Attach $D$ to its old short certificate. The resulting family is tight, since $T$ is contained in the old support, and now contains $E,D$. It certifies this new internal selection at cost at most $l-1$ outside the pair. These credits are distinct, proving (4).

Take $l=\lfloor(\tau+3)/2\rfloor$ at the **final** component and use that one fixed $l$ at all prefixes. It is at most $m$. Every counted selection at the end passes the host transfer of independent forest §4, since $2l-3\le\tau$. On any tight spanning subfamily $B$ of size $l$ all requests and all maximal families count, using $B$ itself as a certificate. Such a family can be taken first in a growth. Consequently
$$
                          Z_l(K)\ge Z(B).                            \tag{5}
$$
No cover test on smaller prefixes is being assumed. Testing with a moving cutoff in the reverse direction would require additional justification.

## 3. A superlinear lower bound at full length

Set
$$
 D_0=s(t+2)/2,\qquad C_0=(2\ell+1)D_0+1,\qquad
 L=\max(\{0\}\cup\{|I|:I\in\mathcal I(K)\}).
$$
The member graph induced by **any** $q$ blocks has at most $D_0q$ angles. Indeed [mark times §§2–4](mark-times.md) distribute two units per angle to its own endpoints with individual load at most $2D_0$. Drop all contributions of angles outside the induced graph. There is no assumption that the induced family itself is tight.

We claim
$$
 \begin{split}
 m(m-1-2D_0)&\le (L+2/\ell)Z,\\
 L(m-L)&\le D_0m+(1+1/\ell)Z,\qquad
 m-L\ge(m-1)/C_0 .                                                   \tag{6}
 \end{split}
$$
For the first inequality use (1) and $R+\sum i=Z+\sum(i-1)\le2Z$. For the others assume $L>0$, fix a largest $I$ and put $C=K\setminus I$. A pair across $I,C$ is a member angle, a pair within another maximal family, or neither. There are at most $D_0m$ of the first kind. Each other maximal family $J$ contributes at most $|J|-1$ pairs across the cut since it intersects $I$ at most once. This gives at most $Z$ of the second kind. The number of the third kind even in the entire member graph is $(R+\sum i)/(2\ell)$ by (1), since the internal pairs of maximal families are disjoint. This proves the middle inequality.

Each $F\in C$ meets $V(I)$ in at most $t-1$ points by closedness inside $K$. Hence all its member neighbours in $I$ contain the same $(t-1)$-face if there are any, and their projections off $F$ are pairwise disjoint by packing. With $d_I,d_C$ the two member degrees at this block, connected projection gives
$$
                     s d_I\le \ell(d_I+d_C)+1 .
$$
Summing yields $A\le(2\ell+1)A(C)+|C|\le C_0|C|$. The member graph is connected, so $A\ge m-1$. This proves (6).

In particular $Z=\Omega_{t,r}(m^{3/2})$. More explicitly for $m\ge4D_0+2$,
$$
  \frac{m^2}{2}\le
            (2C_0 D_0+2/\ell)Z+2C_0(1+1/\ell)Z^2/m.                \tag{7}
$$
One may use $Z\ge c_0m^{3/2}$ with
$$
 c_0=\min\{1/[4(2C_0D_0+2/\ell)],\ 1/\sqrt{8C_0(1+1/\ell)}\}.
$$
Indeed one term in (7) must be at least $m^2/4$.

## 4. A cover bound from the links

Put $C_1=D_0(1+t+(t-1)s^2)$. Then
$$
                            A\le m+C_1\tau.                          \tag{8}
$$
Fix a minimum vertex cover $P$ and write $U=K\setminus P$. Call $E\in U$ exceptional if it has at least $t+1$ points in $V(P)$. There are at most $t\tau$ such blocks, since $x$ of them together with $P$ span at most $r\tau+(\ell-1)x$ points and the sparse lower bound gives $x\le t\tau-t-1$ when $x>0$. Thus the angles on $P$ together with the exceptional blocks are at most $D_0(1+t)\tau$ by the induced estimate.

For each remaining $E\in U$ take a tree of links connecting its $d_E$ projected entries. A pair $F,G$ of neighbours giving one such link belongs to $P$. Their two $(t-1)$-faces in $E$ are distinct and their union has size at most $t$ by the definition of exceptional. Thus their common part has size $t-2$. There is a further common point outside $E$, so $F,G$ form an angle and it links to the original angles. Indeed the point of $E\cap G$ not in $F$ gives the link at $F$. This is a member angle in $P$. For a fixed $F,G$ the block $E$ is determined by the $t-2$ common points chosen from $F\cap G$ and one point each of $F\setminus G,G\setminus F$, since these $t$ points have a unique owner. There are at most $(t-1)s^2$ choices. Therefore the sum of $d_E-1$ over the remaining $E$ is at most $(t-1)s^2D_0\tau$. Each has all neighbours in $P$. Adding back one per such $E$ proves (8).

## 5. Effective finiteness

Fix $0<\theta\le1$ and put
$$
       \Lambda(K)=\frac{2A}{m+\theta(Z_l-1)},\qquad
                     l=\lfloor(\tau+3)/2\rfloor.
$$
This is the coefficient giving rate $\rho=1/(\ell+1/\Lambda)$ in [request forest (8)](request-forest.md). Any valid extra selections only decrease it. Equations (5) and (7) show $Z_l\ge c_0 l^{3/2}$ whenever $l\ge4D_0+2$. If $\Lambda(K)\ge2$, then $\theta Z_l\le (D_0-1)m+\theta$ by the induced estimate on $K$. Thus
$$
 \tau\le 2\max\left(4D_0+2,\left(\frac{(D_0-1)m+\theta}{c_0\theta}
                                   \right)^{2/3}\right),\qquad
 \Lambda(K)\le \frac{2m+2C_1\tau}{m-\theta}.                        \tag{9}
$$
In particular $\Lambda(K)\le 2+O_{t,r,\theta}(m^{-1/3})$ uniformly. Equivalently, if $A\ge(1+\varepsilon)m$ for fixed $\varepsilon>0$, then $Z_l\gg_{t,r,\varepsilon}m^{3/2}$ and $\Lambda(K)=O_{t,r,\varepsilon}(m^{-1/2})$.

The maximum over all component sizes occurs at an effectively bounded size. For instance a triangle with core of size $t-2$, three crossing points and $\ell$ private points per block has $m=A=3$, $Z_l=0$, so its coefficient is $6/(3-\theta)>2$. An explicit cutoff can be obtained by bounding the maximum in (9) by $C_2m^{2/3}$ with $C_2=\max(4D_0+2,(D_0/(c_0\theta))^{2/3})$. For $m\ge2$ the excess over two is at most $(8C_1C_2+4\theta)m^{-1/3}$. Choose $m$ beyond the cube of this numerator divided by the desired positive excess, i.e. beyond $((8C_1C_2+4\theta)/\varepsilon)^3$. There are finitely many block systems on $\ell m+t+1$ points at every remaining size, and the predicates are all finite. These coarse cutoffs establish finiteness but are not practical enumeration bounds.

For a proposed coefficient $L_0>2$ it suffices to check (8) of request forest only on this finite list with $\rho=1/(\ell+1/L_0)$. The host bound then follows at all fixed $k$ from (9) of that note. This reduction concerns a sufficient local inequality and does not decide the optimal host threshold. In particular for $(4,5)$ the test at $\rho=204/245$ amounts to $L_0=204/41$. The finite gap between the small computations and the full tail remains open.

## 6. Checks

[Direct tests](check_finite_forest.py), seed 1505. At each prefix rebuild the member angles by common flags, enumerate all subsets and compute the maximal families and short counts separately. The test checks (1)–(4) for lengths two through eleven, the induced angle estimate on all subsets, (6) and (8) on the prefixes. Across 180 random growths and 15 planted ones it passed 1,950 prefixes, 1,755 insertions and 17,550 short comparisons. There were 894 new maximal pairs, 119 extensions and 6,881 erased short requests summed across lengths. The random run alone saw at most one extension per step.

In a linear triple system the ordered family
~~~
xab yac bcw awp xpu ypv byr arq xqs yqt xyd
~~~
extends two distinct maximal pairs at the last insertion, those on zero-based blocks $4,5$ and $8,9$. Appending $t-2$ common points and $\ell-1$ private points per block preserves both extensions. An earlier attempted seed using $auq$ instead of $byr,arq$ failed the spanning test when adding $yqt$ and is not used. No finite data are needed for the asymptotic proof.
