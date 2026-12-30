# A local conflict condition at the prism moment endpoint

[PROOF, provisional hand proof, 2026-12-28] This sharpens [rectangle labels §4](rectangle-labels.md) by using the completed sign identity before the exceptional-diagonal count of [two marks §3](two-marks.md). We assume only the half regime, $N=o(n^3)$, and $P\to1/128$. Notation is as in those notes, with $P_i,T_i$ the actual matching and inverse for label $i$, and $Q_i$ the extended one. The argument works in each orientation.

## 1. Statement

Mark any $D\subseteq E$ of size at least $\delta n^2$ for a fixed $\delta>0$. For distinct symbols $w,w'$ define
$$
 e_D(w,w')=\#\{i:\ (T_i w,i,w),(T_i w',i,w')\in D,\
                        G(T_i w,w')G(T_i w',w)=1\}.
$$
Both **arms** are marked. The two crosses are required only in the host. There is a constant $\beta(\delta)>0$ such that
$$
          \frac1n\#\{(w,w'):w\ne w',\ e_D(w,w')\ge\beta n\}
                              \longrightarrow\infty .              \tag{1}
$$
In particular $\sum e_D=\omega(n^2)$ even if the mark is chosen adaptively. This excludes the endpoint whenever any one orientation has a positive-density mark with $O(n^2)$ such conflicts. It suffices that for every fixed $\beta>0$ only $O_\beta(n)$ distinct pairs have load at least $\beta n$ in that mark. To get a strict moment improvement for fixed bounds, apply the argument on any subsequence approaching the endpoint.

## 2. A table with a bad diagonal and no row mask

Suppose, on a subsequence, the number of ordered distinct pairs above threshold $\beta n$ is at most $C n$. Set $d=\delta/16$, $\beta=d^2/1024$. Delete all symbols with more than $4C/\delta$ partners at this threshold. This discards at most $\delta n/4$ symbols, hence at most $\delta n^2/4$ marked cells. Keep one of the four blocks of fixed row and label signs with at least $d n^2$ marked cells. Write $I$ for that label half and $U$ for that row half. Write $J$ for the other label half. Finally discard symbols of marked degree below $dn/2$ in this block. The mark $D_0$ still has at least $dn^2/2$ cells. Every retained symbol $w$ has a set $R_w$ of at least $dn/2$ marked rows in $U$. The discarded $o(n^2)$ violations of the binary rule in [switching moment (7)](switching-moment.md) can be removed before the block selection, with room in the constants.

For $i\in I$, $j\in J$ let $B_{ij}$ consist of rows $x$ with $(x,i,P_i x)\in D_0$, $F(x,j)=1$ and $H(i,P_j x)=1$. Then
$$
                  \sum_{i,j}|B_{ij}|=\Omega_\delta(n^3).
$$
Indeed at each $x$ use the cut of $H$ between its marked $i$ and the symbols $P_j x$ for active $j\in J$, which number $(1/4+o(1))n$ in row mean. All occupied cells in this proof may be taken to obey the binary rule by discarding angle incidences at exceptional cells. The resulting cuts and degree estimates are unchanged.

Take two rows $x,p\in B_{ij}$ and write
$$
          t=P_j x,\qquad u=P_j p,\qquad a=T_i t,\qquad
                   v=P_i x,\quad w=P_i p .
$$
Keep $G(a,u)=1$. Both $x\mapsto a$ and $p\mapsto u$ are injective at fixed $i,j$, so this costs a factor $1/2$ up to $o(n^4)$ total error, by cut of $G$. Cauchy thus gives $\Omega_\delta(n^4)$ records. Both $t,u$ have the same vertex sign. Let $l$ be the actual label at $(a,u)$, in $I$ by the binary rule. At $t$ the mixed entry identity gives $Q_j a=v$ missing. At $u$ it therefore gives $P_l p=v$ actual. Also the flip at $i$ gives
$$
                        g(p,v)=-g(x,w).                           \tag{2}
$$
All three statements hold outside $o(n^4)$ records. A bad angle at $t$ leaves $p$ free, one at $u$ leaves $t$ free since $i$ is recovered from $a,t$, and (2) leaves $j$ free.

Put $J_{tu}=\{k\in J:H(k,t)H(k,u)=1\}$, $S_k=T_k u$, $X_k=T_k t$. On this list,
$$
                         g(S_k,v)=g(X_k,w)                        \tag{3}
$$
outside $o(n^5)$ choices. In fact (3) of rectangle labels works at **arbitrary** $p$ if $P_k p$ is replaced by $Q_k p$ and the extra factor $f(p,k)$ retained. Explicitly at $u$ the two angles at $l,k$ and at $t$ those at $i,k$ give
$$
       g(S_k,P_l p)=-f(p,k)g(a,Q_k p)=g(X_k,P_i p),
$$
using $F(p,l)=F(p,i)=1$. For the extended comparison at $u$ the data $u,l,k,p$ leave only $t$ free. At $t$ the data $t,i,k,p$ leave only $j$ free. These bounds precede any diagonal restriction.

Keep records with $o(n)$ failures of (3) at a common vanishing tolerance. By (2), their realizing $j$ always belongs to the exceptional set in (3). At fixed $t,u,v,w$, there are only $o(n)$ such $j$ and each recovers $x,p$ and then $i$ from $x,v$. This is the diagonal saving. It remains to count the possible symbol arrays.

## 3. Restricted packing using only the two marked arms

For typical $t,u,w$ of the indicated signs and retained $w$, the rows
$$
                        X_{tu}=\{X_k:k\in J_{tu}\}
$$
satisfy $|X_{tu}\cap R_w|\ge dn/16$. Indeed the number of rows of $R_w$ occupied at $t$ is $|R_w|/2+o(n)$ in absolute mean by the $G$ cut. Their labels at $t$ belong to $J$ by the sign rule, and are distinct. At fixed $w,t$ keep those active at $u$, costing half up to $o(n)$ in mean by the $H$ cut. Exceptions cost $o(n^4)$ records since $t,u,w$ leave only $j$ free, with $p,w$ recovering $i$. Use the actual signs in $G$ for the crossing test. Equivalently, if working with a cleaned host, its conflicts are bounded above by those in the original host.

At fixed $t,u,v$ the possible $w$ now agree pairwise in their $g$ columns on $X_{tu}$ up to $o(n)$ errors, by (3). For such a $w$ let
$$
                    Y_w=\{i:(T_i w,i,w)\in D_0,\ T_i w\in X_{tu}\}.
$$
Then $|Y_w|\ge dn/16$. For any two different possibilities,
$$
                    |Y_w\cap Y_{w'}|\le e_D(w,w')+o(n),
$$
since a failed cross uses a disagreeing row and each row appears at most once per symbol. We use here that if $w$ is real in its own row then agreement implies the other symbol is real there too.

If the list of $w$ were unbounded, the maximum degree bound $4C/\delta$ would give an unbounded independent sublist in the graph of heavy pairs. The mean intersection of the $Y_w$ for two independent draws in that sublist is at least $(d/16)^2 n$ by Cauchy. It is at most $\beta n+o(n)$ including repetitions, a contradiction. Thus there are boundedly many $w$ per $t,u,v$, and only $O(n^3)$ arrays. The diagonal saving contradicts the positive record count.

This proves (1). When $D=E$ the proof needs only an $O(n)$ count of symbol pairs above the one fixed threshold in this argument. It does not force any one pair to carry an asymptotically full load, or prove that both crossing cells must also belong to $D$.

## 4. Finite accounting

[DATA] [Checks](code/check_codex_marked_moment_gap.py), seed 12231, tested 48 thinnings of binary tables up to order 32 with arbitrary additional arm marks. There were 10,253 records, 112,035 comparisons including 14,847 with the extra row inactive, 8,959 distinct diagonal tests and 391,344 packing comparisons. The flip errors were counted explicitly. This checks the loads and finite inclusions only.
