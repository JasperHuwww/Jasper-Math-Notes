# Finite star bounds through order sixteen

[PROOF with finite computation, provisional] For even $2\le n\le16$, a star colouring of $K_{n,n}$ with $2n-1$ colours must have a full colour. Combined with [star factorization](star-factorization.md) and [star orbits](star-orbits.md), this gives
$$
 \boxed{\chi'_{\rm star}(K_{12,12})\ge24,\qquad
        \chi'_{\rm star}(K_{14,14})\ge28}
$$
and uniqueness of the order-sixteen optimum up to relabelling. The 23-colour case at order twelve was left open by the timed-out search in [the log](attack-log.md) §12.15. No upper bound at 24 or 28 is asserted here. This note uses only the finite part of [star defects](star-defects.md), not its large-order argument.

## 1. The target

Use the notation of [star defects §§1–3](star-defects.md). Thus $n=2k$, there are $4k-1$ colours, $d_c=k+z_c$, $\sum z_c=k$, and $L=k^2-\sum z_c^2$. The full-colour case is forced when $L=0$. Otherwise $1-k\le z_c\le k-1$, since all colours are used. The order-two case already follows. Assume $L>0$.

For a fixed colour $c$ write $\lambda$ for the list of $\ell_{xy}$ at its $k+z_c$ cells, and $Q_c=\sum_i\lambda_i$. These are the degrees at $c$ in the row graphs in which it occurs, and also the degrees at $c$ in the corresponding column graphs. In particular $0\le Q_c\le L$ since the row graphs together have $L$ edges. We have $\sum_c Q_c=2L$. By (4) of star defects and $\|D_X\|_F^2,\|D_Y\|_F^2\ge L$ it is necessary that
$$
 \sum_c\left(\sum_i\lambda_i^2 + 2z_c Q_c
                         + \tfrac12\sum_e\Delta_{ce}^2\right)
 \ \ge\ T=k^3-\sum_c z_c^3+(k+3)L.                             \tag{1}
$$

## 2. Three local upper bounds

**A cap on the degrees.** At a cell of colour $c$ with $\ell=u$, write $z=z_c$ and $j=k-z-u$. Its row and column palettes share $1+j$ colours and omit $j$ colours from their union, since the total palette has size $2n-1$. Write $I$ for the shared colours other than $c$, $O$ for the omitted ones. The two graph sizes are $k$ minus the sum of the deviations in the respective palettes. Each is at least $u$, so
$$
            2u\le k-z+\sum_{e\in O} z_e-\sum_{e\in I}z_e.        \tag{2}
$$
Allow every degree up to the largest $u\in[0,k-z]$ passing (2) when using the $j$ largest and $j$ smallest other deviations for $O,I$.

**A bound from common neighbours.** Order the entries $P^X_{ce}$ decreasingly over $e$. The sum of the first $b$ entries is at most
$$
              B_b=\min\{b(k-|z|),\ \sum_i\min(b,\lambda_i)\}.
$$
Indeed one neighbour occurs at most $k-|z|$ times, and one cell contributes at most $\lambda_i$ distinct neighbours. The same holds for $P^Y$. The increments of $B_b$ from $B_0=0$ are nonincreasing and have sum $Q_c$. They majorize either list after padding with zeros, so either sum of squares is at most
$$
                   U(\lambda)=\sum_{b\ge1}(B_b-B_{b-1})^2 .
$$
For example this follows by summation by parts against the decreasing list of the sums of the two sequences being compared. Since $\Delta=P^X-P^Y$ with both lists nonnegative, $\frac12\sum_e\Delta_{ce}^2\le U(\lambda)$.

**A bound from the two Gram matrices.** In the notation of star defects let $a$ be column $c$ of $A=R-J/2$. Then $\|a\|^2=k/2$, $\sum a_i=z$, and
$$
 \sum_{e\ne c}(A^\top A)_{ce}^2
  =a^\top(kI-D_X-J/4)a-k^2/4
  \le (k^2+L-z^2)/4.
$$
Use the same bound for $B=S-J/2$. The inequality $(x-y)^2\le 2x^2+2y^2$ and $\Delta=A^\top A-B^\top B$ give $\sum_e\Delta_{ce}^2\le k^2+L-z^2$. Its left side is even since the two degree totals at $c$ are equal and $a^2\equiv a\bmod 2$ for integers. Thus the local score in (1) is at most
$$
       V_c(\lambda)=\sum_i\lambda_i^2+2z Q_c+
           \min\{U(\lambda),\lfloor(k^2+L-z^2)/2\rfloor\}.       \tag{3}
$$

## 3. Accounting for the other ends of edges

The lists of different colours cannot be chosen independently. The following two terms are nonpositive **in total** on any actual board.

Choose prices $p(z)$ equal to $0$ for $z\le0$, $p_1$ for $z=1$ and $p_2$ for $z\ge2$, with $p_1,p_2\ge0$. At an occurrence of $c$ of degree $u$ in its row graph, its $u$ neighbours have distinct colours. The positive deviations among them have sum at most
$$
                   k-z-u+\sum_{e\ne c}(-z_e)_+ .
$$
This follows since the whole row has deviation sum at most $k-u$. Let $F_c(u)$ be $u p(z)$ minus the largest sum of prices on at most $u$ other positive deviations with sum within this bound. Then
$$
                         \sum_c\sum_i F_c(\lambda_i)\le0           \tag{4}
$$
because the actual sum of price differences cancels edge by edge in the row graphs. To compute the maximum, fix the two counts of neighbours of deviation one and above one. Among the latter take the smallest available deviations.

Optionally, when the maximum deviation is unique at $c_*$, put $h=k-|z_{c_*}|$ and set $G_{c_*}(Q)=Q$ and $G_c(Q)=-\min(Q,h)$ for every other colour. Then
$$
                              \sum_c G_c(Q_c)\le0                \tag{5}
$$
since $P^X_{c_*e}\le\min(Q_e,h)$ and these counts sum to $Q_{c_*}$. Use zero functions if this option is disabled.

## 4. Integer certificate

For each multiset of deviations passing §1, the [price search](code/check_codex_star_twelve.py) finds integers $a,p_1,p_2,w$ with $w\ge0$ such that
$$
 2La+\sum_c\max_{\lambda}
 \left[4V_c(\lambda)-aQ_c-\sum_iF_c(\lambda_i)-wG_c(Q_c)\right]
                          -4T<0.                               \tag{6}
$$
This contradicts (1) by (3)–(5). Lists in the maximum are sorted nonnegative integers of length $k+z_c$, subject only to the cap of §2 and sum at most $L$. The coefficient $a$ runs from $4k$ through $4k+16$. The triples $(p_1,p_2,w)$ are tried in the order
$$
 (0,0,0),\quad (4,4,0),\quad (6,6,0),\quad
 (4,8,0),\quad (4,6,0),\quad (4,5,8).
$$
Skip the last choice when the largest deviation is repeated. For each triple minimize over $a$, stopping at the first successful triple.

The [second evaluator](code/check_codex_star_prices.py) takes only the proposed prices and claimed gap from the first routine. It generates spectra independently by partitioning the total negative magnitude $b$ and total positive magnitude $k+b$, with $k+2b\le k^2-1$. It generates the degree lists by partitions of their sums, evaluates $B_b$ by its displayed formula and uses a subset recursion for the prices. The first routine uses multiplicities of each deviation, combinations with repetition for the degrees, and the conjugate list clipped at $k-|z|$ with overflow carried to the right. The two evaluations agree exactly.

| $n$ | positive-defect spectra | largest certified left side in (6) |
|---:|---:|---:|
| 4 | 1 | $-24$ |
| 6 | 5 | $-12$ |
| 8 | 26 | $-4$ |
| 10 | 116 | $-16$ |
| 12 | 500 | $-6$ |
| 14 | 2065 | $-4$ |
| 16 | 8227 | $-2$ |

All these orders therefore require a full colour at the lower bound. At order 12 [star factorization §5](star-factorization.md) excludes a full colour. At order 14 Hadamard orthogonality is already impossible. Indeed three rows of a Hadamard matrix of order greater than two require four equal groups of columns after normalizing the first row. At order 16 [star orbits §3](star-orbits.md) identifies every full-colour optimum with the formula. Thus the conclusions in the introduction follow.

The checks are finite Python computations and the inequalities are hand arguments. No proof assistant verification or external submission has been performed.
