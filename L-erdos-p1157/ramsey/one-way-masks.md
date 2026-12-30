# Reversing the negative part of a one-way comparison

[PROOF, provisional] Continue in the one-host half regime with $N=o(n^3)$. For a positive density of comparisons with arbitrary shared row signs, select one scalar sign per pivot, retaining at least half the pairs, and absorb it into the row sign. Thus on a possibly directed selection $D(i,k)$ we have
$$
          f(x,k)h(k,P_i x)=c_i(x)\qquad(x\in A_i)
                                                                   \tag{1}
$$
apart from $o(n^3)$ errors. All statements use full denominators. A deterministic choice from auxiliary data can be made first by maximizing density minus a slowly diverging multiple of the error at each pivot.

## 1. An exact implication with error charges

Write $A_i^\pm=\{x\in A_i:c_i(x)=\pm1\}$, $B_i^\pm=P_i A_i^\pm$, and $Q_i=1_{A_i^-},R_i=1_{B_i^-}$. For any selected $i\to k$, at $z=P_k x$ we have
$$
 \begin{aligned}
   x\in A_i&\ \Longrightarrow\ H(i,z)=Q_i(x),\\
   z\in B_i&\ \Longrightarrow\ F(x,i)=R_i(z).
 \end{aligned}                                                    \tag{2}
$$
The first line uses the flip at $x$ and (1) on the $i$ edge there, where $f(x,k)=1$. The second uses the flip at $z$ and (1) on the $i$ edge ending there, where $h(k,z)=1$. Thus if $e_{ik}$ is the number of failed tests in (1), and $a_{ik},b_{ik}$ count bad row and symbol flips for the pair, at most $2e_{ik}+a_{ik}+b_{ik}$ edges at $k$ fail either implication, by injectivity of both maps. Diagonal label choices can be charged in full.

Consequently, apart from the same errors, on the **whole reverse matching**
$$
  Q_i(x)=R_i(P_k x)=F(x,i)H(i,P_k x),\qquad
  1_{\{u_{ki}(x)=1\}}
       = 1-1_{A_i^+}(x)-1_{B_i^+}(P_k x).                         \tag{3}
$$
Here $u_{ki}=f(x,i)h(i,P_k x)$. In detail the allowed transitions from the three row classes $-,+,0$ to their symbol counterparts, with zero denoting absence at $i$, are
$$
                          (-,-),\quad (+,0),\quad (0,+),\quad(0,0).
$$
In particular, changing (1) into a reverse **bit equality** costs only the two ordinary flip counts and twice the comparison error. It does not impose a common row sign at $k$ fitting every $u_{ki}$.

## 2. Intersections and sizes

For a fixed $l$ and labels $i_1,\ldots,i_l$, put $S=\{k:D(i_j,k)=1\text{ for all }j\}$. Partition $X,Z$ by the membership bits of the $l$ negative sets, taking corresponding sets $X_b,Z_b$ for $b\in\{0,1\}^l$. With $s=|S|/n$, $p_b=|X_b|/n$, $q_b=|Z_b|/n$,
$$
        s|p_b-q_b|=o(1),\qquad p_b(s-q_b)_+=o(1)                  \tag{4}
$$
in absolute mean over the tuple. Indeed every edge of $S$ preserves its entire bit vector apart from the errors of (3), repeated at most $l n^{l-1}$ times for the other positions. The $F,H$ cuts give total edge masses from and to the named cells of $sp_b/2+o(1)$ and $sq_b/2+o(1)$. Their common internal edge count is at most $p_b q_b/2+o(1)$ by the $G$ cut. The tests may depend on the tuple, since each is a fixed rectangle at the time of application.

For one pivot the two negative sets have common size $\mu_i n$. If the selected outgoing density at $i$ stays bounded below, neither $\mu_i$ nor $|A_i^+|/n$ can tend to zero on a positive fraction of those pivots, by [component packing (1)](component-packing.md). In fact on such a fraction (1) here would give a near-constant product in full mean on a positive selection. More formally the fraction with either size below $\epsilon n$ tends to zero in the iterated limit. Consequently on keeping a fixed positive mass of high-degree pivots with both sizes bounded below, (4) gives $|S_i|/n\le\mu_i+o(1)$ in mean positive excess. The same applies separately to either original scalar class on the corresponding orientations.

There is also a local separation test. If $i,j$ have at least $\eta n$ common targets, and (3) has uniformly vanishing error per retained pivot, the symmetric differences of their negative sets on the two axes have sizes agreeing up to $o(n)$. When nonnegligible, each is at least $(\eta-o(1))n$. Apply the same proof to their exclusive-or bit. This is a fixed gap for the negative masks on overlapping outgoing neighbourhoods.

## 3. Limits of this reversal

The equality (3) is a comparison for new columns, possibly much sparser than the original shadow signs. The active-row completion in [symmetric centres §3](../symmetric-centres.md) needs the actual $h$ columns on a matched symbol component. The missing information on the $+,0$ and $0,+$ transitions matters there. Also $A_i^-$ depends on the probe $i$ when used in the reversed problem. The step approximation in [component packing (5)](component-packing.md) controls a common input, and cannot directly propagate these different masks. A possible next test is to use (3) simultaneously for common targets, retaining the containment $Q_i\le F(\cdot,i)$ and $R_i\le H(i,\cdot)$ in the angular transposition.

[DATA] [check_component_packing.py](check_component_packing.py), seed 1157263, tested 20,203 choices of two noncolliding partial matchings and a row sign assignment, exhausting orders up to three and sampling order four. It checked the two symmetric-difference identities for the actual error sets of (2) and the upper bound for (3). There were 1,071 cases with no comparison or flip error, including 217 with both signs present and an active negative position at the other matching. These are local tests only.

