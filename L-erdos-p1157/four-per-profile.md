# At most four representatives per unsigned profile

[PROOF, provisional hand proof] In every finite real system of [shadow frames §§3–5](shadow-frames.md), on any part, an unsigned type as defined in [frame probes §2](frame-probes.md) has at most four representatives modulo overall sign. They have **equal marginal mass** within the type. At three or more they are mutually orthogonal. Four occurs for the constant-cut equality systems, and two occurs already in the connected examples of [frame examples](frame-examples.md). No classification of all finite systems is required.

Consequently each test on one fixed reference type in the proof of [frame probes](frame-probes.md) needs only two binary coordinates, regardless of the total rank. For three or four representatives numbered from one, take the pair coordinates $\{1,2\},\{1,3\}$. For two take the single coordinate constructed there. Pad with zeros if necessary.

## 1. Common readings

Use symmetrized finite supports. Across different parts a nonzero dot product gives a supported triple by (5) there. For $\langle u,v\rangle>0$, the vector $w=u-v$ lies on the third part and
$$
          0<\langle u,v\rangle<\min(\|u\|^2,\|v\|^2).            \tag{1}
$$
This is strict by positive mass and the actual sign law. In particular different parts cannot contain the same vector up to sign.

Let $u_1,\ldots,u_m$ be the row representatives of one type, with common squared norm $a$ by isotropy. Choose any $v$ on the second part meeting this type, and orient the rows so $\langle u_i,v\rangle=t>0$. Put $s=a-t$, $b=\|v\|^2$. The vectors $w_i=u_i-v$ belong to the third part. The mass identity (8) in the frame note gives
$$
                \frac{p_{u_i}}{p_v}=\frac{b-t}{s} .               \tag{2}
$$
Indeed equate the probabilities of the pairs $(u_i,w_i)$ and $(v,w_i)$. Thus the row masses agree. For $i\ne j$ we have $\langle u_i,w_j\rangle=-s$, as the other possibility would give $\langle u_i,u_j\rangle=a$. Hence $\langle u_i,u_j\rangle=t-s$.

Suppose $m\ge3$. Then $u_2+w_1$ is in the second part since $\langle u_2,w_1\rangle=-s$. Its scalar products with $u_1,u_3$ are $t,t-2s$. Their absolute values agree, forcing $t=s=a/2$. This gives orthogonality. The argument holds for every $v$ meeting the type and also in the other order.

## 2. Sign flips

Use the orthogonal axes $u_i$ as a basis of their span $L$. Call a vector in either of the other parts active if its projection to $L$ is nonzero. Its coefficients in this basis are then all $\pm1/2$. For any active vector, reversing any one of these coefficients, keeping all other components including $L^\perp$ unchanged, puts it in the opposite part. This follows by completion with the appropriately oriented $u_i$ and an overall negation. Any sequence of flips is possible. Even numbers stay on the original part.

In fact every active vector has squared norm $b\le3a/2$. For otherwise orient the axes to make all its coefficients $+1/2$, and call the vector $v$. Its three-flip image $v-u_1-u_2-u_3$ has positive dot product with it. Consequently $x=u_1+u_2+u_3$ belongs to the row part. Now $x$ has negative dot product with $v-u_1-u_2$ in the second part. Their sum has coefficient $3/2$ at axis 3, impossible for a vector in the third part.

## 3. Projection counts

Consider any supported triple, oriented so $x=v+w$, with the row $x$ **arbitrary**. If both $v,w$ are active, the projection of $x$ has coefficients in $\{0,1,-1\}$. Suppose $h$ coefficients are nonzero. Orient the axes so $v$ has coefficients $1/2$ and the $h$ nonzero coefficients of $x$ are one.

