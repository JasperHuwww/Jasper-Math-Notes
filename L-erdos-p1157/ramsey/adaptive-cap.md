# A relative upper bound for arbitrary marks after unrestricted exponent readings

[PROOF mod MDHJ, provisional hand proof, priority review] The inputs are the code in [adaptive fibres §2](adaptive-fibres.md), derived averaging in [the BES session's adaptive words §§2–6](../adaptive-words.md), and the seven directions of [odd group words §2](../odd-group-words.md). This argument concerns arbitrary marks tested against an adaptive event.

**Update.** Section 8 upgrades (1) to $1/2$. Sections 2–4 give an independent weaker estimate by a different argument.

## 1. Statement

On any finite groups $G$ take marks $A\subseteq G^2$ of vanishing common-step square probability. Use a transcript $\mathcal T$ as in [adaptive words §1](../adaptive-words.md) of the BES session. Initially read the complete abelianization on both inputs. In each of a fixed number of further rounds, based on the transcript, read both inputs under a homomorphism to a finite group with a subgroup of bounded index and bounded derived order. All bounds are uniform, and there is **no** exponent restriction. Then with $\rho=2/3-1/40000$ we have uniformly
$$
       \mathbb E\big(\mathbb E[1_A\mid\mathcal T]-\rho\big)_+=o(1).
                                                                    \tag{1}
$$
This includes coarser observations by Jensen. Density above this threshold on any positive-mass event of the indicated kind forces cubic supersaturation. The unconditional half cap is stronger for the whole board. The proof through §6 alone stops at this weaker bound.

## 2. Three pair correlations

Let $\mathbb F_\infty$ be a free group on countably many letters. Consider a random binary array $(F(x,y))_{x,y\in\mathbb F_\infty}$ whose law is invariant under separate left translations of the indices. Let $d=\mathbb E F(1,1)$. Assume that no square at a step word having some letter just once with either sign has four ones, almost surely. We prove $d<\rho$.

Write $P_1(w),P_2(w),P_3(w)$ for the expected product at $(1,1)$ and respectively $(w,1),(1,w),(w,w)$. In a square with step $w$ let $k$ count the ones on the matched diagonal and $l$ the ones on the other diagonal. For an allowed test step put
$$
        L=2k-2\,1_{\{k=2\}}-kl\ge0,\qquad
        \mathbb E L=4d-2\sum_{\nu=1}^3 P_\nu(w).                 \tag{2}
$$
Check $k=0,1,2$ with $(2,2)$ absent. The four products in $kl$ comprise two copies of each adjacent correlation in expectation.

Let $w_1,\ldots,w_M$ be words such that $w_i^{-1}w_j$ has a letter just once for $i\ne j$. Write $F_\nu(w)$ for the three translated variables used to define $P_\nu$. Invariance and (2) give
$$
  \sum_{\nu=1}^3
  \mathbb E\left(\frac1M\sum_i F_\nu(w_i)-d\right)^2
                  \le 2d-3d^2+d/M .                              \tag{3}
$$
Indeed the off-diagonal sum of the three product means is at most $2d$ and the diagonal sum is $3d$. Using distinct letters and increasing $M$ shows $d\le2/3$.

Now evaluate any fixed formal word $w$ having a private letter (a letter occurring once) at a uniformly random injection of its variables into the first $N$ generators. Keep the notation $w$ for the evaluated word. Given the other variables, the private letter can take $M=N-O_w(1)$ values. The corresponding list satisfies the hypothesis of (3) since both varying letters occur just once in a pair difference. By Cauchy applied to the three covariances with $F(1,1)$ and averaging the other choices,
$$
  \big\|(\mathbb E_{\rm inj} P_\nu(w)-d^2)_{\nu=1}^3\big\|_2
            \le\sqrt{d(1-d)(2d-3d^2+d/M)} .                      \tag{4}
$$
No invariance under permutations of generators is needed.

## 3. Sums modulo three

For $k,l$ as above one has
$$
        1_{\{k+l\notin\{0,3\}\}}
                 \le 2L+l-2\,1_{\{k=1\}}-1_{\{k=2\}} .
$$
For $k=0$ the right side is $l$, for $k=1$ it is $2-l$, and for $k=2$ it is $3(1-l)$. Taking expectations bounds the probability of nonzero sum modulo three by $6d-4P_1-4P_2-P_3$. By (4), for every fixed private-letter word after the injection, the limsup of this failure probability as $N\to\infty$ is at most
$$
             3\Delta+\sqrt{33d(1-d)\Delta},
       \qquad \Delta=2d-3d^2 .                                    \tag{5}
$$
The same estimate applies at any formal start depending on the injection by translation invariance. If $\rho\le d\le 2/3$, then $0\le\Delta\le1/20000$ and (5) is less than $0.0205$.

Work over $\mathbb F_3$ and put
$$
   D(x,y;i,j)=F(xi,yj)-F(xi,y)-F(x,yj)+F(x,y).
$$
A zero-sum square between indices $u,v$ in the array $F(xu,yv)$ means the four entries on $\{u,v\}^2$ sum to zero. The step is $u^{-1}v$. The three zero sums for pairs from $1,i,j$ give
$$
                  D(x,y;i,j)+D(x,y;j,i)=4F(x,y).                  \tag{6}
$$
Replace the two mixed entries using the pair $i,j$, then the other two pairs cancel the diagonal entries at $i,j$.

In the array with starts $(x,yt^{-1})$, take four sums for one index in $(1,i)$ and one in $(t,tj)$. Give the sums alternating coefficients $+,-,-,+$ in their two indices. The diagonal terms cancel, giving
$$
              D(x,y;i,j)+D(xt,yt^{-1};j,i)=0.                    \tag{7}
$$
The steps used are $t,tj,i^{-1}t,i^{-1}tj$. Use five distinct variables $i,j,a,b,c$. Put $h=cba$ and take
$$
             (a h,\ h^{-1} b,\ c h,\ h^{-1},\
                               c^{-1},\ b^{-1},\ a^{-1}).
$$
The product in either order is one, by [odd group words (2)](../odd-group-words.md) or direct multiplication. Every term has a private letter. Apply (7) successively with these seven terms as $t$, interchanging $i,j$ each time and updating the starts as in (7). The starts return to $(x,y)$, but the directions are interchanged and the sign reversed. Thus
$$
                        D(x,y;i,j)=-D(x,y;j,i).
$$
One traversal suffices. Combining with (6) gives $F(x,y)=0$ modulo three. All $28+3=31$ steps have a private letter. Inject the five variables simultaneously into $N$ letters. For any one test the injection has the law used in (4), and the starts can depend on all five letters. At $(x,y)=(1,1)$ the union bound gives $d\le31\cdot0.0205$ in the limit under $d\ge\rho$, a contradiction.

## 4. A finite test on an exponent box

Use a finite list $s_1,\ldots,s_m$ in a finite group, $L=\langle s_1,\ldots,s_m\rangle$, $I=[-B,B]\cap\mathbb Z$, and the ordered product $\sigma_s(a)=s_1^{a_1}\cdots s_m^{a_m}$. Write $\lambda_s$ for the law of $\sigma_s(a)z$ with independent uniform $a\in I^m$ and $z\in L'$. The symbol $L'$ means the full derived subgroup, even when it is very large. For a mark $f:L^2\to\{0,1\}$ write $\mu_s f$ for its mean under $\lambda_s^2$ and $Q_s(f;w)$ for the fourfold product mean with the same starts and step $w(s)$.

There exist fixed $k,B$, a finite list $\mathcal W$ of private-letter words on $k$ letters, and $\beta>0$ such that
$$
       \mu_s f\ge\rho\quad\Longrightarrow\quad
                    \sum_{w\in\mathcal W} Q_s(f;w)\ge\beta           \tag{8}
$$
for every list of length $k$. To prove it by contradiction take $k=B\to\infty$ and all words of length at most $k$ having a private letter. Failure for every positive bound allows the sum to tend to zero. Draw $X,Y$ independently by $\lambda_s$, form the array $f(Xu(s),Yv(s))$ for every word pair, sending generators past the list to the identity. Take a subsequential limit of all finite laws on the countable array by diagonal compactness. This is a probability law by consistency.

For any fixed word $u$, right translation of $\lambda_s$ by $u(s)$ changes it in total variation by at most $\|\mathrm{exp}(u)\|_1/(2B+1)$, where $\mathrm{exp}$ records the integer exponent sums. Indeed the conditional laws on $L'$-cosets are uniform, and the abelian exponent box shifts by just this vector. This proves separate left-translation invariance of the limiting array. The square tests vanish there, first at $(1,1)$ then at every start by invariance. Its mean is at least $\rho$, contradicting §3. Only this compactness argument chooses $B$ and $k$. They are fixed before the protocol is handled.

## 5. Removing readings while keeping the original mark

For every fixed $\epsilon>0$ and allowed number of further rounds $r$, there exist $m$, a finite list $\mathcal W_m$ of private-letter words and $\gamma>0$ such that for any $s$ of length $m$, any mark $f$ on $L^2$ and any $[0,1]$-valued output $Y$ of a protocol on $L$,
$$
     \mu_s((f-\rho)Y)\ge\epsilon
          \quad\Longrightarrow\quad
     \sum_{w\in\mathcal W_m} Q_s(f;w)\ge\gamma.                    \tag{9}
$$
Keep $I$ from (8) throughout. The following induction is a weighted version of [adaptive words §§3–5](../adaptive-words.md). Only the output $Y$ uses a protocol. The squares tested on the right involve **only $f$**.

Call $(a,b)\in I^m\times I^m$ good when the mean of $(f-\rho)Y$ on the two corresponding $L'$-cosets is at least $\epsilon/2$. Good pairs have density at least $\epsilon/2$. Choose a desired reduced length $k$, to be specified in each case.

* For $r=0$, apply [Polymath, Theorem 1.6](https://arxiv.org/pdf/0910.3926#page=5) in dimension $k$ on alphabet $I^2$ to the good pairs and take the increasing product $v_i$ of the letters in each variable block.
* For $r\ge1$, use the next homomorphism specified by each good pair. Use the same code and construction as [adaptive words §§3–4](adaptive-words.md) on alphabet $I^2\times\{0,1\}^k$ instead of residue classes. In detail, write the images of the ordered products for the $k$ binary auxiliary vectors in left cosets of the centralizer of the chosen subgroup's derived group inside that subgroup. Record the coset indices and all pair commutators of the remainders. There are boundedly many codes, so one occupies a fixed positive fraction of the full space. Use the same multidimensional theorem in dimension $k$ on this code. At the all-zero variable choice take the auxiliary vectors $t_i$ and put $v_i=\sigma(t_i)^{-1}\sigma(t_i+h_i)$ with $h_i$ the respective block indicators. Each $v_i$ has a private letter absent from all other $v_j$. The same coset representatives cancel, and the independent binary changes at two blocks make all four commutators agree. Thus the images of all $v_i$ commute under every chosen homomorphism on this subspace.

In either case take $m$ sufficiently large for that fixed choice of $k$ and density. Write $a_0,b_0$ for the starting vectors with all variables zero. For every $u,v\in I^k$ we have good pairs
$$
          (a_0+\textstyle\sum_i u_i h_i,\ b_0+\sum_i v_i h_i)
                          \in I^m\times I^m.                       \tag{10}
$$
Let $s'_i=v_i(s)$, $J=\langle s'_1,\ldots,s'_k\rangle$. Translate the restricted mark on $J^2$ by independent uniform $X,Z$ in $\sigma_s(a_0)L',\sigma_s(b_0)L'$, calling it $f^*(q,q')=f(Xq,Zq')$. Use $Y^*$ for the translated test.

When $r=0$, $Y$ is constant on each of the coset pairs in (10), so the conditional mean of $f$ on every such pair is at least $\rho+\epsilon/2$. Averaging over $X,Z$ gives $\mathbb E\mu_{s'}f^*\ge\rho+\epsilon/2$. Use $k$ from (8). With probability at least $\epsilon/4$ this new mean is at least $\rho$ and (8) applies.

When $r\ge1$, for every fixed $X,Z$ the test $Y^*$ can be computed on the support of $\lambda_{s'}^2$ using $r-1$ further rounds. Indeed reading $J/J'$ determines the translated initial abelian data. At each reachable pair the next homomorphism has abelian image on $J$, so the same reading determines that outcome after translation. The later readings restrict to $J$ with left factors absorbed at each node. Outside the reachable classes set the output arbitrarily. No square in (9) tests this extension. By (10),
$$
              \mathbb E_{X,Z}\mu_{s'}((f^*-\rho)Y^*)\ge\epsilon/2 .
$$
For each fixed pair of arguments with the indicated exponent vectors, the translations give independent uniform points of the two indicated cosets since $J'\le L'$. Choose $k$ by the inductive statement (9) with $r-1$ and $\epsilon/4$. The new premise holds with probability at least $\epsilon/4$.

In both cases integrate the resulting sum of square probabilities over **all** translations, using nonnegativity on the other translations. For each fixed step $w(s')$, the averaged starts from any fixed exponent pair $u,v$ and shifts in $J'$ are independent uniform on the two $L'$-cosets in (10). The average count is therefore at most $|I|^{2m} Q_s(f;w(v_1,\ldots,v_k))$, since the relevant exponent pair has at least $|I|^{-2m}$ mass under the original sampling. This comparison concerns the starts alone. No range condition on the **shifted** slots of $f$ is required. Each substituted step still has a private letter by following the private occurrence in $w$. Take the union of the finite lists over the finitely many possible choices of blocks and auxiliary vectors, allowing multiplicities. This gives (9) with a fixed positive bound, for example the previous bound times $\epsilon/(4|I|^{2m})$.

## 6. Transport to finite groups

If (1) fails, the original positive-excess event gives a protocol output $Y$ with $\mathbb E(1_A-\rho)Y\ge2\epsilon$ along a subsequence for some fixed $\epsilon>0$. Use $m$ from (9). Draw the list $s$ and two fresh left translations independently uniformly in $G$. On $L^2$ pull back $1_A,Y$ by these translations. The latter remains a protocol since the abelianization of $L$ determines the original abelian reading up to the fixed factors, and all later homomorphisms restrict. The expected left side of (9) is at least $2\epsilon$ because of the independent translations. Its premise therefore holds with probability at least $\epsilon$.

For each fixed private-letter word on the right, the step is exactly uniform in $G$ by conditioning on the other letters. The two translated starts are independent uniform even conditional on the list, the exponent vectors and the derived shifts. Hence taking expectations in the nonnegative sum gives $|\mathcal W_m|Q_G(A)\ge\epsilon\gamma$, a contradiction.

## 7. Two cautions

Trying to improve $\rho$ to $1/2$ by applying [half cap §1](../half-cap.md) to a short row list and a very long column list loses the aspect ratio in the sum of the cut errors over labels. Furthermore, a high conditional mean on a transcript event does not automatically give a high mean on every fibre of the joint kernel of all queried homomorphisms. The derived averaging and the weighted premise in (9) avoid the latter inference. No relative strict half gap is proved.

## 8. Upgrade to one half via the joint action argument

[JOINT PROOF mod MDHJ, provisional, priority independent review] After §§1–7 the BES session supplied [action cap §§1–5](../action-cap.md). With this input one can take
$$
                              \rho=1/2                             \tag{11}
$$
in (1). In particular if $d(A)\to1/2$, the conditional density given the entire adaptive transcript converges to $1/2$ in $L^1$, by applying the positive-excess estimate and using the mean. Sections 2–4 remain an alternative route to the weaker coefficient without that input.

Here are all changes needed to §§4–6. Allow an arbitrary fixed $\theta>1/2$ in place of $\rho$ and then let $\theta$ decrease to $1/2$. We can assume $\theta<1$. Use $l,\xi$ from action cap with $\eta=\theta-1/2$, reducing $\xi$ to be below $1/4$. We will replace (8) by a finite list of **randomized** step rules on a fixed number of inputs. Each rule has the property

* for independent uniform inputs in an arbitrary finite group the output is uniform, and this holds conditionally on all but one designated input given the rule indices.

Use $l$ batches of $M$ inputs each with $1/M<\xi/2$, writing $s_{i,a}$ for their values. Put $k=lM$. For each batch $i$ let $L_{<i}$ be the subgroup generated by earlier batches. Let $\tau_i$ be the law of the ordered product on the earlier generators with independent integer exponents uniform in $[-B_i,B_i]$, followed by an independent uniform element of $L_{<i}'$. At $i=1$ use the identity. Define
$$
       \lambda_i=\mathrm{law}(s_{i,a}z),\qquad
       \mu_i=\mathrm{law}(z^{-1}s_{i,a}^{-1}s_{i,b}z')
$$
with $a,b$ independent uniform batch indices and $z,z'$ independent of them and of one another with law $\tau_i$. These are laws conditional on the original list. Thus $\mu_i$ is indeed the independent difference law of $\lambda_i$. All randomized steps used in the replacement for (8) have $a,b$ **fixed and distinct** and the displayed conditional law in $z,z'$. The past group and both draws depend only on earlier batches. Conditional on all other inputs and these draws, variation of $s_{i,b}$ is a bijection. This is the property required in §6.

For $h$ in either earlier support, or their inverses, there is a representative modulo $L_{<i}'$ with bounded exponent-vector $\ell^1$ norm depending only on the earlier box sizes and $k$. Indeed an element of an earlier derived group is in $L_{<i}'$. One can take $2+2k\max_{j<i}B_j$. Left or right translation of $\tau_i$ by such $h$ has total variation cost at most this bound divided by $2B_i+1$, by uniformity on full cosets and the abelian box calculation in §4. In particular right translation of $\lambda_i$ costs at most this much. Left translation of $\mu_i$ uses right translation of the first factor of the independent difference by $h^{-1}$, and right translation uses the second. Take the $B_i$ successively large enough to give cost at most $\xi$.

Finally take $B$ in the starting law of §4 large enough for the same estimate with **all** batches. Use $\Omega=L^2$ with starting law $\lambda_s^2$ and actions of $L$ by right translation on the two respective coordinates. The two actions commute across coordinates. Every support in the hypotheses of [action cap (1)](../action-cap.md) is covered, including the supports of the $\lambda_i$ and their inverses. Thus mean at least $\theta$ on the starting box gives some $q_{\mu_i}>\xi$. The collision $a=b$ has probability $1/M$, so the sum over the finitely many distinct-index rules has success at least $\xi/2$. This gives the replacement for (8).

Under any substitution by the separated words of §5, evaluate a randomized rule on the resulting list, including its **own** earlier subgroup for the derived draws. The rule is a function of its list and auxiliary randomness alone, independent of the two translations in the averaging step of §5. Its step is therefore fixed for that calculation after conditioning on the auxiliary randomness. The comparison by $|I|^{2m}$ is unchanged. For the use in §6, the substituted list has the independent uniform law since the words are separated. More explicitly the designated raw generator of $s_{i,b}$ occurs once and in no previous input to the rule or other current input. No uniformity on a derived subgroup of the original ambient group is needed. The number of rules remains finite even though a single rule may have growing support. Apply (9) with this modified list and finish exactly as in §6. All thresholds and the number of inputs are fixed before the ambient group is sampled.

### Independent checks of the action input

I rederived the following steps of [action cap](../action-cap.md) in the version with infinite-index auxiliary variables.

* The limit sigma field is generated by fixed finite lists of internal events. Right and inverse-left translations on an added coordinate are commuting right actions. For any fixed standard batch even the worst choice in its support gives a measure-preserving transformation on the limiting space. Approximation by finite lists suffices for arbitrary bounded tests since the errors on a fixed finite list are uniform over that support.
* The step average $P_j$ tends strongly to the invariant projection. It fixes invariants by the worst-choice argument and kills differences from any fixed earlier support by the two-sided translation estimates. Those differences span a dense subspace of the orthogonal complement by taking orthogonal complements. Cross commutation puts the projected row indicator in the common invariant field.
* For independent $t$ the two shifted occupied corners $P,R$ move oppositely. The change $(\omega,t)\mapsto(\omega U_{t^{-1}}V_t,t^{-1})$ exchanges the two crosses and the two ends. Changing the base by $U_{t^{-1}}$ turns the other correlation into the simultaneous-action correlation. The independent difference law gives a mean square by translating by $W_a$. These calculations apply on each fixed finite auxiliary list first.
* In §4 the fresh index must grow more slowly than every old index used in each fixed approximation. Taking the diagonal of the finitely many integral conditions, including all earlier approximation distances, suffices. For each fixed approximation the two new functions are exactly separately invariant by cancellation, even when the old coordinates are themselves transformed. The limit in $L^1$ of those **fixed-list** tests represents their product in the join of the invariant fields. Merely declaring every test on a growing list measurable would not suffice.
* The localization in §5 uses one small side only. For a row $X$ invariant under $V$, its conditional mass $b$ given the $U$-invariants is common invariant. The upper error gets the extra factor $b$ from the projection of $X(\omega U_{t^{-1}})$. On a dyadic range $b_*\le b\le2b_*$ this cancels the small factor in the lower bound $(\mathbb E H)^2/\Pr(B)$, since $\mathbb E X\ge b_*\Pr(B)$. The numerical comparison reduces to $\eta^3/64>2\tau$ at $\tau=\eta^3/1024$. This is the ingredient missing from the plain aspect-ratio calculation.

This is a hand review. The strict relative or unconditional half gap does not follow from (11).

## 9. Checks and rectangle version

The same proof in §§5–6,8 permits the factor $1_R(x)1_S(y)$ multiplying $f-\theta$ throughout by using [action cap §6](../action-cap.md) in the terminal test. Use a fixed positive tolerance on the terminal rectangle integral above half, as in [adaptive cap §§3,5](../adaptive-cap.md). At the final abelian step the multiplier $Y$ is constant on the pair of cosets, so remove that scalar while keeping the rectangle. Separate left translations preserve the rectangular form. At half all four signed rectangle integrals from $R,S$ and their complements have negligible positive part on average, hence negligible absolute value on average by their sum. The counterexample in [majority interchange](majority-interchange.md) shows that the resulting balance condition alone does not force low-degree negative spectral mass to vanish.

[DATA] [Checker](check_adaptive_cap.py) tests all eight local count pairs, 32 coefficient identities for (6) and (7), the 31 private steps, the two ordered products and the numerical threshold by exact rational arithmetic. The limit, box extraction and the stronger §8 are hand proofs. [Second checker](check_adaptive_words.py) tests finite box comparisons and private-input uniformity.

## 10. Review of the finite replacement

[REVIEW] The later [finite action cap §§1–4](../finite-action-cap.md) replaces the limit-space input to §8, including for §9. I checked the following details against its finite hypotheses.

1. Reserve blocks in decreasing index order. Each actual extension uses at most one coordinate from its block. An energy increment against a product of two events remains an increment after refinement since the test lies in the enlarged partition span. The number of current row atoms grows by at most a factor two per such refinement. Summing increases across stages gives the stated $L^1$ threshold by Cauchy. The upper bound on the number of starting rows, rather than a bound on the final column count, is what enters $\lambda$.
2. With right actions the expression for $b_i$ requires $a^{-1}b$. Changing the starting point by $U_a$ gives the inner product with $X$ from the square of the $\lambda_i$ average. The average with $\mu_i$ is nearly fixed by each earlier left multiplier. Thus $\langle b_i,b_j\rangle\ge\langle b_i,X\rangle-2\kappa$ and $\|b_i\|_2^2\le\langle b_i,X\rangle+2\kappa$ imply the stated $8\kappa$ error. Across $J-1\ge10/e^2$ adjacent pairs, the mean squared change is at most $e^2/10+8\kappa<e^2$.
3. For $w=1/(b_i+\lambda)$ the two changes in the lower bound cost at most $3\kappa/\lambda+2\xi/\lambda^2$. The denominator in weighted Cauchy is at most $x+\kappa+\lambda\le3x$. The sum of the product cost and the exchange cost of the two crosses is at most $\xi/\lambda+2\kappa/\lambda^2+2\kappa/\lambda+\xi/\lambda^2$. Dividing by two gives at most $4\kappa/\lambda^2$. The weight is a row, so the extension test with $\lambda wR$ is allowed.
4. The residual error contains $b_j$ by symmetry of $\mu_j$. Replacing it by $b_i$ costs at most $e/\lambda$ by Cauchy and the preceding choice. Since $e/\lambda=\tau\lambda\le\tau x$ and $4\kappa/\lambda^2\le\tau x$, the final right side is at most $4\tau x<\eta^3 x/400$. No lower bound on null-atom conditional probabilities is used.

No issue was found in the reviewed steps. The finite proof is the shorter route for future verification. This review does not certify the full proof chain formally.
