# Spectral tests for a locally saturated graph of negligible pairs

[PROOF, provisional hand proof] This combines the new three-variable lower bound [marked comparison characters §7](marked-comparison-characters.md) with the finite reversal inequality [crossed spectrum §§1–2](ramsey/crossed-spectrum.md). All singular values in this note are in probability normalization. The trace is an ordinary trace.

## 1. Statement

Use the half regime, $N=O(n^2)$ and a symmetric simple label graph $D$ with $\mathbb E DK_3=o(1)$. Suppose $I,J$ have positive lower densities and
$$
                 \mathbb E_{I\times J}D=1/2+o(1).
$$
We can restrict either side to any further positive-density subset since $D-1/2$ has vanishing cut norm across the rectangle by pair cycles (1). Keep the notation $I,J$ for the sets used. Take **any** dense cell mark $B$ with labels in $J$. Put $B(y,z)=0$ off its positions in $X\times Z$, and denote its label by $k(y,z)$ elsewhere.

Use $q_i(k)=2D(i,k)-1$ on $J$, extended by zero to the other labels. For $a\ge1$ let $V_a$ have columns
$$
            V_a(k,\mathbf i)=\prod_{\ell=1}^a q_{i_\ell}(k),
                     \qquad \mathbf i\in I^a .
$$
Use uniform probability on $Y$ (the full label set) and on $I^a$, with replacement. Let $\lambda_j(V_a)$ be the singular values of the entry matrix divided by $\sqrt{n|I|^a}$. Write
$$
       \Gamma(k_1,k_2,k_3,k_4)=
                      \mathbb E_{i\in I} \prod_{\nu=1}^4 q_i(k_\nu).
$$

For a fixed symbol $z$ let $M_z$ be the matching from functions on $Y$ to functions on $X$ given by
$$
                   (M_z v)(y)=B(y,z)v(k(y,z)).
$$
Define
$$
 T_B=\mathbb E_{z,t} (M_z^*M_t)\otimes(M_t^*M_z),\qquad
                   \tau_B=\operatorname{tr} T_B^4 .               \tag{1}
$$
One may use the smaller of this and the analogous trace using the row matchings from labels to symbols. We have
$$
                  \tau_B\to\infty,\qquad \tau_B=o(n).               \tag{2}
$$
For each fixed $a\ge 1$ there are constants $C_a,c_a>0$ with
$$
 \boxed{\quad \sum_{j\le C_a(1+\tau_B)}\lambda_j(V_a)^2\ge c_a,
        \qquad
       \tau_B\,\mathbb E_{k_1,\ldots,k_4\in Y}|\Gamma|^{2a}\ge c_a .
       \quad}                                                     \tag{3}
$$
In particular this applies directly to the original sign matrix on the rectangle ($a=1$) and by switching roles to the other side. The trace in (3) is of the chosen **marked** table. On every fixed rank the head energy tends to zero, including for the product columns. Thus the rank scale actually detected is divergent and sublinear.

## 2. A finite identity and a one-sided test

Let $\Delta$ be the left-hand rectangle average inside the limit in marked comparison characters (1), with $I_0=I$ and the full row and symbol denominators here. In particular $\liminf\Delta>0$. For any positive integer $h$ take $2h$ independent labels in $I$. Put $v=\prod_{\ell\le 2h} q_{i_\ell}$ and
$$
        A_v(y,z)=B(y,z)v(k(y,z)),\qquad u(y)=A_v(y,t)
$$
where $t$ is an independent uniform symbol. With real probability inner products,
$$
 \begin{split}
 P&=\mathbb E_{\mathbf i,t,z}|\langle u,M_z v\rangle|^2\\
  &=\mathbb E_{\mathcal R}1_{\{\mathcal R\subset B\}}
             \left(\mathbb E_{i\in I}
                   \prod_{(y,z)\in\mathcal R}q_i(k(y,z))\right)^{2h}
       \ \ge\ \Delta^h .                                         \tag{4}
 \end{split}
$$
Indeed expand the square at two independent rows. The last inequality is Jensen with the zero values off the mark retained.

