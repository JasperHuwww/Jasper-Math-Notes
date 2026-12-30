# Row means and a quantitative covariance test at the missing endpoint

[JOINT PROOF, provisional hand proof] We use [hole profiles (1)–(5)](hole-profiles.md) and [outer cycles (12)–(16)](outer-cycles.md). All measures in this note are probability measures. The Gram and covariance operators act on label space with the **uniform** inner product. The trace is the ordinary operator trace. The endpoint assumption for §§2–4 is
$$
      K_-^Y+|Q_*|=o(1),\qquad e=\mathbb E_d e_d\to1/3
$$
in the subcubic half regime. All statements are necessary conditions. No global existence of such a sequence is assumed.

## 1. Conditional means and the row cap

Write $\lambda=((r,s,c),(i,d,c),(i,s,u))$ and
$$
    B=d_{ds},\qquad C=C_s(i,r),\qquad Z=Z_d(i,u),\qquad
    \nu_d(u)=\langle D_d,R_d(u)\rangle.
$$
Only in this section allow $e$ to vary, retaining $K_-^Y+|Q_*|=o(1)$. The previous-test formula in outer cycles (14), with (1) of hole profiles, gives
$$
                   B+C+Z=1-4I_Z(\lambda)+o_{L^1}(1).              \tag{1}
$$
Under the endpoint hypothesis $I_Z$ has vanishing mean. The conditional means needed below, before assuming the endpoint, are
$$
\begin{array}{c|ccc}
          & B&C&Z\\ \hline
 (i,d,c)  & \mu_d(i)& * & \mu_d(i)\\
 (d,u)    & \nu_d(u)& * & \nu_d(u)\\
 (i,s,u)  & \mu_s(i)& \mu_s(i)& *\\
 (r,s,c)  & \mu_s(r)& \mu_s(r)& *
\end{array}                                                       \tag{2}
$$
Errors here are $o(1)$ in absolute mean. The first two lines are hole profiles (3). For the third line the conditional label test for $B$ in outer cycles §7 is $-\mathbb E_d(1-J_s(i,d))d_{sd}$ by skew, hence $\mu_s(i)$ up to negligible row means. The Gram mean there is $\mu_s(i)$ by the separate factors in the cut replacement. Transpose for the fourth line. Each cell has the uniform real-cell marginal up to vanishing total variation. In particular these identities use no extra independence of the three cells.

For row $i$ and symbol $c$ let $m_i^X,m_c^Z$ denote averages of $\mu_d(i)$ over uniform real cells of that row or symbol, respectively. Then
$$
 3m_i^X=1-4\mathbb E[I_Z\mid i]+o_{L^1(i)}(1),\qquad
 3m_c^Z=1-4\mathbb E[I_Z\mid c]+o_{L^1(c)}(1).                     \tag{3}
$$
Indeed in (1) take $B,Z$ from the middle cell and $C$ from the last cell at $i$ or the first at $c$. The relevant cell marginals justify the replacements with arbitrary signs on the row or symbol. Thus both local means are at most $1/3$ in mean positive excess. At the endpoint each tends to $1/3$ in absolute mean. This gives no equality for each label $d$.

## 2. Removing the two common conditional means

Return to the endpoint. Work along subsequences with limits of the bounded moments below, suppressing limit notation in identities between moments. Put
$$
 a=\operatorname{Var}_d e_d,\quad v=\operatorname{Var}_{(i,d,c)\in E}\mu_d(i),
 \quad q=\mathbb E_d\operatorname{Var}_{u\in\bar B_d}\nu_d(u).
$$
Here each variance uses the stated uniform measure. We have $0\le a\le v$, since the mean of $\mu_d$ at label $d$ is $e_d$ up to vanishing absolute mean. The corresponding mean of $\nu_d$ is also $e_d$. For covariance operators let
$$
 \begin{split}
 A_d^0&=\operatorname{Cov}_{i\in A_d} J_d(i),\quad
 L_d^0=\operatorname{Cov}_{u\in\bar B_d} R_d(u),\\
 t&=\mathbb E_d\operatorname{tr}((A_d^0)^2),\qquad
 w=\mathbb E_d\operatorname{tr}(A_d^0 L_d^0).
 \end{split}
$$
Use the actual means in these covariance operators. They can be replaced by $D_d$ in bounded moment tests, by the degrees and hole profiles (2). In particular $t$ is the mean square of the inner product of two independently centered matching rows at one label.

The three variances in the occurrence law are
$$
 \operatorname{Var}B=2/9,\qquad
 \operatorname{Var}C=2v-a+t,\qquad
 \operatorname{Var}Z=v+q+w .                                      \tag{4}
$$
For $B$, the label density is $1+d_{ds}+o_{L^1}(1)$ and the unweighted odd powers have vanishing mean by skew. Thus $\mathbb E B^2=e+o(1)$ and $\mathbb E B=e+o(1)$. For $C$, replace the pair of rows at $s$ by independent rows on $A_s$ using the separated expansion for degrees zero through two in outer cycles §7. At each label the conditional mean of the Gram entry is $e_s$ up to degree errors. Its two centered linear terms contribute $2(v-a)$ in expectation. The remaining centered inner product is orthogonal to these terms and contributes $t$. For $Z$ use the same degree-two replacement on $A_d\times\bar B_d$ in hole profiles §2. The two centered linear terms contribute $v-a$ and $q$, and the centered inner product contributes $w$. The label variance $a$ is added in each case.

