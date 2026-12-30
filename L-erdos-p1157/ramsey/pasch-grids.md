# From the Pasch criteria to one colour for all fixed block counts

[PROOF modulo the cited local results and removal, provisional] This connects [hole components](hole-components.md) and [Pasch orientations](pasch-orientations.md) to the BES session's [three brackets §§1–4,6](../three-brackets.md). It also upgrades the six-relation test on links of [Fano links](fano-links.md). The implication from six relations to the grid test supersedes the earlier open direction in that note.

## 1. Statements

Mark any blocks of a linear triple system on $n$ points. Each of the following **separate** conditions suffices.

* $24W/n^3\ge 16/3-\xi$ with the absolute $\xi>0$ from [hole components](hole-components.md).
* In a Steiner triple system, $24W/[n(n-1)(n-3)]+3L\ge5+\epsilon$ with $L$ of [Pasch orientations (1)](pasch-orientations.md) and fixed $\epsilon>0$. This includes the unmarked point test there.
* A positive cubic number of six-line copies each containing at least one mark, or fixed positive marked local triangle density as defined in hole components.

There is a family of $\Omega(n^2)$ marked blocks, independent of any colouring, such that every subset of at least $\eta n^2$ of its members, for fixed $\eta>0$, has
$$
 \Omega_{\eta,k}\big(n^{2+\lfloor(k+2)/4\rfloor}\big)
  \quad k\text{-block sets on at most }k+3\text{ points}            \tag{1}
$$
for each fixed $k\ge4$. Constants can also depend on the input lower bounds. For $k=6$ one can count actual grids with nine different points. In any fixed finite colouring of the marks take a largest colour class of the stated family. This chooses a **single colour independently of $k$**. In the unmarked case (2) of hole components suffices. No condition on the size of one input colour class is required.

More generally, under the mixed six-relation hypothesis of [Fano links §1](fano-links.md) on $r$-element blocks with bounded $t$-codegree, there is a family of $\Omega(n^t)$ marked blocks with the analogous property for subsets of size at least $\eta n^t$. The count and span are
$$
         \Omega_{\eta,k}\big(n^{t+\lfloor(k+2)/4\rfloor}\big),
                     \qquad k(r-t)+t+1 .                            \tag{2}
$$
If the seventh relation was imposed as well, the **same family** also admits the one-point saving at $k=4$ of Fano links. There is no assertion of that saving for all $k$.

## 2. Checking the two inputs to the grid transfer

By hole components §§1–7 the first hypothesis in §1 implies the third. For the second use [Pasch orientations (6)](pasch-orientations.md) and $D_1\ge (N/2)L$. The excess implies cubic hit six-line count or cubic marked three-square flags, which give the marked local triangle density by [Fano roots §7](fano-roots.md). Both conclusions concern the ambient table with one mark, before choosing a colour.

Here is a check of the peer transfer on the two branches. A success has the form
$$
                   E(F(a,b),c)=M(H(a,c),b)=L(G(b,c),a)            \tag{3}
$$
for partial Latin functions on sets of size at most $n$. The relevant role may be taken to be $L$ by symmetry in the following applications.

* On the mixed six relations $acs, axp, cxd, cpy, ady, xys$ of Fano links, take inputs $(x,a,c)$ and intermediate values $(p,d,s)$ in the order $F,H,G$, with common output $y$. The main role is $L(s,x)=y$. Split each relation into a bounded number of partial Latin tables as in Fano links §2. For actual six-line copies, use [Fano roots §2](fano-roots.md) to put one marked block in this role. The matching of the six roles is exact, with no requirement that auxiliary cells be marked.
* For marked local triangles use [local triangles §§3–4,6](../local-triangles.md), including the check in [Fano roots §12](fano-roots.md). This gives a positive cubic number of triples $(t,b,c)$, with $y,h,a_1,i$ frozen, satisfying
$$
           U_c V_b t = V_b U_c t=P_hP_s t,\qquad
           P_s y=P_h U_c V_b y,
$$
where $V_b=P_{a_1}P_b$ and $U_c=P_cP_i$. The original marked cell is $(P_s t,t,s)$. Use $F(t,b)=V_b t,\ H(t,c)=U_c t,\ E(p,c)=U_c p,\ M(d,b)=V_b d,\ L(s,t)=P_hP_s t$. In $G(b,c)=s$ the second equation is read on the other part. Varying either free letter gives distinct endpoints by the matching property at the variable step and injectivity at the others. Hence this is also a partial Latin table. The output of $L$ returns to the actual row by $P_h$ on its image, a fixed injection. Thus the original block behind each retained $L$ entry is known before any recombination.

