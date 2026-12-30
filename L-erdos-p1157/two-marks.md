# Three-step reversals with two different marks at the same letter

[PROOF, provisional hand proof for independent audit] This extends [marked reversals](marked-reversals.md) from a square of labels to a rectangle at each letter. The two sides can vary independently and arbitrarily with that letter. We combine the linear-list consequence in [pair centres §4](ramsey/pair-centres.md) with the diagonal of [occupied diagonal §§4–5](occupied-diagonal.md). Choosing **exactly the same output** twice removes the need to compare predicted states. Both centre types are available together, so a single cut test suffices for activation.

## 1. Statement

Use the half setting of [rectangle centres §1](rectangle-centres.md) with $N=O(n^2)$, where $N$ counts four-edge sets on at most seven vertices. Use its notation for shadows and partial matchings and put $x_j^t=T_j t$ when defined, with $M_t(x_j^t)=j$. For any two marks $L,R\subset E$ write $L_t,R_t$ for the sets of labels of their edges at $t$. Repetitions and overlap are allowed. Define
$$
 K(P;L,R)=n^{-4}\sum_{p\in P,\ t\in Z}
       \sum_{i\in L_t,\ j\in R_t:\ p\in A_i\cap A_j}
                 G(x_j^t,P_i p)\,G(x_i^t,P_j p) .
$$
Here $P\subset X$ is fixed independently of the letter. For each fixed $\delta>0$ we have
$$
   \boxed{\quad \sum_t |L_t||R_t|\ge\delta n^3,\quad
      \text{the rows of }R\text{ belong to }P
            \quad\Longrightarrow\quad\liminf K(P;L,R)>0.\quad}      \tag{1}
$$
This is uniform over the allowed choices along the sequence. In fact there are at least $\delta n^3/2-o(n^3)$ triples $t,i\in L_t,j\in R_t$ with $F(x_j^t,i)=1$. At each $t$ use the uniform cut estimate on $F$ for the rectangle with rows $x_j^t$ and labels $i$, and sum the $o(n^2)$ errors. No row condition on $L$ is needed. The conclusion here concerns the sum of the two centre signs.

We use the cuts and flips in [half cap §7](half-cap.md), with the attribution there to Wu–Peng. Suppose on a contrary subsequence that $K(P;L,R)=o(1)$ in (1). Then $|P|\ge\delta n$ by the hypothesis. For eligible quadruples $p,t,i,j$ in the sum we have
$$
            g(x_j^t,P_i p)=-g(x_i^t,P_j p)                          \tag{2}
$$
except for $o(n^4)$ errors. Indeed the count with both indicators complemented has the same normalized value up to $o(1)$. At each $p,t$ the difference is a sum of the two indicators minus one on a rectangle, so the two cut estimates on $G$ cost $o(n^2)$ uniformly by the two injections.

## 2. A positive family with linearly many choices per output

Consider the triangles
$$
       (a,i,t)\in L,\qquad(x,j,t)\in R,\qquad(x,i,v)\in E,
          \qquad F(a,j)=G(a,v)=H(j,v)=0 .                           \tag{3}
$$
There are $\Omega(n^3)$ choices by the oriented count in §1 and the three angle rules. At a root $\omega=(a,j,v)$ let $m_0$ be its number of such choices. The two further properties needed are
$$
 \sum_{(3)} |U_\omega|=o(n^4),\qquad
 \lim_{\epsilon\downarrow0}\limsup_n
        n^{-3}\sum_{\omega:\ m_0\le\epsilon n}m_0=0,\qquad
 U_\omega=\{p\in P\cap A_j:g(p,v)\ne g(a,P_j p)\}.                 \tag{4}
$$
Here are the restriction checks.

By (2) and the angle at $i$ we first have $\sum_{(3)}|U_\omega\cap A_i|=o(n^4)$. A failure of (2) determines the record, and a bad angle at $i$ has at most $n$ choices of $j$. For each fixed $K$, the mass with $m_0\le K$ is $o(n^3)$. Indeed repeat [marked reversals §2 (4)](marked-reversals.md) on just this family. For fixed $a,j$ the normalized comparison of $g(\cdot,v)$ with $1_{P\cap A_j}g(a,P_j\cdot)$ has negligible mean square over $v$ by cut. The multiplicity loss is at most $K$. Thus the positive positions of the product on $P\cap A_j$ are exhausted by $P\cap A_j\cap A_i$ up to negligible errors, since the latter has size $|P|/4+o(n)$ and the former domain size $|P|/2+o(n)$ in triangle mean. A positive contrary family at a typical $j$ would give a dense table $(a,i)\mapsto v$ with injective columns, row multiplicity at most $K$ per value and the relation
$$
        g(p,v)=g(a,P_j p) f(p,i)
                \qquad(p\in P\cap A_j)
