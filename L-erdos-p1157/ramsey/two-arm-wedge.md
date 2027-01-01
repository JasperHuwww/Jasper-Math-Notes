# A strict improvement at the two-point spectral threshold

[Provisional hand proof for independent review.] Write
$$
       T f(x,y)=\mathbb E_{s\in G} f(xs,ys^{-1})
$$
on the square of a finite group, with uniform probability throughout. This is the operator of [crossed name mixing §2](crossed-name-mixing.md) after inverting the second coordinate. The mean includes the identity step. For a mark $p:G^2\to[0,1]$ of mean $\delta$ put $q=\langle p,Tp\rangle$. The spectral bound $q\ge\delta(3\delta-1)/2$ is not sharp near $1/3$. The improvement below is uniform in the group. It is for **two opposite tests**. A four-position consequence needs the ordinary count hypothesis in crossed name mixing.

## 1. The bottom eigenspace has zero third moment

Use the unitary complex irreducible representations of $G$. On the right indices of the coefficient functions of $\pi(x)\otimes\rho(y)$, $T$ acts by
$$
             \mathbb E_s\pi(s)\otimes\rho(s^{-1}).
$$
By Schur orthogonality the result is zero for inequivalent representations. In matched bases for equivalent representations of dimension $d$ it is the flip divided by $d$. Thus $T$ is self-adjoint and the only possible eigenvalue below $-1/3$ is $-1/2$. Let $P$ denote its spectral projection, zero when absent. A spanning set for its range consists of
$$
        (x,y)\mapsto \ell\big((\pi(x)\otimes\pi(y))\,e\big),
               \qquad e\in\wedge^2\mathbb C^2,                   \tag{1}
$$
where $\pi$ is irreducible of degree two and $\ell$ is an arbitrary linear functional.

**Multiplicity lemma.** For three irreducibles $\pi,\rho,\sigma$ of degree two the invariant space in $\pi\otimes\rho\otimes\sigma$ has dimension at most one.

Otherwise $\pi\otimes\rho$ would be two copies of $\sigma^*$ by dimensions. Write $\chi_\pi$ for the character. Since $|\chi_\pi|\le2$ and $\mathbb E|\chi_\pi|^2=1$,
$$
       4=\mathbb E|\chi_\pi|^2|\chi_\rho|^2
             \le\big(\mathbb E|\chi_\pi|^4\mathbb E|\chi_\rho|^4\big)^{1/2}
             \le4.
$$
Equality gives $|\chi_\pi|=|\chi_\rho|\in\{0,2\}$ pointwise. The common support $H$ is the scalar preimage for each representation and has index four. Their projective images are therefore both $G/H$, necessarily the Klein four group, since cyclic projective image would make the actual image abelian. For each representation all commutators are scalars with determinant one, hence signs. They give a nontrivial alternating bicharacter on $G/H$ by centrality, nontriviality following from irreducibility. There is only one nontrivial such sign pairing on the Klein group since it is determined on one basis pair. The two commutator signs thus cancel in the tensor product. Its image is abelian, contradicting the two degree-two constituents.

For three spanning functions (1), regroup the tensor factors so the three $x$ factors precede the three $y$ factors. The tensor product of the three alternating vectors changes sign upon exchanging these two groups of factors. Independent averaging in $x,y$ projects both groups onto the **same** invariant line or zero, by the lemma. Its tensor square contains no alternating vector. Consequently
$$
              \mathbb E W_1 W_2 W_3=0\qquad (P W_i=W_i).          \tag{2}
$$
No complex conjugation is needed for this identity. In particular it holds for the real projection $W=Pp$.

## 2. A dimension-free tail estimate

Suppose first $p$ is an indicator. Write $f=p-\delta$, $W=Pp$, $Z=f-W$, $\eta^2=\mathbb E Z^2$. The spectral gap gives
$$
   q-\delta(3\delta-1)/2=\langle Z,(T+I/2)Z\rangle
                                           \ge\eta^2/6.          \tag{3}
$$
The cubic identity cannot simply be passed through a small square-mean error on spaces of growing size. For an elementary bound let $P_1$ be projection onto eigenvalue one. It is a Markov operator because $T^j\to P_1$ in this finite space. Put
$$
       B=I/2-T+P_1/2,\qquad V_j=(-2T)^j Bp,\qquad j\ge0.
