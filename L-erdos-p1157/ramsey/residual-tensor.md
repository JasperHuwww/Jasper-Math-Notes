# Two contractions suffice for the large-palette problem on quadruple systems

[PROOF and finite checks, provisional, high priority independent review] Uses the variational limit of [residual palettes §§1–3](residual-palettes.md). The analytic reductions and examples below can be read independently of that host transfer. They concern nonnegative symmetric functions on independent labels from finite probability spaces. Repetition of label values is allowed, as in a homomorphism integral. No claim of priority.

## 1. One field and the two surviving terms

For each pattern $F$ let $t_F(f)$ be the expectation of the product of $f$ on its edges. For a symmetric function $f$ on four labels define
$$
 K_{ab,cd}=\mathbb E_{x,y} f(a,b,x,y) f(c,d,x,y),\qquad
 A(f)=\mathbb E K_{ab,cd}^2,\qquad
 C(f)=\mathbb E K_{ab,cd} K_{ac,bd}.
$$
Write $C^*_{4,3}$ in the parameter order of residual palettes, corresponding to $S(3,4,n)$. Then
$$
       \boxed{\quad 128 C^*_{4,3}
           =\inf_{f\ge0,\ \mathbb E f=1}\big(A(f)+4C(f)\big).\quad}     \tag{1}
$$
In particular the lower and upper estimates from §5 below are
$$
  3\ \le\ 128 C^*_{4,3}
         \ \le\ \frac{23}{7}\left(\frac74\right)^{16/23}
         \ <\ 4.85 .                                                    \tag{2}
$$
The denominator for the host normalization is $n^4/k^3$. For the two-sided limit use the common trimming of residual palettes, taking $n$ to infinity for each fixed $k$ first. The lower bound applies on the full uniform host.

First, the probability-vector infimum in residual palettes (1), **for any of its parameters**, equals
$$
       \inf_{f\ge0,\ \mathbb E f=1}
                         \sum_{F\in\mathcal R}c_F t_F(f).              \tag{3}
$$
For the lower bound normalize each nonzero colour field by its mean $\mu_i$ and use $b^3\sum_i\mu_i^4\ge1$. For the reverse fix a field $f$ of mean one. Give every vertex $b$ independent labels, each with the base law. At a block let $f_i$ be the value on the $i$th label coordinates. Make the colour vector proportional to these $b$ scores, using the uniform vector when their sum vanishes. The expected monochromatic probability on $F$, multiplied by $b^3$, equals the expectation of the product of the four normalized scores for colour one, each multiplied by $b$. For each of the four blocks its empirical mean $b^{-1}\sum f_i$ tends to one, and the chance that any is below $1/2$ decays exponentially since $f$ is bounded at this fixed choice. For example apply the exponential Markov inequality to $\exp(-\lambda\sum f_i)$ with small fixed $\lambda>0$, using $\mathbb E e^{-\lambda f}=1-\lambda+O_f(\lambda^2)$. On the good event the product is uniformly bounded, and elsewhere it is at most $b^4$. Thus the limit is $t_F(f)$. This applies simultaneously to the finite list, proving (3).

## 2. A perturbation which removes four of the six terms

For independent uniform signs $x_1,\ldots,x_4$ let
$$
     g=(x_1+x_2+x_3+x_4-1)\prod_i x_i,\qquad f_\epsilon=1+\epsilon g .
$$
For $0<\epsilon<1/5$ the field is nonnegative of mean one. The conditional expectation of $g$ on three positions is their product and on at most two it is zero. In the notation of [residual palettes §4](residual-palettes.md), the exact polynomials $t_F(f_\epsilon)=1+a_F\epsilon^3+b_F\epsilon^4$ are as follows.

| Blocks | $128c_F$ | $a_F$ | $b_F$ |
|---|---:|---:|---:|
| abef, cdgh, abcd, efgh | 1 | 0 | 17 |
| abfh, cdgh, abcd, efgh | 16 | −1 | 6 |
| abef, acdg, bcdh, efgh | 4 | 0 | 15 |
| abfg, acdg, bcdh, efgh | 64 | −1 | 5 |
| abgh, abdf, cdgh, efgh | 16 | −2 | 0 |
| abfg, abdh, cdgh, efgh | 32 | −2 | 1 |

