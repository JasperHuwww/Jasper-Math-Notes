# Rowwise phases from approximate relations on the actual entries

[PROOF, provisional hand proof] This version of [private quotients](private-quotients.md) has no bound on the number of phase values. It includes arbitrary finite abelian targets, even when the vertex laws in the target are far from uniform. The proof uses the scalar [compact diagonal lemma](compact-diagonal.md) and the local Hilbert-space argument of [adaptive characters](adaptive-characters.md).

## 1. Statement

Let $M$ be an arbitrary order-$n$ partial Latin table as in private quotients §1, so that its three shadows have vanishing cut errors from half and the flip holds at the tested pivot. Use the notation $f=2F-1$, $P_z x=y$ for actual entries. A phase chart $Q=(A,B,C)$ gives one unit complex value per vertex on each part. Put
$$
     e_Q(u,v,z)=|A(u)B(v)C(z)-1|,\quad
     e(Q)=n^{-2}\sum_{M}e_Q,\qquad
     e_w(Q)=n^{-1}\sum_{M\ni w} e_Q .
$$
Here the sums use actual triples and the last subscript is a vertex of any part. At each row $x$ choose a chart $Q^x$. We claim
$$
     \boxed{\quad
     \mathbb E_x(e(Q^x)+e_x(Q^x))=o(1)
      \quad\Longrightarrow\quad
     \sup_{|v|\le1}\mathbb E_x|\mathbb E_y f(x,y)v(y)\overline{B^x(y)}|
                          =o(1).\quad}                           \tag{1}
$$
This is uniform in the simultaneous choices. Column indexing works as well. If the half and subcubic hypotheses are given for actual unordered witnesses the three orientations all apply.

Pass to the minimum-degree core of private quotients §1. The hypotheses and a positive failure persist since only $o(n)$ vertices per part are discarded. By changing the choices on $o(n)$ rows to the identity we can take both costs uniformly vanishing. Work in a contrary ultralimit as in [adaptive characters §2](adaptive-characters.md).

## 2. A dichotomy for fixed charts

Here fixed means independent of the indexing input, still allowed to vary along the sequence. Allow all charts of global error $e(Q)=o(1)$. Their products, quotients and conjugates are allowed as well. Write $a,b,c$ for the means of their three phases. The three cuts and the relation on $M$ imply
$$
         a=\overline{bc}+o(1),\qquad b=\overline{ac}+o(1),
                   \qquad c=\overline{ab}+o(1).                   \tag{2}
$$
Indeed the mean of $A$ on actual triples is $a+o(1)$ by the degree error, and the mean of $\overline{BC}$ there is $\overline{bc}+o(1)$ by the cut on the other two parts. Thus either all three moduli tend to zero or all tend to one. In the latter case the functions are close in mean to constant phases $(a_0,b_0,c_0)$ of product one. The choice of constants and all estimates can be made uniformly on sequences of charts in this branch, by normalizing the first two means and using the product condition for the third. On the core,
$$
     |A(w)-a_0|\le 4\big(e_w(Q)+\|B-b_0\|_1+\|C-c_0\|_1\big)
                           \qquad(w\in X).                      \tag{3}
$$
This follows by summing on its links, each other endpoint occurring at most once. The distinction between (2) and (3) will matter at the diagonal.

Call two fixed charts equivalent if their quotient is in the constant branch. This is an equivalence relation, and inequivalent charts are asymptotically orthogonal on **each** axis. For families of small uniform global error the dichotomy is uniform, by taking a sequence of exceptions otherwise. Thus the finite test $|\mathbb E B|>1/2$ distinguishes the two branches with errors in (2) tending uniformly to zero.

## 3. Local classes and projection energy

Use row readings $D(x,y)=B^x(y)$, and column readings $D'(u,y)=\overline{A^y(u)}$. The superscript indicates the selected chart. In either list require both errors in the indexed hypothesis of (1). For two readings in the same orientation take, at each index, the quotient of their charts and define its level at a fixed chart $\theta$ by equivalence to $\theta$ as detected above. Two inequivalent fixed charts have disjoint levels up to null sets. The union of the positive-mass levels is the agreement set. This notion is transitive by taking products and does not depend on which axis detects the level. It is defined using all fixed globally good charts, even those with errors at individual vertices.

On each level the quotient of the two readings is, in mean square, a product of an indexing unary phase and the evaluated fixed phase from $\theta$ or its conjugate. Therefore the compact coefficients $c_D=\operatorname{proj}_{\mathcal K}(f\bar D)$ obey [adaptive characters (3)](adaptive-characters.md). On the remaining set the two supported subspaces $D\mathcal K$ are orthogonal. In fact let $U_x(y)$ be the quotient of the two row readings, set to zero outside the remainder. For any sequence $x_0$ the chart quotient at $x_0$ is an eligible fixed comparison. The fraction in its level on the remainder tends to zero, and on the rest the inner product of $U_x$ and $U_{x_0}$ tends uniformly to zero by (2). Thus
$$
                 \sup_{x_0}\mathbb E_x
                     |\mathbb E_y U_x(y)\overline{U_{x_0}(y)}|
                                \longrightarrow0.
$$
This implies vanishing cut by Cauchy and hence the asserted orthogonality. The column proof is identical. In particular there is no ambient counting measure on a prescribed dual group in this argument.

