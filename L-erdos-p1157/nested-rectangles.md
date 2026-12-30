# A second rectangle eliminates the bias test at length three

[PROOF, provisional hand draft for audit] This extends [three reversals §3](three-reversals.md) using the common-root colour in [positive parity](ramsey/positive-parity.md) of the parallel Ramsey thread. We impose a second rectangle on the **column indices of the first four rectangles**. The two comparisons sharing an index have the same useful atom bounds as the unrestricted comparison. There is no estimate on the operator norm of the sign matrix for these column indices.

## 1. Statement

Adopt the one-colour half regime, with $N=o(n^3)$ actual configurations of four distinct edges on at most seven points. The signs on $XY,XZ,YZ$ are $f,g,h$. Write
$$
     D(g)=n^{-2}\sum_{c,c'}\langle g_c,g_{c'}\rangle^2,\qquad
     a=D(g)+N/n^3.
$$
Inner products use uniform probability. As in [three reversals](three-reversals.md), $K_3^Y$ uses $Y$ as output, and a uniform triangle is
$$
        (a_*,s,t),\quad(r,b,t),\quad(r,s,c)
$$
with all three outer pairs absent. Write $m=m(a_*,b,c)$ for the number of internal choices. If $K_3^Y=o(1)$ then
$$
        \lim_{\lambda\downarrow0}\limsup_n
           \Pr_\tau(m a\le\lambda)=0.                            \tag{1}
$$
In particular for a configuration-free system the scale in (1) is the inverse **fourth singular sum of $g$ alone**. There is no rate restriction on the exceptional angles having neither cross present. We also obtain a sufficient condition for positive $K_3^Y$ in §5.

## 2. A table at one fixed $b$

Suppose on a subsequence a positive mass of triangles has $m\le L$ with $L\ge1$ and
$$
                         L D(g)+L N/n^3=o(1).                    \tag{2}
$$
This suffices for (1) by diagonal selection. We may take $L$ integral by rounding up. In particular $L=o(n)$ since $D(g)\ge1/n$.

For these triangles $Q(a_*,b,c)=(2/n)\sum_{(p,b,z)\in E}g(p,c)g(a_*,z)$ tends to zero in restricted mean absolute error. This is the truncation in [concentrated pairs §3](ramsey/concentrated-pairs.md). For completeness take $\epsilon\downarrow0$ slowly with $LD(g)/\epsilon^2\to0$. Remove from $g$ in the first factor the singular values of $g/n$ greater than $\epsilon/\sqrt L$, using the corresponding scaling for $g$. Their total squared normalized Frobenius mass is at most $LD(g)/\epsilon^2$. The loss tends to zero in mean since the outer symbol marginal is $O(1/n)$ and the sum over $p$ is bounded by the unrestricted sum of the absolute errors. For the remaining test the mean square in $c$ at any fixed $a_*,b$ is at most $4\epsilon^2/L$ by the operator bound. Multiply by at most $L$ representations, then sum over outer triples. This proves the assertion.

As in [three reversals §3](three-reversals.md), fix a column $b$ with $A=\{p:F(p,b)=1\}$ of size $n/2+o(n)$ and a table of $\Omega(n^2)$ occupied positions $(v,i)$ carrying labels $C(v,i)\in Z$, where $v=a_*$ and $i=s$. The following properties are all that are needed.

1. In a column $i$ a given label occurs at most once. In a row $v$ a given label occurs at most $L$ times. Thus the total multiplicity of each label is at most $n$.
2. There are signs $u_v(p)=g(v,L_{\rm orig}(p,b))$ on $A$ such that on every kept position
$$
              g(p,C(v,i))=u_v(p)f(p,i)\qquad (p\in A)              \tag{3}
$$
up to a uniform $o(n)$ exceptions in $p$. Here $L_{\rm orig}$ means the original partial Latin label.

