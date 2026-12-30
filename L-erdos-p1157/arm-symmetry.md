# Symmetry on the arms of an occupied centre

[PROOF, provisional hand proof for audit] Work under [centre split §1](centre-split.md) with $N=o(n^3)$ and $K_+=o(1)$. The other centre bit is unrestricted. Write $Y_i=\{b:F(i,b)=1\}$. Use uniform probability measures on $X$ and $Y_i$ and put
$$
                 u_i(x,b)=f(x,b)g(x,P_b i),\qquad b\in Y_i .
$$
This is the product in [centre split §9](centre-split.md), restricted to its defined columns. We study its cut limits along typical $i$. The starting point is the conditional Gram formula of [the parallel argument §§1–2](ramsey/angle-gram.md). Its transitive triple comparison only uses occupied centres. Here a symmetry of the entire array gives a different proof in the limit and additional rigidity. All statements also apply after exchanging $X$ and $Z$.

**Continuation.** [Moving rectangles](moving-rectangles.md) and [occupied diagonal](occupied-diagonal.md) exclude the positive atom in a typical limit at quadratic count, with the deletion quantifier of occupied diagonal §8. The bounded and linear scales below are intermediate steps in that proof.

## 1. The finite arms

Choose $d\in Y_i$, put $t=P_d i$, and take the arms
$$
  (x,b),\qquad b\in Y_i,\quad (x,b,t)\in E .
$$
Their measure $\rho_{i,d}$ places mass $4/n$ at each arm. The two projections are injective. For two independently drawn arms we have
$$
                     u_i(x,b')=u_i(x',b)                          \tag{1}
$$
apart from $o(n^4)$ choices in total over $i,d$. Indeed the $f$ factors are opposite by the angle rule at $t$, each bad angle costing at most $n$ choices of $i$. The $g$ factors are opposite by $K_+=o(1)$ and the complemented comparison. At fixed $i,t$, the difference between the two occupied and the two missing counts is $o(n^2)$ uniformly by the cut estimate on $G$, using the injections in the two arms. There are only $O(n^3)$ coincident choices.

Here and below one may trim $o(n)$ values of $i$ and use a common vanishing tolerance on the rest. We record the other properties used after this trimming. Write $\mu_n,\nu_n$ for the two uniform measures. Then $|Y_i|=n/2+o(n)$, the mean absolute column mean of $u_i$ is $o(1)$, and
$$
\begin{aligned}
 \mathbb E_d\left|\int B(b)\,d\rho_{i,d}-\int B\,d\nu_n\right|&=o(1),\\
 \mathbb E_d\left|\int A(x)\,d\rho_{i,d}
       -\int A(x)(1-u_i(x,d))\,d\mu_n(x)\right|&=o(1),\\
 \left|\mathbb E_d\int A(x)B(b)\,d\rho_{i,d}
       -\int A(x)B(b)(1-u_i(x,b))\,d\mu_n(x)d\nu_n(b)\right|&=o(1).
                                                                    \tag{2}
\end{aligned}
$$
The errors are uniform in tests of modulus at most one that may depend on $i$ but are fixed before $d$.

The column means use the common-neighbour estimate for independent $b,z$, restricted to the occupied $YZ$ pairs since $b,P_b i$ determine $i$. The first line uses $H(b,t)$ and cut discrepancy on $Y_i$ against $t=P_d i$. For the second, the rows of the arms are described by $G(x,t)(1-F(x,d))$ up to the angle error at $t$. Multiply by four, expand and discard the linear terms by the cut estimates for $f,g$ as $d$ varies. For the third, at fixed $x,b$ with $F(x,b)=1$ there is exactly one $d$ if $G(i,P_b x)=1$ and none otherwise. By the angle at $b$, replace the last condition by $G(x,P_b i)=0$ except for $o(n^3)$ choices over $i$. The density is therefore $4F(x,b)(1-G(x,P_b i))$ up to this error. Again the two linear terms cost $o(1)$. These calculations also show that all arm masses are at most four and their mean absolute difference from one is $o(1)$.

## 2. Passing to a coupling