If $h\ge3$, flip two of those $h$ coordinates of $v$ to obtain $v'$ on the same part. Then $\langle x,v'\rangle=\langle x,v\rangle-2a<0$ by (1) and §2. The sum $x+v'$ has coefficient $3/2$ at an unflipped nonzero coordinate, impossible. If $h=2$, flip one of the two and one outside. Now $\langle x,v'\rangle$ must vanish since either $x+v'$ or $x-v'$ would have some coefficient $3/2$. Thus $\langle x,v\rangle=a$. Applying the same reasoning to $w$ gives $\langle x,w\rangle=a$, so $\|x\|^2=2a$ and $x$ lies entirely in $L$. Flipping both nonzero coordinates of $v$ now gives $-w$ in the wrong part, again impossible. We have proved $h\le1$.

If $m\ge4$, a triple with just one active vector, say $v$, is impossible. Indeed $x$ has the same projection as $v$. Flip two coordinates of $v$ to get $v'$ as before. If $\langle x,v'\rangle$ is nonzero, one of $x\pm v'$ must be in the third part, impossible because both have some nonzero integral coefficient. Hence $\langle x,v\rangle=a$. To see why this is impossible, flip **three** coordinates of $v$ to get $v''$ in the third part. Now $\langle x,v''\rangle=-a/2$ and $x+v''$ has a nonzero integral coefficient at an unflipped coordinate.

For $m\ge4$, in a uniform actual triple the squared projection of $x$ to $L$ is thus at most $a$ times the indicator that $v$ is active. The latter event has probability $1/a$ by the marginal equation $2\mathbb E|\langle u_1,v\rangle|=1$. Isotropy on the row part gives
$$
                m/4=\mathbb E\|\operatorname{proj}_L x\|^2\le1 .
$$
This proves the claim. In particular when $m=4$ the two active events coincide almost surely, and each incident row has exactly one nonzero projection coefficient.

## 4. No type of size three below relative pair density two

Suppose that the maximum cross dot magnitude $T$ is strictly less than one. The absolute dot product of two distinct representatives modulo sign on the **same** part is at most $T$ as well. If it were larger, orient the two with positive dot product and use the iterated translation in [frame gap §2](frame-gap.md). The translation proof uses only the cross cap, irrespective of its value.

Take three representatives of one unsigned type. Normalize vector units so that their squared length $a$ becomes one, scaling all vectors by $1/\sqrt a$. The new cross and same-part caps are at most $T/a<1$ by $a\ge1$. Write $e_1,e_2,e_3$ for these three axes. On the active second part orient each vector to have an even number of negative projection signs, and on the active third part an odd number. There is a common nonempty list $D$ of residuals in $L^\perp$, with all four permitted projection patterns at every residual on each part. This follows by the sign flips, using odd dimension so the orientation choice is unique.

A supported triple $x=v+w$ cannot have just one active vector on the last two parts. Otherwise, say $v$ is active. Flipping two of its signs gives $v'$ in the same part with $x\cdot v'=x\cdot v-1<0$. The required sum $x+v'$ has a nonzero integral projection coefficient, impossible.

For $d,f\in D$, take $v,w$ with these residuals and with projection signs differing at just one coordinate $i$. Their dot product is $1/4+d\cdot f$. If $d\cdot f\le-1/4$, use instead the pair with opposite projection patterns. Its dot product is $-3/4+d\cdot f\le-1$, impossible. Thus $v-w$ is in the first part, with projection $\pm e_i$ and residual $d-f$. Its absolute dot with $e_i$ is one, forcing it to be that same representative modulo sign. This shows $D=\{d\}$.

All inactive second- and third-part vectors are orthogonal to $d$, since no mixed triple exists. Also $d\ne0$, since otherwise a vector and its opposite on the two parts would violate strict completion. The active mass is $1/a$ by the original marginal equation, and the scaled second moment on the $d$ direction is $1/(4a)$. Hence $\|d\|^2=1/4$. The pair of opposite projection patterns now has negative dot product and yields $2d$ on the first part. Its absolute readings are $1/2$ at all active vectors and zero elsewhere, identical to the three original profiles. This supplies a fourth representative.

Combining with [four profile components §3](four-profile-components.md), at $T<1$ every nonconstant system has at most **two** representatives in each unsigned type. The binary coding in [frame probes](frame-probes.md) then uses at most one bit per test inside each reference type.