The pair terms vanish by the two-position projection. For a triple of blocks contributing to the cubic term each must have at least three positions shared with the others. In these six rows the only such triples have intersection groups of sizes $2,2,1$ on the three pairs, with no triple intersection. Integrate the private labels of the two outer blocks. Their projections multiply to the product of the four signs on the middle block because the singleton sign occurs twice. Pairing with $g$ on that middle block yields $-1$. The last column is unnecessary for the limit and can be verified by summing $2^8$ sign assignments per row in [check_residual_tensor.py](check_residual_tensor.py).

Take $\lfloor\epsilon^{-7/2}\rfloor$ copies of this field on independent coordinates, multiplying the scores. The four rows with $a_F<0$ have product means tending to zero. The other two tend to one. Tensor with any fixed field in (3) and take the limit. The two remaining products are $A(f)$ and $C(f)$ by integrating their two repeated pairs. Since all discarded terms are nonnegative for nonnegative $f$, the complementary lower bound is automatic. This proves (1).

## 3. A signed tensor from nine anticommuting symmetric matrices

Put $n_0=16$, $d=9$, writing $n=n_0$ **only within the matrix calculation**. Use $d$ real symmetric orthogonal matrices $P_i$ of size $n$ which anticommute in distinct pairs. For explicit matrices use the octonion sign from [group crossing §8](group-crossing.md). On the eight basis vectors indexed by $y\in\mathbb F_2^3$ define
$$
            U_x e_y=(-1)^{Q(x,y)}e_{x+y},\qquad
            P_x=\begin{pmatrix}0&U_x\\ U_x^\top&0\end{pmatrix},
       \quad P_*=\operatorname{diag}(I_8,-I_8).
$$
Here $Q(x,y)=\sum_{i\ge j}x_i y_j+x_1x_2y_3+x_1x_3y_2+x_2x_3y_1$. For $x\ne z$ the mixed difference of $Q$ on rows $x,z$ and columns $y,y+x+z$ is one, by the calculation in group crossing. Thus $U_x^\top U_z$ is skew, and so is $U_xU_z^\top$ by orthogonality. This gives the required anticommutation. The sign itself is classical. All relations are also checked directly in the finite program.

Define matrices on ordered pairs by
$$
        B_{ab,ce}=\sum_i(P_i)_{ab}(P_i)_{ce},\qquad
        R_{ac,be}=\sum_i(P_i)_{ab}(P_i)_{ce}.
$$
Thus $B$ is a sum of $d$ outer products and $R=\sum_i P_i\otimes P_i$. We use ordinary unnormalized matrix products and let $\Gamma$ transpose the second pair coordinate, $T^\Gamma_{ab,ce}=T_{ae,cb}$. Direct identities are
$$
 \begin{split}
       B^2&=nB,\quad \|B\|_F^2=dn^2,\quad
                       \sum B_{ab,ce} B_{ac,be}=nd(2-d),\\
       \|R^2\|_F^2&=n^2d(3d-2),\qquad
                \langle R^2,(R^2)^\Gamma\rangle=n^2d(2-d).             \tag{4}
 \end{split}
$$
For the first line the $P_i$ are orthogonal in Frobenius inner product. The crossed sum is $\sum_{i,j}\operatorname{tr}(P_iP_jP_iP_j)$, equal to $n$ per equal pair and $-n$ otherwise. For the second line use
$$
        R^2=dI+2\sum_{i<j}(P_iP_j)\otimes(P_iP_j).
$$
Each product $P_iP_j$ in this sum is skew and orthogonal, and these products are mutually Frobenius orthogonal. In a trace of a product of four generators cancel any repetitions up to sign. A nonempty product of an even number of distinct generators has trace zero by conjugation by one of its members. The transpose in the second coordinate negates the sum and preserves $dI$. This proves (4).

Take $q$ a power of two and $H$ a $q$ by $q$ sign matrix satisfying $HH^\top=qI$, for example the binary character table. Use $2q$ groups in two classes of $q$ each, with $n$ labels per group. Define a symmetric signed tensor $T$ on these $2qn$ labels. It vanishes unless two labels are in one left group $u$ and two in one right group $v$. In this case with internal indices $a,b$ on the left and $c,e$ on the right, take
$$
                          T=H_{uv} B_{ab,ce}.
$$
Use the same definition in every ordering. It is well-defined by the pair symmetries.

## 4. The two contractions exactly