$$
We have $|V_j|\le2^j$ since both $p/2+P_1p/2$ and $Tp$ lie in $[0,1]$. The polynomial keeps the bottom component, kills the eigenvalues $1,1/2$ and has absolute multiplier at most $(5/6)(2/3)^j$ on the rest. Hence
$$
 \mathbb E(-W-1)_+^3
 = 3\int_1^\infty \mathbb E(-W-t)_+^2\,dt
 \le 3\sum_{j\ge0}2^j\|W-V_j\|_2^2
 \le \frac{75}4 \eta^2.                                          \tag{4}
$$
For real $z$ and $a\ge0$, $z^2(z-3a)\le(z-a)_+^3$. Use $z=Z$, $a=1+f$ in the cubic expansion to get
$$
      f^3-W^3\le3 f^2 Z +3Z^2+(-W-1)_+^3 .
$$
Now $f^2=(1-2\delta)f+\delta(1-\delta)$, $\mathbb EZ=0$ and $\mathbb E fZ=\eta^2$. By (2)–(4),
$$
 \delta(1-\delta)(1-2\delta)
     \le (99/4-6\delta)\,\eta^2
     \le 6(99/4-6\delta)\big(q-\delta(3\delta-1)/2\big).          \tag{5}
$$
This already gives a strict improvement, even before optimizing the cutoff.

The resulting scalar inequality between $q$ and $\delta$ extends to fractional $p$. Replace $G$ by $G\times C_N$ and independently mark each pair with its prescribed probability from the two original coordinates. Its random density tends to $\delta$ in square mean and the expected correlation differs from $q$ by at most $1/(|G|N)$ from the identity step. Take expectations in the continuous lower bound for $q$ and then let $N$ grow. This argument also transfers any continuous scalar bound below and density-threshold bounds with a strict margin on the density.


## 3. Stronger product identity without tails

The next proof supersedes §§1–2 except for the description (1). For $W_i$ in the bottom space we have
$$
     W_1 W_2\ \in\ \bigoplus_{\lambda\in\{1,1/2,1/3,1/4\}}
                                        \ker(T-\lambda I).        \tag{6}
$$
In particular there is no zero component. To prove this take two generators from (1), on spaces $U,V$ of dimension two with representations $\pi,\rho$. After regrouping the tensor factors the representation on each input is $R=\pi\otimes\rho$ on $D=U\otimes V$. The right vector in $D\otimes D$ is, up to scale, the inverse tensor of a nondegenerate **symmetric** bilinear form
$$
                    b=\omega_U\otimes\omega_V ,
$$
where each $\omega$ is a nonzero alternating form. Indeed the inverse matrix of a two-dimensional alternating form is proportional to the alternating tensor, and regrouping does not change the order within either pair.

The transpose relative to $\omega_U$ on $\operatorname{End}(U)$ is $M\mapsto(\operatorname{tr}M)I-M$. It fixes scalars and negates the traceless component. The same holds for $V$. In $\operatorname{End}(D)=\operatorname{End}(U)\otimes\operatorname{End}(V)$, the scalar and traceless splittings in both factors are invariant under conjugation by $R$. The two mixed spaces have no invariant vectors, by Schur's lemma for the underlying irreducible on the side carrying a traceless endomorphism. Therefore **every** intertwiner of $R$ equals its transpose relative to $b$. This transpose is bilinear, with no complex conjugation.

Decompose $D$ orthogonally into irreducible summands for the unitary action. Each of the orthogonal projections commutes with $R$ and hence is self-transpose for $b$. Distinct summands are thus $b$-orthogonal, and the restrictions are nondegenerate. In particular the inverse tensor of $b$ is a sum of symmetric tensors, each in the tensor square of one summand. On a summand of dimension $d$ the averaged two-point action is the flip divided by $d$, so it acts by $+1/d$ on this tensor. This proves (6) by linearity, and also gives (2) directly. Nothing about the number of degree-two representations entered the argument.

## 4. A quantitative two-point inequality

For every finite group and every $p:G^2\to[0,1]$,
$$
        \boxed{\quad q\ \ge\
           \frac{465}{1000}\left(\delta-\frac{3253}{10000}\right)
                    +\frac1{100000}.\quad}                        \tag{7}
$$
In particular the lower bound is uniform at density $0.3253$. This is an improvement for two tests. We make no optimality claim.

First take $p$ Boolean and work separately on the connected components of the undirected walk $T$, with the uniform laws on the components. In each component use its own $\delta$. Both the spectrum and (6) hold there since functions and eigenvectors may be extended by zero to the other components. $P_1$ is now the projection onto the constants. Keep $f,W,Z$ from §2. By (6), the self-adjoint operator
$$
       J=\frac{I-9T+26T^2-24T^3}{15}+\frac25 P_1,\qquad H=I-J
