# A coset test for bounded-dimensional coefficients

[PROOF, provisional hand proof] The following compactness lemma avoids any classification of finite linear groups.

## 1. Statement

Let $G$ vary over finite groups. Let $0\le w\le1$ with
$$
  \max_{\substack{N\triangleleft G,\ [G:N]\le b\\g\in G}}
           |\mathbb E (w-\lambda)1_{gN}|=o_b(1)                  \tag{1}
$$
for every fixed $b$, where $\lambda>0$ is fixed. Let $\pi$ be any unitary representation of dimension bounded by a fixed $D$. Let $P$ be any polynomial of bounded degree with bounded coefficients in the entries of $\pi(g)$ and their conjugates. Then
$$
        \mathbb E_g w(g)|P(\pi(g))|=o(1)
                  \quad\Longrightarrow\quad
        \mathbb E_g |P(\pi(g))|=o(1).                             \tag{2}
$$
The choice of representation and polynomial may depend on $w$. In (1) a fixed positive lower bound on each conditional weight for each fixed index bound would suffice.

## 2. Finite quotients in a compact limit

In a contrary sequence pass to a subsequence of constant dimension and converging polynomial coefficients. The images $K_n=\pi_n(G_n)$ converge in Hausdorff distance to a nonempty compact subgroup $K$ of the fixed unitary group. This uses compactness of closed nonempty subsets of a compact metric space, or successive finite nets. Closure under products and inverses passes by continuity. Pass also to weak limits of the image measures of uniform and of $w$ times uniform. Write these as $\mu,\nu$ on $K$. We have $0\le\nu\le\mu$ and $\mu$ is a probability invariant under left translation by every element of $K$, by approximating that element from $K_n$. In particular its support is all $K$.

Each continuous finite quotient $\phi:K\to D_0$ pulls back to homomorphisms on $K_n$ for large $n$. Indeed the fibres are compact, separated from one another, and a nearest point of $K$ to any member of $K_n$ determines a unique fibre. This assignment respects products since the product of two approximate representatives is still uniformly close to the product. It is onto by Hausdorff convergence. Composing with $\pi_n$ and using (1) gives
$$
                        \nu(\phi^{-1}(d))=\lambda/|D_0|
                         \qquad(d\in D_0).                       \tag{3}
$$
For the weak limit one can use a continuous function equal to the respective indicator on disjoint fixed neighbourhoods of the fibres.

## 3. Linear spans

Use the finite-dimensional real vector $v(g)$ of all monomials up to the fixed degree in the real and imaginary parts of the matrix entries, including the constant one. Left multiplication acts by invertible linear substitutions $v(ag)=T_a v(g)$, continuously in $a$. The limiting polynomial is a real-linear map $L$ on these vectors, allowing a two-dimensional output. The premise of (2) gives $Lv(g)=0$ for $\nu$-almost all $g$.

Take a linear subspace $V$ of minimum dimension with $\mu\{g:v(g)\in V\}>0$. All its translates have the same positive mass and any two distinct translates have null intersection in this measure by minimality. Thus there are finitely many distinct translates. They cover the orbit of $v(1)$ by transitivity. The action on this finite family is continuous since the action on the Grassmannian is continuous. Its kernel is open and normal. For each translate $W$, one coset of this kernel maps entirely into $W$ under $v$, by taking any $g$ with $v(g)\in W$. Thus $W$ has positive mass also under $\nu$, by (3). Since $\nu\le\mu$, the intersection $W\cap\ker L$ has positive mass for $\mu$. Minimality forces $W\subseteq\ker L$. This holds on every translate, giving $Lv=0$ on $K$ and contradicting failure of (2).

The proof concerns a fixed dimension bound and a vanishing weighted integral of a nonnegative function. It does not assert unrestricted correlation cancellation against bounded-dimensional coefficients from (1) alone.