Write $A_0,C_0$ for the **unnormalized** sums giving $A(T),C(T)$, so the common denominator is $(2qn)^8$. Then
$$
 \begin{split}
        A_0&=2q^3dn^4+16q^2n^2d(3d-2),\\
        C_0&=2q^3n^3d(2-d)+8q^2n^2d(2-d).                           \tag{5}
 \end{split}
$$
To verify this let $K$ be the ordinary matrix square of the flattening of $T$ on two ordered positions versus two others. On the sector of pairs in one group only pairs in the **same** group can couple under $K$, by orthogonality of the rows and columns of $H$. There $K=q n B$. Thus this sector gives the first term of $A_0$ by the square norm and of $C_0$ by the crossed sum in (4), with $2q$ group choices. In either pairing of such a quadruple all four groups coincide.

For the other nonzero sector each pair has one index on either side. The two pairs must have the same two groups. Within a fixed group pair and in either order of each pair the entry of $K$ is $2R^2$ in left-right notation, the factor two from the two orders of the intermediate pair. This contributes $4q^2\cdot4\|R^2\|_F^2$ to $A_0$. For $C_0$, the four positions $a,b,c,e$ must have $a,e$ on one side and $b,c$ on the other for both pairings $(ab,ce)$ and $(ac,be)$ to be mixed. There are $2q^2$ choices. With $a$ on the left, the two entries are proportional to $(R^2)_{ab,ec}$ and $(R^2)_{ac,eb}$. Hence the contribution is $2q^2\cdot4\langle R^2,(R^2)^\Gamma\rangle$, also for the other orientation by symmetry. There are no terms between the two sectors. This proves (5).

For $q=1$ the sums are $2101248$ and $-645120$, respectively. In particular $C_0/A_0=-35/114<-1/4$. The checker enumerates all $13824$ nonzero entries of the symmetric tensor, then forms its square and evaluates both integer contractions directly. By (5),
$$
               \lim_{q\to\infty} C_0/A_0=(2-d)/n=-7/16 .
$$

## 5. Returning to nonnegative fields

Adjoin a private fair sign to each vertex label and multiply $T$ by the four incident signs. Call the result $T'$. For sufficiently small $\delta>0$ the field $1+\delta T'$ is nonnegative and has mean one. In either pattern of (1) every vertex has degree two and the block intersection graph is connected. Every nonempty proper subcollection therefore leaves some sign to the first power. For the full collection all signs cancel. Hence the two product means are exactly
$$
           1+\delta^4 A_0/(2qn)^8,\qquad 1+\delta^4 C_0/(2qn)^8 .
$$
This already gives a strict decrease below $5$ in (1). In particular $C$ by itself fails the Sidorenko inequality. For an indicator-graph formulation, rescale the field to $[0,1]$ and approximate by simple finite graphs via the independent sampling argument in [palette powers §1](palette-powers.md).

Fix $x>0$. At each fixed $q$ take $m$ independent copies with $\delta^4=x(2qn)^8/(mA_0)$ and let $m$ tend to infinity. The product means approach $e^x,e^{x C_0/A_0}$. Now send $q$ through powers of two to infinity. This gives an upper bound $e^x+4e^{-7x/16}$ in (1). Its minimum is at $x=(16/23)\log(7/4)$, giving (2). The lower bound follows from [residual palettes (6)](residual-palettes.md). Neither limit requires a field with infinite support because (1) is an infimum. This leaves a gap between the two bounds.

## 6. A general test on three blocks

There is a shorter reduction covering all $r>t\ge2$ that avoids auxiliary reserved colours in [residual palettes §3](residual-palettes.md). In a list of four-edge patterns with pair intersections at most $t-1$ and fixed nonnegative weights, the infimum of (3) is unchanged by discarding every pattern having three edges $E_1,E_2,E_3$ such that
$$
          |E_i\cap(E_j\cup E_k)|\ge t
                 \qquad(\{i,j,k\}=\{1,2,3\}).                       \tag{6}
$$
This is also true if the two infima use only finite vertex alphabets of arbitrary size, as throughout this note. Take a variable $X$ equal to $2,-1$ with probabilities $1/3,2/3$, so its mean is zero, its second and third moments strictly positive. On $r$ labels use the symmetric score
$$
          g=-\sum_{I\subseteq[r],\ |I|\ge t}\ \prod_{i\in I} X_i .