Indeed on $F(p,i)=1$ active agreement for this test follows from [reverse words (6)](reverse-words.md). This accounts for $n/4+o(n)$ rows at typical records. The estimate for $Q$ forces the opposite sign on the remaining half up to $o(n)$ errors, so averaging after trimming gives the table. The two multiplicity assertions follow from the decoding of the triangle and the restriction on $m$.

## 3. Arranging the rectangles

At a fresh $y\in Y$ use $T_y c$ for the actual row of symbol $c$, when defined. A label is active when that row exists in $A$. There are $\Omega(n^5)$ choices of $y$ and an ordered rectangle of the table with all four labels active, by [three reversals §3](three-reversals.md). In detail the mean number of active positions is $\Omega(n^2)$ by the cut test on $G$ at $A$ and the label bound $n$. A graph with $m_0$ positions has at least $m_0^4/n^4$ ordered rectangles including repetitions by Cauchy–Schwarz. Now average over $y$.

Fix the upper left label $q$. An ordered rectangle with this label is parametrized by $i,j,w$ with labels
$$
     \begin{pmatrix}q&c\\ r&s\end{pmatrix}
       =\begin{pmatrix}C(v,i)&C(v,j)\\ C(w,i)&C(w,j)\end{pmatrix}.
$$
Indeed $q,i$ determine $v$. Colour the active rectangle by
$$
                    g(T_y q,c)g(T_y c,q)\in\{\pm1\}.              \tag{4}
$$
For each $y,q$ keep the larger colour class. At fixed $y,q$, form a weighted graph on the ordered **column indices** $i,j$ by giving each pair weight $1/n$ times the number of kept choices of $w$ there. Its entries lie in $[0,1]$.

A weighted rectangle count in this new graph gives $\Omega(n^{10})$ records of the following kind. Choose
$$
             y,q,\quad i_0,i_1,j_0,j_1,\quad
                       w_{00},w_{01},w_{10},w_{11}.              \tag{5}
$$
For every $\alpha,\beta\in\{0,1\}$ the rectangle at $i_\alpha,j_\beta,w_{\alpha\beta}$ is kept. Indeed the mean entry of the weighted graphs over $y,q$ is bounded below. Take fourth powers of their densities and use Cauchy–Schwarz and convexity as above. Restoring the four counts of the bottom rows gives the asserted exponent. Equivalently independent uniform choices in (5) succeed with probability bounded below. All estimates below count errors **before** imposing success. Write $v_\alpha$ for the row at $q,i_\alpha$ and $c_{\alpha\beta}=C(v_\alpha,j_\beta)$.

## 4. Three comparisons and a contradiction

For two formal labels put $J_y(u,v)=g(T_y u,v)g(T_y v,u)$ on activity. Compare the rectangle at $00$ with each of $01,10,11$. For either pair of rectangles the product of the sixteen $J_y$ over one position from each rectangle is $+1$ apart from negligible probability. Indeed the product of the four $g$ columns of a rectangle is one on $A$ up to $o(n)$ exceptions by (3). For fixed data other than $y$, each evaluation $T_y u$ costs at most $1/n$ per row by injectivity. This bound applies also when $u$ came from the same rectangle or was the common root. Imposing activation and the colours afterwards is harmless.

The root-root comparison equals one. The two comparisons of a root and the other top label multiply to one by (4). The twelve comparisons involving at least one bottom position are negative outside negligible total probability by the usual angle estimate. To justify this even for shared $i$ or $j$, the bottom row $w$ of one rectangle is fresh relative to the entire other rectangle. At a fixed column the bottom label costs at most $1/n$. Every single label of the other rectangle costs at most $1/n$ marginally. In particular at fixed $i,j$ a prescribed $c$ determines $v$ and thus $q$. All these estimates ignore the success restriction, also allowing missing entries to give no mass. With $y$ independent we may apply the $o(n^3)$ bound on arbitrary failed angles to these twelve comparisons.

It follows that
$$
                      J_y(c_{00},c_{\alpha\beta})=1
                    \qquad(\alpha\beta=01,10,11).                \tag{6}
