# Replacing one copied coordinate in a triangle average

[PROOF, provisional hand proof for independent audit] All averages are probability averages. This lemma is intended for [one pivot on binary products](binary-pivot.md). The alphabet sizes can grow arbitrarily fast compared with the number of coordinates.

## 1. Statement

Let $U,Y,P$ be independent words with the same product law on $m$ finite alphabets. The law at each coordinate is arbitrary. Let $f(u,y),g(y,p),h(u,p)$ be real tests bounded by one in absolute value. For a word $p$, write $p[k:a]$ for replacing its $k$th coordinate by $a$. Let $k$ be a uniform index independent of the words, and let $P'$ be a fresh independent copy. Then as $m\to\infty$,
$$
\begin{split}
 &\mathbb E f(U,Y)g(Y,P[k:U_k])h(U,P[k:Y_k])\\
 &\hspace{12mm}=\mathbb E f(U,Y)g(Y,P)h(U,P[k:P'_k])+o(1).          \tag{1}
\end{split}
$$
The error is uniform over the laws and tests. The same holds for a uniformly random set of $r$ copied coordinates when $\lfloor m/r\rfloor\to\infty$, with simultaneous replacement on that set. Indeed first randomly partition into $\lfloor m/r\rfloor$ blocks of size $r$ and a remainder. Freeze the remainder and use one random block. Extra independent private variables or common random parameters may be frozen before applying (1), provided the displayed product law is unchanged.

## 2. Simultaneous conditional cut approximation

For any $\theta>0$ there is a bounded list $I$ of coordinates, of size bounded in terms of $\theta$ alone, and a decomposition
$$
       f=f_0+R,\qquad
       f_0=\sum_{\ell=1}^{D} c_\ell a_\ell(u,y_I)b_\ell(u_I,y)
$$
with $|f_0|\le1$, $|R|\le2$, all factors and coefficients bounded by one, and $D$ bounded in terms of $\theta$. For **every** $k$,
$$
       \mathbb E_{s,t}
          \|R\mid_{u_k=s,y_k=t}\|_{\rm cut}\le\theta.              \tag{2}
$$
The cut is the absolute supremum of integrals over rectangles on the remaining two words with their product law. Here $s,t$ are independent letters of their coordinate law.

Begin with the trivial partition and use conditional expectation as the approximant. If (2) fails, choose on each slice a witnessing rectangle and a sign. They give a single test $a(u,y_k)b(u_k,y)$ with correlation above $\theta$ with the current residual: put the sign into $a$ and use the indicator for $b$. Refine by both finite-valued factors. Orthogonal projection increases the squared norm of the approximant by more than $\theta^2$. There are at most $\theta^{-2}$ such steps. Take $I$ to be the selected coordinates and expand the last conditional expectation on the atoms of the partition. Each atom is the product of two indicated indicators, and there are at most $6^{\lceil\theta^{-2}\rceil}$ atoms.

## 3. First replacement

Compare the left side of (1) with
$$
                    \mathbb E f(U,Y)g(Y,P)h(U,P[k:Y_k]).           \tag{3}
$$
In the original expectation substitute an independent letter $P_k$ for $U_k$ in all factors and integrate the old $U_k$ out. Equivalently, conditional on $k,y,p$, the $u$-average against $g(y,p)$ now uses $u_k=p_k$. In (3) it uses a fresh $u_k$. Define $p^*=p[k:y_k]$. It suffices to bound the mean square of
$$
   \mathbb E_{u\mid u_k=p_k} f(u,y)h(u,p^*)-
                          \mathbb E_u f(u,y)h(u,p^*).              \tag{4}
$$
Since $p_k$ is independent of $y,p^*$, this is a variance.

For the residual $R$ in §2, discard the subtracted square of the mean. At fixed $s=p_k,t=y_k$, the remaining mean square is
$$
  \mathbb E_{y_{-k},p_{-k}}
     \left|\mathbb E_{u_{-k}} R_{s,t}(u_{-k},y_{-k})
                                   h_{s,t}(u_{-k},p_{-k})\right|^2 .
$$
This is at most $8\|R_{s,t}\|_{\rm cut}$. Indeed expand the square, freeze the second $u_{-k}$ and $p_{-k}$, and test the first residual by the bounded function of $u_{-k}$ from $h$ and the function of $y_{-k}$ from the second residual, bounded by two. Signed tests of unit bound cost a factor four. Thus the residual part of (4) has $L^2$ norm at most $\sqrt{8\theta}$.

Consider one product $a(u,y_I)b(u_I,y)$ and $k\notin I$. Condition inside both averages on $u_I$. By Jensen in this variable and the unit bound on $b$ the mean square is at most
$$
 \mathbb E_{u_I,y_I,p^*}
 \left\|\Pi_k\left(a((u_I,\cdot),y_I)
                           h((u_I,\cdot),p^*)\right)\right\|_2^2 . \tag{5}
$$
Here $\Pi_k$ on the remaining $u$-variables projects onto centered functions of $u_k$ alone. The key point is that $y_I,p^*$ have independent ordinary product laws for every $k\notin I$. Indeed $y_k$ is fresh relative to $y_I$ and replaces an independent letter of the same law. Hence the average of (5) with denominator $m$, over $k\notin I$, is at most $1/m$ by orthogonality. For $k\in I$ the variance is at most one. By the triangle inequality the total norm in (4) is at most
$$
                \sqrt{8\theta}+D\sqrt{(1+|I|)/m}.
$$
First take $m\to\infty$, then $\theta\downarrow0$. This proves the first replacement without controlling the alphabet sizes.

## 4. Second replacement

In (3) fix $u,p$. The test on $y$ is $f(u,y)g(y,p)$, independent of $k$. Replacing $y_k$ by a fresh letter in the last factor costs at most the $L^2$ norm of the projection of this test onto centered functions of $y_k$. The mean over $k$ is at most $m^{-1/2}$ by orthogonality. This proves (1).

The replacement leaves a **fresh pair** of letters at the chosen position on the right, with a common background at all other positions. It does not replace the pair by a common letter. For instance, in the uniform binary cube use $f=1$ and let $g,h$ be the parity signs of their last input. A common letter at the chosen position would give one, while both averages in (1) vanish.


## 5. Diffuse sets of copied coordinates

[PROOF, provisional] In (1) the set $K$ of copied coordinates may have **any** law independent of the words, if two independent draws intersect with probability $o(1)$. No uniformity of the cardinality or coordinate distribution is needed. Tests still cannot depend on the draw. To prove this take $m$ independent draws and use a uniformly random one. With probability $1-o(1)$ at each fixed $m$ they are disjoint by a union bound. Conditional on the sets in that event, freeze the outside variables and regard the $m$ sets as coordinates of a new product. An empty set can be represented by a one-point alphabet. Apply §1 and then let $m$ grow. If a further weight of absolute value at most one depends on $K$ alone, the result still holds by splitting it into positive and negative parts and tilting the law for each part of nonvanishing mass. Alternatively absorb the sign in the individual first- and second-replacement bounds in §§3–4 after taking absolute values separately at each coordinate.

The proof also gives
$$
 \mathbb E_K\left|\mathbb E_{U,Y,P} f g_{\rm copied} h_{\rm copied}
             -\mathbb E_{U,Y,P,P'}f g h_{\rm fresh}\right|=o(1),
$$
since a deterministic sign depending only on the chosen set realizes this absolute value. The statement concerns the conditional **integrals**, not the mean absolute difference of the pointwise products.


## 6. Uniformity for two arbitrary unit vectors

[PROOF, provisional, priority audit] In (1) and §5 it suffices to assume $|f|\le1$ and
$$
                     \|g(Y,P)\|_2,\ \|h(U,P)\|_2\le1.             \tag{6}
$$
This strengthens the statement to operator norm convergence. We compare the two ends of (1) directly. Each individual coordinate experiment has each of the two vector marginals unchanged, so any discarded set of indices costs at most twice its mass.

For a fixed $k$ write $s=U_k,t=Y_k$ and $z=P_{-k}$. In the copied integral the arguments of $g,h$ are respectively
$$
                 ((t,Y_{-k}),(s,z)),\quad ((s,U_{-k}),(t,z)),
$$
where the notation inserts the distinguished coordinate in its actual place. All $s,t,z,U_{-k},Y_{-k}$ are independent. In the fresh integral use two extra independent letters $s',t'$ instead of $s,t$ in the second word of each function, keeping the first words unchanged.

Use §2 with accuracy $\theta$. For a structured summand and $k\notin I$ freeze $u_I,y_I,p_I$. Absorb $a(u,y_I)$ into $h$ and $b(u_I,y)$ into $g$. For the resulting two tests there is no $f$ left. In the copied integral the averages in $Y_{-k},U_{-k}$ now separate. At each fixed second word $p$, replace the average in $Y_{-k}$ by the average in the whole remaining $Y$, with the frozen coordinates still fixed. Averaged over $k\notin I$, the squared error in $(s,t,z)$ is at most the conditional squared norm of the first test divided by $m-|I|$, by orthogonality of centered one-coordinate projections. Here $(s,z)$ is the full remaining second word and $t$ is independent of it. The analogous estimate for the second test uses $(t,z)$ and $s$. Thus the difference from the fresh integral is at most $2/\sqrt{m-|I|}$ times the product of conditional norms, by Cauchy. The average of their product over frozen data is at most one by (6). The $|I|$ excluded positions cost $2|I|/m$ per summand.

For the residual let
$$
                    B_k=\{(s,t):\|R_{s,t}\|_{\rm cut}>\sqrt\theta\}.
$$
Its probability is at most $\sqrt\theta$. On the good slices the residual operator norm is at most $(32\sqrt\theta)^{1/4}$, by the unconstrained four-corner integral and $|R|\le2$. Freeze all second-word data and use this norm against the two tests as functions of $Y_{-k},U_{-k}$. Cauchy in the frozen variables and $s,t$ costs at most one in each experiment. In particular no pointwise vector bound is needed there.

On the bad slices pay two for the residual. In the copied experiment the remaining absolute integral, before this factor two, is
$$
       \mathbb E_{s,t,z}1_{B_k}(s,t)\,
                 G_k(t;s,z)H_k(s;t,z),
$$
where $G_k$ is the average of $|g|$ over $Y_{-k}$ and $H_k$ the corresponding average of $|h|$. In the fresh experiment use $G_k(t;s',z)H_k(s;t',z)$. In both cases replace the averages by $G_0(p)=\mathbb E_Y|g(Y,p)|$ and $H_0(p)=\mathbb E_U|h(U,p)|$. This costs at most $2/\sqrt m$ in mean over $k$, again by orthogonality and Cauchy, dropping the event for these errors. After replacement the two factors depend respectively on $(s,z),(t,z)$ in the copied case. At fixed $z$ Cauchy in $s,t$ costs at most $\theta^{1/4}$ times the product of their conditional second norms, using independence of $s,t$. Averaging these products costs at most one. The fresh case has the same bound since its second words are independent of $s,t$. This step handles arbitrary concentration of the vectors on rare distinguished letters.

Now take $m\to\infty$ at fixed $\theta$, then $\theta\downarrow0$. This proves the strengthening. All bounds permit absolute differences of the two **integrals** averaged over the index. The extension to diffuse sets follows from §5 since the cost of intersecting draws is bounded by two and the average product of the norms after freezing outside variables is at most one. This last assertion uses Cauchy and the original marginal laws.