$$
up to $o(n)$ errors per cell after trimming. The shared-corner parity contradiction there uses only these hypotheses and fresh unmarked labels.

Consequently $m_0$ tends to infinity in occurrence probability. Draw a uniform occurrence after a slow lower truncation, conditioning on its root. The label $i$ has maximum conditional atom $o(1)$ and marginal atoms $O(1/n)$. Apply [fresh flip (5)](fresh-flip.md) to $U_\omega$ to get the first part of (4).

If the second assertion of (4) fails, there is positive mass at $m_0\le M=o(n)$. Retain this mass, trimming holes $a,j$ with fewer than $\alpha n$ occurrences at sufficiently small fixed $\alpha>0$. For a uniform retained occurrence conditional on $a,j$, the output $v$ has atoms at most $M/(\alpha n)$ and marginal atoms $O(1/n)$. The set
$$
         V_{aj}=\{p\in P\cap A_j:g(a,P_j p)=1\}
$$
has size $|P|/4+o(n)$ in this law by cut at fixed $j$ as $a$ varies. Almost all of it is occupied at $v$ in mean by the first part of (4). For independent outputs $v,v'$ at this hole and a fresh uniform label $y$, the two preimages $T_y v,T_y v'$ both belong to $V_{aj}$ with probability at least $(|P|/(4n))^2-o(1)$ by Jensen and Latin uniqueness. A missing cross costs the previous mean loss per direction, since $T_y v$ visits each row at most once as $y$ varies. Repetitions cost $o(1)$, and two occupied crosses at distinct symbols cost $O(N M/n^3)=o(1)$ by the joint atom bound. This contradiction proves (4).

## 3. Exact coincidences and the diagonal

Keep roots with $m_0\ge\epsilon n$ for a small fixed $\epsilon>0$, retaining positive mass. At such a root take two representations with letters $t,u$, writing
$$
 x=x_j^t,\quad p=x_j^u,\quad i=M_t a,\quad l=M_u a,\qquad
                    P_i x=P_l p=v .
$$
In each list, $t\mapsto i$ and $u\mapsto p$ are injective. Hence $F(p,i)=1$ on $m_0^2/2+o(n^2)$ ordered pairs uniformly per root by cut. There are $O(n^2)$ retained roots. We get $\Omega(n^4)$ records with this activation. Write $w=P_i p$. By the angle at $i$,
$$
                        g(p,v)=-g(x,w) .                           \tag{5}
$$
This fails on $o(n^4)$ records, including repetitions, since the angle leaves only the choice of $j$. We do not need $G(p,t)=1$.

For $J=R_t\cap R_u$ and $k\in J$ write $S_k=x_k^u$, $T_k'=x_k^t$. If $F(p,k)=1$, two uses of (2) give
$$
        g(S_k,v)=g(S_k,P_l p)=-g(a,P_k p)
                     =g(T_k',P_i p)=g(T_k',w).                    \tag{6}
$$
Here $p$ belongs to $P$ by the row hypothesis on $R$. At $u$ the labels are $l\in L_u,k\in R_u$ and at $t$ they are $i\in L_t,k\in R_t$. The former comparison leaves only $t$ free since $p,u$ recover $j$ and $l,u$ recover $a$. The latter leaves only $j$ free since $p,j$ give $u$ and $i,t$ give $a$. Hence (6) fails on $o(n^5)$ choices.

