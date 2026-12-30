# Comparing the two multiplicity regimes across common rows

[PROOF, provisional hand proof for independent audit] We continue [pivot transfer §5](pivot-transfer.md). The crucial observation is that two different spectral tests, on small and large multiplicities, each force a constant sign on a neighbourhood in the **same graph**. The chosen signs can differ. The opposite matching gives the same conclusion on rows where neither test initially applies.

**Continuation.** [Common outputs §§1–4](common-outputs.md) resolves the intermediate multiplicity issue at quadratic configuration count under (1), with no separate input rank hypothesis. The subcubic rate variant has an additional condition. The tests below at subcubic count are independent of that continuation.

## 1. Statement

Use the half setting of [centre split §1](../centre-split.md) with $N=o(n^3)$, output $Y$ and
$$
                         K_-+|Q_*|=o(1).                         \tag{1}
$$
Normalize singular values as $\lambda_i(A)=\sigma_i(A/n)$ in decreasing order and $T_A(r)=\sum_{i>r}\lambda_i(A)^2$. Write $\|\cdot\|_2$ for the matrix or vector norm in uniform probability. Then
$$
 \boxed{\quad T_f(r)+T_h(q)=o(1),\quad rq=o(n)
       \quad\Longrightarrow\quad
          T_g(k)=o(1)\text{ for some }k=o(n).\quad}              \tag{2}
$$
The ranks are positive integers and may vary. In particular two approximations of rank $o(\sqrt n)$ suffice. Equivalently in the conclusion, for every fixed $L$ the squared mass of $g/n$ at singular values at most $L/\sqrt n$ tends to zero. This follows by the argument of [missing energy §1](missing-energy.md). There is **no** condition on the multiplicity distribution in (2). The individual $o(n)$-rank conclusions of missing energy are insufficient to give the hypothesis $rq=o(n)$.

In fact choose integer thresholds $1\le l\le u\le n$ so that
$$
      (r+q)l=o(n),\qquad \min(r,q)=o(u).                          \tag{3}
$$
The result still holds if the number of triangles with $l<m<u$ is $o(n^3)$. For (2) take $l=u$ strictly between the two scales $\min(r,q)$ and $n/(r+q)$, with both ratios diverging. The bound also has a version for complementary orders in §6.

Use triangles at labels $b,s$ with three missing outer pairs
$$
        (a,s,t),(i,b,t),(i,s,c),\qquad
                  F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $P_b:A_b\to B_b$ for the matching, $T_b$ for its inverse, and $m=m(a,b,c)$ for the full multiplicity. For $p\in A_b$ put
$$
 z=P_b p,\quad W=g(p,c)g(a,z),\quad x=g(p,t),\quad
 D_{bs}=\{p\in A_b:f(p,s)=h(s,P_b p)\},\quad M_{bs}=A_b\setminus D_{bs}.
$$
By [missing paths (2)](../missing-paths.md), off $o(n^4)$ tests in total,
$$
  W= f(p,s)\quad(p\in D_{bs}),\qquad
  W=-x f(p,s)\quad(p\in M_{bs}).                                 \tag{4}
$$
An integral over triangles and tests below means their sum divided by $n^4$. For each $b,s$ the allowed $p$ and the selected triangles form a rectangle if we restrict to either $D_{bs}$ or $M_{bs}$, and $a,i,t,c$ separately parametrize the triangle list injectively there.

Choose $k=o(n)$ with
$$
   (r+q)l+n\min(r,q)/u=o(k),\qquad
                         \sqrt{k}\lambda_{k+1}(g)=o(1).         \tag{5}
$$
This is possible by first increasing the left side by a sufficiently slowly diverging factor, then choosing among dyadic multiples within $o(n)$ as in [one product §2](one-product.md). Let $D=g^{[k]}$ be the leading terms restored to entry scale and $R=g-D$. We use $\lambda_1(R)\le1/\sqrt{k}$ as well as (5). On any of the rectangles just described a pairing of $R$ with $D$ in the same coordinates costs at most $\sqrt k\lambda_{k+1}(g)=o(1)$ in the $n^{-2}$ normalization per $b,s$. Also
$$
       n^{-3}\sum_s\sum_{v,w\in A_s}
              |R(v,P_s w)+R(w,P_s v)|^2=o(1).                  \tag{6}
$$
For $g$ this is the usual angle flip. For $D$ use the inherited skew proof of [one product §2](one-product.md), then subtract. All three applications retain full denominators.

## 2. Small multiplicity kills the residual on agreement

We claim
$$
                     \int_{m\le l,\ p\in D_{bs}} R(p,c)^2=o(1). \tag{7}