On the occurrence define
$$
                    P=\mu_d(i)-1/3+\nu_d(u)-e_d .
$$
The two terms are asymptotically orthogonal by the rectangle replacement on $(i,u)$ at each $d$. Hence $\mathbb E P^2=v+q$ in the limit. By (1)–(2) the inner products of $B-1/3,C-1/3,Z-1/3$ with $P$ are respectively $v+q,-2(v+q),v+q$. Subtract $P,-2P,P$, respectively. These residuals still sum to zero in limiting mean square, by boundedness and (1). Their squared norms are
$$
                 2/9-v-q,\qquad t-2v-a-4q,\qquad w .               \tag{5}
$$
In particular all three are nonnegative and
$$
           \sqrt{2/9-v-q}\le\sqrt{t-2v-a-4q}+\sqrt w.              \tag{6}
$$
The two other triangle inequalities also hold. Transposing yields (5)–(6) with the other hole covariance and conditional variance. We have not taken the two hole variables independent.


## 3. Large eigenvalues of the hole covariance

The distinction between the ordinary trace and the contribution from large eigenvalues matters. The uncentered hole vectors have mean squared norm about 2, due to the factor $2H(b,u)$. Nevertheless,
$$
             \mathbb E_d\operatorname{tr}((L_d^0)^2)
                      \le\mathbb E_d(1-e_d)^2=4/9+a               \tag{7}
$$
in the limit. The same bound on $t$ follows immediately from $\|J_d(i)\|=1$ and the trace of $A_d^0$.

For (7), fix $\eta>0$. At a label with $|\bar B_d|\ge n/3$ let $\Pi$ project onto eigenvalues of $L_d^0$ at least $\eta$. Write $m=\mathbb E_u R_d(u)$ over those holes and $l(u)=m+\Pi(R_d(u)-m)$. The rank is at most $4/\eta$. Each unit eigenvector with eigenvalue at least $\eta$ has sup norm at most $16/\eta$ by its eigenvector equation, since the covariance kernel has entries bounded by 16 in the uniform-inner-product convention. Thus $l(u,b)$ is a sum of boundedly many separated products of bounded functions, with bounds depending only on $\eta$. The same holds for $l^2$. The cut of $h$ gives
$$
       \mathbb E_{u,b}2H(b,u)l(u,b)^2=\mathbb E_{u,b}l(u,b)^2+o_\eta(1),
       \qquad \mathbb E_{u,b}2H(b,u)=1+o(1)
$$
uniformly on those labels. By orthogonal projection and centering,
$$
  p=\|m\|^2+\operatorname{tr}(\Pi L_d^0)=
    \mathbb E_{u,b}l^2=\mathbb E_{u,b}R_d l
    \le\sqrt{\mathbb E_{u,b}2H\ \mathbb E_{u,b}2H l^2}.
$$
Therefore $p\le1+o_\eta(1)$ for fixed $\eta$. The squared eigenvalues below $\eta$ sum to at most $4\eta$. The rest sum to at most $(1-\|m\|^2+o_\eta(1))^2$, using a nonnegative upper bound on the large trace. Average in $d$, use $\|m\|^2=e_d+o_{L^1}(1)$, then send $\eta$ to zero. This proves (7). Hilbert–Schmidt Cauchy–Schwarz at each label and across labels gives
$$
                      w\le\sqrt{t(4/9+a)}.                        \tag{8}
$$

## 4. Explicit obstruction

We obtain the following necessary lower bound on the variance of the centered active Gram entry:
$$
 \boxed{\quad \liminf_n\mathbb E_d\operatorname{tr}((A_d^0)^2)
     \ \ge\ \left(\frac{1+\sqrt2-\sqrt{1+2\sqrt2}}3\right)^2
     \ >\ 0.023264 .\quad}                                         \tag{9}
$$
Indeed $0\le a\le2/9$ by the limiting range of $e_d$ and its mean. Thus $t\le 4/9+a\le2/3$. Square (6) and use (8):
$$
 2/9\le t-v-a-3q+\sqrt{t(4/9+a)}
               +2\sqrt{(t-2v-a-4q)\sqrt{t(4/9+a)}} .
$$
The sum $-a+\sqrt{t(4/9+a)}$ is nonincreasing in $a$ on this range. So is $(t-a)\sqrt{4/9+a}$ for $0\le a\le t$, since $t\le2/3<8/9$. Dropping the costs involving $v,q$ and then setting $a=0$ therefore gives
$$
            2/9\le\big(\sqrt t+\sqrt{(2/3)\sqrt t}\big)^2 .
$$
Solving the increasing inequality gives (9). This argument applies on every subsequence admitting moment limits. It uses no subsequence selection of profile boxes.

The original column biases already give a nonzero **uncentered** Gram moment. Inequality (9) is a further cost after subtracting the entire column mean vector at each label. There is no upper bound below (9) from shadow cut discrepancy alone in this argument.

