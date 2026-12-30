# Sampling diagonal records and testing joint collision costs

[PROOF, provisional hand proof, 2026-12-28] This continues [marked moment gap §2](marked-moment-gap.md). Section 4 checks public mathematical leads against the local sampling laws. The arguments in §§1–3 are elementary given the preceding endpoint deductions.

## 1. Two samplings of the same records

Assume the subcubic half regime at $P\to1/128$. For any dense edge mark $D$, take one of its dense blocks as in marked moment gap §2. Here no deletion by conflict degree is needed. Keep the notation there. For each key $b=(t,u,v)$ use the list $L_b$ of realizing labels $j$. For any fixed $t,u,v,j$ there is at most one record, since $x=T_j t$ and $v$ give $i$, and $w=P_i T_j u$. At every retained record,
$$
  j\in J_{tu},\quad S_j=T_j u,\quad X_j=T_j t,\quad
  (X_j,i,v),(S_j,i,w_j)\in D,\quad
                  G(S_j,v)=1,\quad G(X_j,w_j)=0 .                  \tag{1}
$$
In fact the first sign is positive since $P_l p=v$ in the proof there. For each record,
$$
     \#\{k\in J_{tu}:g(X_k,w_j)\ne g(S_k,v)\}\le\epsilon_n n
                                                             \tag{2}
$$
with $\epsilon_n\to0$, after trimming. The lists have total size $\Omega_\delta(n^4)$ with at most $n^3$ keys. Keep only lists of size at least $\gamma n$ for a sufficiently small fixed $\gamma=\gamma(\delta)>0$. We can also require $|J_{tu}|=(1/8+o(1))n$ uniformly. Indeed the opposite half $J$ is fixed, and two independent columns of $H$ have this common degree in $J$ by cut, in absolute mean. A pair $t,u$ has at most $n^2$ records. These trims still leave $\Omega_\delta(n^3)$ keys each with a linear list.

Use any probability measure $\pi$ on these keys. Conditional on $b$ take the laws
$$
      a_b={\rm Law}(X_k:k\text{ uniform on }L_b),\qquad
      q_b={\rm Law}(w_j:j\text{ uniform on }L_b).
$$
The first law has maximum atom at most $1/(\gamma n)$ by injectivity. The second has maximum atom at most $\epsilon_n/\gamma$ because every $j$ realizing a given $w$ is a distinct error of (2) for that $w$. Thus both maximum atoms tend to zero. Sample independently under these two laws given $b$. We obtain
$$
     \mathbb E_{\pi}\sum_{x,w} a_b(x)q_b(w)g(x,w)
                             \ge1-2\epsilon_n/\gamma.             \tag{3}
$$
This follows by (2) since $G(S_k,v)=1$ on $L_b$. Under the **coupled** draw $j=k$ the same average is exactly $-1$ by (1).

In particular for every fixed $h$ there are $\Omega_{\delta,h}(n^{3+h})$ ordered choices of a key and distinct list members $j_1,\ldots,j_h$ with distinct $w$ values and
$$
              G(X_{j_q},w_{j_r})=1_{\{q\ne r\}}.
$$
This follows by sampling $h$ times independently from each list and taking a union bound. This is an indexed array count.

## 2. A one-shadow condition for strictness

