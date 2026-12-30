# The lift of a cut residual to two real edges

[PROOF, provisional hand proof] The argument of [paired boxes](paired-boxes.md) extends to **any** dense graph of small unsigned pairs. The new ingredient is a removal argument on a parameter, a row and a label. It allows a moving family of permitted label sets without having to compare the size of a net to its error.

## 1. Statement

In the half regime with $N=O(n^2)$ take any symmetric simple label graph $D$ with $\mathbb E DK_3=o(1)$. Write $M_t a=i$ on actual cells. Let $A,B$ be arbitrary sets of cells viewed in row-symbol coordinates. Let $P(i,k)\in[0,1]$ be a family of matrices admitting rectangular step approximations of bounded complexity in normalized $L^1$ at every fixed accuracy. The approximation may depend on the order.

Suppose that, for some $\lambda>0$, there are $\Omega(n^3)$ choices of
$$
     A(a,t) B(x,t) D(i,j)=1,\qquad P(i,j)\ge\lambda,\qquad
                  i=M_t a,\quad j=M_t x .                        \tag{1}
$$
This is a test at a **common symbol**. It does not impose the orientation of the angle there. Then for the two **independent** cells $(a,t)$ and $(y,z)$, $k=M_z y$,
$$
      \liminf \|A(a,t)B(y,z)(D(i,k)-P(i,k))\|_{\Box^4}>0 .         \tag{2}
$$
Use zeros off the indicated domain. The norm is as in paired boxes (2). The same result holds at a common row by transposition.

More precisely take any $0<\lambda'<\lambda$ such that $L(i,k)=1_{\{P(i,k)\ge\lambda'\}}$ is also step approximable in normalized $L^1$. After extraction this is possible at all but countably many levels by taking a weak limit of the empirical entry distributions and using continuous approximation at non-atoms. On a further subsequence of every subsequence there is a product $C$ of four indicator masks, one on each triple of $(a,t,y,z)$, with
$$
            \mathbb E A B L(i,k) C\gg 1,\qquad
            \mathbb E A B L(i,k) C D(i,k)=o(1).                  \tag{3}
$$
In proving (2) we can include this extraction on a contrary subsequence. Indeed (3) gives a negative pairing bounded away from zero against $L C$. Approximate $L$ by a bounded step matrix at fixed accuracy much smaller than this bound. This costs at most its $L^1$ error since $(i,k)$ on independent cells has atoms at most $1/n^2$ in full denominators. Each term in the step expansion separates into a mask on $(a,t)$ and one on $(y,z)$ and is absorbed into the proper faces. The four Cauchy–Schwarz steps bound the resulting pairing by a fixed multiple of the norm in (2).

## 2. Selecting the marked comparisons

Peel the graph to minimum nonzero degree $\delta n$ for sufficiently small fixed $\delta$, preserving positive mass in (1). In this proof write $D$ for the **original** graph in (2)–(3). For all comparisons restrict labels to the unpeeled set $Y_0$ and use the induced graph there, so all tests between its vertices still use $D$. In (1) require $i,j\in Y_0$. Replace $L(i,k)$ below by $L(i,k)1_{i,k\in Y_0}$, retaining a step-approximable matrix. The two vertex restrictions can be included in the eventual masks in (3).

