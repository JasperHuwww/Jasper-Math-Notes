# Fourth labels with the same sign after testing both rectangles

[PROOF, provisional hand proof] We use [joint faces](joint-faces.md) and [fourth lists](fourth-lists.md). There is an asymmetric way of pairing two probes in the line estimate. It preserves the sign of the original correlation and permits a second correlation in which the admissible probes can depend on the actual eight cells.

## 1. Statement

Use the hypotheses and extracted selectors of joint faces. Let $\Lambda\subseteq I^h$ be any dense list of fixed-length tuples, with
$$
     v_{\mathbf u}(k)=\prod_{\ell=1}^h q_{u_\ell}(k),\qquad
     \Gamma(a,b,c,d)=\mathbb E_{\mathbf u\in\Lambda}
                            \prod_{k\in(a,b,c,d)}v_{\mathbf u}(k).
$$
For an actual cell $e=(y,k,z)$ of the mark $B$ put
$$
       C_{\mathbf u}(e)=\prod_{\ell=1}^h (R_X R_Z)(u_\ell,y,z).
$$
We may remove an arbitrary negligible set of triples $(s,y,z)$ from the joint selector, for instance all failures of sign prediction using $\operatorname{sgn}S_s(y,z)$ and all with $|S_s|<1-\epsilon_n$ for a sufficiently slowly decreasing $\epsilon_n$. Indeed by (1) of joint faces the latter loss is negligible with that choice. For the sign, the selector times $\operatorname{sgn} S$ can be tested using a fixed pair approximation to $S$ and to the selectors with arbitrarily small error on the selected set, since $|S|$ tends to one there. Thus the approximation in $\mathcal D$ shows negligible mismatch with the real sign.

Use any record family and mark satisfying [fourth lists (1)–(2)](fourth-lists.md), with fibres $\rho$ and marks $B_\rho$ there. A path $P$ consists of **actual** ordered rectangles in the respective arrays
$$
                \begin{pmatrix}a&s\\r&b\end{pmatrix},
               \qquad \begin{pmatrix}s&c\\d&r\end{pmatrix}.        \tag{1}
$$
Their intermediate diagonal labels coincide as shown. Write
$$
      \Gamma_P=\mathbb E_{\mathbf u\in\Lambda}
             \left(\prod_{e\in P} C_{\mathbf u}(e)\right)
             \prod_{k\in(a,b,c,d)}v_{\mathbf u}(k).               \tag{2}
$$
The denominator includes tuples rejected at any of the eight cells.

For $\Omega(n^3)$ fibres, on $\Omega(n^3)$ triples $(a,b,c)$ there are $\gg n/\tau$ fourth labels $d$ in the same fibre, each with a path $P$ in $B_\rho$, such that
$$
                     \Gamma(a,b,c,d)\,\Gamma_P\ge c_*>0.           \tag{3}
$$
Here $\tau$ is the upper trace of fourth lists §1, and the six labels in (1) can be taken distinct. The same conclusion holds if (2) also requires both arrays to have at least $\alpha n$ copies **each** in the cells $B_\rho C_{\mathbf u}$ for a sufficiently small fixed $\alpha>0$. In fact we can require (3) both before and after that further restriction. Thus the sign of the four-label response is preserved and a positive fraction of the original probes are admitted at all eight positions. The supporting probes may vary along the list. The sparsity and correlation thinnings in fourth lists §4 still apply.

## 2. A finite asymmetry in the box test

Temporarily use an arbitrary cell mark $A\subseteq B$ and uniform independent $\mathbf u,\mathbf v\in\Lambda$. For a real matrix $L$ use
$$
                \mathcal B(L)=\mathbb E_{\mathcal R}\prod_{e\in\mathcal R} L(e)
$$
over unrestricted ordered rectangles in the row and symbol square. Matrices vanish off their domains. This is the fourth power of the Schatten four norm in probability scaling. Write the signs on cells by using the label at that cell. Suppose
$$
        \Delta_C=\mathbb E_{\mathbf u,\mathbf v}
                 \mathcal B(A C_{\mathbf u} C_{\mathbf v}
                                v_{\mathbf u} v_{\mathbf v})\ge\delta>0 . \tag{4}
$$
Suppose also that $C_{\mathbf v}$ admits a binary approximation with mean error at most $\delta/8$ under the full cell law and uniform $\mathbf v$, by a disjoint sum of $L$ terms
$$
               \sum_{j=1}^L A_j(y,z)u_j(\mathbf v,y)w_j(\mathbf v,z)