Each supported $g_w$ has inner product at least $|J_{tu}|/n-2\epsilon_n$ with the vector having value $g(S_k,v)$ at $X_k$ and zero elsewhere, in probability units. The squared norm of that vector is $|J_{tu}|/n$. After normalizing it we get a **common unit probe**, with positive response of square $\ge 1/8-o(1)$ on every supported column. Thus for every fixed $0<\theta<1/8$ the independence number of the graph
$$
                  w\sim w' \iff w\ne w'\ \text{and}\
                  n^{-1}\sum_x g(x,w)g(x,w')>\theta               \tag{4}
$$
on the support is at most $1/(1/8-\theta-o(1))$. Indeed the squared norm of the mean of $m$ independent-set columns is at most $1/m+\theta$ and at least the squared response. As the maximum atom of $q_b$ tends to zero, the support diverges. In particular it contains cliques of any fixed size by finite Ramsey.

For **every** fixed-density subset $S$ of symbols and every fixed integer $K$, all but $o(n)$ symbols of $S$ must have more than $K$ partners from $S$ in (4). Otherwise take the mark to consist of all edges with symbol in the exceptional set. This has positive density by the degree estimate. Each list from §1 then has support on that set. Greedy independent-set selection there contradicts the preceding bound. Thus on any such $S$ a linear bound on the number of ordered pairs in (4) excludes the moment endpoint. This needs only a bound on one shadow and uses no rate for the witness count beyond subcubic. The conclusion applies in each orientation.

One can require the conflicts of marked moment gap §3 and the correlations in (4) on the **same pairs**. For this keep that proof's minimum marked degree and restriction to typical $X_{tu}\cap R_w$, but skip deletion by conflict degree. On the candidate set the conflict graph at threshold $d^2 n/1024$ has bounded independence by its intersection estimate. The correlation graph has bounded independence as well. If the intersection graph had an unbounded independent set, colour each pair of that set by one of the two failed conditions and apply Ramsey. In particular (1) of marked moment gap holds for pairs satisfying (4) as well, by starting with bounded heavy **joint** degree after trimming if it failed.

## 3. Necessary growth of tuple collision costs

For fixed $r$ define
$$
  p_r(\mathbf w)=\mathbb E_\pi\prod_{q=1}^r q_b(w_q),\qquad
  B_r=n^r\sum_{\mathbf w\ {\rm injective}}p_r(\mathbf w)^2 .
$$
Let $\beta$ be the cut norm of $g$ against bounded functions in probability units. It is positive and tends to zero. For any fixed $r>r_0$, where $r_0$ is any fixed integer with $(3/4)^{r_0}<\gamma/2$, we have
$$
                  B_r\gg_{\gamma,r} \beta^{-(r-r_0)} .              \tag{5}
$$
Indeed, a draw from $p_r$ has distinct entries except with probability $o(1)$. By (2) it has at least $\gamma n-r\epsilon_n n\ge\gamma n/2$ common occupied rows. For an independent uniform tuple the probability of this last event is at most $2^r(4\beta/\gamma)^{r-r_0}$ for all large $n$. Expose a column at a time. While the surviving row set $A$ has mass at least $\gamma/2$, the fraction of columns keeping more than $3|A|/4$ rows is at most $4\beta/\gamma$ by the cut test with $A$ and those columns. At most $r_0$ of the other steps are possible on the stated event. Sum over the locations of the steps, using the bound conditional on each prefix. Apply Cauchy to the supported injective tuples in the event to obtain (5).

For the two-sided cost let
$$
       J_r=n^{2r}\sum_{\mathbf x,\mathbf w\ {\rm separately\ injective}}
          \left(\mathbb E_{\pi}\prod_{q=1}^r
                     a_b(x_q)q_b(w_q)\right)^2 .
$$
For each fixed $\mathbf w$, summation over injective $\mathbf x$ before squaring keeps at least $1-\binom r2/(\gamma n)$ of $p_r(\mathbf w)$. Thus $J_r\ge(1-o(1))B_r$. In particular the cost in the proposed sparse-mixture transfer necessarily diverges for each sufficiently large **fixed** $r$ in this application. One cannot derive the desired upper bound on this cost from the original shadow cut.

## 4. Checking the proposed toolkit transfers

The following are mathematical comparisons with public Lean statements at revision 4c1e37c0b5. No import is used and no project authorization or formal verification is inferred.

* [FiniteMatrixBiasKit](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/4c1e37c0b52ba5cd1a400442cdf1dbf422c59417/lean/GoldbachCircleToolkit/FiniteMatrixBiasKit.lean). In **small_bias** the upper error is $t$ times the sum of the total product mass, twice the sum of the mixing weights, and one. For probability mixtures of probability factors this is $4t$. Apply it to both signs of the matrix for an absolute estimate, since negating one test function preserves the cut hypothesis. The atom cap $L/n$ must satisfy $4r^2 2^{r^2} L^2\le t^2n$. For fixed $t\in(0,1]$ and fixed $C,k$ the statement allows a sufficiently large fixed $r$, then sufficiently small cut depending on these parameters. But its cost hypothesis is $J_r\le(Cr^k)^r$ with separate injectivity, contradicted by §3 regardless of the atom cap for every sufficiently large fixed $r$. The coupled draw in §1 is not the conditional product being tested. For **moment_lift**, take uniform keys, the weight reciprocal to their number and $K(b,w)=nq_b(w)$. The average first moment is one, but the mean square of the order-$r$ column moment, now including all tuples with coincidences, is at least $B_r$. Thus for $2k>r_0$ the requisite bounded order-$2k$ mean square fails on this table as well.
* [CoherentAtomListKit](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/4c1e37c0b52ba5cd1a400442cdf1dbf422c59417/lean/GoldbachCircleToolkit/CoherentAtomListKit.lean). The common probe argument of §2 is the real singleton case with a one-sided change. Since all responses have the same sign, the upper bound on correlations within an independent set suffices, even if some correlations are very negative. Small mean squared coherence alone would not give the uniform off-diagonal hypothesis in **exists_list** or **joint_list** on an adaptively chosen support.
* [NestedSpectralSweepKit](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/4c1e37c0b52ba5cd1a400442cdf1dbf422c59417/lean/GoldbachCircleToolkit/NestedSpectralSweepKit.lean). Under $0\le x_i\le z$, $\sum x_i=M>0$, $e_i\ge0$ and $\sum x_i e_i\le E$, **exists_threshold** retains at least $M/4$ mass on at least $M/(4z)$ indices with arithmetic mean error at most $2E/M$, using a single positive superlevel threshold. This could synchronize errors on a retained list. It does not supply an upper rank or spectral separation in [tensor packing](tensor-packing.md). Equal positive weights always retain the whole list.
* [IntertwiningWordsKit](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/4c1e37c0b52ba5cd1a400442cdf1dbf422c59417/lean/GoldbachCircleToolkit/IntertwiningWordsKit.lean). The same-marginal estimate **mean_word_sq** does give a conclusion for the endpoint. Here is the precise specialization, with a direct proof so the boundary conventions are explicit.

Complete each $Q_i$ separately to a permutation $X\to Z$ by matching its unused rows and symbols arbitrarily. This adds $o(n^2)$ cells in total. Put
$$
 U_i(x,z)=f(x,i)1_{\{Q_i x=z\}},\qquad
 \mathcal J=\begin{pmatrix}g&0\\0&g^\top\end{pmatrix},\qquad
 L_i=\begin{pmatrix}0&U_i\\U_i^\top&0\end{pmatrix},\qquad
 R_i=\begin{pmatrix}0&U_i^\top\\U_i&0\end{pmatrix}.
$$
The domain of $\mathcal J$ is $Z\oplus X$ and its codomain is $X\oplus Z$. In ordinary unnormalized Frobenius norm,
$$
             E_1=\mathbb E_i\|L_i\mathcal J+\mathcal J R_i\|_F^2=o(n^2).
$$
Indeed the upper-right block is $U_i g^\top+g U_i^\top$, zero except at failures of the completed skew in [rectangle labels §3](rectangle-labels.md). The lower-left block $U_i^\top g+g^\top U_i$ is the upper-right block multiplied on the left and right by $U_i^\top$. Each added cell costs at most $2n$ ordered row pairs.

For any law on length-$l$ words with every letter marginal uniform,
$$
 \mathbb E\|L_{i_1}\cdots L_{i_l}\mathcal J
        -(-1)^l\mathcal J R_{i_1}\cdots R_{i_l}\|_F^2\le l^2 E_1.    \tag{6}
$$
In the telescoping sum the $a$th term is the one-step error at $i_a$, with left prefix and right suffix, up to sign. Both multipliers preserve the norm. Cauchy and the marginals prove (6). The right product has the **same order** as the left product, since the right actions are successively appended. Equivalently these are commuting left and right actions on matrices with the minus sign included in the latter. A marginal bound $C/n$ costs at most a factor $C$. Independence is unnecessary. The error remains a whole-matrix estimate even for words chosen using the table. It gives no control on a prescribed exceptional diagonal.

## 5. Checks

[DATA] [Finite checks](code/check_codex_candidate_laws.py), seed 12233, cover 914 one-sided response tests, 153 separately injective collision sums and 240 signed permutation matrices of orders two through six. For 360 laws given by a random common cyclic shift of a fixed word, all 1,440 individual word bounds and the averaged bounds held with integer arithmetic. These tests keep finite errors and make no existence assertion at the endpoint.
