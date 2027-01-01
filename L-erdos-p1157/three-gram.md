# Three products and three differences on the actual two-coloured table

[PROOF, provisional hand proof] We work on a full Latin table with arbitrary signs on the entries. There are no rank hypotheses, restrictions on the table, or assumptions on short returns. The new feature is to retain the error at the **individual actual entry** in all orientations, then to use the products of the sign matrices in the fourth moments of those same matrices.

## 1. Counts and line sums

Use parts $X,Y,Z$ of order $n$. Let $f,g,h$ be the sign matrices on $XY,XZ,YZ$. At each actual entry $p=(x,y,z)$ they give the same sign $a_p$. Write $d_x,d_y,d_z$ for the sums along the corresponding lines, and
$$
      s_X=n^{-2}\sum_x d_x^2,\qquad S=s_X+s_Y+s_Z
$$
with the cyclic conventions. In the $x$-matching compare $p$ with a distinct entry of the same colour. Let $u_X(p)$ count those for which both other crosses have the **opposite** colour and $q_X(p)$ those for which both have the **same** colour as $p$. Set $w_X=u_X-q_X$ and rotate. Put
$$
 B=n^{-2}\sum_{p,i} u_i(p),\qquad Q=n^{-2}\sum_{p,i} q_i(p),
                   \qquad i\in\{X,Y,Z\}.
$$
Thus $Q$ uses ordered distinct hits at the quadratic scale, and $n^2 Q\le12 N$ for the number $N$ of unordered monochromatic four-sets using at most seven letters. Indeed a four-set supports at most twelve ordered choices of the two matched ends, which determine the rest. By [line powers (1)](line-powers.md), after removing repetitions,
$$
 n^{-2}\sum_p w_Z(p)=1-(s_X+s_Y)/2,\qquad B-Q=3-S.              \tag{1}
$$
In particular $S,B\le3+Q$.

## 2. A product identity before summation

View three matrices as functions on actual entries via the indicated projections. Define
$$
 C_Z(p)=(gh^\top)_{xy},\qquad C_Y(p)=(fh)_{xz},\qquad
 C_X(p)=(f^\top g)_{yz}.
$$
Then pointwise, with cyclic permutations,
$$
       \boxed{C_Z(p)+a_p d_z=2(1-w_X(p)-w_Y(p)+w_Z(p)).}       \tag{2}
$$

To see this take the $z$-matching and include $p$ among the matched entries of its own sign. Their number is $(n+a_p d_z)/2$. Count the two crosses of sign $a_p$ with multiplicities. This gives
$$
 \frac{n+a_p d_z}{2}+1-w_Z(p)
    =\frac{n+a_p(d_x+d_z)+C_Y(p)}4
       +\frac{n+a_p(d_y+d_z)+C_X(p)}4 .