$$
Fix $a,b$. Use rows $p$ and columns $s$, keeping only the selected triangles $m\le l$ and $p\in A_b$. The column $s$ is well defined since $a,b,s$ determine $t,i,c$ in order. Form the matrix with these columns $R(p,c)g(a,P_b p)$, padded with zero. Its normalized operator norm is at most $\sqrt l\,\lambda_1(R)$ since each $c$ occurs at most $l$ times and the sign factor is a row sign. The mean squared matrix norm over $a,b$ is at most one by injectivity of $c$ at $b,s$.

Pair this matrix with
$$
                 V_b(p,s)=1_{A_b}(p)(f(p,s)+h(s,P_b p))/2.
$$
Replacing $f,h$ by their respective leading terms costs $o(1)$ on average by Cauchy–Schwarz. Indeed row restriction and the partial bijection of rows preserve the separate error bounds. The approximant has rank at most $r+q$ and norm at most one. The pairing thus costs at most $\sqrt{(r+q)l/k}+o(1)=o(1)$. But $V_b$ vanishes on disagreement and equals $W$ on agreement off the errors of (4). A single residual factor has squared integral at most one, so the same substitution is valid here. We have proved
$$
                    \int_{m\le l,\ p\in D_{bs}} R(p,c)g(p,c)=o(1).
$$
Replace $g$ by $R$ using the separation in (5) at **fixed $b,s$**, giving (7). No rank bound is asserted after selecting entries of an arbitrary matrix.

## 3. Large multiplicity kills the residual on disagreement

We claim
$$
                     \int_{m\ge u,\ p\in M_{bs}} R(p,t)^2=o(1). \tag{8}
$$
First suppose $r\le q$. On the $p,s$ matrix at fixed $a,b$ keep $m\ge u$ and use columns $1_{A_b}W$. This matrix has at most $n/u$ distinct nonzero columns since each distinct $c$ uses at least $u$ occurrences before any restriction. Multiply entrywise by $f(p,s)$, first replacing $f$ by its rank-$r$ approximation. The error in norm is $o(1)$ uniformly, since the original $W$ test is bounded. The new rank is at most $rn/u$ by expanding products. Its norm is at most one. The pairing with $R(p,t)$ costs at most $\sqrt{rn/(uk)}+o(1)=o(1)$ since $t=P_s a$ is injective at fixed $a$. By (4) the unapproximated entries are
$$
                      Wf(p,s)=1_{D_{bs}}(p)-x1_{M_{bs}}(p)
$$
outside the charged errors on $A_b$. The first term paired with $R(p,t)$ is $o(1)$ by its operator norm on every rectangle at fixed $b,s$, since the set $D_{bs}$ does not depend on $t$. Subtracting gives the pairing of $R$ with $g$ on the mixed tests. Apply (5) on those rectangles to get (8).

For $q<r$, at the same $a,b$ multiply by $h(s,P_b p)$ instead. Its approximation is a row relabelling of the rank-$q$ approximation of $h^\top$. On agreement the result is still $+1$ and on disagreement it is $+x$. The opposite sign of this term does not affect the conclusion. As in §2 the angle and path errors are paired with only one residual and are negligible by Cauchy–Schwarz.

The coordinates in (7) and (8) differ. They cannot be combined just by adding their left sides.

## 4. A common-row test in the same graph

Fix $\epsilon>0$ and use the graph $J(p,z)=1_{\{|R(p,z)|>\epsilon\}}$. For each matching $s$ put
$$
      v_s(y,b)=f(y,b)h(b,P_s y)\quad (y\in A_s),\qquad
      w_s(z,b)=v_s(T_s z,b)\quad (z\in B_s).
$$
A common row $i\in A_s\cap A_b$ has $v_s(i,b)=-v_b(i,s)$ off $o(n^3)$ choices by the angle flip at $i$. Likewise a common symbol $z$ has $w_s(z,b)=-w_b(z,s)$ off $o(n^3)$ choices by the flip there.

First consider the order with $v_s(i,b)=-1$. Thus $c=P_s i$ is outside $B_b$ and $t=P_b i$ lies in $B_s$ apart from angle errors. Taking $a=T_s t$ gives the triangle of §1 except for $o(n^3)$ choices by the flips at $t,s$. Each failed flip determines the candidate and a missing multiplicity range in (3) discards another $o(n^3)$ choices. There is a sign $\xi_{sbi}$ for which
$$
 \#\{s,b,i,y:\ i,y\in A_s\cap A_b,\ v_s(i,b)=-1,\ 
           J(i,P_s y)=1,\ v_s(y,b)\ne \xi_{sbi}\}=o(n^4).         \tag{9}
$$
The two choices are as follows.