Now take the two countable lists of positive-energy readings and their supports as in adaptive characters §§2–3. The proof there needs only the agreement sets, equivalence of the supported projections on them, and orthogonality on their complements. At threshold $\tau$ the two sums $h_R,h_C$ defined in (6) there have total inner product with $F$ equal to half their total retained energy. Indeed the constant chart has zero coefficient by the cut. For some common continuity threshold this total is positive under a failure of (1).

## 4. Transport and the prescribed argument

Choose a typical pivot sequence as in adaptive characters §§4–5, including its diagonal tail conditions, inside arbitrary sets of pivots of positive lower density. In addition require, for every listed row family, vanishing of the following three errors, and impose the exchanged conditions for each listed column family:
$$
 \mathbb E_x e_z(Q^x),\qquad
 \mathbb E_x G(x,z)e_{P_z x}(Q^x),\qquad
 \mathbb E_x G(x,z)e_{Q^x}(x,P_z x,z).
                                                                    \tag{4}
$$
All have vanishing pivot averages, using injection at fixed $x$ in the second and the own error in the last.

Transport a row chart at $x$ to the same chart indexed by $y=P_z x$. Off the active set take the identity. By the second error in (4) this is admissible on the other axis, after changing a negligible fraction of indices as needed for uniformity. On the active square the row reading at $(x,P_z u)$ is the transported column reading at $(u,y)$ times $\overline{C^x(z)}$, with vanishing mean error by the first condition in (4). The factor depends on $x$ alone at the pivot. This also holds starting with a listed column family and transporting backwards. The agreement sets of two families transport on the active domain by (2) and partial bijectivity. As in adaptive characters (8)–(11), the compact comparison holds in mean and identifies the local weights on that domain. For the use of (8) on a transported reading, the positive-weight portion is covered by the fixed countable list up to equivalence, preserving coefficient moduli. Thus the above-threshold listed terms pair bijectively at almost every active $x$.

Fix a row term $i$, a paired column term $j$ and one level $\theta$ on their pairing set. In particular the chart
$$
                        Q_i^x\,\overline{Q_j^y}\,\bar\theta
$$
is in the constant branch there. Let its approximating first phase be $\omega_x$. With $v=P_z u$, the two actual phase values satisfy
$$
   D_i(x,v) \ =\
     \overline{C_i^x(z)}\,\bar\omega_x\,\overline{A_\theta(u)}
                         D_j(u,y) +o_{L^1}(1)                    \tag{5}
$$
with $x$ in this piece and $u$ on the whole active domain. Crucially, (5) holds also at $u=x$ in diagonal mean. Indeed the last error in (4) gives the substitution for $Q_i^x$ there. For the chart quotient in the constant branch apply (3). Its error degree at $x$ is bounded by the sum of those of $Q_i^x,Q_j^y,\theta$. The first is small by the own bound and the second in active mean by the exchanged middle test in (4). For the third, $\theta$ is a fixed sequence on this piece, possibly chosen using the pivot, but its global error bounds the mean over $x$. This proves the diagonal assertion for the phase ratio without evaluating a product-space error at a prescribed pair.

The flip and (5) give the compact comparison for $c_i,c_j$ with the negative conjugate of the displayed multiplier. Indeed cut errors remain small under the partial permutations, row restriction and unary factors. The remaining compact error vanishes in mean square. Apply [compact diagonal §6](compact-diagonal.md) on that piece and multiply back using the diagonal assertion of (5). This gives $D_i c_i=-D_j c_j$ on the actual matched diagonal in mean. Summation, the diagonal tail conditions and choice inside arbitrary positive-density pivot sets give $\mathbb E F|h_R+h_C|\to0$ as in adaptive characters §5. This contradicts positive retained energy and proves (1).

## 5. Splitting a common abelian label

Let $L$ be **any** finite abelian group, with no bound relative to $n$. Suppose $s:X\to L,t:Y\to L,r:Z\to L$ obey
$$
                         s(x)+t(y)+r(z)=0
$$
on all but $o(n^2)$ actual entries. No local error hypothesis is needed here, since the maps are shared. Then
$$
       \sup_{|U|,|V|,|W|\le1}
       |\mathbb E_{x,y,p} f(x,y)U(x,p)V(x,t(y)-p)W(y,p)|=o(1),     \tag{6}
$$
where $p$ is uniform on $L$, and $x,y$ still use their **original** uniform laws. This last distinction permits a sparse image of $t$.

For any choice of characters $\chi_x$ use the chart
$(\chi_x\circ s,\chi_x\circ t,\chi_x\circ r)$ at $x$. Both averages in (1) tend to zero since each is at most twice the common normalized error count. Thus
$$
       \sup_{|v|\le1}\mathbb E_x\max_{\chi\in\widehat L}
                   |\mathbb E_y f(x,y)v(y)\chi(t(y))|=o(1).
$$
Remove $W$ by Cauchy in $(y,p)$ and fix $x,x'$. The $p$ average of
$U(x,p)\overline{U(x',p)} V(x,t-p)\overline{V(x',t-p)}$
is a convolution at $t$ whose Fourier coefficients have absolute sum at most one by Parseval. Use the last display with $v=f(x',\cdot)$ and then average in $x'$. This proves (6).

In particular, at each order one can test all exact formal additive relations on the entries by using the free abelian group on the three vertex sets modulo the actual triple sums. Every assignment of phases satisfying the exact relations factors through this group by the defining quotient property, and is already included in (1). No injectivity of the formal names or finite-index comparison is implied. The general partial Latin problem remains open.