$$
Its mean and every projection on fewer than $t$ positions are zero. On three edges the product expectation is nonpositive. Indeed in any expanded term a vertex selected once gives zero and every other term has the same negative sign. A strictly negative term exists exactly under (6). Necessity follows since every selected vertex must be shared, and sufficiency follows by selecting in each edge all positions shared within the three. Thus the product of $1+\epsilon g$ on any four-edge type has mean $1-c_F\epsilon^3+O_{r,t}(\epsilon^4)$ with $c_F>0$ exactly on the discarded types, and $c_F=0$ otherwise. As in §2 take $\lfloor\epsilon^{-7/2}\rfloor$ independent copies and tensor with any fixed field for the retained terms. Pair intersections were needed only to make all the pair coefficients vanish.

Every critical triple in residual palettes satisfies (6), since with $d(J)=v(J)-\ell |J|$, $\ell=r-t$, adjoining a block to a pair of $d\ge t+1$ to get $d=t$ means the new block meets their union in at least $t+1$ positions. Every triangle type there also satisfies (6). Consequently one may use the following route to the host result (2) of that note. On the common trimming use the uncoloured upper count of [greedy entropy §3](greedy-entropy.md) on all four-edge patterns and the absence step of its §1. The remaining leading types have $d=t+1$ and all nonempty subpatterns have $d\ge t$. For a lower bound, use that note's §7 colour transfer just on the types without (6), since every multi-edge subpattern there has $d\ge t+1$. For the reverse use the upper counts and a fixed mean-one field on all leading types, passing to arbitrarily many colours by the independent coordinate normalization of §1. Equation (6) makes the two single-field infima equal. No incident-pair bound or repairs are needed in this proof.

## 7. Classification at strength three

Write $c$ for the common intersection size of the four blocks. Remove these common points and put $s=t-c$. Keep the notation $E_i$ for the residual blocks of size $\ell+s$. Let $y_i$ be the number of points belonging to precisely the three blocks different from $i$, and $Y=\sum_i y_i$. For a leading type of span $4\ell+t+1$ the residual deficit (sum of degrees minus one over used vertices) is $3s-1$. The sum of the six pair intersections is therefore $3s-1+Y$. Put
$$
          m_{ij}=s-1-|E_i\cap E_j|\ge0,\qquad
                   \sum_{i<j} m_{ij}=3s-5-Y .
$$
In the triple missing $k$, failure of (6) requires some block $i$ there to have $|E_i\cap(E_j\cup E_l)|\le s-1$. Equivalently $m_{ij}+m_{il}\ge s-1-y_k$. Sum over the four triples, bounding these two deficits by all three per triple. Then
$$
              2(3s-5-Y)\ge 4(s-1)-Y,\qquad Y\le2s-6.               \tag{7}
$$
Thus $s\ge3$. At $t=3$, $c=0$, $s=3$, $Y=0$, and equality throughout implies the deficit sum on each triple is two. Subtracting these four equations gives equality of the deficits on opposite pairs. The three intersection sizes on opposite matchings consequently sum to four and are at most two each. They must be $(2,2,0)$ or $(2,1,1)$ up to order. Both work since any deficit sum of two on a triangle of integer deficits can be covered by two incident edges. Each block has four nonprivate points, leaving $\ell-1$ private ones. This includes all block sizes $r\ge4$ with no enumeration bound on $r$.

For a mean-one nonnegative symmetric function $f$ on $r$ labels let $f^{(4)}$ denote the projection onto four positions. Integration over private points and the automorphisms in residual palettes §5 give
$$
     \boxed{\quad \frac{128 C^*_{r,3}}{(r-3)^4}
            = \inf_f\big(A(f^{(4)})+4 C(f^{(4)})\big). \quad}         \tag{8}
$$
The normalized right hand side is nondecreasing in $r$ by marginalization. Its range is contained in the **same** interval (2) for every fixed $r$. To see the upper bound replace the perturbation in §5 by
$$
             1+\delta\sum_{I\subseteq[r],\ |I|=4} T'_I .
$$
The incident fair signs give zero projections of $T'$ on all proper subsets. Thus the four-position projection is exactly $1+\delta T'$. At fixed $r,q$ all sufficiently small positive $\delta$ give a nonnegative function, and projection commutes with the tensor powers used in §5. This proves the claimed upper bound. An arbitrary nonnegative four-label field need not extend in this manner without scaling.
