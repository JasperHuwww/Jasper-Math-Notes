# The law of the six crosses and a marked diamond bound

[PROOF, provisional hand proof] Use [centre split §1](../centre-split.md) with $N=o(n^3)$, no spectral rate and no vanishing assumption unless specified. In particular $m=|E|=(1/2+o(1))n^2$. The conclusion here corrects a redundant test proposed after [diamond transfer (8)](diamond-transfer.md) and strengthens the useful part of that comparison.

## 1. Independent edges

Draw two edges $e=(i,b,t)$ and $e'=(k,s,u)$ independently and uniformly from $E$. Use
$$
 A=f(i,s),\quad C=f(k,b),\qquad B=h(s,t),\quad D=h(b,u),
        \qquad L=g(k,t),\quad R=g(i,u)
$$
and put $P_F=AC$, $P_H=BD$, $P_G=LR$. Let
$$
                    T=\mathbb E_{e,e'} P_F P_G P_H .
$$
The three signs $\xi_X=P_F P_G,\ \xi_Y=P_F P_H,\ \xi_Z=P_G P_H$ are precisely the comparisons of [product columns §1](../product-columns.md) in the three orders. Their product is one identically. Moreover
$$
          \mathbb E \xi_X=-e_X+o(1),\quad
          \mathbb E \xi_Y=-e_Y+o(1),\quad
          \mathbb E \xi_Z=-e_Z+o(1).                              \tag{1}
$$
Indeed, condition on $i,k$. The two products $f(k,b)g(k,t)$ and $f(i,s)g(i,u)$ are independent given the two labels. In the unconditional sum their means give exactly $(n^4/4m^2)\mathbb E_{i,k}d^X_{ik} d^X_{ki}$, with the expectation now uniform on vertices. Apply approximate skew. The other cases are permutations. Consequently, writing $\Omega$ for the event that all three comparisons are positive,
$$
            4\Pr(\Omega)=1-e_X-e_Y-e_Z+o(1).                      \tag{2}
$$
In particular the sum bound is unconditional in the half regime. It cannot alone detect a nonzero centre probability.

## 2. Every singleton shadow disappears

Take a square-free monomial in the six signs. If it contains exactly one of the two signs from **any** one shadow then its expectation is $o(1)$, even after multiplication by arbitrary real weights $\phi(e)\psi(e')$ of modulus at most one. For instance suppose it contains $A$ but not $C$. Fix $t,u$. In the two matchings at $t,u$, the remaining factors other than $A$ separate into functions of the two edges, since each $G,H$ sign now has a fixed endpoint. The row $i$ and the label $s$ index the two matchings injectively. The resulting signed sum at fixed $t,u$ has absolute value $o(n^2)$ uniformly by cut discrepancy of $F$. Sum over $t,u$ and divide by $m^2$. The other cases follow by permutation. This proof even allows the weights to depend jointly on $t,u$ in this particular singleton test.

Thus for $\alpha,\beta,\gamma\in\{-1,1\}$ we have
$$
 \Pr(P_F=\alpha,P_G=\beta,P_H=\gamma)
   =\frac{1-e_X\alpha\beta-e_Y\alpha\gamma-e_Z\beta\gamma
                            +T\alpha\beta\gamma}{8}+o(1).         \tag{3}
$$
Here single pair means such as $\mathbb E P_F$ vanish: project the two edges onto their $XY$ coordinates, use the $F$ weights of their two occupied pairs, and average $f(i,s)f(k,b)$ by cut discrepancy, freezing $k,b$. The same argument works with any bounded separate edge weights, since $i,b$ recover $e$ and $k,s$ recover $e'$. In detail the cross $f(k,b)$ is constant at fixed $k,b$, and the two remaining edge weights depend separately on $i,s$.

Each of the eight assignments of the original six signs giving these products has one eighth of the probability in (3), up to $o(1)$. This follows by the sign-monomial expansion of the point indicators. In particular
$$
                  |T|\le 1-e_X-e_Y-e_Z+o(1).                     \tag{4}
$$
If the sum tends to one, almost every edge pair has exactly one positive comparison, and the product $P_F P_G P_H$ is balanced.

With $D_{\rm mix}$ defined as in diamond transfer §5, one has
$$
        64D_{\rm mix}=1-e_X-e_Y-e_Z+T+o(1) .                       \tag{5}
$$
Indeed $i,k$ are common rows of $b,s$ just when $A=C=+1$, and the two retained types are $B$ and $-D$. Their being opposite means $BD=1$. The row product $U_b(i,k)U_s(i,k)$ is $-LR$ by skew at $b$, so the mixed negative count requires $LR=+1$. The omissions due to failed angles or missing assignments cost $o(n^4)$ as in diamond transfer §2. This gives
$$
 D_{\rm mix}=(m^2/n^4)\Pr(A=C=1,\ P_H=P_G=1)+o(1).
$$
Use (3) and the uniform split for $A=C$ at $P_F=1$. In particular the mixed deficits in all part orders agree up to $o(1)$. The right side in (5) measures the part of $\Omega$ where all three products are positive.

## 3. A marked comparison, using the two ends of each arc

For arbitrary $\phi:E\to[-1,1]$ and $\psi:Y\to[-1,1]$ we have
$$
 \boxed{\quad
  \left|\mathbb E_{e,e'}\phi(e)\psi(s) P_F P_G P_H\right|
                       \le128\min(K_+^Y,K_-^Y)+o(1).
          \quad}                                                  \tag{6}
$$
The superscript fixes the output part. The error is uniform in both marks. The first mark can inspect all of the first edge, and the second mark can inspect the output label of the second edge. Taking the two marks constant recovers the unmarked conclusion of diamond transfer (8) via (5). In particular $|T|$ bounded below by a fixed positive number forces positive lower limits for **both signs in every output**. No such lower bound on $|T|$ is asserted.

To prove (6) put $P=P_G$. By the marked cancellations in §2,
$$
 \mathbb E\phi(e)\psi(s)1_{A=B=1}P(CD-1)
   =\tfrac14\mathbb E\phi(e)\psi(s)P_F P_G P_H+o(1).               \tag{7}
$$
Expand $(1+A)(1+B)(CD-1)$. Apart from the full product every term has a singleton shadow or is the single pair $-P$.

Now fix $s,b$. In the tournament at $s$, $e$ with $A=B=1$ defines the arc $i\to j=T_s t$ of colour $b$. The second edge $e'$ runs over all vertices $k$ at that matching. The entries with $C=1,D=-1$ are exactly the tails $k$ of arcs $k\to l=T_sP_b k$ of colour $b$, those with $C=-1,D=1$ their heads $l$, up to the usual discarded arcs. This follows by the flips at the common row and symbol: for a tail $k$ we have $P_b k\in B_s$ and $P_s k\notin B_b$, with $l\notin A_b$. Conversely a head $l\notin A_b$ with $P_s l\in B_b$ gives $k=T_bP_s l\in A_s$. The assignments are one-to-one. The $CD=1$ terms drop out.

Write $S=S_s$. At a second vertex $k$,
$$
               P(k)=g(k,t)g(i,P_s k)=-S(j,k)S(i,k)
$$
up to the skew errors. For two disjoint arcs as above (6) of centre split gives $S(i,l)=S(j,k)$, and (7) there gives $S(j,l)=-S(i,k)$ off the diamond failures. Therefore $P(k)+P(l)=0$. Both terms have the same weight $\phi(e)\psi(s)$, and both are multiplied by $-2$ in (7). Repeating the first arc costs $O(n^3)$ terms. As in centre split §5, each discarded arc or skew error has only $O(n)$ extensions on the records considered, giving $o(n^4)$ terms in total. For a skew error at two endpoints in different arcs, fixing $s$ and the endpoints leaves at most $n$ choices of colour and then fixes their partners.

Each ordered failed diamond costs at most four, with at most $2\min(K_+^Y,K_-^Y)n^4+o(n^4)$ failures by centre split (8). Divide by $m^2$ and multiply by four from (7). This proves (6).

In particular, choosing $\phi$ after $\psi$ to take the sign of the inner sum controls its absolute mean over $e$. Thus when one bit vanishes, almost every first edge sees a balanced six-sign product against any fixed bounded mark of the second label, with the exceptional edges allowed to depend on the mark. The proof does not let the second mark depend freely on $k$ or $u$. The two ends of the second arc would then no longer have equal weights.

## 4. Absolute control on the double mask

In fact put
$$
     M(e,s)=\frac{n}{m}\sum_{k\in A_s}
           \left(P_F P_G P_H\right)(e,(k,s,P_s k)).
$$
The following estimate is before averaging in the second label:
$$
 \boxed{\quad \mathbb E_{e,s} 1_{\{A=B=1\}} |M(e,s)|
                           \le32\min(K_+^Y,K_-^Y)+o(1).\quad}     \tag{8}
$$
Here $s$ is uniform over the part and $e$ over edges. Indeed on this mask the product is $P CD$. For $P(CD-1)$ the pairing in §3 did not require any restriction on the dependence between $e$ and $s$ in the mark. The remaining term $P$ has negligible absolute row sum in mean. For fixed $s,i$, apply cut discrepancy of $G$ to the sum over $k$ of $g(k,t)$ tested against $1_{A_s}(k)g(i,P_s k)$ as $t$ varies. Each pair $i,t$ determines at most one $e$. This proves (8). Thus the first-edge product vectors
$$
        U_e(k)=f(k,b)g(k,t),\qquad W_e(u)=g(i,u)h(b,u)
$$
have small signed correlation across a typical second matching when both endpoint tests succeed, provided one sign vanishes. The statement covers a mask of asymptotic mass $1/4$. It is not an absolute bound on the other three masks.

There is also a signed estimate separately on each of the four masks. Against $\phi(e)\psi(s)$, inserting $1_{\{A=a,B=b_0\}}$ in the left sum in (6) multiplies the signed value by $1/4$ up to $o(1)$, by the singleton cancellations. Thus the same constant 32 applies after the $s$ average and absolute value in $e$ on each mask. The order of averaging and taking absolute values matters.

## 5. Checks and connection to centre descent

[DATA] [check_six_signs.py](check_six_signs.py) checked 456,224 edge pairs on 136 boards, the full finite signed expansion in (7) including its error terms, the three-sign identity, the conditional means, and the product law before dropping the single pair terms. In 8,744 ordered pairs of disjoint arcs there were 4,055 pairs satisfying the three preliminary sign tests. On those the absolute paired cost was exactly four on each of 2,511 failed diamonds and zero on each successful one. The order-eight example passed on all six permutations. These are unit checks, not tests of a limiting lower bound.

For [centre descent §6](../centre-descent.md), taking $e=(p,b,z),e'=(a,s,t)$ gives
$$
    P_F P_G P_H=f(a,b)g(a,z)h(b,t)f(p,s)V_{ab}(p,s).
$$
The marks of (6) do not allow arbitrary tests at fixed $a,b$ of $V_{ab}$. On an occupied pair $(p,s)$ the two angle flips replace $V_{ab}$ by $g(a,P_s p)h(b,P_s p)$ on its domain, up to $o(n^4)$ errors. It would be invalid to insert this occupied mask in an arbitrary cut witness for $V_{ab}$ using cut discrepancy of $F$ alone. The extra factor $V_{ab}$ is not a product of two separate tests.

## 6. Extending the absolute estimate to either active endpoint

The conclusion of (8) extends from $A=B=1$ to the union of the masks $A=1$ and $B=1$. The argument uses more of the centre test than its restriction to diamonds. For either fixed $\sigma$,
$$
\begin{aligned}
 \mathbb E_{e,s}1_{\{A=1\}}|M(e,s)|&\le32K_\sigma^Y+o(1),\\
 \mathbb E_{e,s}1_{\{B=1\}}|M(e,s)|&\le32K_\sigma^Y+o(1),\\
 \mathbb E_{e,s}1_{\{A=1\ {\rm or}\ B=1\}}|M(e,s)|
                           &\le64K_\sigma^Y+o(1).                 \tag{9}
\end{aligned}
$$
In particular the absolute estimate holds on a set of asymptotic mass $3/4$ if one bit vanishes. For the mass use cut discrepancy or common-neighbour concentration between the free endpoints $i,t$, which determine $e$.

In the notation of §3 let $\mathcal M_{bs}$ be the arcs $k\to l$ of colour $b$ at $s$ retained by the two endpoint tests of [diamond transfer §2](diamond-transfer.md). Use $y=P_b k=P_s l$, and $u=P_s k$. Then $k\in A_b\cap A_s$, $l\in A_s\setminus A_b$, and $u\notin B_b$. Fix $e=(i,b,t)$ and require only $i\in A_s$, writing $c=P_s i$. We have
$$
     P(k)+P(l)=g(i,y)\big(g(k,c)+g(l,t)\big).                     \tag{10}
$$
Indeed $g(k,t)=-g(i,y)$ at $b$ and $g(i,u)=-g(k,c)$ at $s$. Exceptional angles contribute $o(n^4)$ terms by the same one-free-index counts as in §3. Here $t$ need not be active at $s$.

For arbitrary real coefficients $|\lambda_{ibs}|,|\mu_{bskl}|\le1$,
$$
 \frac{1}{n^4}\left|\sum_{b,s}\sum_{i\in A_b\cap A_s}
    \sum_{(k,l)\in\mathcal M_{bs}}
      \lambda_{ibs}\mu_{bskl}(P(k)+P(l))\right|
                 \le 4K_\sigma^Y+o(1).                           \tag{11}
$$
Replace $g(i,y)$ in (10) by the **constant** $-\sigma$. The cost is at most four when $g(i,y)=\sigma$ and $g(k,c)=g(l,t)$, zero otherwise. The latter two signs are the two crosses at the eligible centre $(i,y)$ with labels $b,s$. The double positive count is $K_\sigma^Y n^4$ over all ordered labels, and double negative has the same count up to $o(n^4)$ by the complemented comparison. An arc here selects at most one order of each pair of labels, since $k=T_b y\in A_s$ but $l=T_s y\notin A_b$. Thus the number of costly replacements is at most $K_\sigma^Y n^4+o(n^4)$. Each centre and ordered labels recover the record. After replacement each of $g(k,c)$ and $g(l,t)$ has weighted sum $o(n^2)$ at fixed $b,s$, uniformly by cut discrepancy of $G$. Both maps from $i$ and both maps from the arc to the required endpoints are injective. This proves (11), including the option to optimize the two coefficient vectors separately at every $b,s$.

Use $\mu=1$ and choose the other coefficient to take the sign of the sum over arcs at each $i,b,s$. In $M$ the factor $AB$ is harmless in absolute value. Subtract the $P$ term as in §4 and use $CD-1=-2$ on the paired endpoints. Thus the loss in (11) has multiplier $2n^4/m^2=8+o(1)$ in (9). Interchanging $X,Z$ interchanges $A,B$ and preserves the six-sign product and the centre counts. This proves the second inequality and hence the third.

For $A=B=-1$ the same arcs yield instead
$$
        P(k)+P(l)=g(i,y)\big(g(l,t)-g(i,u)\big)
$$
by the flip at $b$ alone. The comparison in parentheses is the disagreement test on the triangle $(l,s,y),(k,b,y),(k,s,u)$ with the extra edge $e$. Both baseline tests are absent. One cannot charge this term to the prescribed centre $(i,y)$, where $i\notin A_s$. No absolute estimate on this last mask has been obtained.

## 7. A further sufficient test on the double missing mask

The following is a separate estimate. It needs no small-centre hypothesis and bounds the whole absolute mean. The averages here are insensitive to the status of the centres. It can cover the remaining mask in §6 given an extra hypothesis.

Use the array $\mathcal G(k,b,i)=1_{A_b}(i)g(k,P_b i)$ of [centre descent §6](../centre-descent.md). Put
$$
 \begin{aligned}
 R(i,i',k,k')&=\mathbb E_b
       \prod_{v\in(i,i')}\prod_{w\in(k,k')}\mathcal G(w,b,v),\\
 J&=\mathbb E_{i,i',k,k'} R(i,i',k,k') R(k,k',i,i').
 \end{aligned}
$$
Products use both positions even for coincident indices. With the normalized fourth singular sum $D$ of centre descent, write
$$
 W_{bs}(i,k)=\mathcal G(k,b,i)\mathcal G(i,s,k).
$$
Then
$$
 0\le J=\mathbb E_{b,s}D(W_{bs})\le\mathcal O(\mathcal G),\qquad
 \boxed{\quad \mathbb E_{e,s}|M(e,s)|\le(n^4/m^2)J^{1/4}.\quad}    \tag{12}
$$
Indeed expand a rectangular product in $W_{bs}$ and average first in $b,s$ to obtain the exact overlap with the transpose, then apply Cauchy–Schwarz. This makes the nonnegativity of the overlap explicit. To bound the mean, for each $b,s$ the column test is $f(k,b)h(b,P_s k)$ on the valid columns. Choose the row test to take the sign of the sum in each row, absorbing $AB$. The resulting absolute sum divided by $n^2$ is at most the largest singular value of $W_{bs}/n$, bounded by $D(W_{bs})^{1/4}$. Average and use concavity. Swapping the input parts just reindexes the rows and columns by $P_b,P_s$ on their domains and pads with zeros again. Thus the same $J$ is bounded also by the dual octahedral average.

The test $J=o(1)$ is sufficient, as is vanishing of either octahedral average of this shadow. This adds a necessary overlap condition for a failure on the double missing mask. It does not show that the overlap vanishes, nor that small $M$ forces the mixed operator in centre descent to be small.

For a comparison with [missing paths §2](../missing-paths.md), in the notation following (11) suppose $K_-+|Q_*|=o(1)$. Both baseline tests are absent on a doubly missing row, so $g(i,u)g(l,t)=-1$ there except for $o(n^4)$ records by its (2). Thus $P(k)+P(l)=-2g(i,y)g(i,u)$ there. The expression is a product at two different letters, not a single cut test. The cut estimate in §6 after replacing a coefficient by a constant therefore does not apply here.

[DATA, §§6–7] The same script checked the paired identity with the flips present on 15,894 records, including 9,434 where only the first endpoint was active. It checked the remaining single-flip expansion on 4,163 doubly missing records. The 6,255 nonzero costs over both choices of sign charged distinct unordered centre records within each board. There were 96 independent integer checks of the transpose overlap, its octahedral upper bound and the fourth-power form of (12).