Impose $F(a,j)=0$ on (1). Indeed on the position $(t,i)\mapsto a$ and test $j$, the masks are $B(T_j t,t)$ and the graph test including $P(i,j)\ge\lambda$, and $A$ is a position mark. Thus [moving glue](ramsey/moving-glue.md) gives positive mass. Three angle flips now give the actual triangle with three outer holes, including $(x,i,v)$. Following [paired boxes §2](paired-boxes.md), form $\Omega(n^4)$ records with both first arms in $A$, both middle arms in $B$, and both label pairs passing $D$ and the high-$P$ test. Again obtain $\Omega(n^4)$ parameters $\omega=(a,a',t,u)$ with the common record set $R_i\cap R_o$ of size at least $\delta_0 n$ for some $\delta_0>0$. Denote this family by $\Omega$. The four corner labels are
$$
        i=M_t a,\quad l=M_u a,\quad o=M_t a',\quad l'=M_u a'.
$$
Write
$$
    K_\omega(k)=\prod_{b\in(i,l,o,l')}D(b,k),\qquad
    H_\omega(k)=\prod_{b\in(i,l,o,l')}L(b,k).
$$
All common record labels $j$ have $K_\omega(j)=H_\omega(j)=1$ and $B(T_j t,t)=1$.

Take the comparison indicators $U_\omega,V_\omega$ of [pair majority §3](pair-majority.md). They have
$$
 \mathbb E_{\omega\in\Omega}\mathbb E_{y,z}
           B(y,z)H_\omega(k)K_\omega(k)|U_\omega(y)-V_\omega(z)|
                           =o(1),                                \tag{4}
$$
and almost all common seeds $T_j t$ are in $U_\omega$ in the same full mean. In §4 the strip of the diagonal must be independent of $i$ once the reference $t,u,o$ is fixed. Merely approximating $U_\omega$ on an uncontrolled moving row set would not suffice.

## 3. Incidence removal for seed degrees

Define
$$
                  b_\omega(y)=\mathbb E_z B(y,z)H_\omega(M_z y).
$$
Then
$$
 \lim_{\eta\downarrow0}\limsup_n n^{-5}\!
    \sum_{\omega\in\Omega}\#\{j\in R_i\cap R_o:
                          b_\omega(T_j t)<\eta\}=0 .              \tag{5}
$$
No compactness of $H$ is needed for this step. If (5) fails take $\eta_n\to0$ with $\Omega(n^5)$ such seeds on a subsequence. Build the tripartite graph on $\Omega,X,Y$. The $\omega,y$ edge tests $b_\omega(y)<\eta_n$, the $\omega,j$ edge tests $H_\omega(j)=1$, and the $y,j$ edge asks for an actual cell at $y,j$ belonging to $B$.

Each chosen seed gives a triangle at $y=T_j t$. Its mass, with weight $n^{-5}$ per seed, has densities at most one on **all three pair projections** relative to the uniform product measures. At fixed $\omega,j$ or $\omega,y$ there is at most one seed since $t$ is fixed. At fixed $y,j$, the cell determines $t$, leaving at most $n^3$ choices of $a,a',u$. Thus removing a vanishing fraction of each pair space cannot kill these triangles. Ordinary tripartite triangle removal with the three pair normalizations gives $\Omega(n^6)$ triangles. For this normalization one may clone the three vertex sets to equal sizes using a common multiple and lift each seed by independent uniform cloning. But each $\omega,y$ edge has fewer than $\eta_n n$ completions by the definition of $b_\omega$. This is a contradiction.

## 4. A compact lower approximation on the common seeds

We claim
$$
          \mathbb E_{\omega\in\Omega}\mathbb E_{y,z}
                B(y,z)H_\omega(k)|U_\omega(y)-V_\omega(z)|
                             \gg 1 .                              \tag{6}
$$
Suppose this tends to zero. Write
$$
          d_\omega(y)=\mathbb E_z B(y,z)H_\omega(M_z y)V_\omega(z).
$$
Then $0\le d_\omega\le b_\omega\le1$ and
$$
          \mathbb E_{\omega\in\Omega}
                    \|d_\omega-b_\omega U_\omega\|_1=o(1).        \tag{7}
$$
For each fixed accuracy $\epsilon>0$, all but an arbitrarily small fixed fraction of the $d_\omega$ are within $\epsilon$ in normalized $L^1$ of a bounded list independent even of the reference. To see this, approximate $L$ in mean absolute error by a step matrix in $[0,1]$. Each of the four corner labels has bounded density under the parameter law by Latin uniqueness and $|\Omega|\gg n^4$. Thus the mean $L^1(k)$ cost of replacing $H_\omega$ by a member of a bounded list is at most a fixed multiple of the approximation error. This bounds even the uniform-in-$y$ cost in $d_\omega$ by injectivity at $y$. Apply Markov. For each of the finitely many resulting fixed kernels $B(y,z)H(M_z y)$ use singular truncation and a net of the unit ball at fixed rank. This proves the assertion.

Fix a small $\eta>0$ in (5) so that on at least three quarters of the parameters at most $\delta_0 n/8$ seeds have $b_\omega<\eta$. Then at least $3\delta_0 n/4$ seeds have $d_\omega\ge3\eta/4$ on a positive proportion of the parameters, by (7), the seed assertion following (4), and injectivity in $j$. For any fixed $\gamma>0$ choose a net as above with accuracy below $\gamma\eta/16$ and exceptional fraction at most $1/8$, and threshold each approximant at $\eta/2$. For a positive proportion of parameters one of these sets $C$ contains at least $\delta_0 n/2$ common seeds, and
$$
                              |C\setminus U_\omega|<\gamma n     \tag{8}
$$
for $\gamma$ sufficiently small compared with $\delta_0$. Indeed on the complement of $U_\omega$ the integral of $d_\omega$ tends to zero in mean by (7). The loss of high seeds and the false inclusions are both bounded by the fixed threshold gaps and the net error. The size of the net is chosen **after** the degree and distance thresholds.

Here are the exact changes to [pair majority §3](pair-majority.md). Use its distance threshold $\eta_0=\delta_0^3/10^6$ for $U_\omega$, taking $\gamma\le\eta_0/2$. Choose the fixed strip
$$
        \{k:\ t,u\in B_k,\ D(o,k)D(l',k)=1,\ T_k t\in C\}.
$$
Require also $k\in Y_0$. At least $\delta_0 n/2$ common records remain per selected parameter. On this strip the sum of the transport distances divided by $n$ is at most $\eta_0+2\gamma$ by (8). This is the only use of approximation to $U_\omega$ in the fixed-strip argument of [comparison components §§5–6](comparison-components.md). To give the margins, at $\delta=\delta_0/2$ use $\theta=\delta^2/10000$. We have $\eta_0+2\gamma<\delta\theta/4$. Thus the estimate against the entire strip, summed over the surviving records using the $i,v$ key, gives at least half the records with at most $\theta n$ discrepancies there. Only now pigeonhole a single $C$ at fixed $t,u,o$. The other transport errors are negligible by the same full keys used there, and the unapproximated mask $D(i,k)D(l,k)$ remains on the record edges for the final triangle count. Bounded-list packing and triangle removal give the same contradiction. This proves (6).

## 5. Conclusion and a version with no prescribed marks

Insert the four actual graph tests of $K_\omega$ successively between (6) and (4). Apply [paired boxes §4](paired-boxes.md) at the first zero limit. Freeze the other row and symbol. Each $H_\omega$ factor except the one at the selected corner uses at most one of the two remaining first-cell coordinates, so it is a proper face as well. At the selected corner keep the $L(i,k)$ factor in (3). The marked positions in $A$ and $B$ give the remaining domain restrictions. This proves (3), hence (2).

In particular, take **any** dense graph $D$ of negligible unsigned pairs. On an extracted sequence take $P$ cut-close to $D$ and step approximable in normalized $L^1$, for example using the nested-step cut limit of [pair projections §2](pair-projections.md) in the two label roles. Then (2) holds with $A=B=E$. Indeed $\mathbb E D P=\mathbb E P^2+o(1)\gg1$ by step approximation, so there is positive pair mass in $D$ above some positive threshold in $P$. The number of common symbols per pair is $n/4+o_{L^1}(n)$ by the shadow cut. This gives (1). When $D$ is supported across two label sets the same argument applies to the corresponding two full edge marks with positive directed density.

Thus a residual which is cut-small on the labels has nonvanishing box norm on the four independent endpoints of the two actual cells. A zero residual is impossible in particular, recovering the compact-neighbourhood obstruction in this setting. This does not preclude high box norm, and it does not prove that the graph of bad pairs is sparse.

## 6. Heredity and finite checks

One consequence with no new marking hypothesis is worth spelling out. Fix arbitrary row and column sets $I,J$ of labels with $\mathbb E_{i,k}D(i,k)1_I(i)1_J(k)$ bounded below, using full denominators. In the cut-approximation case of §5 let $A,B$ consist of all cells on $I,J$ respectively. The same calculation gives $\mathbb E_{I\times J}DP=\mathbb E_{I\times J}P^2+o(1)$ even for these moving sets. The common-symbol count now gives (1) on these marks. Thus (2) holds on **every** label rectangle carrying positive graph mass. More generally on any directed positive sublist $D'\le D$ one can symmetrize by union with its transpose and apply §5 to a cut approximation of that union. If the sublist lies on a fixed orientation of a disjoint cut, the ordered restriction in the preceding statement restores that orientation.

[DATA] [Checks](code/check_codex_face_residuals.py) used 40 boards with 27,182 moving sets, 201,388 degree identities and 21,249 marked low-degree seed triangles among 330,171 low-degree triangles. They retain the actual disagreement in (7) and check the three incidence loads including the cloning denominators. They do not prove the passage to the compact family of operators, the separation lemma, or triangle removal.
