# Difference energy on products of punctured binary spaces

[PROOF, provisional hand proof, priority independent audit] There is no bound on the number of factors, their relative sizes, or any of the sums of reciprocal powers of their sizes. This note is independent of the earlier inverse arguments. It gives the large-block estimate needed in [all singleton data](all-singletons.md).

## 1. Notation and claims

Let $V_i$ be binary vector spaces and $P_i=V_i\setminus\{0\}$, $b_i=|P_i|$. Use $V=\prod_i V_i$, $P=\prod_i P_i$, $b_*=\min_i b_i\to\infty$. Empty products are allowed with the evident one-point formulas. All means and Hilbert norms use probability measures. For real $|F|\le1$ on $P$ put
$$
 L_a=P\cap(P+a),\qquad d_F(a)=\mathbb E_{x\in L_a} F(x)F(x+a),
 \qquad D(F)=\mathbb E_{a\in V}d_F(a)^2 ,
$$
$$
          \beta(F)=\max_{\xi\in V}|\mathbb E_{x\in P}F(x)\chi_\xi(x)|.
$$
The inner normalization depends on the difference. Then uniformly
$$
                  \beta(F)^4-o(1)\le D(F)\le\beta(F)^2+o(1).      \tag{1}
$$
In particular this difference energy detects ordinary restricted characters, with no density loss from extending $P$ by zero. Two features of its normalization will also be used:

* In $D$ the atom at zero of each coordinate difference may be changed to **any** vanishing probability, independently, keeping uniform choice among nonzero differences.
* Freeze a random subset $B$ of positions by independent inclusion with probabilities $p_i$ with $p_*=\max_i p_i\to0$, then take independent uniform letters $z$ there. Write $F_z$ for the slice on the other positions. Then
$$
                          \mathbb E_{B,z}D(F_z)=D(F)+o(1).         \tag{2}
$$

Throughout, when independent local couplings have centered conditional expectation norms bounded by $\lambda\le1$, their tensor has norm at most $\lambda$ off constants. Indeed the constant and centered spaces match across each coupling, and every nonempty support costs at least one such factor. The claim applies also with different alphabets and measures on the two sides. One useful bound on a local centered norm is the square root of the mean squared deviation from one of the joint density relative to the product of the marginals, by Cauchy.

## 2. Interchanging the two differences

Write $D_q$ for the energy with independent differences having atom $q_i$ at zero and the remaining mass uniform on $P_i$. For any two lists $q,r$ and $b_*\ge7$ we have
$$
         |D_q(F)-D_r(F)|\le \max_i q_i+\max_i r_i+4/(b_*-3).      \tag{3}
$$
Here is a common four-point experiment. At each position draw independent zero indicators for two differences $a,c$ with probabilities $q_i,r_i$. Draw all the nonzero values uniformly **without replacement** at that position. Choose $x_i$ uniformly outside $\{0,a_i,c_i,a_i+c_i\}$. Use independent experiments across sites and average
$$
                    F(x)F(x+a)F(x+c)F(x+a+c).
$$
Given $a_i$, $x_i$ is uniform on the local $L_{a_i}$, both when $c_i=0$ and when $c_i\ne0$. Indeed in the latter case the pair $x_i,y_i=x_i+c_i$ is uniform over pairs in $L_{a_i}$ with $y_i$ outside the orbit $\{x_i,x_i+a_i\}$. Each such pair determines its difference uniquely and the number of choices of $x_i$ for each allowed nonzero $c_i$ is constant. The orbit has size one for zero $a_i$ and two otherwise. The transition averaging outside that orbit has centered norm $l/(|L_{a_i}|-l)$ for orbit size $l$, by subtracting the orbit sum from the full sum. Thus the conditional transition from $x_i$ to $y_i$ has centered norm at most $r_i+2/(b_i-3)$. By tensorization the average differs from $D_q$ by at most $\max r_i+2/(b_*-3)$, applying the transition to the functions $F(x)F(x+a)$ at fixed $a$. Exchange $a,c$ to obtain (3).

## 3. Random slices

In each slice replace the difference law on its free sites by atom $q_i=\sqrt{p_*}+1/b_*$ at zero, reducing to sufficiently large orders so $q_i\le1$. This costs $o(1)$ uniformly by (3). On a frozen site set the difference to zero and take both basepoints equal to the frozen letter. Averaging over the freezes, the difference now has zero probability $p_i+(1-p_i)q_i$ at each site. Conditional on the difference word, each basepoint separately is uniform on $L_a$. The two basepoints are independent locally except for a possible common draw at sites where $a_i=0$. The conditional probability of this common branch is
$$
                \frac{p_i}{p_i+(1-p_i)q_i}\le p_*/q_i .
$$
The conditional joint law remains a product across positions. Thus the centered norm is $o(1)$, even if the number of common letters tends to infinity. Replace the basepoints by independent ones at this cost, and apply (3) again. This proves (2). Using the original zero probability $1/(b_i+1)$ directly in this computation would not suffice when $p_i$ is comparable to $1/b_i$.

## 4. A Gram matrix from finitely many translations