Crucially $j\in J$, $F(p,j)=1$ and (5) contradicts (6) at $k=j$. To charge this one exception apply [occupied diagonal §§4–5](occupied-diagonal.md). Here are all the needed inputs. We can retain $\Omega(n^4)$ records with $|J|\ge\zeta n$ and $o(n)$ errors in (6) uniformly. Indeed a smaller intersection costs at most $\zeta n^4$ by choosing $t,u,j,i$ and we may use Markov on the total errors. Fix $t,u$ with $\Omega(n^2)$ records still present. Make the table of row $v$, column $j$, value $w$. The pair $j,v$ recovers $i$ from $x,v$ and the pair $j,w$ recovers $i$ from $p,w$. In either case all other variables are then determined. Both maps $S_k,T_k'$ are injective on the common set $J$. For
$$
              D_{vw}=\{k\in J:g(S_k,v)\ne g(T_k',w)\}
$$
we thus have at each position
$$
                  j\in D_{vw},\qquad
                  \sum_{k\in D_{vw}}F(S_j,k)=o(n).                \tag{7}
$$
This is exactly (8) of that argument with arbitrary index set $J$. For precision, bounded-repetition cells would give the product relation with $f(S_j,k)$ there by cut, violating the same shared-corner test. At growing repetition the transposed fresh flip on the common set $D_{vw}$ gives $|D_{vw}|=o(n)$ after trimming. The restricted-column list bound then leaves $O(n)$ pairs $v,w$, since all their $w$ columns for a fixed $v$ agree to vanishing tolerance on the linear set of $T_k'$ rows. Every column index $j$ realizing the pair lies in $D_{vw}$ and determines the record. This leaves $o(n^2)$ records, a contradiction. This proves (1).

This use of the diagonal needs the same set $J$ at all positions for fixed $t,u$. A general graph of allowed label pairs would replace $J$ by a mask depending also on $i,l$, so that (7) would no longer have its stated form.


## 4. Local consequences

Here are several forms of (1). They need the quadratic count and no spectral assumption.

* For any sequence $P$ of density bounded below and fixed $\delta>0$, set $z_t$ equal to the minimum of the inner count at $t$ divided by $n^3$ over two sets of eligible labels $L_t,R_t$ of sizes $\ge\delta n$ each, requiring $x_j^t\in P$ for $j\in R_t$. Give it value one if no choice exists. Then
$$
                  \lim_{\epsilon\downarrow0}\limsup_n
                          \Pr_t(z_t\le\epsilon)=0.                 \tag{8}
$$
Otherwise choose minimizing label sets at each offending $t$ and empty marks elsewhere, contradicting (1). The quantifier for the start set $P$ precedes the choice of $t$.
* For every three sets $P\subset X$, $S,T\subset Y$ of densities bounded below one has $\liminf K(P;E_S,E_T)>0$, where $E_S$ comprises edges with label in $S$. Use $L=E_S$ and restrict $R=E_T$ to rows in $P$. Then $|L_t|=|S|/2+o(n)$ in letter mean by cut of $H$, while $|R|=|P||T|/2+o(n^2)$ by cut of $F$. Thus the label-pair mass in (1) is bounded below. With $P=X$, in the notation of [pair centres §1](ramsey/pair-centres.md), this gives
$$
               \liminf_n\mathbb E_{i\in S,j\in T}K_3(i,j)>0         \tag{9}
$$
even for disjoint $S,T$. There is no assumption on Latin octahedra.
* For arbitrary dense sets $P\subset X$, $S\subset Y$, $U\subset Z$ one can impose $p\in P$, $i\in S$, $t\in U$ simultaneously, leaving $j$ unrestricted. Intersect the two marks with the letters in $U$, using $x_j^t\in P$ on the right. The two sizes before imposing $U$ are $|S|/2+o(n)$ and $|P|/2+o(n)$ in letter mean by cut. The general simultaneous criterion is the product sum in (1).

In all these results repetitions contribute $O(n^3)$ as in [odd extension §5](odd-extension.md), so a positive normalized count gives $\Omega(n^4)$ simple six-edge supports with the indicated marks. These are not four-edge witnesses.

## 5. An occupied-centre test for two marks

Denote by $K_\sigma(P;L,R)$ the sum in §1 restricted to $g(p,t)=\sigma$. For the marked triangle family (3), count with multiplicity $m_0$ as there. If the rows of $R$ belong to $P$, then
$$
       \liminf n^{-4}\sum_\omega m_0^2>0
                    \quad\Longrightarrow\quad
                    \liminf K_+(P;L,R)>0 .                       \tag{10}
$$
Indeed, (2) still holds on $g(p,t)=1$ if the right side vanishes along a subsequence, by complement balance on the rectangle at each centre. A positive second moment in this normalization leaves $\Omega(n^3)$ occurrences on roots of multiplicity at least $\epsilon n$ for fixed small $\epsilon>0$. We do not use §2's agreement assertion.

In the notation of §3 we now need both $F(p,i)=1$ and $G(p,t)=1$, while $G(p,u)=1$ is automatic. For clarity we repeat the activation argument from [occupied diagonal §3](occupied-diagonal.md) for these exact lists. At fixed $a$, every retained root at $a$ gives a matching of the pairs $(x_j^t,M_t a)$ over the letters in its list. They are matchings by the Latin property and edge-disjoint at fixed $a$ because $(a,i)$ gives $t$ and $(x,t)$ gives $j$, then $P_i x=v$. There are at most $n/\epsilon$ such matchings at $a$. If the simultaneous count were $o(n^4)$, fix $a$ carrying $\Omega(n^2)$ matching edges and $o(n^3)$ simultaneous activations. Make the tripartite graph on rows, labels and matching indices using those matching edges and joining each index to both sets of its endpoints. There are $\Omega(n^2)$ edge-disjoint triangles. Every triangle has a row $p$ and a label $i$ in the same indexed rectangle with $F(p,i)G(p,P_i a)=1$, since each matching edge is such a position. Thus the triangle count is $o(n^3)$, contrary to the graph triangle removal lemma. This argument also allows overlapping marks.

We now have $\Omega(n^4)$ records. Both applications of (2) in (6) are at occupied centres, so the entire rest of §3 is unchanged. This proves (10).

## 6. An occupied sign on every dense label rectangle under a flat strip

Suppose one shadow sign has a positive-density strip with uniformly integrable squared singular values at scale $\sqrt n$, in the sense of [strip supply §5](strip-supply.md). Then
$$
         \boxed{\quad\liminf_n\mathbb E_{i\in S,j\in T} K_+(i,j)>0
                     \quad}                                      \tag{11}
$$
for arbitrary $S,T\subset Y$ of densities bounded below. This includes all three possible outputs, by permutation. The start set is all of $X$ here. The proof uses the bounded-multiplicity and sublinear-multiplicity parts of the parallel [pair centres §§3,5,6](ramsey/pair-centres.md).

Suppose the mean tends to zero on a subsequence and set $D=(S\times T)\cup(T\times S)$. We obtain the comparison (2) at occupied centres for the whole graph $D$ by taking the two rectangles and using cut at fixed centre. The primed comparison with the input parts interchanged follows as well, since $P=X$ and the label marks use the entire matching at their label. These give exactly the two implications in pair centres (7) for sign $+1$. The triangle family at pairs in $D$ has positive mass by §1. Its occurrence multiplicity $m_D$ satisfies
$$
                       n^{-4}\sum_\omega m_D^2=o(1)              \tag{12}
$$
by (10) separately in the two orders and $(m_1+m_2)^2\le2(m_1^2+m_2^2)$. In particular $m_D/n\to0$ in occurrence probability.

Here is why no additional repeated-rectangle assumption is involved. By [strip supply §5](strip-supply.md) the corresponding whole sign is flat. In the input-flat case the argument of pair centres §5 uses the small-octahedron hypothesis only to give the last multiplicity assertion once the baselines are known. With (12), truncating $g$ at $C\sqrt n$ gives $Q\to0$ in triangle mean square on $D$. On favourable orders the bounded-list exclusion (8) there and its independent resampling test (11) then give the contradiction by fresh activation. In the adjacent-flat case use the orientation with $f$ flat. On the whole $D$ family the switch is permitted by symmetry, so pair centres (12)–(13) apply. The positive favourable subfamily has $Q\ge1/2-o(1)$ and the simultaneous rule there. By (12) here we can trim at $m_D\le M_0=o(n)$ and retain positive mass, exactly the input to the bounded-$R$ comparison in §6 there. Its incompatible lower and upper energy bounds finish the proof. Neither application needs a graph weight in the complement balance, already proved on the rectangles themselves.

This signed result uses the actual membership of $(p,j,u)$ in §3. It does not assert the missing-centre analogue of (11). The distinction matters for the diagonal argument.


## 7. A further conditional consequence and checks

In the setting of [pair centres §9](ramsey/pair-centres.md), (18) there now gives
$$
      \liminf_n\mathbb E_{i\in S_1,j\in S_2}
                             \min_\sigma K_\sigma(i,j)>0            \tag{13}
$$
for **every** two dense subsets $S_1,S_2$ of its label set $S$, including disjoint subsets. Indeed a vanishing left side on a subsequence would imply vanishing of the unsigned average on the symmetrized rectangle, contrary to (9). For this conclusion the additional hypotheses of §9 there are retained, namely a flat sign and the product operator bound (15) there, or flatness in mean of one product family on $S$. No comparable claim for an arbitrary graph of pairs follows from (9).

[DATA] [check_codex_two_marks.py](code/check_codex_two_marks.py) checked 12,077 marked systems including separate, overlapping and disjoint marks on cyclic and binary addition restrictions. It verified 160,400 centre balances, 334,054 tests of the first comparison, 114,548 activated records including 41,497 with different letters and both centres occupied, and 803,940 endpoint tests. It checks the recovery maps and explicit errors, allowing both types of failed angle. It does not check the limiting deletions or the graph removal lemma.