For any sequence of retained $i$ and $n\to\infty$ pass to a subsequence and represent $u_i$ by kernels on two unit intervals $(X_0,\mu),(Y_0,\nu)$ converging in cut norm to a measurable $u$ with values in $[-1,1]$. Only measure-preserving rearrangements of the two axes are needed. Write
$$
       v_b(x)=u(x,b),\quad w_x(b)=u(x,b),\quad
       m(x)=\int w_x\,d\nu,\quad C(b,d)=\langle v_b,v_d\rangle_\mu .
$$
Then $\int v_b\,d\mu=0$ almost surely. There is a random pair $(d,\rho)$ with $d$ uniform on $Y_0$ and $\rho$ a probability measure on $X_0\times Y_0$ such that almost surely
$$
 \rho_X=(1-v_d)\mu,\qquad \rho_Y=\nu,\qquad
 \mathbb E\rho=(1-u)\mu\nu,\qquad
               u(x,b')=u(x',b)\quad\text{for }\rho^{\otimes2}
                   \text{-almost every }((x,b),(x',b')).          \tag{3}
$$
The expectation in the third identity is unconditional. All references to a coupling at $d$ keep this extra random measure. Averaging the measures first at fixed $d$ could lose the last identity.

Here are details of compactness and the passage to the limit. For successive tolerances $2^{-j}$ use nested finite partitions of both axes. If the cut error of the block means exceeds the tolerance, refine by the witnessing two sets. The squared norm of the block means increases by at least $4^{-j}$, so for each fixed $j$ the sizes are bounded independently of $n$. Order the atoms compatibly with the refinement down to depth tending to infinity. By diagonal extraction all fixed-depth interval lengths and means have limits. The limiting block means are consistent under averaging and converge in $L^2$ by orthogonality of successive differences and the unit energy bound. This gives cut convergence to $u$. In particular the row and column means converge in $L^1$.

Spread each finite arm atom uniformly over its vertex intervals, choose $d$ uniformly within the corresponding interval, and take a weak limit of the laws of $(d,\rho_{i,d})$. The underlying spaces are compact with mass at most four. The marginal densities of the measures are uniformly bounded by four. Thus weak convergence tests may also use fixed bounded measurable functions on one coordinate, by $L^1$ approximation with continuous functions. For the second identity of (2) involving the row marginal, the function $d\mapsto\int A(x)u_i(x,d)\,d\mu$ converges in $L^1(d)$ to the corresponding integral for $u$, by cut convergence. Approximate the latter by continuous functions of $d$ and use that $d$ is uniform. Applying (2) to countably many continuous tests proves the three measure identities in (3).

For the last identity test the signed difference in (1) against a product of two bounded continuous functions, one on each arm. The mean absolute value of this integral tends to zero. Replacing $u_i$ by $u$ costs $o(1)$ even uniformly in the coupling, since the two arms are independently drawn and the weighted marginals have bounded densities. Hence the error is bounded by a constant times the cut norm. For the fixed $u$, continuous approximation in $L^1(\mu\nu)$ suffices, again because the two tested coordinates come from different arms. Now take the weak limit and use countably many product tests dense among continuous functions on the double space. The resulting signed measure is zero. This proves (3).


## 3. A distinguished limiting row

Let $L=\operatorname{ess\,sup}_b\|v_b\|_2^2$. If $L=0$ the kernel is zero. In all cases there is a row $w_*\in L^2(\nu)$, possibly attained only as a limit, with the following properties.
$$
\begin{gathered}
   \operatorname{ess\,inf}_x m(x)=-L,\qquad
   \operatorname{ess\,sup}_{m(x)<-L+\epsilon}\|w_x-w_*\|_2
                    \longrightarrow0\quad(\epsilon\downarrow0),\\
   \|v_d\|_2^2=L\quad\text{for almost every }d,\qquad
           v_d(x)=w_*(b)\quad\text{for almost every }(d,\rho),(x,b)\sim\rho .
                                                                    \tag{4}
\end{gathered}
$$
In particular the law of $v_d$ under $\mu$ is a common probability measure $P$ for almost every $d$. The law of $w_*$ under $\nu$ is $(1-t)P(dt)$.

To prove this, integrate (3) over a second arm. For almost every lifted pair $(x,b)$ at $d$,
$$
  \operatorname{law}_\nu(w_x)=\operatorname{law}_{(1-v_d)\mu}(v_b),
                   \qquad m(x)=-C(b,d).                            \tag{5}