Fix $m\ge4$ with $b_*>2m$. Draw $z_1,\ldots,z_m$ independently uniform in the full group $V$. Given these, draw $t$ uniformly from the translations for which all $z_j+t$ lie in $P$. There is a nonempty product of possibilities. Form
$$
              H_{jk}=\mathbb E_t F(z_j+t)F(z_k+t).
$$
For each realization $H$ is positive semidefinite and $\operatorname{tr}H\le m$. We claim that for $j\ne k$,
$$
       \mathbb E|H_{jk}-d_F(z_j+z_k)|^2
                         \le (m-2)/(b_*+1-m).                    \tag{4}
$$
Fix $z_j,z_k$ and set $a=z_j+z_k$. In terms of $x=z_j+t$ the allowed set is $L_a$ with the other $m-2$ values $z_j+z_l$ forbidden locally in every coordinate. These extra lists are independent uniform with replacement on the full spaces. At a single position, after averaging the list, $x_i$ is uniform on $L_{a_i}$ by symmetry of exclusions within it. Relative to this marginal its conditional density given the list is a constant on the surviving letters and zero elsewhere. Its mean squared deviation from one is the ratio of the number removed from $L_{a_i}$ to the number surviving, at most $(m-2)/(b_i+1-m)$. Apply the product centered norm estimate of §1 from $x$ to the extra lists, on the function $F(x)F(x+a)$. Its conditional expectation given the lists is precisely $H_{jk}$. This proves (4). In particular there is no conditioning of the original sampling of the $z_l$ on a common success event.

For the eigenvalues of $H/m$, Hölder gives
$$
      \operatorname{tr}((H/m)^4)
           \ \ge\ \big(\operatorname{tr}((H/m)^2)\big)^3 ,
$$
since their sum is at most one. By (4) and Jensen the expectation of the right side is at least $((1-1/m)D(F)-o_m(1))_+^3$. For the left, index tuples with repetitions cost at most $6/m$. For distinct indices replace the four entries by the corresponding $d_F$ values using (4), telescoping with unit bounds. The mean product so obtained is the fourth trace of the full-group kernel $d_F(z+z')$, hence $\sum_\xi \widehat d_F(\xi)^4$ by the Walsh basis. Consequently
$$
      D(F)^3\le\sum_\xi\widehat d_F(\xi)^4+o(1),                  \tag{5}
$$
uniformly by first fixing $m$ and taking $b_*$ large and then taking $m$ large. Only finitely many test points were translated together.

## 5. Identifying the coefficients

For a uniform difference $a$ and uniform $x\in L_a$, put $y=x+a$. At each position $x_i,y_i$ both have uniform nonzero marginal, and conditional on $x_i$ the second is equal with probability $1/(b_i+1)$ and otherwise uniform distinct. The centered norm is $1/(b_i^2-1)$ by the off-diagonal kernel formula. Therefore
$$
     \left|\widehat d_F(\xi)-\left(\mathbb E_P F\chi_\xi\right)^2\right|
                                          \le 1/(b_*^2-1)          \tag{6}
$$
simultaneously for all $\xi$, by applying the product estimate to the two copies of $F\chi_\xi$. Since $D(F)=\sum_\xi\widehat d_F(\xi)^2$, (6) gives the lower bound in (1). For the upper bound combine (5) with
$$
       \sum_\xi\widehat d_F(\xi)^4\le
                        (\beta(F)^2+1/(b_*^2-1))^2 D(F).
$$
If the claimed uniform upper bound failed by a positive constant on a sequence, $D$ would be bounded below there, permitting division and giving a contradiction. This proves (1).

## 6. A restricted sum correlation

Use independent positions with $t_i$ uniform nonzero, $r_i$ uniform outside $\{0,t_i\}$ and $w_i$ uniform outside $\{0,t_i,r_i\}$. For any real tests $G,H$ bounded by one on the indicated pairs and $F$ as above,
$$
       \left|\mathbb E G(r,t) H(w,t) F(r+w)\right|^4
                              \le D(F)+o(1).                     \tag{7}
$$
In particular the auxiliary $t$ may be shared by the tests, with no bound on the number of letters.

Apply Cauchy discarding $G$ and draw $w,w'$ conditionally independently given $r,t$. Put $a=w+w'$. The squared correlation is bounded by the mean of
$$
                      H(w,t)H(w',t) F(x)F(x+a),\qquad x=r+w.
$$
The difference law has independent zero probabilities $1/(b_i-2)$ and uniform nonzero values by linear symmetry. At fixed $t,w,w'$ the basepoint $x_i$ is uniform on $L_{a_i}$ excluding $w_i,w_i+t_i$ because $r_i$ must avoid $0,t_i,w_i,w'_i$. Given just $a_i$, $x_i$ is uniform on $L_{a_i}$: the linear group stabilizing $a_i$ is transitive there, also for $a_i=0$. Thus the conditional density deviation calculation of §4 costs at most $2/(b_i-3)$ in squared norm. Tensorizing at fixed $a$, replace the last product by $d_F(a)$ with error at most $\sqrt{2/(b_*-3)}$ in the integral. The resulting bound is at most $(D_q(F))^{1/2}$ by Cauchy for $q_i=1/(b_i-2)$. Square and apply (3) to prove (7).

This last step uses the averaged $t$ law. It does not assert a convolution bound uniformly at every fixed list of forbidden letters.