Use any $a\le 2h$. Fix the last $2h-a$ labels so the remaining mean in (4) is at least $\Delta^h$. Let $S$ multiply by their product on $J$, extended by $1$ outside $J$, also using $S=1$ if none are fixed. The input probes are now $S V_a(:,\mathbf i)$ and $t$ is just an additional probe index. There is no change to the matching matrices. In particular the fourth moment of the input inner products is
$$
   \mathbb E_{\mathbf i,\mathbf i'\in I^a}
      \langle V_a(:,\mathbf i),V_a(:,\mathbf i')\rangle^4
                      =\mathbb E_{Y^4}\Gamma^{2a}.                  \tag{5}
$$
This is obtained by expanding in four independent labels of $Y$. The choice of $S$ is common to all probes after conditioning. The real input and output norms are at most one.

For clarity, the one-sided trace argument works for arbitrary such probes $u,v$ and the fixed matching family. Put $L=\mathbb E_z M_z\otimes M_z$ and $w=v\otimes v$. For the resulting squared score $P_0$,
$$
 P_0^2\le\mathbb E\|Lw\|^2
       =\mathbb E\langle w,T_B w\rangle,\qquad
 P_0^4\le\mathbb E\langle w,T_B^2 w\rangle .
$$
In the equality, one of the two identical real quadratic forms is unchanged by transposing its matrix. This is only a scalar identity. Pairing $T_B^2$ with the covariance of $w$ gives
$$
                    P_0^8\le\tau_B\,\mathbb E\langle v,v'\rangle^4 .
$$
The last expectation uses independent probes. Hence for **every** $h\ge1$, $1\le a\le 2h$,
$$
        \tau_B\,\mathbb E_{Y^4}|\Gamma|^{2a}\ge\Delta^{8h}.         \tag{6}
$$
Although (6) is finite, our positive lower bound on the right is only uniform at fixed $h$.

## 3. Location and limits of the energy

Split the input into its first $r$ singular terms and the orthogonal residual on the left, then apply $S$ to both. The head contribution to the square root of the score is at most the square root of the head energy, by contraction. The residual has norm at most one on every column. Its fourth inner-product moment is bounded by the squared trace moment of its covariance, hence by the largest eigenvalue of that covariance, at most $1/(r+1)$. Keep the original output probes. The triangle inequality and the same trace estimate give
$$
       \Delta^{h/2}\le
            \left(\sum_{j\le r}\lambda_j(V_a)^2\right)^{1/2}
                      +\left(\frac{\tau_B}{r+1}\right)^{1/16}.       \tag{7}
$$
This proves the first assertion of (3) with $h=\lceil a/2\rceil$ after choosing the constant sufficiently large.

For fixed $a$, the operator norm of $V_a$ is at most that of $V_1$. Indeed the covariance is an average of conjugates of the single covariance by diagonal signs, fixing the last $a-1$ factors and using the zero extension of the first factor. The cut estimate implies $\lambda_1(V_1)=o(1)$ by truncation. Thus (7) requires $\tau_B\to\infty$. For the upper bound in (2), use crossed spectrum (2) at length one. Its grid hypothesis holds for the full host by angular flips as detailed in §4 there, hence also for the mark by inclusion. This is the only use of nonplanar grid transfer in the deduction.

For example, if either side of a proposed saturation rectangle has vanishing energy on every sublinear rank, (7) rules out saturation. Equivalently a proposed dense rectangle with a cut-uniform sign of density half and uniformly integrable squared singular values on the square-root scale cannot consist of negligible pairs in this regime. More precisely, for a graph with that cut condition, and the same host hypotheses, such a spectral assumption gives positive lower limit of $\mathbb E_{I\times J}D K_3$ by restricting $D$ to the rectangle and its reversal on a contrary subsequence (take disjoint sides). The needed singular values here are those of the sign matrix on the label rectangle. There is no singular-value assumption on $f,g,h$.

Neither (6) nor (7) yields full concentration of the energy in those ranks. The liminf in (1) of marked comparison characters is an input to (3), not a claim that the sign on the label rectangle must be cut-large.

## 4. Finite accounting

[DATA] [Checks](code/check_codex_comparison_traces.py) on 45 partial Latin tables verified (4)–(6) in rational arithmetic for $h=1,2$ and all $1\le a\le 2h$, with both input orientations. Of 270 trace bounds, 264 involved positive scores and 135 used odd numbers of unfrozen probes. The rank and limiting assertions use the hand argument.
