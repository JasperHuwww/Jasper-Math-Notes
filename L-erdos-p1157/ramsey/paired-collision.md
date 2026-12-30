# Actual path collisions after signed transfer

[PROOF, local, independent audit and finish of the peer's signed transfer argument]

Use [signed transfer §§1–5](../signed-transfer.md), including the subprobability reverse steps $Q_i$ and the arrays $B_y$ with **full** column vectors as entries. Here is a short way of handling repeated letters and possible concentration of the reverse steps. The only counted collisions use actual red triples. We do not need any equality between endpoints of randomly completed paths.

**Conclusion.** In the half-density regime with $o(n^3)$ boxes, $K_5(X,Z;Y)=o(1)$ and $\mathcal R=1-o(1)$ are incompatible. This is a statement about correlation and reversal counts. The argument does not imply a positive box count from a positive reversal count.

## 1. Inputs and audit

Assume a linear matching of pairs of nearly opposite $g$ rows with no condition on $f$. Denote its index set by $I$. Let $H_a:Z\to Y$ at $t$ be the actual column for the unique active member of pair $a$, with sign $s_a(t)=g(x_a^+,t)$. Discard the $o(n^2)$ undefined positions. At fixed $t$ the images are distinct over $a$, and at fixed $a$ there are at most two inverse images of any $y$. Write
$$
          A_{ab}(t)=s_a(t)D_{H_a t}(x_b^+).
$$
All these vectors have values in $\{\pm1\}^X$. By the actual angle at $t$ and signed isometry,
$$
          A_{ab}(t)\simeq - A_{ba}(t)                               \tag{1}
$$
for diffuse $t,a,b$. Here and below a diffuse tuple of $k$ variables has atoms $O(n^{-k})$, up to negligible mass. We use subprobabilities with their original weights.

Some details checked in the reduction to this point:

* The second branch of [signed transfer §1](../signed-transfer.md) uses the angle at $u$ on $(p,b,u),(x,e,u)$. The triple $b,x,p$ is recovered since $p,u$ specifies $b$. The angle at $x$ uses $x,c,u$, which is diffuse since $u$ is injected by $p$ given the original data. Thus both angles can use the actual-edge estimates.
* In §3 of that note, after restricting to $G(p,t)=1$, the first branch of §1 requires the two angles but **does not** test the error of $D_b(x)\simeq g_t$ at the dependent $p$. Their laws are controlled by $x,c,p$ and $p,b,t$. The inverse isometry is used at $b$ with $x,t$ separately diffuse against $b$. The positive conditional probability is the common-neighbour estimate at $c,p$ even if $b$ depends on them.
* In the extension lemma the reverse outcome $t$ has bounded marginal density at each of $i,t$ and $b,t$, in the joint unconditioned law of the experiment. After putting $c=H_i t$, both $c,i$ and $d,i$ are diffuse. To test the selected active row $z=X_i(t)$ one first obtains agreement on $A_c$ by the common red witness in $A_b\cap A_d$, then on $A_d$ by §3 with a fresh row, then at $z$ by §3 with a dependent row. This second use is essential. The small-intersection case tests the original $b,d$ at a fresh direction, before the reverse draw. The mass of a reverse draw tends to $1/4$ in mean absolute error, sufficient to remove it.
* The sign of a reverse outcome $(u,\lambda)$ at $i,y$ satisfies $\lambda g_u\simeq D_y(x_i^+)$ and $\lambda=s_i(u)$ under the stated diffuse law. In particular any actual reverse $H_i u=y$ has weight at least $1/8$ with its prescribed sign. Thus a test on two such actual choices, even if specified by other variables, is dominated by a constant times the two reverse measures whenever the law of the base variables is diffuse.

Two consequences of the transfer argument suffice.

1. If $v,v'$ each have diffuse marginal and $g_v\simeq\sigma g_{v'}$, then for fresh uniform $b,j$,
$$
               A_{bj}(v)\simeq\sigma A_{bj}(v').                   \tag{2}
$$
This follows by (5) there and testing the arrays at $j$.
2. Suppose $H_b z=y$ is an actual step, draw $(u,\lambda)$ by $Q_i y$, and take a fresh $j$. For diffuse $y,b,i,j$ with the reverse draw as indicated,
$$
   s_b(z) A_{ij}(z)\simeq -\lambda A_{bj}(u).                       \tag{3}
$$
Indeed the $Y$ swap of (10) there gives opposite exterior signs on $H_i z,H_b u$ and close arrays. Test those arrays at $j$. This holds also if a specified actual reverse is used instead of the draw. The base law is compared first with independent $y,b,i,j$, then the bounded number of actual choices is dominated by their reverse weights. This avoids conditioning an array comparison on a prescribed value of the test direction.

## 2. A comparison for two actual paths

Let
$$
     H_a t=H_b z,\qquad H_i t=H_j w,\qquad
     e_{ab}=s_a(t)s_b(z),\quad e_{ij}=s_i(t)s_j(w).
$$
For diffuse $t,a,b,i,j$ with any such choices of $z,w$,
$$
             e_{ab} A_{ij}(z)\simeq e_{ij} A_{ab}(w).               \tag{4}
$$
Draw independent reverse outcomes $(u,\lambda)$ at $i,H_a t$ and $(v,\mu)$ at $a,H_i t$. By (3) the two sides in (4) are respectively close to
$$
           -s_a(t)\lambda A_{bj}(u),\qquad
           -s_i(t)\mu A_{jb}(v).
$$
The laws of $H_a t,b,i,j$ and $H_i t,j,a,b$ are diffuse by the fibre bounds, or by first keeping all four letters. The signs in (1) at $t,a,i$ imply
$$
              s_a(t)\lambda g_u\simeq -s_i(t)\mu g_v.
$$
Now (2) at $u,v$ and (1) at $v$ give (4). In this use of (2) one may start with independent $t,a,i,b,j$, since the initial law is bounded by a constant times this one and the reverse measures for $u,v$ depend only on $t,a,i$. Both outputs have diffuse one-point marginals by the reverse bounds. The two sides of (4) are independent of the extra outcomes. Their joint sampling mass tends to $1/16$ in mean absolute error by the two individual estimates and boundedness. This proves (4) even after eliminating the draws.

If instead $i=a$, with $t,a,b,j$ diffuse, then
$$
              e_{ab} A_{aj}(z)\simeq -e_{aj} A_{ab}(w).             \tag{5}
$$
Indeed apply (3) twice at $y=H_a t$, using the specified actual reverse at $a$ back to $t$. The expressions **before** the minus sign between the two sides become $-A_{bj}(t)$ and $-A_{jb}(t)$, which are opposite by (1). Here $H_a t,a,b,j$ is diffuse. No estimate at an independent pair of indices was used on two copies of the same index.

## 3. Counting the two collisions

Count all choices of $t,z,w,a,b,c,d,i,j,k$ with
$$
    H_a t=H_b z,\qquad H_c t=H_d z,\qquad
    H_i t=H_j w,\qquad H_a t=H_k w.                               \tag{6}
$$
Use only defined actual steps. Put $N_{tz}=\#\{a,b:H_a t=H_b z\}$. By summing squared degrees on $Y$, $\sum N_{tz}=\Omega(n^3)$. For fixed $t,a$ let $Q_{ta}$ count choices $z,b,c,d$ in the first two equations. The last two give equally many choices $w,k,i,j$. Thus
$$
       \sum_{t,a} Q_{ta}^2\ge
          \frac{(\sum_{t,z}N_{tz}^2)^2}{n|I|}=\Omega(n^6).
$$
The uniform law on (6) has the following diffuse projections. Given the retained and free letters, use the displayed recovery order, with at most two possibilities for a point via an inverse $H$ and at most one for a missing letter at prescribed endpoints.

| retained | free | recover in order |
|---|---|---|
| $t,a,b,i,j$ | $c$ | $z,w,d,k$ |
| $t,c,d,i,j$ | $a$ | $z,w,b,k$ |
| $t,a,b,k$ | $c,i$ | $z,w,d,j$ |
| $t,c,d,a,k$ | $i$ | $z,w,b,j$ |

Apply (4) to the first, second and fourth projections, and (5) to the third. We obtain
$$
\begin{aligned}
 e_{ab} A_{ij}(z)&\simeq e_{ij} A_{ab}(w),&
 e_{cd} A_{ij}(z)&\simeq e_{ij} A_{cd}(w),\\
 e_{ab} A_{ak}(z)&\simeq - e_{ak} A_{ab}(w),&
 e_{cd} A_{ak}(z)&\simeq e_{ak} A_{cd}(w).
\end{aligned}
$$
The first line gives $e_{ab} A_{ab}(w)\simeq e_{cd} A_{cd}(w)$ and the second gives opposite signs on the same vectors. This contradicts distance one to the negative.

This excludes a linear matching on the row side. The argument after signed isometry and the actual angle rules is symmetric in $X,Z$, so it also excludes such a matching on the symbol side. For clarity, the dual skew is obtained by substituting $x=\Phi_b^{-1}t$, $p=\Phi_b^{-1}u$ in the original skew and multiplying by both marks. The two actual-angle rules in signed form interchange by the opposite cross marks. The weights on actual edges and outer triples have the same pair bounds in both directions. No assumption on $K_5$ in a second orientation is necessary. [Metric completion §1](../metric-completion.md) now gives the claimed contradiction.
