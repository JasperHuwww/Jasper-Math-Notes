# Triple discrepancy after prescribing the exceptional trace tag

[PROOF, provisional hand proof] This extra estimate is needed to preserve the **whole density** when passing from a twisted fibre to its quotient. It does not follow formally from an unweighted triple estimate.

Use the notation of [input spectrum](input-spectrum.md). For the nonconstant tag at the exceptional input pivot, or the constant tag in its absence, we have uniformly for unit-bounded complex functions
$$
 \mathbb E_{a,y} f(a)g(y)h(M_a y)1_{T(y,M_a y)=e}
   =d^{-1}(\mathbb E f)(\mathbb E g)(\mathbb E h)
       + O_{P,Q}(n^{-1/40}).                                       \tag{1}
$$
This property of a tagged triple is invariant under permutation of the three roles.

## 1. A weighted return trace

Use $P,Q$ as ordered for this input pivot. For the unweighted estimate let $N_a$ send $e_y$ to $e_{M_a y}$ on the nonzero alphabet. In the exceptional case write $\psi$ for the standard additive character of $F$ via absolute trace. The nonconstant Fourier terms of the tag indicator use instead
$$
 N_a e_y=\psi(2\beta t a y^{P+1})\,e_{M_a y},\qquad \beta\in E^\times.
$$
This follows from the trace identity of input spectrum §3 at $z=y$. Set $B=\mathbb E_a N_a\otimes\overline{N_a}$ from ordered input pairs to ordered output pairs. Restrict on both sides to pairs independent over $E$. Each matching preserves the condition, and the deleted part of a bounded pair average costs $O_Q(1/n)$.

The trace of $(B^*B)^5$ counts the two $R$ tracks of [input boundary §1](input-boundary.md), weighted by $n^{-10}$. For the nonconstant terms the weight additionally includes $\psi(S)$, where, with track vectors $y,y'$,
$$
 S=2\beta t\sum_i \big(a_i y_i^{P+1}-b_i y_{i+1}^{P+1}
                   -a_i (y'_i)^{P+1}+b_i (y'_{i+1})^{P+1}\big).
 \tag{2}
$$
The unweighted trace is $1+O_{P,Q}(n^{-1/2})$. Indeed the single projection of the monodromy contains the special linear group by [input monodromy §2](input-monodromy.md), and the exceptional dimensions are at most $7+2$ by input boundary. Thus there is a unique geometric top component. The constants already contribute one in the unweighted case.

## 2. A noncommuting pair of translations

Work over algebraically closed constants. On the finite étale cover of independent $R$-frames of length two over the open word base of [input monodromy §1](input-monodromy.md), consider
$$
                           Z-Z^p=S.                               \tag{3}
$$
This cover is connected. To prove this, use the same one-parameter line as input monodromy (1), with $j=i+1$, $b_i=b$ free and all other $b$'s zero. Take $y$ to be the lift of $u_j e_j$ and $y'=u_i e_i$. These are independent over the whole line. The first vector has new entry $u_i Y$ at $i$, and the connected curve for $Y$ has translation group $\mathbb F_Q$ over $b$ by the one-term calculation there. Zeros at other coordinates are permitted on the frame cover.

Along this line the only term in $S$ involving $Y$ is $A Y^{P+1}$ with
$$
                       A=2\beta t a_i u_i^{P+1}.
$$
Crucially $A^P=-A$ since $t^{P-1}=-c$, $u_i^{P^2-1}=c^{-1}a_i^{1-P}$ and $E\subseteq\mathbb F_P$. Suppose that (3) has a rational solution on this curve. Write $\Delta_\xi Z=Z(Y+\xi)-Z(Y)$, keeping $b$ fixed. For $\xi\in\mathbb F_Q$,
$$
 \Delta_\xi S=A(\xi^P Y+\xi Y^P+\xi^{P+1})
    =U_\xi-U_\xi^P+A\xi^{P+1},\qquad U_\xi=A\xi^P Y.
$$
Let $L(X)=\sum_{m=0}^{i_0-1}X^{p^m}$ with $P=p^{i_0}$. Then $\Delta_\xi Z=L(U_\xi)+\text{constant}$, since the constants are algebraically closed and $L(U)-L(U)^p=U-U^P$. Commuting the two differences now forces
$$
                  L\big(A(\xi^P\eta-\eta^P\xi)\big)=0
                   \quad\text{for all }\xi,\eta\in\mathbb F_Q.      \tag{4}
$$
For $\xi=1$ the differences $\eta-\eta^P$ run over the trace-zero line for $\mathbb F_Q/\mathbb F_P$. Multiplication by $A\ne0$ maps that line onto $\mathbb F_P$ since $A^P=-A$. Its absolute trace is surjective, contradicting (4).

Thus the degree-$p$ translation cover on the line is connected. Over the connected two-frame base a disconnected cover (3) would consist of $p$ copies by the prime order translation action, impossible on restriction. This proves geometric connectedness, hence irreducibility by smoothness. Deleting the nongeneric zero coordinates afterwards preserves it.

## 3. Cancellation and the three tests

For each absolute-trace value $j\in\mathbb F_p$ choose $c_j\in F$ with that trace. The cover $Z-Z^p=S-c_j$ is geometrically isomorphic to (3). A rational point of the two-track base has $p$ rational lifts when $\operatorname{Tr}_{F/\mathbb F_p}S=j$ and none otherwise. Applying the same uniform Lang–Weil bound to these finitely many bounded-degree covers gives equal leading counts for every $j$. Outside the open base the unweighted dimension estimate suffices. Hence the nonconstant weighted trace is $O_{P,Q}(n^{-1/2})$, and $\|B\|=O_{P,Q}(n^{-1/20})$ there. For the unweighted case the same norm bound holds after removing the constant singular vector by §1.

Finally the square of the absolute triple average with a single character weight is at most the second moment in $a$ of the inner $y$-average, by Cauchy. The latter is a pairing against $B$ of the two bounded tensor tests formed from $g,\bar g$ and $h,\bar h$, in probability units. In the unweighted case centre $g$ first, as its constant part gives the desired main term exactly. Its centred tensor has mean $O_Q(1/n)$ on independent pairs. This proves (1) by Fourier expansion. No independence of the tag from a full pair of coordinates is asserted.