$$
In each case the two top companions have atom bound $L/n^2$ before drawing $y$. Here is the full check.

* For $01$, expose $q,i_0,j_0$ first. The new $j_1$ can give any prescribed label at $v_0$ in at most $L$ ways.
* For $10$, expose $q,i_0,j_0$ first. A prescribed second label in column $j_0$ determines $v_1$. With $q$ fixed there are at most $L$ choices of $i_1$ at that row.
* For $11$, expose also $j_1$ before $i_1$, and use the same bound as for $10$.

In all cases $c_{00}$ has marginal at most $1/n$. Thus coincidences cost $O(L/n)=o(1)$. Two positive crosses on distinct symbols cost $O(LN/n^3)=o(1)$ with the independent $y$, since a configuration witnesses at most a bounded number of ordered angles. The two signs in each comparison (6) must therefore both be negative. We never bound the number of angles with two missing crosses on these concentrated pairs.

Now evaluate (3) for the four top companions at $p=T_y c_{00}$. With negligible failure probability
$$
      \prod_{\alpha,\beta}g(p,c_{\alpha\beta})
       =\prod_{\alpha,\beta} u_{v_\alpha}(p)f(p,j_\beta)=1.       \tag{7}
$$
The same independent-$y$ argument proves this even at the designated companion itself. Its own entry equals one by actual incidence. The three other entries are negative by (6) and the preceding paragraph. This contradicts (7), finishing (1).

## 5. A criterion with only two fourth sums and the actual configuration count

Let $L_0\ge1$ be such that for any fixed $\eta,\delta>0$ one may discard $\delta n$ indices, leaving each retained $f$ column with at most $O_{\eta,\delta}(L_0)$ retained partners of inner product at least $\eta$. Then
$$
 L_0\big(D(g)+N/n^3\big)=o(1)
      \quad\Longrightarrow\quad \liminf_n K_3^Y>0.                \tag{8}
$$
There is a dual assertion with the rows of $h$. Indeed on a contrary subsequence (1) gives $m/L_0\to\infty$ in probability. The averaging in [three reversals §4](three-reversals.md) gives active agreement, bounding the contribution of high partners by $\min(1,O_{\eta,\delta}(L_0)/m)$. For the two independent outer symbols $c,c'$ at a common $XY$ hole, either the distance of $g_c,g_{c'}$ goes to zero or their product is near $f_b$, in the sense of the minimum of these two errors in mean. For each fixed distance lower bound on a positive mass, (7) of that note makes both columns agree on the active half up to negligible errors. At most $O_{\eta,\delta}(L_0)$ retained $b$ can have their active half avoid the difference set, by §5 there, using $\eta$ smaller than one eighth the distance lower bound. After trimming the discarded $b$ at small cost, the two-symbol atoms are $O_{\eta,\delta}(L_0/n^2)$ since $(b,c)$ is diffuse. Thus their inner products tend to zero in mean square by $L_0D(g)=o(1)$. This gives the asserted product alternative, as in [synchronization §1](ramsey/synchronization.md).

Use [synchronization §§1–3](ramsey/synchronization.md) and [paired switches §6](paired-switches.md), including the **dual** bound on the columns of $f$. At threshold $1/2$ the partner assumption gives the required near-duplicate bound $O_\delta(L_0)$. Hence $N=\Omega(n^3/L_0)$, a contradiction. This proves (8).

For example $L_0=nD(f)$ works by the degree argument of [three reversals §1](three-reversals.md). Consequently every sequence with $K_3^Y=o(1)$ in the half regime must have
$$
     \liminf_n n\,\min(D(f),D(h))\big(D(g)+N/n^3\big)>0.          \tag{9}
$$
Indeed otherwise pass to a subsequence with the same minimizing side. For a configuration-free system this says $D(g)\min(D(f),D(h))=\Omega(1/n)$. It gives no general contradiction when all three spectra are concentrated.

