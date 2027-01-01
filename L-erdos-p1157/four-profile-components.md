# Classification of a component carrying four representatives of one type

[PROOF, provisional hand proof] This note concerns the limiting systems in [shadow frames](shadow-frames.md), with real signs. Suppose one unsigned type on the first part has four representatives modulo overall sign. The entire connected component of the cross-part incidence graph containing them has only four possible forms. This need not describe components with at most three representatives per type.

## 1. Splitting off the component

Use [four per profile §§1–3](four-per-profile.md). With $u_i$ the four representatives of squared length $a$ and $L$ their span, the active second and third parts have equal mass $1/a$, occur together, and have projections with coefficients $\pm1/2$ on the $u_i$. The incident first-part vectors have projection $\pm u_i$ for some $i$. All other triples have all three projections zero. Thus this set of triples is closed under all cross incidences. It forms one component since every active vector on either other part meets all four $u_i$. Different components span orthogonal subspaces, even on the same part since every vector is a signed sum of two vectors on the other parts.

Rescale the component to unit mass on each part and divide all vectors by $\sqrt a$. The normalization of the pair law, isotropy on its span and completion rules stay valid. Write $e_i$ for the four bare unit vectors. Use $p_x$ for the new class masses. Recall that for any two incident classes
$$
     p_x(\|x\|^2-t)=p_y(\|y\|^2-t),\qquad t=|x\cdot y|.           \tag{1}
$$

The four projection signs, considered modulo simultaneous negation, have a parity. Opposite parts can interact only across opposite parities, because a supported sum has precisely one nonzero projection coefficient. If there were a second-part and a third-part vector of the same parity they would be orthogonal. Flipping two projection signs of the first stays on its part, and the dot product cannot stay zero under every such operation. Indeed at least two of the four coordinate products have the same sign. Hence after choosing axis orientations all second-part signs are even and all third-part signs are odd.

## 2. Residual lists

Every second-part vector, including both orientations, is of the form
$$
                  (\epsilon_1,\epsilon_2,\epsilon_3,\epsilon_4)/2+d,
              \qquad d\in D\subset L^\perp .
$$
Here each of the eight even sign choices occurs with each $d$, by the two-flip rule. The third part uses the eight odd choices with the same $D$ by a single flip. Therefore $D=-D$. We have $\|d\|^2\le1/2$ by §2 of the four-per-profile note. All the classes at a given residual have the same mass, including the opposite residual and the other part, by (1) with a bare axis. Denote the common mass at the bare axes by $p_0$. A class at residual $d$ on the other two parts has mass $p_0/(1+2\|d\|^2)$.

The first part, oriented to have positive projection, consists exactly of
$$
        e_i+z,\qquad z=d+f,\quad d,f\in D,\quad d\cdot f<1/2.    \tag{2}
$$
In fact the two projected vectors can agree at just the chosen coordinate and be opposite on the others, with dot product $-1/2$ in $L$. This proves sufficiency by completion and also necessity by the supported sum. For each such $z$ and $g\in D$ we have
$$
    |z\cdot g|\le1/2,\qquad
    z-g\in D\quad\text{if }z\cdot g>-1/2.                        \tag{3}
$$
For the first inequality compare with a second-part vector at $g$ whose projected sign at $i$ is opposite to the sign of the residual product. A larger absolute value would force a completion with coefficient $3/2$ in absolute value. For the second assertion take positive sign at $i$ and use the difference rule.

## 3. The four lists

Take nonzero $d,f$ with $0\le d\cdot f<1/2$ and $z=d+f$. Then
$$
                 \|d\|^2+d\cdot f=\|f\|^2+d\cdot f=1/2 .         \tag{4}
$$
Indeed $x=e_i+z$ has strictly larger squared length than the second-part vectors at $d$. Their masses are the same as each other, so (1) allows only one **nonzero** absolute dot product with $x$. The available readings are $1/2\pm z\cdot d$ in absolute value. As $z\cdot d>0$, (3) forces $z\cdot d=1/2$. Exchange $d,f$.

Take $f=d$ in (4) whenever possible. Every nonzero residual has squared length $1/4$ or $1/2$. Any two distinct unoriented nonzero directions can be oriented for (4), so they have equal lengths. At squared length $1/4$ there is only one direction by (4). It cannot coexist with zero, since (2) would give $z=d$ and (3) at $g=-d$ would give $2d\in D$.

At squared length $1/2$ different directions are orthogonal. If two occur, put $z=d+f$ for two orthogonal ones. No third direction or zero can occur since (3) would give a residual of squared norm at least one. A single such direction without zero is also impossible. It would leave only $z=0$ in (2), contradicting isotropy on the residual span.

Thus the entire table of choices is as follows. In it $d,f$ in the last line are perpendicular, the displayed cardinalities count representatives modulo overall sign, and the normalized maximum is taken over all three pairs.

| $D$ | squared nonzero residual | first-part residuals | class counts | rank | max absolute dot |
|---|---:|---|---|---:|---:|
| $\{0\}$ | — | $0$ | $4,4,4$ | 4 | $1/2$ |
| $\{\pm d\}$ | $1/4$ | $0,\pm2d$ | $12,8,8$ | 5 | 1 |
| $\{0,\pm d\}$ | $1/2$ | $0,\pm d$ | $12,12,12$ | 5 | 1 |
| $\{\pm d,\pm f\}$ | $1/2$ | $0,\pm d\pm f$ | $20,16,16$ | 6 | 1 |

The masses on each part are obtained by normalization. On the first part the mass ratio of a nonzero residual class to a bare class is respectively $1/6,1/2,1/4$ in the last three rows by (1). On the second and third parts use §2. These lists also suffice as finite systems. One direct finite verification is [the rational checker](code/check_codex_frame_gap.py). It tests isotropy, the marginal equations, strict completion, (1) and the maximum for every ordered cross pair. For each incident pair the unique signed completion has nonzero other readings since $0<t<\min(\|x\|^2,\|y\|^2)$. Equation (1) around the three sides makes the pair masses consistent, giving a joint law. This asserts realization as finite systems. Physical realization is addressed separately.

In particular if one type has four representatives and **all** cross dot products in the original system are strictly below one, the component is the first row and has mass $>1/2$. Distinct components would have to satisfy the same mass lower bound even without a four-element type, by the marginal equation at an arbitrary vector of that component. Thus in this case the whole system has constant unsigned kernels.
