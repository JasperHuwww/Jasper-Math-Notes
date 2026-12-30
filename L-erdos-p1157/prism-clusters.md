# Repeated outputs force arrays of activated prisms

[PROOF, provisional hand proof] The multiplicity used here counts records at fixed **four** entries. It is not the triangle multiplicity at a missing tip. We use the coincidence test from [prism scales §§1–2](ramsey/prism-scales.md), and a bounded-neighbourhood argument related to [shared output arrays](ramsey/shared-output-arrays.md). We assume no reversal condition. Section 5 gives an application to the unsigned statistic.

## 1. Statement

Use a partial Latin square $E$ in the half regime with $N=o(n^3)$ as in [reverse words](reverse-words.md). Write $P_i x=t$ and $T_i t=x$ at a real edge. Take **any** family of at least $\delta n^4$ different records
$$
 (a,i,t),(x,j,t),(x,i,v),\qquad (a,l,u),(p,j,u),(p,l,v),\qquad (p,i,w).
                                                                    \tag{1}
$$
In the application the first two triples of cells are two representations of the same missing tip $(a,j,v)$, with the last cell activating their pair. We will not require the missing pairs.

Work at fixed $t,u$. The row index is $i$, the slot is $j$, the output is $z=(v,w)$. Let $A_i$ be the set of occupied slots in this row of the record table, $R_i$ its set of outputs, $I_z=\{i:z\in R_i\}$, and $m_z=|I_z|$. As usual the dependence on $t,u$ is suppressed. In full units
$$
                         \sum_{t,u,z}m_z\ge\delta n^4.
$$
Assume first that $g=2G-1$ is flat, i.e. for every fixed $\eta>0$ it has an approximation of normalized Frobenius error at most $\eta$ and ordinary operator norm $O_\eta(\sqrt n)$ along the sequence.

**Claim.** For any fixed integer $h\ge2$ there is $c>0$ such that a set of keys $t,u,z$ with $\sum m_z\ge c n^4$ has the following property. At least $c m_z^h$ ordered choices of distinct $i_1,\ldots,i_h$ in $I_z$ have **both**
$$
                 |\bigcap_d R_{i_d}|\ge c n,\qquad
                 |\bigcap_d A_{i_d}|\ge c n.                      \tag{2}
$$
The row pairs $\{i_d,l_d\}$ can be required disjoint. The two common sets need not correspond to each other slot by slot. We may assume all the $m_z$ on this set tend uniformly to infinity by [prism scales (4)](ramsey/prism-scales.md). They are also sublinear in occurrence probability by the same result.

In particular if $m_z\ge\ell$ on the original list, with $\ell\to\infty$, then at least $\Omega(n^3\ell^{h-1})$ distinct tuples $t,u,i_1,\ldots,i_h$ satisfy (2). For each fixed $k\ge1$ this gives
$$
   \Omega_{h,k}(n^{3+k}\ell^{h-1})\quad
      \text{distinct sets of }2h+5hk\text{ edges on }
                    2+3h+(2+3h)k\text{ vertices}.                 \tag{3}
$$
The constants here and below may depend on the initial density and the spectral approximation bound. The case $h=2,k=1$ counts fourteen edges on sixteen vertices. This particular template alone does not force four edges on seven vertices.

## 2. A test and its bounded number of large correlations

Discard the $O(n^3)$ degenerate records with $t=u$, retaining the original $m_z$ for the other fibres. Indeed $t=u$ gives $l=i$ and $x=p$. In every other fibre $l\ne i$ is determined injectively by $i$ through $a=T_i t=T_l u$. Write $X_j=T_j t$, $S_j=T_j u$ and $J$ for the common domain. Then
$$
       x=X_j,\quad p=S_j,\qquad v=P_i X_j=P_l S_j,\qquad w=P_i S_j .
$$
Each of $v,w$ is injective on the row, and $v,w$ together with $j$ determine $i$. Use probability norms on $k'\in Y$, writing
$$
          Y_z(k')=1_J(k')g(S_{k'},v)g(X_{k'},w).
$$
By [prism scales (2)](ramsey/prism-scales.md) or the flips at $l,i$,
$$
        \sum_{t,u,i}\sum_{z\in R_i}
        \langle 1_{A_i},1-Y_z\rangle=o(n^4).                     \tag{4}
