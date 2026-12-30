# Reusing middle labels in directed tests

[JOINT CONSEQUENCE, provisional hand proof] We apply [angular support §§6–7](angular-support.md), [three-input paths](three-input-paths.md) and, for the stronger version, p1157 [local discrepancy §§3–5](../local-discrepancy.md). The labels on the targets below are the actual labels of other real edges. We distinguish a second edge with the same label from a second test on the same pair of edges.

## 1. Directed patterns

Use the half regime with $N=o(n^3)$ and $K(S)=o(1)$ for some $|S|\ge\rho_0 n$. Extract the two supports as in angular support §7 on the single trimmed list, with $R=1+N/n^2$ and $M=\min(n,\lceil R\log(2+R)\rceil)$. Write $e=(p,b,z)\in E$, $b(e)=b$, and assign mass $n^{-2}$ to each real edge. The possible factors of an edge $e$ and independent label $s$ are
$$
       W(e,s)=W_b(p,s), \qquad Q_{\sigma,\tau}(e,s)
       \quad(\sigma,\tau\in\{-1,1\}).
$$
Here $W$ counts disagreements on the trimmed list divided by $n$ and $Q_{\sigma,\tau}=L(p,s)L'(z,s)1_{\{f(p,s)=\sigma,\,h(z,s)=\tau\}}$. The factor $Q_{+,+}$ can instead be the real triangle $T$ with both outer marks in [angular support (9)](angular-support.md).

Take any fixed directed graph on $m$ vertices, without loops or two opposite arcs. For each arc $ij$ choose any one of these factors $U_{ij}$. For a moving $C\subseteq S$ with $|C|\ge\rho n$ put
$$
    \mathcal I(C)=n^{-2m}\sum_{e_1,\dots,e_m\in E}
       \prod_i 1_C(b(e_i))\ \prod_{ij}U_{ij}(e_i,b(e_j)).
$$
The following hold uniformly over those $C$.

1. If the graph is acyclic then $\liminf\mathcal I(C)>0$.
2. In fact it suffices that the subgraph of **$W$ arcs alone** is acyclic, still at $N=o(n^3)$. In particular any tournament, including a directed cycle, can be prescribed for the four marked sign tests. This uses the new [angular rectangles (2)](../angular-rectangles.md), which gives the rectangle hypothesis of local discrepancy (6) at the full subcubic scale.

In both assertions one may require pairwise distinct rows, labels and symbols among the sampled edges. Every $W$ slot may be required to have at least $\eta n$ different discrepancy triangles for some fixed $\eta>0$. Each such triangle has both activation tests missing after dropping negligible mass. For a fixed number of copies of each vertex one may use distinct sampled edges with the **same label within a group** and require identical outgoing specifications on every copy.

## 2. Transfer with the labels attached

