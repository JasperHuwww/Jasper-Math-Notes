# Two spectral tests on the same physical label

[PROOF, provisional hand proof] This is a separate necessary condition in the low-count branch of [transported rank](transported-rank.md). It couples the two endpoint transitions, the seven-slot targets and the true matching at the label. It does not require the fourth-entry test or a model of the table by names.

## 1. Two operators

Use the raw tests, $v=\Delta+S_0+S_1$ and $u=S_2+S_*$ there. Add the unshifted seven-slot test
$$
          S_7=n^{-5}\sum_{x,y,z}G_7(x,y,z) F(x,y)G(x,z)H(y,z).
$$
Use $A=J^X/n^4$, $B=J^Y/n^4$ and $C=J^Z/n^4$. These are symmetric positive semidefinite substochastic matrices. At each $z$ put $P_z(x,y)=G_7(x,y,z)/n^3$, with both sums at most one by the two-coordinate bound. For $\xi=\pm1$ define the real symmetric positive semidefinite operator $L_z^\xi$ on the ordinary Euclidean space indexed by the disjoint union of $X,Y$ by
$$
\begin{split}
 \langle b,L_z^\xi b\rangle={}&
  \tfrac12\sum_{x,s}A(x,s)(b_x-b_s)^2
 +\tfrac12\sum_{y,t}B(y,t)(b_y-b_t)^2\\
 &+\sum_{x,y}P_z(x,y)(b_x-b_y)^2
 +\sum_{x,y}T(x,y,z)(b_x-\xi b_y)^2 .
\end{split}                                                       \tag{1}
$$
Only the last term changes. In the negative test this charges equality at the actual entry, while the punctured-cube term still charges disagreement.

For any fixed $0<\epsilon<1$, when $v+u+S_7$ is sufficiently small depending on $\epsilon$, on at least $(1-\epsilon)n$ labels **both** operators have at least $c_\epsilon/v$ eigenvalues at most
$$
                         C_\epsilon(\sqrt v+u+S_7).               \tag{2}
$$
This is a numerical condition on each original label, without aligning its eigenvectors with those on any other label. At small errors $v>0$ by [transported rank (1)](transported-rank.md).

## 2. Coupled signs

Use a uniform $z$ and raw weight $C(z,z')$ on $z'$. Write $m_z=\sum_{z'}C(z,z')\le1$. By [transported overlap §4](transported-overlap.md), $m_z$ is bounded below by an absolute positive constant outside $O(\sqrt v)n$ labels. Set
$$
         b_x=g(x,z)g(x,z'),\qquad b_y=h(y,z)h(y,z') .
$$
Here $g,h$ are the signs on $XZ,YZ$. We claim that the mean energy (1) at $\xi=-1$ on $b/\sqrt{2n}$ is $O(\sqrt v+u+S_7)$ in the raw law.

The two within-part errors are exactly of the four-corner form (up to an absolute factor), hence $O(\sqrt v+u)$ by [transported overlap §2](transported-overlap.md) on rotating the axes. On the true matching, $g(x,z)=h(y,z)=1$ and $g(x,z')=-h(y,z')$ fails on mass $O(v)$ by the zero-move opposite-sign test at $Z$. On the punctured term use the two requirements
$$
                f(x,y)g(x,z)h(y,z)=-1,\qquad
                f(x,y)g(x,z')h(y,z')=-1.                          \tag{3}
$$
For the second, the measure is exactly the rotated fifteen-slot experiment, including the $1/n$ for $z$ and $1/n$ from the energy normalization. Its error costs $O(\sqrt v+S_*)$. For the first we may drop the $z'$ sample since $m_z\le1$. Expand the unshifted success $S_7$. Every first- and second-order term costs $O(\sqrt v)$ by averaging a variable occurring only once as output of a closed page, using the zero-step degree bound and injectivity of the opposite path. Thus its error costs $O(\sqrt v+S_7)$. Together (3) force $b_x=b_y$. This proves the claimed energy bound.

Restrict to the labels with the fixed lower bound on $m_z$ and draw $z'$ with probabilities $C(z,z')/m_z$. This costs a bounded factor. For the positive test multiply the signs pointwise from two independent such draws at the same $z$. Failure at any term costs at most the sum of the two separate errors, since the two opposite requirements at a true entry now give equality.

## 3. Multiplicity by a covariance estimate

Let $R_z$ be the second moment matrix of the conditional unit vector of §2 on a retained label. It has trace one. We claim
$$
               \frac1n\sum_{z\ {\rm retained}}\operatorname{tr}R_z^2
                         \ll v .                                 \tag{4}
$$
Indeed the trace is the mean squared inner product between two independent vectors. This is at most the mean of the corresponding squares on $X$ and $Y$ separately, normalized on each part. In the $X$ term the factors at $z$ cancel. Expanding the square and dropping the restriction **before** expansion, at bounded cost for the denominators, leaves the upper bound up to that factor
$$
             \mathbb E_{x,s}\frac1n r_{xs}^{\mathsf T} C^2 r_{xs},
                    \qquad r_{xs}(a)=g(x,a)g(s,a).
$$
Since $0\le C\le I$ in operator order, replace $C^2$ by $C$ from above. The result is the mean of the nonnegative signed-row array in [transported rank §2](transported-rank.md), now on $XZ$. Its bound is $O(v)$. The $Y$ term uses $YZ$. For the two-draw sign product the entry of its second moment matrix at indices $i,j$ is $2n(R_z(i,j))^2$. Its absolute value is at most $|R_z(i,j)|$, giving (4) for that test as well.

By Markov discard at most $\epsilon n$ labels in total so the two conditional mean energies and two squared traces satisfy the indicated bounds with constants depending on $\epsilon$. For either test write $R$ for the second moment matrix and $P$ for the spectral projection in (2). Take $C_\epsilon$ large enough that $\operatorname{tr}PR\ge1/2$ by the energy bound, since $L_z^\xi$ is positive semidefinite. Then $\operatorname{rank}P\ge1/(4\operatorname{tr}R^2)$ by Cauchy. This proves §1.

Finally $S_7\le K/n+\sqrt{(D_7-1)U_7/n^3}$ by closing the actual targets and applying Cauchy to the others. Thus under $\Delta=o(1)$, $K=o(n)$ and $U_{15}=o(n^3/K)$ the count of small eigenvalues diverges for nearly all labels, with thresholds tending to zero. The same holds at the other two orientations. In particular a bounded multiplicity near zero in even one of the two tests on a fixed positive fraction of labels excludes this regime. There is no proof that an arbitrary sequence must have that spectral property.