$$
In fact the two cross signs are both $-g(S_j,P_i X_{k'})$ except for the charged flips. Formula (4) includes the exceptional diagonal.

Take $g_0$ as in §1 and replace the second factor of $Y$ by $g_0$, writing $\widetilde Y$. The mean over the records, in units of $n^4$, of $\|\widetilde Y_z-Y_z\|_2^2$ is at most $\eta^2$. At each $t,u$ use injectivity of $X_{k'}$ and the at most $n$ occurrences per $w$. For any fixed small $\theta>0$ and each $z$ put
$$
             L_z=\{z':\langle \widetilde Y_{z'},Y_z\rangle
                                          \ge\theta\}.
$$
If $\|g_0\|_{\rm op}\le B\sqrt n$ in ordinary units then
$$
                           |L_z|\le B^2 n/\theta^2.                \tag{5}
$$
Indeed at fixed $v'$ the sum over $w'$ of the squared pairings is at most $B^2$. Transfer the vector $Y_z(k')g(S_{k'},v')$ to the coordinates $X_{k'}$ on $J$, extending by zero. Its Euclidean norm is at most $\sqrt n$, and the pairing has denominator $n$.

## 3. Dense common sets

Keep rows with $|A_i|\ge d n$, where $d=\delta/4$. The lost mass is at most $d n^4$. At each retained row Cauchy gives
$$
 \sum_{z,z'\in R_i}\langle Y_{z'},Y_z\rangle
       =\left\|\sum_{z\in R_i}Y_z\right\|_2^2
       \ge |R_i|^2\,|A_i|/n
           -2|R_i|\sum_{z\in R_i}\langle 1_{A_i},1-Y_z\rangle .
$$
This follows by projecting on $1_{A_i}$ and discarding the nonnegative squared error. Thus the sum over retained rows is at least $d^2\delta n^5/2-o(n^5)$. Replacing $Y_{z'}$ by $\widetilde Y_{z'}$ costs at most $\eta n^5$ in absolute difference summed over all pairs. More precisely, off $O(\eta/\theta)n^5$ pairs each change is below $\theta$. Since the original pairings are bounded by one, choosing first $\theta$ then $\eta$ sufficiently small gives $\Omega(n^5)$ pairs with $z'\in L_z$. Denote the retained rows in $I_z$ by $I_z^0$. By averaging, on keys of total $m_z$ weight $\Omega(n^4)$ we have
$$
                   \sum_{i\in I_z^0}|R_i\cap L_z|\ge c_0 m_z n .    \tag{6}
$$
Indeed every left side is at most $m_z n$.

At such a key the rows $i\in I_z^0$ support the rectangles $(R_i\cap L_z)\times A_i$ in a universe of size at most $B^2n^2/\theta^2$. The total area is at least $dc_0m_z n^2$. Raising the point degrees to the $h$-th power and using Jensen gives total intersection area over ordered $h$-tuples of rows at least $c_1m_z^h n^2$. Each term is at most $n^2$. A prescribed $i$ forbids at most four choices of another index by intersection of the two label pairs, since $i\mapsto l$ is injective. The loss is $O_h(m_z^{h-1}n^2)$. Remove keys with bounded $m_z$ by prism scales (4). A positive fraction of the tuples therefore have intersection at least $c_1 n^2/2$ after adjusting constants, giving (2). A tuple with $t,u$ fixed can occur for at most $n$ outputs $z$ since these lie in the first row. Summing $m_z^h\ge\ell^{h-1}m_z$ proves the tuple count.

## 4. Counting the supports

For each retained tuple take the common inputs $(a_d,i_d,t),(a_d,l_d,u)$ with $a_d=T_{i_d}t$ distinct. Choose $k$ distinct further output pairs $(v_b,w_b)$ successively in the common set of (2). Each supplies for every $d$ the five cells
$$
 (x_{db},j_{db},t),\quad (x_{db},i_d,v_b),\quad
 (p_{db},j_{db},u),\quad (p_{db},l_d,v_b),\quad (p_{db},i_d,w_b).
$$
First omit from the original record family those with $G(x,w)=1$. This costs $o(n^4)$ by the flip at $i$ since $G(p,v)=1$ and the extra label $j$ suffices for recovery. In §3 one can use only the remaining records and their reduced row sets, keeping the original $m_z$ and $I_z$ as upper bounds for the denominators. In particular (6) and its proof still hold with the same positive-order lower bounds, since each deleted record costs at most $2n$ pairs.

For one choice of $b$, all $x_{db}$ are distinct by $v_b$ and all $p_{db}$ by $w_b$. These two sets are disjoint by $G(x_{db},w_b)=0$ and $G(p_{db},w_b)=1$. The labels $j_{db}$ are distinct by $t$. Across choices of $b$, exclude all previous vertices, including the initial rows and labels, from the new indices. This costs $O_{h,k}(1)$ possibilities at each choice, since all five types $v_b,w_b,x_{db},p_{db},j_{db}$ vary injectively for each fixed $d$. Also $v_b\ne w_b$ since $t\ne u$. This proves the claimed vertex and edge counts. The array determines all parameters, so each unordered set costs only a bounded factor. This proves (3).

## 5. A consequence for arbitrary pair sets at subcubic count

Continue to assume flatness of $g$. Let $D\subset Y^2$ be any symmetric graph of density bounded below on which the full-denominator unsigned reversal count is $o(1)$. Then

1. $D$ becomes bipartite on removing $o(n^2)$ edges.
2. There is a sequence $\ell\to\infty$ for which (2)–(3) hold with all the pairs $i_d,j_{db}$ and $l_d,j_{db}$ in $D$. Thus if $D$ has no such arrays even at order $\omega(n^{3+k})$ for some fixed $h\ge2,k\ge1$, the unsigned count on $D$ has positive lower limit.

Indeed the family of triangles on $D$ with missing outer pairs has positive mass by [adaptive triangles §7](adaptive-triangles.md). On it $m_{\rm tip}/n$ stays away from zero in probability, with $m_{\rm tip}$ the number of these representations of a given tip. Otherwise on a positive sublist $m_{\rm tip}\le o(n)$ uniformly. Use (1),(4) of that note, choosing a slowly growing $A$ still giving $A m_{\rm tip}=o(n)$ there. Flatness gives $B_g(o(n))=o(1)$ by truncation, a contradiction. This is precisely the first-load condition in [universal switching §7](universal-switching.md), since the good symbol angles give one triangle per unordered pair, with the orientations both allowed. This proves assertion 1. In particular a weight supported on many triangles of the label graph cannot have vanishing total reversal mass under this flatness assumption.

For assertion 2 retain a positive mass of representations on tips with at least $\epsilon n$ representations each. Pair two at each such tip and impose $F(p,i)=1$ as in (1). For each fixed tip the two lists of $i$ and of $p$ are injective, so by the cut of $F$ this retains half the squared count up to $o(n^2)$ per tip. There are only $O_\epsilon(n^2)$ tips retained. Both imposed graph edges are inherited from the list. This gives a positive density of records. By [prism scales (4)](ramsey/prism-scales.md), discard the $o(n^4)$ records in output classes of size below a slowly growing $\ell$, deleting whole classes. Sections 1–4 now apply. The conclusion also holds starting directly from any positive triangle moment in the $n^4$ normalization, with both representations taken from that list. These assertions do not exclude an arbitrary bipartite graph.

## 6. A second version with a growing spectral bound

Let $B=B_n\ge1$, $D_0=B^2$. The proof of (5) uses just one approximation with ordinary norm at most $B\sqrt n$ and normalized error at most a small fixed $\eta(\delta)$. Suppose a list of the stipulated density has minimum output multiplicity $\ell$ and $\ell/D_0\to\infty$. A variant of the argument gives, for fixed $h$, at least
$$
                 \Omega_h(n^3(\ell/D_0)^{h-1})                    \tag{7}
$$
tuples with both intersections in (2) of size at least $c_h n/D_0^{h-1}$. In (7) assume $D_0^{h-1}=O(n)$, and for (3) assume $D_0^{h-1}=o(n)$, replacing its lower bound by (7) times $(n/D_0^{h-1})^k$.

To check the repeated-index issue in §3, the universe for (6) now has size $O(D_0 n^2)$. Discard points of degree less than $c' m_z/D_0$, where $c'$ is a sufficiently small fixed constant. They account for less than half the total area by the size of the universe. On remaining points their degree tends uniformly to infinity, so one can greedily choose disjoint label pairs with at least half the unrestricted ordered $h$-tuple count. Jensen on the remaining degrees, padded with zeros, gives total intersection area $\Omega_h(m_z^h n^2/D_0^{h-1})$. At most $m_z^h$ tuples have to be considered, giving $\Omega_h(m_z^h/D_0^{h-1})$ tuples above a sufficiently small constant times $n^2/D_0^{h-1}$. Undo the at most $n$ choices of key per tuple as before. No tail estimate for an arbitrary graph of label pairs is asserted.

## 7. Exact checks and limitation

[DATA] [Checks](code/check_codex_prism_clusters.py) on 52 finite partial Latin systems covered 107,408 records, 1,347,648 evaluations of the two flip errors, and 13,960 keys with nonempty rectangles in the Jensen calculation, including 12,171 with repeated outputs. These tests keep the errors and do not require the asymptotic hypotheses.

The script also checked the abstract template of §4 with $h=k=4$. It is linear and all 2,331,890 four-edge selections use at least eight vertices. This suffices for arbitrary $h,k$ since four edges mention at most four indices of either kind, and one can relabel those indices injectively into the four-by-four template. Thus even the simultaneous arrays in (3) need extra relations to yield a four-edge witness.

**Bipartiteness update.** By [residual masks §7](residual-masks.md), assertion 1 of §5 only needs positive energy below some fixed multiple of $\sqrt n$ in the ordinary singular scale of $g$. The argument for the simultaneous arrays in assertion 2 still uses the approximation hypothesis stated here.