$$
with binary factors. Then there is a **single** submark $A'=A A_j$ with
$$
  \mathbb E_{\mathbf u,\mathbf v}
            \mathcal B(A' C_{\mathbf u} v_{\mathbf u}v_{\mathbf v})
                      \ge\delta/(2 L^4).                          \tag{5}
$$
Indeed in (4) change just the mask $C_{\mathbf v}$ at cost at most $\delta/2$, by the four one-cell marginals. Use the triangle inequality for the Schatten norm and $(\sum b_j)^4\le L^3\sum b_j^4$ on nonnegative $b_j$. Multiplication by the last two factors in a summand is left and right diagonal contraction. Discard these contractions and choose $j$ after averaging. The argument does not assert monotonicity of the signed rectangle average under an arbitrary cell restriction.

In our application (4) holds uniformly for dense $A\subset B$ at any fixed lower density. In fact $A C_{\mathbf u}v_{\mathbf u}$ has absolute mean of its modulus bounded below by the star case of joint faces §7. It is approximable at every fixed accuracy in $L^1$ by a bounded step function on three pair partitions of $(\mathbf u,y,z)$. Indeed approximate the selectors first, then the signs on them as in §1. The error in the original full single-label law costs at most a fixed multiple in each slot by the density of $\Lambda$. The extra mark $A$ is a cell factor. It follows that the three-pair test seminorm has a positive lower bound. Pair with the sign of a sufficiently accurate step approximation, then select one atom of the bounded partition. Three Cauchy applications bound the eighth power of this seminorm by (4), the three-variable box average. The disjoint-sum hypothesis for $C_{\mathbf v}$ follows from the same pair partitions without decoding any signs. All complexities in (5) are therefore fixed independently of the chosen dense submark.

## 3. Comparing the two signed correlations

At each $\mathbf u$ form the matching operator $T_{\mathbf u}$ of fourth lists §2 using the mark $A'C_{\mathbf u}$. Put $w=(v_{\mathbf u}v_{\mathbf v})^{\otimes 2}$. Then the left side in (5) is precisely $\mathbb E\langle w,T_{\mathbf u}w\rangle$. By self-adjointness, $\|w\|\le1$ and Cauchy,
$$
  (\delta/(2L^4))^2
       \le\mathbb E\langle w,T_{\mathbf u}^2w\rangle
       = n^{-6}\sum_{P\text{ in } A'} \Gamma_P\Gamma(a,b,c,d).    \tag{6}
$$
Indeed the intermediate diagonal contributes no sign in the expanded matrix coefficient. The path is admitted for $\mathbf u$ only when all eight tests hold, with no condition on the independent $\mathbf v$. Each actual path has weight $n^{-6}$ before the tests. This is a signed lower bound, even though neither individual correlation has a prescribed sign. Squaring with both marks present would give $\Gamma_P^2$ instead.

## 4. Retaining marked copies and passing to lines

Apply (6) to every dense $A=B_\rho$ after the deletions of fourth lists §4. Let the fixed lower bound there in (6) be $g>0$. We can compare the two versions of (2) in mean absolute error over the fibres and paths. Using the triangle inequality and then averaging over $\mathbf u$, it is enough to count paths all of whose cells belong to $B_\rho C_{\mathbf u}$ but having one light array in that mark. For fixed $\rho,\mathbf u$, the normalized mass is at most twice the mass of light rectangles in that mark, by the substochastic sums of the other rectangle. Dropping $A_j$ is legitimate here since the copy restriction is on $B_\rho C_{\mathbf u}$.

For arrays with fewer than $\lambda n$ copies in the whole host drop the tuple mask too. In fibre mean this costs $o_{\lambda\downarrow0}(1)$ after upper limits in the order, by the common-neighbour estimate in fourth lists §3. Every surviving array with at least $\lambda n$ full copies belongs to a list of size at most $n^3/\lambda$. Thus the remaining cost is at most $2\alpha/\lambda$ for each $\rho,\mathbf u$. Choose $\lambda$ and then $\alpha$ small. Delete paths with an absolute difference between the two correlations larger than $g/8$. The total loss can be made arbitrarily small in mean. The repeated-label exclusions of fourth lists §3 cost $O(1/n)$. Hence on a positive proportion of dense fibres we still have at least $3g/4$ in (6) on the remaining paths. The normalized path count is at most one. Keep only paths with signed product at least $g/4$. They have mass at least $g/2$ and the further copy restriction still leaves a product at least $g/8$.

For clarity, the path law after this step need not be a square of an operator. Its masses on exterior quadruples are bounded above entrywise by $T_B^2/n^2$ for the original mark. The triple marginal cap and the squared mass bound $\tau/n^4$ therefore hold. Lines of length less than $g^2 n/(16\tau)$ occupy fewer than $g^2 n^4/(16\tau)$ quadruples. Cauchy gives mass at most $g/4$ there. Hence at least $g/4$ of the triples have the required length, and one may take any one retained path per label. Choosing a common sign on a list loses at most a factor two. This proves §1.

## 5. Checks

[DATA] [Checks](code/check_codex_signed_fourth_lists.py) passed 40 asymmetric mark tests and 160 exact operator squares on 377,468 paths. There were 41,316 negative individual terms in the signed expansion, so termwise positivity was not used. These tests are on arbitrary finite masks with exact disjoint pair representations. They do not establish the asymptotic joint selector theorem.