$$
For the first term sum over the actual columns $y'$ of this matching using $(1+a_p f_{xy'})(1+a_p h_{y'z})/4$. The second term uses the actual rows. Hence $C_Y+C_X+a_p(d_x+d_y)=4(1-w_Z)$. Add the equations at $X,Y$ and subtract the one at $Z$ to obtain (2). Summing (2) over the table yields (1) after solving the three equations.

## 3. A difference identity retaining the unordered axes

For distinct $x,t$ let $R_Z^X(x,t)$ count $z$ where the ordered entries of rows $x,t$ at $z$ have the same colour and both other crosses have the opposite colour. Define $J_Z^X(x,t)$ with both crosses the same colour as the matched entries. Take zero on the diagonal. These are symmetric matrices in ordered-pair conventions. Use $R_Y^X,J_Y^X$ at $y$ and rotate the part names for the other matrices. Then
$$
          L_X=ff^\top-gg^\top
             =2(R_Y^X-J_Y^X-R_Z^X+J_Z^X).                      \tag{3}
$$
For either colour the common-neighbour difference on $Y$ versus $Z$ is exactly the corresponding difference of its two-hole and two-hit counts by [matching quartets (7)](matching-quartets.md). Both colours have the same common-neighbour difference since the degrees of each row on the two boards agree. Adding the two differences gives $(ff^\top-gg^\top)/2$, proving (3).

## 4. A single inequality at quadratic precision

Write
$$
\begin{aligned}
 D&=n^{-3}\sum_{F=f,g,h}\|FF^\top-nI\|_F^2,\qquad
 A=\frac1{2n^3}\sum_i\|L_i\|_F^2,\\
 T&=n^{-3}\sum_{p,i}u_i(p)^2,\qquad
 P=n^{-3}\sum_i\sum_{j\ne i}\|R_i^j\|_F^2 .
\end{aligned}
$$
Each ordered event contributes to two different pair projections in $P$. The quantity $T$ uses the degree of the first **entry**, whereas $P$ uses the multiplicity at a pair of distinct **letters**. A large value of one need not follow from a large value of the other by definition.

There is an exact energy identity and a one-sided estimate
$$
 \boxed{3+D=A+n^{-3}\sum_{p,i} C_i(p)^2,\qquad
 \sqrt{3+D-A}
      \le\sqrt{3+Q-B}+4\sqrt{T+Q}+2\sqrt{3/n}.}                  \tag{4}
$$
Indeed expand each squared Gram difference. At part $X$ the mixed term is $\|f^\top g\|_F^2$, precisely the squared sum of $C_X$ on the entries. Each fourth moment occurs twice, and $\|FF^\top\|_F^2=n^3+\|FF^\top-nI\|_F^2$. For the estimate apply the triangle inequality in (2). The vector of functions $a_p d_i$ has squared norm $n^3 S$. The matrix acting on the three $w$ values at an entry is $2(2I-\mathbf1\mathbf1^\top)$, of operator norm four. We have $w_i^2\le u_i^2+q_i^2$ and $\sum q_i^2\le n^3 Q$. This proves (4).

Moreover
$$
                 \sqrt A\le \sqrt{2P}+2\sqrt Q .                 \tag{5}
$$
Use (3) and nonnegativity in the bound $\|R_Y^X-R_Z^X\|_F^2\le\|R_Y^X\|_F^2+\|R_Z^X\|_F^2$. The analogous sum over $J$ is at most $2n^3 Q$ since each entry is at most $n$. This gives (5) with no use of regularity.

## 5. Consequences

Suppose $N=o(n^2)$. If $T+P=o(1)$, then (4) and (5) force
$$
               B=o(1),\qquad D=o(1),\qquad s_X,s_Y,s_Z=1+o(1).
                                                                    \tag{6}
$$
For the last assertion use the three equations in (1). In particular all three real ranks are $n-o(n)$, by the zero eigenvalues' contribution to $D$. Conversely $B=o(1)$ already gives $T+P=o(1)$ by the entry caps. Thus whenever the total opposite-colour count stays of quadratic order, a fixed fraction is concentrated at large entry degrees or at large pair multiplicities. More explicitly if $B\ge b>0$ then some $c_b>0$ gives $T+P\ge c_b$ for all large orders. Take a small fixed $\epsilon_b$. The cells of the nine arrays $u_i,R_i^j$ with values below $\epsilon_b n$ contribute at most $3\epsilon_b B$ to $T+P$. Every remaining cell contributes at most $1/n$ and costs at least $\epsilon_b n$ in the total first moment $3Bn^2$. Hence some one array has $\Theta_b(n)$ such cells. The same alternative holds when some $s_i$ stays away from one, or some sign matrix has rank at most $(1-b)n$, by the same inequalities.

There is also a direct sufficient test for $\Omega(n^2)$ monochromatic witnesses. Any fixed positive violation of the limiting version of (4)–(5) at $Q=0$ forces $Q$ bounded below, and any fixed palette of two colours can be tested after seeing the table. At any proposed exact order with $Q=B=0$, (1)–(4) force $s_i=1$ and all three matrices are exactly Hadamard. This last assertion concerns the simultaneous absence of two kinds of counted pairs. The concentration alternative allows the quartet examples, in which a two-hole partner can recur at the same letters on many matchings.

## 6. A uniform fourth moment at the quadratic scale

Write $\mathcal E=3+D$ and $U=\mathcal E-A$. For all orders,
$$
          \mathcal E\le 11.5(3+2Q).                                \tag{7}
$$
In fact, taking the inner product in (3) with $L_X$ and using $|L_X|\le 2n$ entrywise gives $A\le4(B+Q)$. More precisely each ordered comparison counted in $B$ contributes at most
$$
      n^{-2}\big(|L_j(s,t)|+|L_k(s',t')|\big)/n                 \tag{8}
$$
to the upper bound for $A$, where $j,k$ are its nonpivot parts and $(s,t),(s',t')$ its two ordered projections. The same holds for $Q$. For $U$ multiply (2) by $C_i$, use $\sum_{p,i} C_i=n^2 S$ and $|C_i|\le n$. This gives
$$
       U\le 2S/n+6(B+Q)+\sqrt{US}
          \le 2S/n+6(B+Q)+U/5+5S/4 .
$$
Now $B+Q=3+2Q-S$, proving (7). In particular $N=O(n^2)$ implies that every matrix has real rank $\Omega(n)$ and operator norm $O(n^{3/4})$. Every row or column of each $C_i$ or $L_i$, as a matrix on its natural letter sets, has sum of squares $O(n^{5/2})$ by applying this norm to a vector of length $\sqrt n$. The constants in these last assertions are absolute if $Q\le1$.

## 7. Separating the two kinds of concentration

**Correction, 2027-01-01.** The [Round 8 audit](audits/codex/round8-gram.md) identified a missing estimate on small incidences at a different pivot from the exceptional letter. We retain a weighted term in the mixed-product estimate and pay for it by row-wise Cauchy in (12). The rate in (9) and (11) is unchanged. For the middle estimate of (10) separately the claimed error is now $O(Q+n^{-1/12})$.

Here is a sharper bound with an absolute implied constant. At every order
$$
 \boxed{\quad \mathcal E+3S+4T\le 12+O(Q+n^{-1/6}).\quad}        \tag{9}
$$
Consequently a fixed positive excess of the left side over twelve implies $\Omega(n^2)$ unordered witnesses. All terms on the left use only line sums, sign matrices and comparisons with two opposite crosses. We make no assertion about attainment as $n$ tends to infinity.

By (7), (1) and $T\le B$ it suffices to treat $Q\le1$. Write $\lambda=n^{-1/6}$ and $e=Q+\lambda$. Call $(p,i)$ large if $u_i(p)\ge\lambda n$ and put $H=n^{-2}\sum_{\rm large}u_i(p)$. There are $O(n/\lambda)$ large incidences. We will show
$$
           A\le4B-8H+O(e),\qquad
           U\le S+6H+O(Q+\sqrt\lambda),\qquad 2T\le H+O(e).                  \tag{10}
$$

First, there are few comparisons large at **both** ends on the same matching. For instance at $x$ summing the equation before (2) on that matching gives
$$
         \sum_{p\ni x} w_X(p)
          = n-\tfrac12\left(\sum_y f_{xy}d_y+\sum_z g_{xz}d_z\right)
          = O(n^{3/2}).
$$
Use $S\le4$ for the last bound. On lines with total $q_i$ above $n^{3/2}$ the total $u_i$ is therefore $O(Qn^2)$. Every other line has $O(\sqrt n/\lambda)$ large ends. On the latter lines the number of ordered comparisons with both ends large is $O(n^{3/2}/\lambda^2)=O(\lambda n^2)$. Thus the ordered mass with at least one large end is $2H+O(e)$.

On comparisons starting at a large incidence, consider one projection in (8). Its first letter is fixed at that incidence, and the second letters are distinct as the partners vary, by Latin uniqueness. The sum of the squares of all these $L$ readings over both projections and all large starts is $O(n^{7/2}/\lambda)$ by §6. There are $O(n^2)$ readings, so their absolute sum divided by $n^3$ is $O(n^{-1/4}/\sqrt\lambda)=O(\lambda)$. Reverse comparisons to handle large final ends. The other comparisons have cost at most $4/n^2$ each in (8), proving the first inequality of (10).

There are $O(\lambda^{-2})$ letters with $|d_i|>\lambda n$. On their own matchings the total $u_i$ is $O(n^{3/2}/\lambda^2+Qn^2)=O(e n^2)$ by the line estimate. On the other matchings each $u_i\le(1+\lambda)n/2$ by the same-colour requirement. Terms below the large cutoff contribute at most $\lambda B$ to $T$, proving the last inequality of (10).

## 8. Charging the mixed products

Split the entries according to whether they contain a letter with $|d_i|>\lambda n$. On those with no such letter, use (2), keeping the diagonal sum $\sum_{p,i} d_i^2$ on this region. In the remaining terms, replacing $w$ by $u$ costs $O(Q n^3)$ since all factors are $O(n)$. Terms involving the constant two cost $O(n^2+n^{5/2})$ by $S=O(1)$ and the first moments. The mixed terms of $u$ with a line sum cost $O(\lambda n^3)$ here. The purely quadratic term in $u$ is bounded pointwise by
$$
       4\|(2I-\mathbf1\mathbf1^\top)u\|^2
             =12\sum_i u_i^2-8\sum_{i<j}u_i u_j\le12\sum_i u_i^2.
$$
After division by $n^3$, this costs at most six times the part of $H$ here, plus $O(e)$.

There are $O(n/\lambda^2)$ entries containing an exceptional letter. On each choose one such letter, say $x$. The two products $C_Y,C_Z$ involving that letter have squared sum $O(n^{5/2}/\lambda^2)=O(\lambda n^3)$ over all choices by the row and column estimates of §6. At an entry put $l_p=\sum_{i:\,u_i<\lambda n}u_i$, $h_p=\sum_i u_i-l_p$, and $q_p=\sum_i q_i$. Factor the remaining difference of squares and apply (2) twice:
$$
\begin{aligned}
 C_X^2-d_x^2
   &\le4n(1+h_p+q_p)+2l_p |C_X-a_p d_x|\\
   &\le4n(1+h_p+q_p)+4|d_x|l_p+4l_p(1+h_p+l_p+q_p).
\end{aligned}
$$
The final product costs $O(\lambda n^3)$ since $l_p\le3\lambda n$ and the first moments are bounded in $n^2$ units. The term in $l_p$ at the $X$ pivot costs $O(e n^3)$ in $4|d_x|l_p$ by the exceptional matching bound of §7. For the other pivots define
$$
 W_X=\frac1{n^2}\sum_{p:\,|d_x|>\lambda n}
           \frac{|d_x|}{n}\sum_{i=Y,Z}u_i(p)1_{u_i(p)<\lambda n}
$$
and rotate. Thus the remaining cost is at most $4W_X$ in normalized units at the chosen $x$ entries. Each $W_X=O(\sqrt\lambda)$ by Cauchy, using $\sum_p d_x^2=O(n^3)$ and $\sum_p l_p^2=O(\lambda n^3)$. This proves the separate middle bound of (10). For the sharper assertions keep the $W$ terms until §9.

## 9. Individual boards

Let $H_i$ denote the contribution from pivot $i$ to $H$ and $B_i,Q_i$ its contributions to $B,Q$. Use $U_i=n^{-3}\sum_p C_i(p)^2$. **Each** board satisfies the following inequality, displayed for $f$:
$$
       \boxed{\mathcal E_f+S+2H_Z\le 4+O(Q+n^{-1/6}),\qquad
                  \mathcal E_f=n^{-3}\|ff^\top\|_F^2.}           \tag{11}
$$
In particular at $N=o(n^2)$ even a single board has $r_4(f)\ge n/4-o(n)$.

To prove this, take the inner product in (3) with $ff^\top$ instead of $L_X$. If $a_{xt}=\langle f_x,f_t\rangle/n$, it gives
$$
      \mathcal E_f-U_X = 2 n^{-2}\sum_{x,t}a_{xt}
                 (R_Y^X-J_Y^X-R_Z^X+J_Z^X)(x,t).               \tag{12}
$$
The large-end argument of §7 works unchanged for this one projection, since $ff^\top$ also has the required row bounds. Thus with $e=Q+n^{-1/6}$ the right side is at most
$$
                  2(B_Y+B_Z)-4(H_Y+H_Z)+O(e).
$$
We can subtract $6W_X$ from this upper bound. In fact set $\beta_x=|d_x|/n$. The part of $W_X$ with $\beta_x>1/3$ costs $O(\lambda)$ because only $O(1)$ such letters occur, with at most $2\lambda n$ small incidences counted with multiplicity per entry. Also the terms with $u_i(p)<\lambda |d_x|$ contribute $O(\lambda)$ by summing $2\lambda d_x^2/n^3$ over entries. For the remaining small starts ignore any large partner. These ignored comparisons number $O((n/\lambda)\lambda^{-2})=O(\lambda n^2)$, since each large end has at most one partner per exceptional $x$.

On each of the retained comparisons reserve the fraction $3\beta_x\le1$ of its absolute projected cost. This fraction has negligible total cost in (12). Indeed at each retained starting incidence the second letters are distinct as the partners vary, so the sum of the squared Gram readings $(ff^\top)_{xt}^2$ is at most $O(n^{5/2})$. The sum of the **weights of starting incidences**, before counting their partners, satisfies
$$
     \sum_{(p,i)\ {\rm retained}}\beta_x
             \le\sum_{p,i}\frac{u_i(p)}{\lambda n}=O(n/\lambda).
$$
Here the lower cutoff $u_i(p)\ge\lambda |d_x|$ is essential. Thus the weighted second moment is $O(n^{7/2}/\lambda)$ as for the original large starts. Cauchy against total comparison weight $O(n^2)$ costs $O(\lambda)$ in normalized units. Bounding the unreserved fraction by one now saves $2\cdot3 W_X$ up to $O(e)$ in (12), without any near-parallel classification.

Average with the column version, which saves $6W_Y$. In estimating $U_X+U_Y$ on entries with no exceptional letter the pure quadratic term is now
$$
       8\big((u_X-u_Y)^2+u_Z^2\big)\le8\sum_i u_i^2.
$$
This costs at most four times the part of $H$ there, plus $O(e)$. On entries containing an exceptional letter §8 pays for both products when $z$ is chosen, for $C_Y$ when $x$ is chosen, and for $C_X$ when $y$ is chosen. Only $C_X$ at chosen $x$ and $C_Y$ at chosen $y$ require the difference-of-squares bound. Hence
$$
    U_X+U_Y\le s_X+s_Y+4H+4(W_X+W_Y)+O(e).
$$
Use (1) to obtain
$$
   \mathcal E_f+W_X+W_Y
           \le B_X+B_Y+2B_Z+(s_X+s_Y)/2-2H_Z+O(e)
           =4-S-2H_Z+O(e).
$$
This proves (11). Sum the three rotations and use $2T\le H+O(e)$ to get (9). For $Q>1$ the assertions follow from (7), (1) and the first moments as before.

If $Q=o(1)$ and $\mathcal E_f\to4$, both right-side bounds in the averaging argument are tight up to $o(1)$, as is the bound for $U_X+U_Y$. Consequently $S,H_Z=o(1)$. Apart from ordered mass $o(n^2)$ the two-opposite comparisons on the $Z$ matchings have **nearly negative rows and nearly negative columns of $f$**, in the sense of $o(n)$ Hamming errors. In fact in (12) the non-large comparisons of this type cost $2(1+a_{xt})/n^2$ in slack. Apply the same observation to columns. On the $Y$ matchings the analogous non-large comparisons use nearly equal rows, and on the $X$ matchings nearly equal columns.