$$
satisfies $J(W^2)=J1=0$ and $JW=W$. The cubic numerator factors as $(1-2t)(1-3t)(1-4t)$. On the spectrum the multiplier of $J$ lies in $[0,1]$, with $J(-1/3)=14/27$. These statements follow by substitution at $1,\pm1/2,\pm1/3$ and by the three factors on $[-1/4,1/4]$.

Write $V=Jp=f-HZ$. Since all powers of $T$ are Markov operators,
$$
                V\ge -11/5+2\delta/5.
$$
Expanding $0=\mathbb E W^2 V=\mathbb E(f-Z)^2(f-HZ)$ and using the Boolean identity for $f^2$ gives the exact equality
$$
  \delta(1-\delta)(1-2\delta)
     = 2(1-2\delta)\|Z\|_2^2
       + \mathbb E(1-2p) Z HZ-\mathbb E V Z^2 .                   \tag{8}
$$
Here products such as $Z HZ$ mean the pointwise product of $Z$ and $HZ$. In obtaining (8) one uses $\mathbb E fHZ=\mathbb E ZHZ$ since $HW=0$.

For $\delta\le1/2$ put $a=13/27$ and $D=21/5-22\delta/5\ge2$. The right side of (8) is at most
$$
         (D+a/2)\|Z\|_2^2+\|HZ\|_2^2/(2a)
               \ \le\ 6(D+a)\langle Z,(T+I/2)Z\rangle .
$$
For the first inequality apply $2|uv|\le a u^2+v^2/a$. At $-1/3$ the second is exact since $H(-1/3)=a$. Everywhere else on $Z$ we have $\lambda\ge-1/4$ and $D+a/2+1/(2a)\le 3(D+a)/2$. Therefore
$$
 q\ge \frac{\delta(3\delta-1)}2+
       \frac{\delta(1-\delta)(1-2\delta)}{6(21/5-22\delta/5+13/27)}
                   \qquad(0\le\delta\le1/2).                      \tag{9}
$$

To see (7), with $t=\delta-3253/10000$ multiply the difference between the right sides of (9) and (7) by the positive denominator of the last fraction in (9). The resulting cubic is
$$
 \frac{187895443}{3750000000000}
 -\frac{641771}{1125000000}t
 +t^2\left(\frac{1046831}{37500}-\frac{188}5 t\right).
$$
The parentheses are at least $21$, and the quadratic lower bound has negative discriminant. For $\delta\ge1/2$ the first term of (9) alone suffices by (3), comparing values and derivatives at $1/2$. Average the **affine** bound (7) over the components and pass to fractional marks as in §2. We need not average a nonlinear bound by substituting the global density.

## 5. Physical consequence

For a balanced exact group lift in [crossed name mixing §1](crossed-name-mixing.md) with the actual mark of density $\delta$, each prescribed pivot has
$$
        Q/n^3 \ge
          \delta^2\left[\frac{465}{1000}(\delta-0.3253)
                               +0.00001\right]-b_* .              \tag{10}
$$
In particular $\delta\ge0.3253$ and $\epsilon=o(1)$ there suffice for cubic supersaturation on **every** finite group sequence. The same conclusion holds when $\epsilon$ is at most a sufficiently small positive absolute constant. For a three-colouring of a full balanced lift it suffices to have this small excess on a largest colour. Applying (7) at the base is valid because the physical block fractions are in $[0,1]$ and have the same mean. This does not give a four-test theorem for arbitrary group marks without the count hypothesis.

## 6. Scope of the checks

[Finite checker](check_two_arm_wedge.py) tests 13 group tables, including the quaternion group, $\mathrm{SL}_2(3)$ and $S_3\times S_3$. It computes a scaled column of $P$ by polynomial filtering and uses left translation to check the product annihilator on 970 pairs of columns up to joint translation in components with a nonzero bottom space. It also checks sampled indicators and the rational scalar coefficients.

[Lean scalar checks](TwoArmWedge.lean) passed locally on Lean 4.36.0 with Mathlib. In the namespace Ramsey.TwoArm the declarations pointCost, spectralCost, polynomial, affine and third use only propext, Classical.choice and Quot.sound. These cover the scalar estimates leading from (8) to the line and its value at one third. The representation theory, operator steps, averaging, random rounding and physical comparison remain hand proofs. At $\delta\ge1/3$ the line gives $q\ge7491/2000000$ and hence $Q/n^3\ge7491/18000000-b_*$.


**Update.** [Adjacent three-step samples](seven-coupling.md) further lower the threshold to $0.3225$. Take the maximum of the two lower bounds, since (7) retains the larger margin at one third.