For every nonnegative pair of bounded tests $u(e),v(e')$, with bounds one, the edge-axis version of angular support (8)–(9) is
$$
    \int u(e)v(e')\big[4W(e,b(e'))-Q_{\sigma,\tau}(e,b(e'))\big]
                  \,d e\,d e' \le o(1).                          \tag{1}
$$
In fact the induced test of $s$ is $n^{-1}\sum_{e':b(e')=s}v(e')\le1$. This also controls the cost of replacing $Q_{+,+}$ by $T$. When replacing the factor of $ij$, freeze all edges except $e_i,e_j$. The remaining factors separate on the two unfrozen variables, since **no other slot uses that unordered pair**. Thus any chosen collection of $W$ slots can be changed to any of the four signs, with the factor four of (1) at each change and a vanishing total error. Factors bounded by a fixed constant instead of one are allowed by rescaling. Single-vertex marks are allowed throughout these inequalities.

To start with a complete acyclic pattern of $W$ slots, use induction on the number of ordered vertices. For one vertex $|E_C|/n^2=|C|/(2n)+o(1)$ by the cut of $F$. By three-input paths (1) and the trimming argument,
$$
      \int 1_C(b(e))\ \mathbb E_s1_C(s)W(e,s)\,d e
                            =\Delta_C+o(1)\ge\delta>0             \tag{2}
$$
uniformly at every fixed lower density, with a possibly different $\delta$ at each density. Consequently there are $\Omega(n^2)$ choices of the first edge at a label in $C$ such that at least $\eta n$ labels of $C$ have $W(e,s)\ge\eta$, for a fixed sufficiently small $\eta>0$. Use this label set as the new $C$ for the remaining vertices. The induction is uniform since its assertion on each fixed density holds for all moving sets by a contrary sequence. This proves positivity for all forward $W$ slots in a total order. Delete unneeded factors, which are at most one, and apply (1) in a topological ordering. This proves assertion 1.

## 3. Inserting a backwards test on a fresh pair

By [angular rectangles §§1–6](../angular-rectangles.md) the two invariant supports from the trimmed list meet every positive-area rectangle, since the total discrepancy discarded in the trimming tends to zero. Consequently each marked sign test has positive integral on every product of two fixed-positive-mass sets of edges, uniformly in the chosen sets. To see this, for an edge set $D'$ of mass $\gamma$ keep the labels $s$ having at least $\gamma n/2$ edges of $D'$. There are at least $\gamma n/2$ such labels. By [local discrepancy (8)](../local-discrepancy.md), $Q$ has positive mass on $D$ times these labels for any positive-mass $D$. Angular support (8) gives one quarter of that mass for every sign pair. This proves the assertion for edge sets, hence also for two bounded nonnegative functions with integrals bounded below by thresholding at a small fixed level.

Begin with just the $W$ slots by assertion 1. Add the remaining factors one at a time. For a fresh pair freeze all other vertices. If the integral so far stays positive, on positive mass of the frozen choices the two separate functions of $e_i,e_j$ each have integral bounded below. The preceding rectangle property gives a positive integral after inserting the slot, in either direction. A fixed number of iterations proves assertion 2. This does not allow reversing a slot while retaining the original slot as well.

## 4. Multiplicity and repeated labels

Terms with a common row, symbol or label between different vertices cost $O_m(1/n)$ by Latin uniqueness and boundedness. The effect of restricting a $W$ slot to values at least $\eta$ is at most $\eta$ before normalization by the positive count. The weighted count of triangles failing an activation omission is $o(1)$ by the two active tests and the bounded marginal density at each edge and label pair. Thus one may first delete these triangles, and then choose a fixed sufficiently small $\eta$. At each slot the triangles can be chosen independently, giving $\Omega(n^{2m+q})$ assignments of edges and discrepancy witnesses for $q$ such slots before imposing any extra identifications.

For the repeated-label version first use a common number $r$ of copies at each vertex. Given all $b_1,\ldots,b_m$, the integrand factors by the **source** of an arc. Define
$$
     A_i(\mathbf b)=1_C(b_i)n^{-1}
            \sum_{e:\,b(e)=b_i}\prod_{ij}U_{ij}(e,b_j).
$$
The first count equals $\mathbb E_{\mathbf b}\prod_i A_i$. The count with $r$ copies, using denominator $n^{m+mr}$, equals $\mathbb E_{\mathbf b}(\prod_i A_i)^r$, at least the $r$-th power of the first by Jensen. Nonuniform bounded repetition follows by reducing exponents since $0\le A_i\le1$. Conditional on a prescribed label, two chosen edges with a common row or symbol coincide. Such terms have at most $n^{r-1}$ choices for that group, so repetitions cost $O_{m,r}(1/n)$. Cross-group row and symbol collisions have the same bound by injectivity at fixed labels. This argument makes the outgoing constraints identical within each group. It supplies no independence between two different outgoing profiles prescribed at the same label.

## 5. An additional colour condition

In assertion 1 one can impose a common colour on **all retained discrepancy arcs** for any fixed finite colouring of ordered pairs of labels. First use the all-forward pattern in §2 on a sufficiently large fixed number of ordered vertices, at a fixed positive threshold for $W$. Every such tuple has a monochromatic forward subtuple of the desired size by finite Ramsey, colouring an unordered pair of indices by the colour of the forward arc. Each subtuple has at most $O(n^{2(M_0-m)})$ extensions from $M_0$ ordered vertices. Thus a positive mass of the smaller tuples is available. Drop the colour conditions from slots to be replaced, keeping them on the discrepancy arcs. They still separate for each replacement. Allowing an order-dependent common colour is harmless since the palette is fixed. Apply the same argument before §3 in assertion 2. A prescribed common colour on the replaced slots is not obtained by this proof.

## 6. Why a reciprocal slot is different

[OBSTRUCTION] Even two-sided vanishing cut error in (1) would not by itself permit a second test on the same unordered pair. Take synthetic factors on any full Latin square of order $n=2^h$, labelling the middle part by $\mathbb F_2^h$. Let
$$
      D(b,s)=(-1)^{b\cdot s},\qquad
      A(e,s)=\tfrac12(1+D(b(e),s)),\qquad B(e,s)=1-A(e,s).
$$
Think of $A$ as the scaled factor $4W$. Since $DD^\top=nI$, averaging any unit-bounded edge function over its label fibres and using Cauchy gives
$$
 \left|\int u(e)v(e') (A-B)(e,b(e'))\,d e\,d e'\right|
 \le n^{-1/2}.
$$
But $A(e,b(e'))A(e',b(e))$ has mean $(1+1/n)/2$, whereas $B(e,b(e'))A(e',b(e))$ vanishes by symmetry. Thus replacing just one factor fails in the presence of its reverse. These synthetic factors only show the insufficiency of the cut comparison. They do not model an actual discrepancy table or a half-regime host.

[DATA] [Finite checks](check_reused_labels.py) on 25 partial cyclic Latin tables of orders 3 through 7, with seed 1157338 and synthetic binary factors, checked 50 one-slot cut bounds and 50 label-fibre counts with uniform and unequal repetition on transitive triples and cycles. The 20 smaller cases also matched direct six-edge enumeration. The reciprocal example passed 5,460 orthogonality checks and all six count comparisons for $h=1,\ldots,6$.