* For $m\le l$ take $\xi_{sbi}=+1$. If $v_s(y,b)=-1$ then $P_s y\notin B_b$ and $P_b y\in B_s$ off the angle errors, so $y\in D_{bs}$. Equation (7) kills $R(y,c)=R(y,P_s i)$ in squared mean. Use (6) at $s$ to obtain the threshold conclusion for $R(i,P_s y)$.
* For $m\ge u$ take $\xi_{sbi}=-1$. If $v_s(y,b)=+1$, then $P_s y\in B_b$. Put $p=T_b(P_s y)$. We have $p\notin A_s$ off the angle errors at $P_s y$, since $y\in A_b$. Thus $p\in M_{bs}$ with $P_b p\in B_s$. Equation (8) kills $R(p,t)=R(p,P_b i)$. Use (6) at $b$ to obtain the conclusion for $R(i,P_b p)=R(i,P_s y)$.

If both alternatives apply use either one. In either application each bad angle has at most $n$ choices of the other row, each original triangle and test determines $y$ in its branch, and each use of (6) has at most $n$ extensions. For the latter in the second branch, given $b,p,i$ choose $s$, then $y=T_s(P_b p)$. One can threshold each factor at $\epsilon/2$ before applying the squared mean estimates. All errors are counted with bounded indicators after thresholding.

### 4.1. Removing the restriction on the second row

For fixed $s,i$ let $L=\{y\in A_s:J(i,P_s y)=1\}$. As $b$ varies, for either sign $\xi$ the number of $y\in L\cap A_b$ with $v_s(y,b)\ne\xi$ differs from half the corresponding count in all of $L$ by $o(n)$ in absolute mean over $b$, uniformly in $s,i$. Indeed the difference equals
$$
                 \tfrac14\sum_{y\in L}
                          \big(f(y,b)-\xi h(b,P_s y)\big).
$$
Use cut discrepancy for each sum and injectivity of $P_s$. This uniformity permits $\xi$ to depend on $b$ and permits restriction of the averaged error to the relevant $b$. Thus (9) holds with $y\in A_s$ alone. Equivalently, on common rows $i$ negative in this order, the signs $w_s(z,b)$ are constant up to $o(n^4)$ errors on $z\in B_s$ with $J(i,z)=1$.

### 4.2. Moving to the opposite matching

Now take any common row $i$. If $v_s(i,b)=+1$, apply the preceding conclusion with $s,b$ interchanged, then use $w_s(z,b)=-w_b(z,s)$ on **common symbols**. If $v_s(i,b)=-1$ simply restrict to common symbols. Thus for some sign $\zeta_{sbi}$ we have
$$
 \#\{s,b,i,z:\ i\in A_s\cap A_b,\ z\in B_s\cap B_b,\ 
            J(i,z)=1,\ w_s(z,b)\ne\zeta_{sbi}\}=o(n^4).          \tag{10}
$$
The common-symbol condition is important in the first case. Here the graph $J$ is the same in both orders. It depends only on the ambient $g$ and the threshold. In particular switching does not require the two triangles to have comparable multiplicities.

For fixed $s,i$ remove $z\in B_b$ from (10) in the same way as in §4.1. This time on the list $z\in B_s$ with $J(i,z)=1$ the difference from half the unrestricted error is the sum of $(h(b,z)-\zeta_{sbi} f(T_s z,b))/4$. Use the two cut estimates and injectivity of $T_s$. We obtain (10) with $z\in B_s$ alone.

## 5. Contradiction from two neighbours