In either case we may first keep only successes whose three actual points of the desired cell lie in prescribed disjoint parts. A random three-way split retains a fraction $1/27$ in expectation. Hence the final cells in that role give distinct unordered triples and all nine vertices of a grid are different on the original ground set.

## 3. Checking a mixed-role step and the hereditary conclusion

For clarity, fix an output $z$ in (3) and draw one triangle per success $(d,b,c)$ on the three vertices $(F(d,b),c),(H(d,c),b),d$ in separate parts. Each part has at most $n$ vertices by Latin uniqueness. Any edge determines the success at this $z$. There are $\Omega(n)$ outputs with $\Omega(n^2)$ such edge-disjoint triangles each. By graph triangle removal there are $\Omega(n^4)$ graph triangles in sum. Write $a_0$ for the third vertex of one, retaining $(d,b,c)$ from the edge joining the first two parts. The other edges give successes $(a_0,b',c),(a_0,b,c')$ with
$$
      F(a_0,b')=F(d,b),\quad H(a_0,c')=H(d,c),\quad
                             G(b',c)=G(b,c').
$$
The last equality uses Latin uniqueness at the common output and $a_0$. These records have no multiplicity given $a_0,b,c,b',c'$ since the first equality recovers $d$ and then $z$ is determined. The quadruple $(b,c,b',c')$ has at most $n^3$ possibilities. Cauchy gives $\Omega(n^5)$ pairs of records on that quadruple, allowing another third vertex $a$ and its own generator. The successes at $a$ imply
$$
                        E(F(a,b),c')=M(H(a,c),b').
$$
Fix $a_0$ by averaging. Then $b'$ is a partial Latin function of $(d,b)$ and $c'$ one of $(d,c)$. From $a,b,c,d$ both are recovered. This gives $\Omega(n^4)$ distinct mixed arrays in [grid transfer (3)](grid-transfer.md), using the original roles $F,H,E,M$ on entries appearing in successes. Permute the input variables **before** this step to put the desired outer role $L$ among $E,M$. This does not claim that all six original functions appear in the recombined array.

Consequently any positive cubic list of successes gives the mixed grid hypothesis at the desired role. The recombination above uses graph removal, e.g. [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6). To make the final set independent of the colouring, retain from the chosen role in the original list those cells supporting at least $\kappa n$ successes for a sufficiently small fixed $\kappa$. A cell of an outer role has load at most $n$ by choosing one more input. Thus we retain $\Omega(n^2)$ cells and every positive-density subset of them retains cubic success count **at that one role**. Apply the same mixed-array argument on this restricted list. [Grid transfer §2](grid-transfer.md) and [joint box labels §2](joint-box-labels.md) produce $\Omega(n^4)$ grids entirely in the restricted table. The counts (1) now follow from [grid crosses](grid-crosses.md), [grid five](grid-five.md) and [joint box labels §3](joint-box-labels.md). This uses the higher partite removal steps in the four- and five-cell proofs.

## 4. Link counts and traces

For (2) take the positive fraction of roots supporting cubic assignments as in Fano links §2. Assign one witnessing original block per main triple and enforce distinct witnesses between different main cells while splitting. The same selection by $\kappa n$ successes used above works also for assignments obeying the seventh condition, because in this case we start with that restricted list. The seventh relation need only persist at the input of the separate four-block proof. A subset of the union of high-load blocks of size at least $\eta n^t$ retains quadratically many cells on a positive fraction of roots. Lifting a $k$-set uses at most
$$
                 (t-2)+(k+3)+k(r-t-1)=k(r-t)+t+1
$$
points, with at most $\binom r{t-2}$ contributing roots per unordered output and no repeated witnesses within a root. This proves (2), and the extra four-block assertion uses [Fano links §2](fano-links.md) on these same lists.

Alternatively it suffices to have linear triple systems of traces on a positive fraction of the links satisfying either Pasch threshold in §1 with uniform constants. Use the actual triple of the relevant role after the local-triangle or six-line reduction, splitting its table into a bounded number of pieces with distinct witnessing blocks before selecting high loads. This works because each witness has at most $(r-t+2)(r-t+1)(r-t)$ ordered traces. In particular for $r=t+1$ one may take the actual triple links. None of these hypotheses is proved for arbitrary Steiner systems.
