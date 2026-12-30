# A square lower bound with two singleton middles

[PROOF, provisional hand proof for priority independent audit] This is independent of box inverse theorems, additive approximation and the singleton inverse. It works directly with the actual projective law, with no bound on multiplicities. It also works in the separately conditioned one-diagonal finite test.

## 1. Statement

Use $A=(x,y)$, $D=(u,v)$, $B'=(u,y)$, $C'=(x,v)$ with $B(u,y)=B(x,v)$. Let $f$ be any real field on cells, $w$ a real field depending only on the diagonal mask and its actual letters. Both fields have absolute values at most one. Under the uniform projective law, with $b_*=\min_i b_i\to\infty$ and **arbitrary** lengths,
$$
  \mathbb E f(A)f(D)w(B')w(C')
     \ \ge\ \big(\mathbb E f(A)w(B')\big)^2-o(1)
     \ =\ (\mathbb E f)^2(\mathbb E w)^2-o(1).                    \tag{1}
$$
Under the conditioned uniform one-diagonal test with $a,L\to\infty$ the same conclusion holds, with **no** condition on $L/a$. In both cases there is a stronger conditional squared-norm formula below. Singleton information includes all letters on the entire diagonal set. The result does not allow the middle weights to read arbitrary off-diagonal entries.

## 2. Conditioning the types and the two outer symbols

Use [one diagonal §1](one-diagonal.md) for the local types. Fix the set $T$ of all-common sites and their common letters. Under the original law, on each remaining site $i$ the three mutually exclusive types $A,D,C$ have conditional probabilities $1/(b_i+1)$ each, independently across sites. Denote their respective sets by $I,J,K$. Thus the outer masks both equal $T\cup I$, and the two middle masks are $T\cup J,T\cup K$. Given $I$ as well, each site off $T\cup I$ goes to $J$ or $K$ with probability $1/b_i$ each, exclusively. In the one-diagonal test $T$ is empty and $I,J,K$ are three distinct uniform singleton sets sampled in order.

On $I$ take the two outer letters $t,t'$ uniform distinct at each site. On sites off $T\cup I$ put
$$
                   p=x+y,\qquad p'=u+v.
$$
Both are nonzero and are the actual outer symbols there. The conditional law given the sets is a product with these rules.

| Site | Symbols | Outer rows | Middle singleton letter |
| --- | --- | --- | --- |
| Ordinary ($O,J$ in the type table) | $p=p'$ uniform nonzero | $x$ uniform outside $0,p$, then $u$ uniform outside $0,p,x+p$ | none |
| In the set $J$ | $p,p'$ uniform distinct nonzero | $x=p',\ u=p+p'$ | $p+p'$ at $B'$ |
| In the set $K$ | $p,p'$ uniform distinct nonzero | $x=p+p',\ u=p$ | $p+p'$ at $C'$ |

The letter $J$ in the name of the ordinary independent type is unrelated to the index set $J$ for the second slot's diagonal. To verify the first row, write $y=x+p,v=u+p$. All four cells are off-diagonal exactly with the displayed exclusions, and all allowed triples have equal probability. For the other two rows substitute $y=u$ or $v=x$ into the table rule. In particular $p$ alone has the same product marginal for every $J,K$, and given $p$, the forced $x$ on $J\cup K$ has the ordinary product row marginal on those sites. The analogous statement holds for $p',u$.

For fixed $T$, common letters and $I$, let $P$ denote the product of nonzero spaces off $T\cup I$. For $p\in P$ write
$$
             g(p)=\mathbb E_{t,x} f(A).
$$
Here $t$ is uniform on $I$, $x$ has the ordinary product row law given $p$ off $T\cup I$, and the rest of $A$ is determined. For a possible $J$ write $w_J(z)$ for the value with singleton mask $T\cup J$ and letters the fixed common letters and $z$ on $J$.

## 3. Averaging the outer rows before the middle updates

Work conditional on $T$, its common letters and $I$. Throughout this section average over $J,K$ with their original conditional law. The middle weights depend only on $J,K,p,p'$ and the fixed data.

First replace $t,t'$ by independent uniform words at a cost at most $1/(b_*-1)$, by the centered norm of the unequal transition and tensorization. On ordinary positions the coupling from $x$ to $u$ excludes a single permuted letter among $b_i-1$ letters. Its centered norm is $1/(b_i-2)$ by subtracting that permutation from the all-ones matrix. Conditional on $p,p'$ and the forced rows, replacing this coupling by independence costs at most $1/(b_*-2)$ on the product. These bounds apply to unit-bounded fields with arbitrary dependence across positions.

The first remaining row average conditional on $p$ and the forced $x$ on $J\cup K$ may now be replaced by $g(p)$ with mean absolute error at most $\sqrt q$, where
$$
          q=2/b_* \quad\text{or}\quad q=2/(L-1)
$$
in the two regimes respectively. Indeed, given $p$ the forced values have the usual row marginal at the indicated positions, and the set of forced positions has maximum inclusion probability at most $q$. The mean squared deviation is bounded by $q$ by expanding the row function in orthogonal tensor supports. Every nonempty support can be contained in the forced set with probability at most $q$. The argument uses the marginal before weighting and is valid by dropping the other bounded factors in the absolute error. Apply the same estimate to the other field. Thus the original conditional integral differs by at most
$$
                e_0=1/(b_*-1)+1/(b_*-2)+2\sqrt q                 \tag{2}
$$
from the average with the two outer fields replaced by $g(p),g(p')$, using $b_*=a$ in the second regime. The corresponding two-field integral with $f(A),w(B')$ costs at most $\sqrt q$ for the replacement by $g(p),w(B')$.

## 4. A square on the actual punctured spaces

For any possible $J$ define on $L^2(P)$
$$
        (R_J h)(p)=\mathbb E_{\tilde p}
                    w_J(p_J+\tilde p_J)h(\tilde p),
$$
where $\tilde p$ agrees with $p$ off $J$ and each updated letter is independently uniform nonzero distinct from the original one. This is a self-adjoint contraction by symmetry of both the transition and the weight. No sign hypothesis on $w$ is required.

For disjoint $J,K$ the two updates commute and their composition has exactly the two middle weights in §2. Hence the conditional average after the replacements is
$$
         \mathbb E_{J,K}\langle R_J g,R_K g\rangle .
$$
At a single site off $T\cup I$ the centered correlation of the two exclusive mask bits with marginal $1/b_i$ is $-1/(b_i-1)$. The product conditional expectation therefore has centered norm at most $1/(b_*-1)$. In the one-diagonal test the unequal-index transition has centered norm $1/(L-2)$. These scalar bounds extend to the Hilbert-valued fields $R_Jg$ by summing in an orthonormal basis. In particular
$$
 \left|\mathbb E_{J,K}\langle R_J g,R_K g\rangle
            -\left\|\mathbb E_J R_J g\right\|_2^2\right|
         \le e_1,\qquad
 e_1=1/(b_*-1)\ \text{or}\ 1/(L-2).                              \tag{3}
$$
Only the vector pairing is compared with independent masks. There is no claim of small total variation between the mask laws, and no use of commuting updates for intersecting sets.

The squared norm is at least the square of the constant coefficient $\mathbb E_J\langle g,R_J 1\rangle$. This coefficient is exactly the replaced two-field average of §3. Averaging over the conditioning and using Jensen proves the first inequality of (1) with error at most $e_0+e_1+2\sqrt q$.

## 5. The two-field marginal

In the original law $A$ and $B'$ have independent rows given their common column $y$. Given $y$, the diagonal set $J_0$ of $B'$ has independent inclusion probabilities $1/b_i$ and its letters are $y_{J_0}$. Thus $\mathbb E(w(B')\mid y)$ differs from its mean in $L^2$ norm by at most $1/\sqrt{b_*}$. By duality, test against a centered unit vector of $y$ and project it onto the positions $J_0$, using the same support bound as in §3. This proves the second assertion of (1) with additional error at most $2/\sqrt{b_*}$.

In the one-diagonal test the two masks necessarily differ. After the row replacement, the mean of $w_J(p_J+\tilde p_J)$ given $p$ differs in $L^2(P)$ from $\mathbb E_z w_J(z)$ by at most $1/(a-1)$, since the argument is uniform nonzero outside $p_J$ at the singleton site. Thus the two-field mean is within $\sqrt q+1/(a-1)$ of the average of the two mask means at distinct uniform indices. The latter differs from the product of the means by at most $1/(L-1)$ by the unequal-index transition. This proves (1).

## 6. Only a centered middle obstruction is needed

For a Boolean mark $F$ of density $\delta$, let $m$ be its conditional mean given the full singleton data of a cell. In both regimes, (1) gives
$$
           \mathbb E F(A)F(D)m(B')m(C')\ge\delta^4-o(1).
$$
If the actual four-hit probability is at most $\delta^4-\epsilon$, for fixed $\epsilon>0$, telescoping just the two middle factors gives a correlation of magnitude at least $\epsilon/2-o(1)$ with $F-m$ in one middle slot. This statement has no external dependency.

In the regimes of [common unaries §1](common-unaries.md), this forces a correlation bounded below with **one** test (1) there, using three common unary factors, one common bilinear sign and only private linear characters and a scalar. This last phase description uses the cited external inverse theorem. One does not need the outer-slot version to obtain it. In particular there is no need to approximate the common-symbol factor by a mask-dependent family in this density application.