In (10) with the second restriction removed, take two neighbours $z,z'\in B_s$ of $i$. Their signs agree except on $o(n^5)$ choices with $i\in A_s\cap A_b$, since each error leaves at most $2n$ choices of the other neighbour and its placement. Remove $i\in A_b$ at cost of its factor $1/2$ and $o(n^5)$ errors. Indeed for fixed $s,z,z'$ the row set $\{i\in A_s:J(i,z)J(i,z')=1\}$ is independent of $b$, and the sign disagreement is a function only of $b$. This is precisely a cut test of $F$. Thus
$$
   \sum_s\sum_{i\in A_s}\sum_{z,z'\in B_s}
       J(i,z)J(i,z')\,d(w_s(z,\cdot),w_s(z',\cdot))=o(n^4),     \tag{11}
$$
where $d$ is normalized Hamming distance on labels.

If $J$ has positive density on a subsequence, then
$$
          \sum_s\sum_{i\in A_s,z\in B_s}J(i,z)
                    =\tfrac n4\sum_{i,z}J(i,z)+o(n^3)
$$
by the common-neighbour estimate for $F,H$. By Cauchy–Schwarz the mass on the left of (11) before inserting $d$ is $\Omega(n^4)$. Hence with a slowly vanishing tolerance there are $\Omega(n^3)$ pairs $s,z,z'$ whose profiles are that close, dropping $i$ at cost at most $n$. But $w_s(z,\cdot)$ is precisely the product vector of the real edge $(T_s z,s,z)$. Taking the largest ball at each $s$ contradicts [product columns §1 (1)](../product-columns.md), whose proof uses a six-cycle in a dense family of real edges.

Consequently $R\to0$ in probability. No uniform integrability of $R^2$ is needed: by orthogonality $\|R\|_2^2=\langle R,g\rangle\le\mathbb E|R|\to0$ since $\|R\|_2\le1$. This proves (2) and the version (3).

## 6. Only one order needs large multiplicity

There is a useful additional sufficient condition. Suppose $T_f(r)+T_h(q)=o(1)$ and choose $u\le n$ with $\min(r,q)=o(u)$. At each ordered pair $b,s$ let $L_{bs}$ count its triangles with $m<u$. Instead of requiring the small-multiplicity argument of §2 assume
$$
                         \sum_{b,s} L_{bs} L_{sb}=o(n^4).         \tag{12}
$$
Then the same conclusion $T_g(k)=o(1)$ holds at some $k=o(n)$. This version needs a rank approximation for only the smaller of the two ranks. One can set the other equal to $n$ and omit the first term on the left of (5).

Indeed take $\xi_{sbi}=-1$ throughout (9). For a hypothetical exception with $v_s(y,b)=+1$ the opposite triangle is
$$
               (p,b,u'),\quad(y,s,u'),\quad(y,b,w),
       \qquad u'=P_s y,\quad p=T_b u',\quad w=P_b y .
$$
The three holes follow from the flips at $u',y,b$ off the usual exceptions. If the forward triangle has $m\ge u$, use §4 as before. If the opposite triangle has multiplicity at least $u$, test it by $i\in A_s$. This is a mixed test since $F(i,b)=1$ and $H(b,P_s i)=0$. Thus (8) directly kills $R(i,u')=R(i,P_s y)$. Each opposite triangle and test specifies the common rows in order. The remaining records cost at most the sum in (12), proving (9). Continue with §§4.1–5.

In particular, under (1), suppose for every fixed $C$ only $o(n^3)$ triangles at $d_{bs}\ge-\eta_n$ have $m\le C\sqrt n$, where $\eta_n\downarrow0$ slowly enough to retain one order off $o(n^2)$ pairs. By [missing energy §7](missing-energy.md) with $R_n=\sqrt n$ we may take $r,q=o(\sqrt n)$, so (2) applies. Alternatively, $u=\lceil\sqrt n\rceil$ gives (12). More generally positive residual mass at a fixed bounded singular scale would force positive mass of *paired* opposite lists below each threshold $u$ with a vanishing adjacent tail at rank $o(u)$.

The remaining issue is the intermediate range where neither rank comparison applies and the opposite order can also be small. Even complete concentration at sublinear rank is a necessary spectral condition in this argument, not a contradiction to the half regime.

## 7. A simultaneous combinatorial test without any spectral hypothesis

Here we need only the half regime and $N=o(n^3)$. Let $J\subseteq X\times Z$ have density bounded below. For a triangle $\tau$ write
$$
 \begin{split}
   I_{bs}&=\{y\in A_s\cap A_b: P_s y\notin B_b\},\\
   C_{bs}&=\{y\in A_s\cap A_b: P_s y\in B_b\},\\
   a_\tau&=n^{-1}\sum_{y\in I_{bs}}1_J(i,P_s y),\qquad
   b_\tau=n^{-1}\sum_{y\in C_{bs}}1_J(i,P_s y).
 \end{split}
$$
This notation $C_{bs}$ is local to this section. Then
$$
                   \liminf n^{-3}\sum_\tau a_\tau b_\tau>0.      \tag{13}
$$
In particular there are $\Omega(n^3)$ triangles at which **both** lists of neighbours are linear. No invariance of $J$ under moves is assumed.

Indeed on a contrary subsequence choose $\xi_{sbi}$ for each triangle as the majority sign of $v_s(y,b)$ among the indicated neighbours, using either value for ties. The minority size divided by $n$ is at most $\sqrt{a_\tau b_\tau}$. By Cauchy–Schwarz its total is $o(n^4)$ before division by $n$, giving (9) with this $J$. Negative common rows which do not give triangles still cost only $o(n^3)$ by the angle condition. Now §§4.1–5 give the contradiction. The list count itself involves no path estimates.

An application to arbitrary separated ranks makes the limitation of the spectral approach more precise. Suppose (1) holds, $T_f(r)+T_h(q)=o(1)$ and $k$ is separated with $\liminf T_g(k)>0$. For any $1\le l\le u\le n$ satisfying
$$
             (r+q)l=o(k),\qquad n\min(r,q)/u=o(k),
$$
there must be positive triangle mass at $l<m<u$ with both lists linear for $J=\{|R|>\epsilon\}$, for some fixed $\epsilon>0$. Indeed $R=g-g^{[k]}$ has positive absolute mean by orthogonality and hence such a threshold gives positive density. The tests in §§2–4 kill the first list in mean at $m\le l$ and the second at $m\ge u$. Use (13) on the remainder. Either one-sided exclusion works alone with its own rank condition.

## 8. Rates

For (2) put $r_0=\min(r,q)$ and take $l=u=\lceil\sqrt{nr_0/(r+q)}\rceil$. Then both terms on the left of (5) are $O(\sqrt{nrq})$ since $rq=o(n)$. For **any** integer rank sequence $j$ with $\sqrt{nrq}=o(j)$, one can choose a separated $k\le j$ satisfying (5), hence $T_g(j)=o(1)$. For example, rank approximations at exponents $\alpha,\beta$ with $\alpha+\beta<1$ imply a rank approximation at every exponent exceeding $(1+\alpha+\beta)/2$. Here an approximation means vanishing normalized squared error.

In the one-order case (12), it suffices to have $n\min(r,q)/u=o(j)$. Thus if for some $1/2<\alpha<1$ the favourable multiplicities escape every fixed multiple of $n^\alpha$ apart from negligible mass, [missing energy §7](missing-energy.md) gives $r,q=o(n^{1-\alpha})$. Using $u=\lceil n^\alpha\rceil$ gives $T_g(\lceil n^{2-2\alpha}\rceil)=o(1)$. In fact the approximating ranks for $g$ can be taken $o(n^{2-2\alpha})$ by decreasing $j$ slowly. These rates are conditional on (1). They provide no automatic lower bound on the multiplicities in an arbitrary half-regime square.

[DATA] [check_residual_diamonds.py](check_residual_diamonds.py) checked 6,480 rank bounds, 22,375 mixed tests, 3,049 small and 2,161 large switches, 2,144 opposite pairs, 76,972 mask identities and 24,468 common symbols on 114 boards. It records the 8,554 failed common-row flips separately. These are finite bookkeeping and numerical projection checks, not a proof of (13) or the asymptotic statements.

## 9. A marked version on a single row

There is a stronger form of (13) with a shorter final step. Mark an arbitrary subset $E_0$ of the actual edges. Write $S_i=\{s:(i,s,P_s i)\in E_0\}$, and $Z_i=\{z:(i,z)\in J\}$ for an arbitrary graph $J$. Suppose that for some $\delta>0$, at least $\delta n$ rows $i$ satisfy
$$
                     |S_i|,\ |Z_i|\ \ge\delta n.
$$
Then
$$
       \boxed{\quad\liminf n^{-3}
             \sum_{\tau:\ b,s\in S_i} a_\tau b_\tau>0.\quad}     \tag{14}
$$
In particular the two edges meeting at the central row may be marked, and the two lists both test membership of the **same prescribed symbol set at that row**. Only the half hypotheses with subcubic count are needed. Neither the test rows $y$ nor the edge on the other row $a$ are marked.

Suppose (14) fails along a subsequence. As in §7 the minority argument gives (9) with $b,s\in S_i$ and $J$ as here. Steps 4.1 and 4.2 hold with the same restriction. In fact for given $s,i$ the estimates are uniform over restrictions of $b$, and the restriction is unchanged by switching $s,b$. Thus some signs $\zeta_{sbi}$ satisfy
$$
  \sum_i\sum_{b,s\in S_i}\sum_{z\in B_s\cap Z_i}
                1_{\{w_s(z,b)\ne\zeta_{sbi}\}}=o(n^4).
$$
Choose one of the indicated rows $i$ with error $o(n^3)$ and fix $S=S_i$, $Z'=Z_i$. For all but $o(n^2)$ pairs in $S^2$, the set $B_s\cap B_b\cap Z'$ has size $|Z'|/4+o(n)$ by two cut estimates on $H$. This is uniform in $Z'$. On these common symbols the two products are opposite by the angle flip, with $o(n^3)$ exceptions in all. Consequently
$$
                     \zeta_{sbi}=-\zeta_{bsi}
                     \quad\text{off }o(n^2)\text{ pairs in }S^2 .
$$
Take the graph of real edges $e=(p,s,z)$ with $s\in S,z\in Z'$ on the two input parts. It has $(1/2+o(1))|S||Z'|$ edges by cut of $H$. For $e$ of label $s$ use $w_e(b)=f(p,b)h(b,z)$. Off $o(n^4)$ ordered pairs $e,e'$ of this graph, with labels $s,b$, respectively, we have
$$
                       w_e(b)w_{e'}(s)=-1.
$$
Indeed a failed prediction leaves at most $n$ choices of the other edge, and an exceptional label pair admits at most $n^2$ choices. On adjacent edges there are only $o(n^3)$ exceptions by the angle flip directly.

The dense graph has $\Omega(n^6)$ labelled simple six-cycles by the sixth singular moment and deletion of $O(n^5)$ repeated-vertex walks. An exceptional adjacent pair spoils at most $O(n^3)$ cycles, and a disjoint pair at most $O(n^2)$. On a surviving cycle all fifteen pair comparisons are negative. Their product must be positive, since for each test label the six products multiply to one by paired endpoints and every self-comparison uses the positive self-test. This contradiction proves (14) directly. It also supplies an alternative to §5 without the final cut removal or a separate product-column lemma.

Equivalently, for any fixed $\delta>0$ the lower tail at zero of
$$
   \min_{\substack{S\subseteq\{s:i\in A_s\},\,Z'\subset Z\\
                         |S|,|Z'|\ge\delta n}}
          n^{-2}\sum_{\tau:\,\text{central row }i,\ b,s\in S}
                            a_\tau(Z') b_\tau(Z')
$$
vanishes over uniform $i$ in the iterated limit, with an empty minimum interpreted as one. In these lists $Z'$ is used in place of $Z_i$. Otherwise choose minimizers independently at a positive fraction of rows, working along a subsequence where these minima tend uniformly to zero. Set $S_i=\varnothing$ on other rows and apply (14).

### 9.1. A local spectral hypothesis with a global conclusion

In (2), (3), (12) and the associated rank rates, it is enough to know the required rank approximations on a **single common dense set of labels** $S$, i.e. for $f1_S$ and $1_Sh$ with full denominators. The conclusion still concerns the whole matrix $g$. In §§2–3 use only $b,s\in S$. At fixed $a,b$ the tested columns now all lie in $S$, so replacing the two signs uses only the restricted approximations. The large multiplicity rank bound still uses the original full number of occurrences before any restriction. The switch is symmetric in the two labels. If the threshold graph $J$ is dense then a positive fraction of rows have $|Z_i|$ linear and all but $o(n)$ rows have $|S_i|=|S|/2+o(n)$ for $S_i=\{s\in S:i\in A_s\}$ by cut. Thus (14) contradicts the marked form of (9). For (12) the same reasoning works with the sum of opposite list products restricted to $S^2$.

The freedom to take $S_i$ different at different rows in (14) is a combinatorial conclusion. When using the spectral estimates one must still justify the matrix approximation at fixed $a,b$ as $s$ varies. Separate low-rank approximations chosen after seeing the central row are not used in §9.1.

## 10. Explicit row bound

In fact for all but $o(n)$ rows $i$, **uniformly** over $S\subseteq\{s:i\in A_s\}$ and $Z'\subseteq Z$ with $\alpha=|S|/n,\ \theta=|Z'|/n$,
$$
 \boxed{\quad
   \frac1{n^2}\sum_{\tau:\,\text{central row }i,\ b,s\in S}
           \min(a_\tau(Z'),b_\tau(Z'))
                    \ge \frac{\alpha^4\theta^2}{46080}-o(1).
       \quad}                                                     \tag{15}
$$
In particular the sum with the product instead of the minimum is at least $\alpha^6\theta^4/46080^2-o(1)$ in the same normalization, by Cauchy–Schwarz and at most $|S|^2$ choices. This makes (14) quantitative. For the proof it suffices to keep both fractions bounded below by an arbitrary fixed positive constant, since a fixed positive violation requires both fractions bounded below.

Take a typical row $i$ where all but $o(n^2)$ common label pairs obey the opposite sign rule and the negative order gives a valid triangle. The global $o(n^3)$ angle error gives this simultaneously for all restrictions. Write $p$ for the left side in (15). Choosing the majority predictions as in §7 costs at most $pn^3+o(n^3)$ exceptions to (9) at this row. Let $e$ be the number of failed predictions of $w_s(z,b)$ as in §9, with $s,b\in S$ and $z\in B_s\cap Z'$, divided by $n^3$. Then
$$
                         e\le 8p+o(1).                            \tag{16}
$$
Indeed the first cut removal costs a factor two. Transferring to both orders on common symbols costs at most two since an error can be used once directly and once in the opposite order. The flip errors on common symbols are $o(n^3)$ even before any restrictions. Removing the common-symbol requirement costs a final factor two. Each cut removal has uniform $o(n^2)$ additive error for fixed $s,i$.

Let $B_0$ be the number of ordered pairs in $S^2$ with equal predicted signs, divided by $n^2$. The common-symbol comparison gives
$$
                       \theta B_0/4\le 2e+o(1)
$$
by the common-neighbour estimate in mean and at most two uses of each failed prediction. In the graph on $X,Z'$ of edges labelled in $S$, the fraction with denominator $n^4$ of ordered edge pairs with positive comparison is at most
$$
                 2\theta e+\theta^2 B_0\le 10\theta e+o(1).
$$
A prediction error and a specified label for the other edge allow at most $|Z'|$ choices of that edge. An exceptional label pair allows at most $|Z'|^2$ choices.

There are $(\alpha\theta/2+o(1))n^2$ graph edges by cut of $H$. Thus the number of ordered simple six-cycles, starting in $X$, is at least $(\alpha^6\theta^3/64-o(1))n^6$ by the largest singular value bound on the $n$ by $|Z'|$ adjacency matrix, after deleting repeated vertices. Adjacent errors spoil $o(n^6)$ choices. Among the nine nonadjacent pairs some comparison must be positive. For each of the nine placements a fixed ordered pair of disjoint edges has at most $|S|^2$ completions. At distance two the remaining three-step path has at most $|S|$ choices at each end. At distance three each remaining two-step path has at most $|S|$ choices. These bounds use degree at most $|S|$ on both sides, and the vertex parts specify the orientation of each placed edge. Consequently
$$
           \alpha^6\theta^3/64
                  \le 90\alpha^2\theta e+o(1)
                  \le 720\alpha^2\theta p+o(1).
$$
This proves (15). The calculation uses no unspecified rates inside the choice of the two sets.

[DATA] [check_row_diamonds.py](check_row_diamonds.py) tested the two cut removals with their exact deviations, the switched predictions, the common-symbol skew error and the pair count on 114 boards, using a row of maximal degree with both full and random restrictions. There were 790 valid triangles in the minority comparisons and 22,034 predictions. In the cycle audit (all boards of order at most six and a seeded selection above that size), 130,068 labelled simple cycles included 1,212 with all adjacent comparisons negative. The code checked 984,978 nonadjacent positive placements with the bound $|S|^2$ per ordered pair and placement. These finite checks include systems with many angle errors. They impose no asymptotic conclusion on a small board.

## 11. An unrestricted comparison using only the two occupied crosses

For this section drop (1) entirely. Assume only the half regime, subcubic count and $K_{\min}=o(1)$. Fix any dense label set $S$, and suppose
$$
      T_{f1_S}(r)+T_{1_Sh}(q)=o(1).
$$
For an integer $l\ge1$ assume $rql=o(n)$. Then on triangles with $b,s\in S$, $m\le l$, and for any separated rank $k$ with $rql=o(k)$, we have
$$
 \boxed{\quad \int_{m\le l,\, b,s\in S,\ p\in A_b}
                   F(p,s)H(s,P_b p)R(p,c)^2=o(1),\quad}        \tag{17}
$$
where $R=g-g^{[k]}$ and the integral retains denominator $n^4$. On the indicated tests the comparison $W=+1$ holds outside $o(n^4)$ errors by [centre split §2 (3)](../centre-split.md) and the flip at $b$. Indeed the two activation indicators are both one, and one of the opposite centre bits matches the prescribed vanishing sign. This is just the diamond constraint of §5 there. No statement about $W$ on the two missing crosses is used.

To prove (17) repeat §2 with $V_b$ replaced by
$$
                   1_{A_b}(p) F(p,s)H(s,P_b p)
$$
on the selected labels. This matrix has a rank-$(r+1)(q+1)$ approximation with mean squared error $o(1)$ over $b$. Here one must justify multiplying potentially unbounded approximants. Write $A(p,s)$ and $B(z,s)$ for the approximants of $F(p,s)1_S(s)$ and $H(s,z)1_S(s)$ obtained by adding the marked constant term to the respective projected sign and dividing by two. Each column has normalized norm at most one by projection on its row coordinates and the triangle inequality. On $s\in S$ use
$$
       F(p,s)H(s,z)-A(p,s)B(z,s)
       =(F(p,s)-A(p,s))H(s,z)+A(p,s)(H(s,z)-B(z,s)).
$$
The first error is immediate. For the second, the mean square over $b,p,s$ with $p\in A_b,\ z=P_b p$ is at most the unrestricted mean over $p,z,s$ by linearity of the square. At fixed $s$ the latter separates, so the column norm bound and the approximation of $H$ suffice. This also bounds the mean squared norm of the approximant by one. Do not rely on a pointwise bound on $A$ or $B$.

At fixed $a,b$ the pairing against $R(p,c)g(a,P_b p)$ now costs at most $\sqrt{(r+1)(q+1)l/k}$ times the approximant norm, using the same operator bound as §2. Average before estimating the approximation error. On the two occupied crosses, replace $g(a,P_b p)$ by $g(p,c)$ using only the diamond comparison and Cauchy–Schwarz. Finally use (5)'s separation estimate on the rectangles at fixed $b,s$ to replace $g(p,c)$ by $R(p,c)$, giving (17).

Suppose in addition that all but $o(n^3)$ triangles at $b,s\in S$ have $m\le l$. The small branch of §4 uses only $p=y\in A_b\cap A_s$ with $P_b y\in B_s$, exactly the tests in (17). Thus that branch alone gives (9) on $S^2$ with $\xi_{sbi}=+1$, up to the omitted mass. Section 9.1 gives $T_g(k)=o(1)$. More generally:
$$
 \boxed{\quad
   \frac{mrq}{n}\longrightarrow0\ \text{in triangle probability on }S^2
       \quad\Longrightarrow\quad
      T_g(j)=o(1)\text{ for some }j=o(n),\quad}                   \tag{18}
$$
under the stated two rank approximations and either vanishing bit. The count on $S^2$ is $\Omega(n^3)$ by degree concentration and the opposite orders. Choose $l$ by a slow diagonal, then a separated rank between $rql$ and $n$. Likewise $mrq/j\to0$ in that probability suffices for $T_g(j)=o(1)$ at any given $j\le n$ by taking the separated rank at most $j$.

A sufficient moment hypothesis is $Mrq=o(n)$ for $M=n^{-3}\sum_\omega m_\omega^2$. For instance, if both approximating ranks stay bounded by powers $n^\alpha,n^\beta$ and $M=O(n^\gamma)$ with $\alpha+\beta+\gamma<1$, then $T_g(\lceil n^\nu\rceil)=o(1)$ for every $\alpha+\beta+\gamma<\nu<1$. This gives a sufficient two-sign test if a positive residual at such a rank is known. In particular (18) applies when $K_+$ vanishes, where $Q_*$ is bounded away from zero. It gives no unconditional contradiction at a high comparison.

### 11.1. Marked multiplicities and a prism consequence

In (18) one can select **both edges at the central row** by any common dense mark $E_0\subseteq E$ supported on labels in $S$. Use the actual multiplicity $m_0$ within the selected list, with the third edge unrestricted. In particular with $M_0=n^{-3}\sum_\omega m_0(\omega)^2$,
$$
  \boxed{\quad \liminf T_g(j)>0\quad\Longrightarrow\quad
     M_0=\Omega(j/(rq)),\qquad
      \mathcal N_{E_0}\mathcal N_E
                   =\Omega\big(n^6(j/(rq))^4\big).\quad}         \tag{19}
$$
This uses the hypotheses of §11 including a vanishing bit and the two approximations on $S$. The lower bounds are uniform at each fixed minimum mark density. The third edge need not be marked. In particular (19) is not a statement counting prisms with all six edges in $E_0$.

Indeed (17) is valid with the columns restricted to this list and $m_0\le l$, since only those columns enter the operator estimate. If the marked version of (18) at $j$ fails, pass to a subsequence and a separated $k\le j$ with $rql=o(k)$ and $T_g(k)\ge T_g(j)\ge\beta>0$. By [one product (4)](one-product.md), all but $o(n)$ rows have $\mathbb E_z R(i,z)g(i,z)=T_g(k)+o(1)$, by subtracting the head from the total. The squared row norms of $R$ are at most one by projection. Thus for $\epsilon=\beta/4$ the threshold graph has at least $(\beta/2)^2 n$ neighbours at each such row for large $n$, by Cauchy–Schwarz. This gives the common supply of rows in (14) for the dense mark. The small branch on the marked list contradicts (14), proving the claim. The first bound of (19) follows by contradiction and Markov. Indeed the marked list has size $\Omega(n^3)$ by summing squares of marked row degrees and using opposite orders.

For the second bound use [prism overlaps (2)–(3)](../prism-overlap.md) with its matrices $L,W$ formed in $E_0$ and $V$ in the host $E$. Each pair of selected triangles contributes to $\langle W,L^\top V\rangle$, since the two equalities defining $L,W$ use only edges at the central rows. Also $\|W\|_F^2\le n^3$ and $\|L^\top V\|_F^2\le\sqrt{\mathcal N_{E_0}\mathcal N_E}$ in unnormalized Frobenius norms. This gives $(n^3 M_0)^2\le n^3\sqrt{\mathcal N_{E_0}\mathcal N_E}$ and proves (19). On using [octahedron diamonds (1)](octahedron-diamonds.md), $\mathcal N_E=o(n^5)$, the marked octahedron count actually satisfies $\mathcal N_{E_0}/(n(j/(rq))^4)\to\infty$ under the same hypotheses. The estimate can be weak compared with degenerate counts for small $j/(rq)$.

[DATA] The extension of [check_residual_diamonds.py](check_residual_diamonds.py) checked 684 occupied-cross product ranks and the averaged projection error via the injective real-edge projection. On 114 seeded edge marks it verified the mixed prism inequality with the actual marked matching degree sum in place of $n^3$, with total unnormalized marked second moment 2,109. The numerical tests use direct projections of the two incidence matrices as test inputs for the product bound.