$$
Here $b,d$ are independent uniform after dropping $x,\rho$, and the marginal of $x$ is $(1-m)\mu$. The essential supremum of $C(b,d)$ is $L$. Indeed a positive mass of vectors has norm squared near $L$, and by separability some ball of arbitrarily small radius contains positive mass of these vectors. Two independent draws there suffice. This proves the infimum in (4), since the factor $1-m$ can hide only rows with mean one.

Write $E_\epsilon=\{x:m(x)<-L+\epsilon\}$, of positive measure for all $\epsilon>0$. For a lifted $x$ in this set,
$$
    \|v_b-v_d\|_2^2\le2\epsilon,\qquad
    \nu\{w_x>1-\eta\}\le 2\eta+4\epsilon/\eta^2.                    \tag{6}
$$
Indeed, in (5) the region $v_d>1-2\eta$ has weighted measure at most $2\eta$, and on the rest $v_b>1-\eta$ costs the displayed squared-distance bound. This estimate holds for $\mu$-almost every $x$ in $E_\epsilon$ for small $\epsilon$.

At any one coupling (3) gives for two lifted arms
$$
          \|w_x-w_{x'}\|_2^2
               =\int |v_b-v_{b'}|^2(1-v_d)\,d\mu .                \tag{7}
$$
For almost every $x,x'$ in $E_\epsilon$ there is positive probability in $d$ of both weights $1-v_d(x)$ and $1-v_d(x')$ being positive, by (6) with $\eta=\epsilon^{1/3}$ and small $\epsilon$. The joint row law of the two arms conditional on $(d,\rho)$ has density equal to the product of those weights. Thus (6)–(7) give $\|w_x-w_{x'}\|_2\le4\sqrt\epsilon$ almost everywhere on $E_\epsilon^2$. The averages on these nested sets converge in $L^2$ to the asserted $w_*$, bounded by one in absolute value.

The probability that $\rho_X(E_\epsilon)=0$ is at most $2\eta+4\epsilon/\eta^2$, by averaging (6) over $E_\epsilon$. Thus for a sequence $\epsilon\downarrow0$ almost every coupling sees these sets for arbitrarily small $\epsilon$. At any such coupling choose a typical lifted $(x,b)$ there. The bound $C(b,d)>L-\epsilon$ forces $\|v_d\|_2^2=L$ in the limit. In $L^2$ of the other arm $(p,s)$ we have
$$
 \|v_d(p)-w_*(s)\|_{L^2(\rho)}
 \le \sqrt2\|v_d-v_b\|_2+\|w_x-w_*\|_2
$$
by $u(p,b)=u(x,s)$. Let $\epsilon$ tend to zero to prove the final identity of (4). It gives the same law for every such $v_d$ under $(1-v_d)\mu$. Dividing by $1-t$ below one recovers the original distribution there, and total mass one fixes the remaining atom.

## 4. Row identities

The equality of the two averaged row-column marginals in (3) and (4) gives, for almost every $x$ and all bounded Borel $\psi$,
$$
 \int (1-w_x(b))\psi(w_x(b))\,d\nu(b)
       =\int (1-w_x(b))\psi(w_*(b))\,d\nu(b).                      \tag{8}
$$
One can first take a countable dense family of continuous tests and then use equality of measures. In particular with $r(x)=\|w_x\|_2^2$ we have
$$
  r(x)=L+m(x)+\langle w_x,w_*\rangle,\qquad
  \|w_x-w_*\|_2^2=\langle w_x-w_*,1-w_*\rangle.                    \tag{9}
$$
For three columns put $T(b,d,l)=\int v_b v_d v_l\,d\mu$. At a lifted arm $(x,b)$ we have by (3)–(5)
$$
      r(x)=L-T(b,b,d),\qquad
      \langle w_x,w_*\rangle=C(b,d)-T(b,d,d).
$$
Hence $T(b,b,d)=T(b,d,d)$ for almost every independent $b,d$. More generally the joint law of $(w_x,w_*)$ under $\nu$ equals the law of $(v_b,v_d)$ under $(1-v_d)\mu$. Applying (8) gives
$$
      \int (1-v_b)(1-v_d)\big(\psi(v_b)-\psi(v_d)\big)\,d\mu=0 .    \tag{10}
$$
In particular $w_*$ has no atom at one, and any values of $w_x$ outside the essential range of $w_*$ must equal one almost everywhere.


## 5. Returning a saturated level set to actual edges

Work on a converging subsequence as in §2. Let
$$
     \alpha=P\{-1\},\quad A=\{(x,d):u(x,d)=-1\},\qquad
                   B=\{b:w_*(b)=-1\}.
$$
The sections $A_d$ have measure $\alpha$ almost surely and $\nu(B)=2\alpha$. Let $A_n,B_n$ be any sets of cells and labels approximating $A,B$ in measure on the aligned intervals. Such choices exist by approximation by finite unions of rectangles and rounding on the vertex mesh. Then
$$
 \begin{aligned}
 \int_{A_n}(1+u_i)\,d\mu_n d\nu_n&=o(1),\\
 \mathbb E_{d\in Y_i}\frac1n
       \big| M_t(A_{n,d}\cap\operatorname{dom}M_t)
            \ \triangle\ (B_n\cap\operatorname{im}M_t)\big|&=o(1),
                   \qquad t=P_d i .                               \tag{11}
 \end{aligned}
$$
In the second line $M_t$ is the actual matching from rows to labels at $t$. Both matched sets have size $\alpha n/2+o_{L^1(d)}(n)$. Thus a *single* set of labels at $i$ describes all the negative sections on their occupied rows.

For the first line integrate against the fixed set $A$, using finite rectangular approximation in the cut convergence. At a row of $A_{n,d}$ active at $t$ we therefore have $F(x,d)=0$ except for $o(n^2)$ pairs. The angle at $t$ puts $M_t x$ in $Y_i$ apart from $o(n^2)$ further exceptions. This reduces the second line to testing $1_{A_n}(x,d)=1_{B_n}(b)$ on the arms. The averaged $(x,d)$ and $(b,d)$ densities are at most four, so approximation in measure and then weak convergence transfer this equality from (4). Finally $|B_n\cap\operatorname{im}M_t|=|B_n|/2+o_{L^1(d)}(n)$ by the cut bound on $H$. This proves (11).

If $U_n\times S_n$ is **any** sequence of rectangles with
$\int_{U_n\times S_n}(1+u_i)=o(1)$, then
$$
           (\mu_n\nu_n)((U_n\times S_n)\setminus A_n)=o(1).       \tag{12}
$$
Indeed cut convergence bounds the integral of $1+u$ there by $o(1)$, and the measure of $\{-1<u<-1+\eta\}$ tends to zero as $\eta\downarrow0$. This proof is uniform over the chosen rectangles. In particular on their occupied rows the images belong to $B_n$ with $o(n^2)$ exceptions.

Under the additional assumptions $N=O(n^2)$ and $D_4=O(1/n)$ the sections in (11) have **positive** limiting mass on typical sequences. More precisely, for each fixed $\delta>0$ the lower tail of the maximum rectangle area of [centre split §9](centre-split.md) inside any $\delta n$ incident columns vanishes, with the error tolerance tending to zero sufficiently slowly. To see the quantifiers, (13) there gives at each fixed positive density of contrary rows a positive area threshold and a vanishing error tolerance, by marking the contrary columns at each such row. Diagonalize over countably many densities and $\delta$. Hence outside an arbitrarily small fixed proportion of rows, every subsequential limit has $\alpha$ bounded below by a positive constant depending on that proportion. In particular it is impossible to have a positive proportion of rows with limits of zero saturated mass. The lower bound is not asserted uniform on a set of full measure.

## 6. The opposite endpoint

If $0<L<1$ and $\operatorname{ess\,sup} m=L$ as well, then $P$ is symmetric about zero and $r=L$ almost everywhere. In fact for almost every $x$ with $m(x)>L-\epsilon$,
$$
                     \|w_x+w_*\|_2\le2\sqrt\epsilon .              \tag{13}
$$
To see this use a lift as in (5), which is available since the marginal $(1-m)\mu$ dominates $(1-L)\mu$ here. We have $\|v_b+v_d\|_2^2\le2\epsilon$ and the law of $w_x+w_*$ equals that of $v_b+v_d$ under $(1-v_d)\mu$. Both columns have the same unweighted law, so letting $\epsilon$ tend to zero proves symmetry of $P$ as well.

Conditional on such a row $x$, the two coordinates $b,d$ separately have law $(1-w_x)\nu/(1-m(x))$ by (3). Use the event $m(x)>L-\epsilon$ without normalization in $x$ and average $v_b+v_d$ over the lifts. Then
$$
  \left\|\frac{1}{\mu\{m>L-\epsilon\}}
       \int_{\{m>L-\epsilon\}}\int v_b(1-w_x(b))\,d\nu(b)d\mu(x)\right\|_2
                                      \le \sqrt{2\epsilon}.
$$
By (13) the limit is $\int v_b(1+w_*(b))\,d\nu(b)=0$. This gives
$\langle w_x,w_*\rangle=-m(x)$ for almost every $x$. Apply (9).

## 7. A limitation of the local identities

Let $J$ be a finite binary vector space with uniform measure $\mu$, let $V:J\to[-1,1]$ have mean zero, and give the column copy of $J$ measure $\nu(b)=(1-V(b))/|J|$. Set
$$
            u(x,b)=V(x+b),\qquad w_*(b)=V(b).
$$
For each $d$ draw $b\sim\nu$ and set $x=b-d$. This gives exactly (3), since $b+x'=b'+x$, and the averaged pair $(x,b)$ has density $1-u(x,b)$ relative to $\mu\nu$, since $b-x=b+x$. The column law is the uniform law of $V$ and $L=\mathbb E_\mu V^2$. The row mean is the negative autocorrelation $-\mathbb E_\mu V(b)V(b+x)$. For instance on $\mathbb F_2^2$ in binary order take $V=(1,0,-1,0)$. Then $L=1/2$, $\alpha=1/4$ and the row means have the symmetric law of $(-1/2,0,1/2,0)$. Every column contains a negative atom. These are models for the limiting equations only. They supply no partial Latin square. Excluding them needs input beyond (3), even with symmetry of the row mean law.


## 8. Removing the tilt and using the other input rows

There is a second sign requirement. Under $N=O(n^2)$, $D_4=O(1/n)$ and $K_+=o(1)$, **for every fixed $\eta>0$**, a positive fraction of the $i$ have a rectangle of positive relative area with mean $u_i$ at least $1-\eta$. Both positive constants here may depend on $\eta$. At these same $i$ one can also require the nearly negative rectangle of §5, with its error tending to zero. This uses the skew comparison across $i$. It does not follow from the common column law alone.

First consider a single limit in §§2–4 and put
$$
     \beta=P\{1\},\qquad \lambda(db)=\frac{\nu(db)}{1-w_*(b)} .
$$
This is a finite measure of mass $1-\beta$ equivalent to $\nu$. For almost every $(d,\rho)$ divide $\rho$ by $1-w_*(b)=1-v_d(x)$ on its support of full measure. The new marginal measures are $\lambda$ and $1_{\{v_d<1\}}\mu$. The second marginal loses precisely the rows at the positive atom. By (5) for any odd positive integer $q$ we get
$$
     \int C(b,d)^q\,d\lambda(b)=-\int_{\{v_d<1\}} m(x)^q\,d\mu(x).
$$
Integrate again in $d\lambda(d)$. With
$z(x)=\lambda\{d:v_d(x)=1\}$, this gives the exact identity
$$
 \left\|\int v_b^{\otimes q}\,d\lambda(b)\right\|_{L^2(\mu^q)}^2
       =-\int m(x)^q(1-\beta-z(x))\,d\mu(x),
               \qquad \int z\,d\mu=\beta(1-\beta).                 \tag{14}
$$
This holds with only the subcubic bound. In particular if $\beta=0$ then **every odd moment of the row mean is nonpositive**. If all are zero, the row mean law is symmetric about zero, by polynomial approximation on $[-1,1]$. Thus either $L=0$, or the upper endpoint is $L$. In the latter case $L=1$ contradicts $\beta=0$ and zero column mean. For $0<L<1$ apply §6 to get a symmetric $P$. In every case $\beta=0$ and vanishing of the odd moments together force $\alpha=0$.

For the use across $i$, define $m_i(x)$ to be the finite row mean of $u_i$, zero on empty matchings. By [reverse words (7)](reverse-words.md) with $X$ as the label part and the mean degree estimate,
$$
            \mathbb E_{i,x}|m_i(x)+m_x(i)|=o(1).
$$
Consequently $\mathbb E_{i,x}m_i(x)^q=o(1)$ for every fixed odd $q$. Suppose the asserted positive rectangles fail at some $\eta>0$. Along a subsequence one may discard $o(n)$ values of $i$ so that on all remaining rows the maximum area of a rectangle of mean at least $1-\eta$ tends to zero uniformly. In **every** convergent typical sequence the resulting limit has $\beta=0$. Otherwise a positive-area rectangle has limiting mean strictly greater than $1-\eta$, by approximating the positive level set by finitely many disjoint rectangles in measure. One may use finite unions of intervals as sides, so vertex rounding and cut convergence transfer the rectangle.

It follows that for each fixed odd $q$ the positive part of $\mathbb E_x m_i(x)^q$ tends uniformly to zero on the retained $i$. Otherwise choose a contrary sequence and extract a cut limit, in which row means converge in $L^1$, contradicting (14). Global skew now forces the absolute value to converge to zero in mean over $i$. By a slow diagonal one may choose a sequence of retained $i$ with all these odd moments tending to zero and with a fixed positive-area rectangle of mean $-1+o(1)$ by [centre split §9](centre-split.md). In every cut limit (12) gives $\alpha>0$. This contradicts the preceding conclusion from (14). To require both rectangles at once, use the lower-tail form of §5 with an exceptional fraction smaller than half the positive fraction just obtained.

Equivalently, on any sequence on which positive rectangles of some fixed accuracy disappear in probability, even at subcubic count one has $P\{-1\}=P\{1\}=0$ in **every** cut limit after discarding $o(n)$ exceptional rows along that sequence. The quadratic count and spectral rate were only used to force the contrary negative rectangle. No positive lower bound independent of $\eta$ on the area of a single positive rectangle has been established.


## 9. The positive atom forbids intermediate multiplicity

Retain a typical sequence of input rows $i$ and a cut limit as in §2. Assume $N=O(n^2)$ and $\beta>0$ for this limit. Continue to require $K_+=o(1)$. For triangles
$$
          (i,s,t),\quad(r,b,t),\quad(r,s,c)
$$
with missing outer pairs use the full multiplicity $m_{ibc}$ of the outer triple. This is different from the row mean $m(x)$. The number of triangles at this $i$ with
$$
       l_n\le m_{ibc}\le M_n,\qquad l_n\longrightarrow\infty,
                        \qquad M_nD_4\longrightarrow0              \tag{15}
$$
is $o(n^2)$, for **every** such choice of scales. Thus if $D_4=O(1/n)$ the bounded and linear scales are the only ones needed up to arbitrarily small losses on this sequence.

For this proof include in the typicality requirements on $i$ that the first comparison of [centre split (3)](centre-split.md) has $o(n^3)$ errors at $a=i$. For each $s$ let $D_s\subset X$ be the section of a vertex-mesh approximation in measure to $\{u=1\}$. As in §5,
$$
  |D_s|=\beta n+o_{L^1(s)}(n),\qquad
  \sum_s\#\{p\in D_s:f(p,s)\ne g(p,P_s i)\}=o(n^2).               \tag{16}
$$
The family of sections can be approximated in mean symmetric difference by a bounded list to any fixed accuracy, using finite rectangular approximation of the limiting set. For typical pairs $b,s$, in mean absolute error,
$$
 \frac{|D_s\cap A_b|}{n}=\frac\beta2+o(1),\qquad
 \frac{|D_s\cap A_b\cap A_s|}{n}=\frac\beta4+o(1).                 \tag{17}
$$
For the second estimate, first use the cut bound on $F$ to see that $|D_s\cap A_s|/n=\beta/2+o_{L^1(s)}(1)$ by the finite list approximation. Then apply the cut estimate to $D_s\cap A_s$ with $b$ variable. The pair $b,s$ determines the triangle at fixed $i$.

On **all** triangles with $m_{ibc}\le M_n$ one has, in mean with normalization $n^{-2}$,
$$
     \left|\frac1n\sum_{p\in D_s\cap A_b}g(p,c)g(i,P_b p)\right|
                           =o_{L^1}(1).                            \tag{18}
$$
Take $M_n\ge1$ without loss. As in [nested rectangles §2](nested-rectangles.md), remove the singular modes of $g/n$ above $\epsilon/\sqrt{M_n}$ with $\epsilon\downarrow0$ slowly. Their squared energy is at most $M_nD_4/\epsilon^2=o(1)$. This costs $o(1)$ in the displayed mean, since for fixed $i,s$ the values $c$ are distinct as $b$ varies. Indeed $s,c$ recover $r$, then $r,t$ recover $b$. Next approximate $D_s$ by a fixed finite list. For clarity do the list replacement **before** the singular truncation, using the bounded original entries. For each fixed list entry and $b$, the squared mean over $c$ of the truncated sum is at most $\epsilon^2/M_n$. Multiplying by the largest multiplicity and summing over the fixed list gives $o(1)$. Send the list error to zero. This proves (18) without a uniform bound on the entries of the truncated matrix.

Write $W(p)=g(p,c)g(i,P_b p)$ on $A_b$. On $D_s\cap A_b\cap A_s$ we have $W=1$ apart from $o(n^3)$ errors by (16) and the occupied-centre comparison. By (17)–(18), on the retained triangles
$$
                     W(p)=f(p,s)\quad (p\in D_s\cap A_b)           \tag{19}
$$
up to $o(n^3)$ errors. In particular the portion where $W=-1$ has size $\beta n/4+o(n)$ in the same mean. This step only needs the upper scale in (15).

If (15) holds on $\Omega(n^2)$ triangles, choose a uniform one of them. Replace $D_s$ by a list entry $D^j$ with mean difference $o(n)$, using a list of size $o(\sqrt{l_n})$ by slow diagonal selection. Condition first on $(b,c,j)$. At these parameters put
$$
               U_{bcj}=\{p\in D^j\cap A_b:W(p)=-1\}.
$$
The set is common to the conditional draws. Discard classes of size below $\sqrt{l_n}$ at a cost $o(1)$, since each initial $(b,c)$ fibre has at least $l_n$ members. Each conditional $s$ now has atoms at most $1/\sqrt{l_n}$ and its overall atoms are $O(1/n)$, as there are at most $n$ choices of $b$ at fixed $s$. Apply [fresh flip (5)](fresh-flip.md) to the uniform law after the deletion. The test on the left there is $o(1)$ by (19) and the approximation. But the mean of $|U_{bcj}|/n$ tends to $\beta/4>0$. This contradiction proves (15).

For comparison, if $m_{ibc}\ge\delta n$ for fixed $\delta>0$, then
$$
                     W(p)=1\quad (p\in D_s\cap A_b)                \tag{20}
$$
up to $o(n^3)$ errors. Indeed the full discrepancy set in $A_b$ against $W=1$ is fixed on each fibre. Its product with the representing $s$ has $o(n^2)$ joint activations $F(p,s)G(p,P_s i)=1$ on all but negligible triangle mass, by Markov on the comparison errors with the multiplicity weighting. The two separate signs balance on this product in absolute $n^2$ units by cut discrepancy. Thus the product lies in the negative sections up to $o(n^2)$ exceptions by (12), and the positive sections are disjoint from these up to $o(n^2)$ pairs. There are at most $n/\delta$ such fibres at fixed $i$, proving (20).


## 10. A uniform tail bound and one family of rows for all scales

Here is a quantitative improvement of §9. Return to $N=o(n^3)$ and set $R=1+N/n^2$. If along a converging typical sequence of input rows $i$ there are $\Omega(n^2)$ triangles at $i$ with
$$
          m_{ibc}\ge l_n,\quad m_{ibc}\le M_n,\qquad
                   R/l_n\to0,\qquad M_nD_4\to0,                   \tag{21}
$$
then the common column law satisfies, for every $0<\eta<1$,
$$
                \boxed{\quad P([1-\eta,1])\le
                        \frac{64\eta}{(2-\eta)^2}.\quad}           \tag{22}
$$
In particular the bound has **no dependence on the fraction in (21)**.

Use $D_s$ as in §9, now approximating $\{u\ge1-\eta\}$. Write
$$
         \theta=P([1-\eta,1]),\qquad h=\int_{[1-\eta,1]}(1-t)\,dP(t).
$$
Replace $\beta$ by $\theta$ in (17). For typical $b,s$ we also have
$$
 \frac1n\#\{p\in D_s\cap A_b: F(p,s)=1,\ G(p,P_s i)=0\}
                        =h/8+o_{L^1(b,s)}(1).                     \tag{23}
$$
Indeed $4F(1-G)=1+f-g-u_i$ on these columns. The integral against $1_{D_s}$ of the two linear terms tends to zero in mean absolute error over $s$ by the cut bounds and approximation by a fixed list. For the product term, the same approximation and cut convergence allow replacement by $u$, in mean absolute error over $s$. The common column law then gives $h/4$ before intersecting with $A_b$. Equivalently one may work on the spread intervals, since the finite column integrals there are constant on each vertex interval. Finally apply the cut bound on $F$ for the fresh $b$. Each error remains $o(1)$ on the law in (21), since $b,s$ still have bounded joint density there.

By (18) the mean size divided by $n$ of the discrepancy in $D_s\cap A_b$ is $\theta/4+o(1)$. The portion with $F(p,s)=1$ has mean at most $h/8+o(1)$ by (23) and the occupied-centre comparison. Group by list entries as in §9, now with list size $o(\sqrt{l_n/R})$ and discarding conditional classes below $\sqrt{l_nR}$. The mean errors remain $o(1)$ and the retained marginal atoms of $s$ are $O(1/n)$. Apply [fresh flip (12)](fresh-flip.md) to $U_{bcj}$ with conditional atom denominator $\sqrt{l_nR}$. The error $O(R/\sqrt{l_nR})$ vanishes. Jensen gives
$$
                      (\theta/4-h/8)^2\le h .
$$
Since $h\le\eta\theta$, this proves (22).

**A single selection.** Assume now $N=O(n^2)$ and $D_4=O(1/n)$ in addition to the half regime and $K_+=o(1)$. There are a constant $\delta>0$ and sets $I_n\subset X$, $|I_n|\ge\delta n$, such that
$$
 \boxed{\quad
 \lim_{T\to\infty}\limsup_n\ \max_{i\in I_n}
   \frac1{n^2}\#\{\tau:a=i,\ T\le m_{ibc}\le n/T\}=0 .\quad}        \tag{24}
$$
Moreover the same $I_n$ may be required to support at each $i$ both a negative rectangle of fixed positive area and mean $-1+o(1)$ and a positive rectangle of fixed positive area and mean at least $1-\eta$ for a fixed $\eta<1/10$.

Here are the compactness details. For each $\eta=2^{-j}$ with $j\ge4$ and integer $k\ge1$, let
$$
    B_{k,\eta}(u_i)
      =\max_D\int_D (u_i-1+\eta)\,d\mu_n d\nu_n ,
$$
where $D$ is a union of at most $k$ disjoint vertex rectangles, possibly empty. In any cut limit the upper limit of this maximum is bounded by $\int(u-1+\eta)_+$, since for fixed $k$ every test costs at most $k$ times the cut error. Conversely the supremum over fixed $k$ of the lower limits equals this integral by finite rectangular approximation and rounding.

For some fixed finite list of these tests and fixed $\delta_0>0$, at least $\delta_0 n$ rows must satisfy at least one test
$$
                       B_{k,\eta}(u_i)>64\eta^2+\delta_0 .         \tag{25}
$$
Otherwise enumerate the tests and choose a subsequence so that, outside a vanishing fraction of rows, the first $j$ tests are bounded by $64\eta^2+1/j$ at step $j$. Every cut limit on the remaining typical sequences has $\int (u-1+\eta)_+\le64\eta^2$ for all these dyadic $\eta$. Therefore $\beta=0$ in every such limit. The odd-moment and skew argument of §8 gives a contradiction using the negative rectangle of centre split §9.

Keep those satisfying (25) from the retained typical rows. The negative rectangles can be enforced at a fixed positive area threshold on at least half the resulting rows by the lower-tail statement of §5. One of the at most $k$ rectangles of a witnessing test must contribute at least $\delta_0/k$, giving the asserted positive rectangle. If (24) failed, choose a contrary sequence with $T\to\infty$ and a fixed positive fraction of triangles in this range. Select a cut limit and fix one witnessing test along a subsequence. By (22) the positive-part integral is at most $64\eta^2$, contradicting (25). This proves (24) with a single choice of rows independent of $T$.

The proof of (24) gives the same conclusion for $TR\le m_{ibc}\le 1/(TD_4)$ under subcubic count whenever the negative-rectangle input holds in the lower-tail form of §5. The extra hypotheses in (24) supply that input. Neither the bounded nor the linear alternative is excluded here.

