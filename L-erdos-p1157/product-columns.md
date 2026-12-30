# Products on a matching and three-column correlations

[PROOF, local draft for audit] Work at half density with $o(n^3)$ boxes. Follow [reverse words §§3–7](reverse-words.md) with sign kernels $f,g,h$ on $XY,XZ,YZ$. We start without a reversal hypothesis. The first step localizes the six-cycle sign argument there to dense subfamilies with no uniformity requirement on their labels.

## 1. No positive fraction can have a common product at each label

For a real edge $e=(p,b,z)$ put
$$
          u_e(s)=f(p,s)h(s,z),\qquad b_e=b.
$$
Write $d$ for normalized Hamming distance. Then
$$
 \lim_{\epsilon\downarrow0}\limsup_n
  n^{-2}\sum_{b\in Y}\ \max_{v\in\{\pm1\}^Y}
        \#\{e:b_e=b,\ d(u_e,v)\le\epsilon\}=0 .                   \tag{1}
$$
This also holds for distance modulo an overall sign, by splitting a projective ball into two ordinary balls.

Otherwise on a subsequence take $D$ of size $\Omega(n^2)$ and vectors $v_b$ with $u_e\simeq v_{b_e}$ uniformly for $e\in D$. Put
$$
                  \xi(e,e')=u_e(b_{e'})u_{e'}(b_e).
$$
For two edges sharing their $X$ or their $Z$ endpoint, $\xi=-1$ except for $o(n^3)$ ordered choices by the corresponding angle estimate. At a shared $X$ endpoint in $D$, the same holds with $v_b(b')v_{b'}(b)$ in its place. Indeed after fixing one edge any specified other label is possible at most once at that endpoint. Thus for $J_p=\{b:(p,b,z)\in D\text{ for some }z\}$,
$$
      \sum_p\#\{b,b'\in J_p:v_b(b')v_{b'}(b)\ne-1\}=o(n^3).
$$

Choose a single $p$ with $o(n^2)$ bad pairs in $J_p$ and with $\Omega(n^2)$ edges of $D$ labelled in $J_p$. Such a $p$ exists because the sum of these edge counts is the sum of squares of label multiplicities, at least $|D|^2/n$. Keep this dense subfamily $D'$. Now $\xi=-1$ for all but $o(n^4)$ ordered pairs of its edges. A bad pair of labels costs at most $n^2$ choices. An error in $u_e$ on a test label costs at most $n$ choices of the other edge.

Use $D'$ as a simple bipartite graph on $X,Z$. It has $\Omega(n^6)$ labelled copies of a six-cycle with repetitions allowed. Indeed the count equals the sum of squared numbers of three-step paths at each pair of endpoints, and there are $\Omega(n^4)$ such paths, for example by trimming to minimum degree $\Omega(n)$. The nonsimple copies cost $O(n^5)$. For the six successive edges,
$$
                             \prod_{i<j}\xi(e_i,e_j)=1 .
$$
This follows by including $u_e(b_e)=1$ and pairing the two occurrences of every vertex at each test label. Yet exceptional adjacent pairs cost $o(n^3)n^3$ copies and exceptional nonadjacent pairs cost $o(n^4)n^2$. The remaining copies give fifteen negative signs, a contradiction.

## 2. A strict sign bias at almost every active test of a hole

Take only the hypothesis $K_3^Y=o(1)$ in addition to the half regime. For each hole $(a,b)$ in $XY$ use the triangles
$$
             (a,s,t),\quad(r,b,t),\quad(r,s,c_s)
$$
with all three outer pairs missing. Write $S_{ab}$ for the set of their internal $s$. These indices are distinct at a hole, and $|S_{ab}|=n/4+o(n)$ in mean absolute error over the holes. Ignore exceptional holes of size below $n/8$, which have mass $o(1)$. Choose the hole uniformly and $p$ independently uniformly, restricting to $F(p,b)=1$ and writing $z=L(p,b)$. Put
$$
       \eta_{ab}(p)=g(a,z)\ \mathbb E_{s\in S_{ab}} g(p,c_s).
$$
Then
$$
       \lim_{\lambda\downarrow0}\limsup_n
         \Pr\big(F(p,b)=1,\ \eta_{ab}(p)\le\lambda\big)=0.          \tag{2}
$$
An analogous assertion holds on the other side by interchanging $X,Z$. This is a lower-tail statement on active tests, without a claim of a fixed uniform positive bound.

By [reverse words (6)](reverse-words.md) the product $g(a,z)g(p,c_s)$ is positive if $F(p,s)=1$ or $H(s,z)=1$, except with $o(1)$ averaged error under these choices and uniform $s\in S_{ab}$. Each of the two conditions separately has frequency $1/2+o(1)$ in mean absolute error over the choices of hole and active test. For a fixed hole this uses the cut bound on the set $S_{ab}$ and injectivity of $p\mapsto z$. Hence
$$
       \eta_{ab}(p)\ge
       \Pr_{s\in S_{ab}}(u_{(p,b,z)}(s)=-1)-o_{L^1}(1).            \tag{3}
$$
Indeed twice the size of the union minus one, in relative units, equals the size of the symmetric difference plus the two marginal errors.

If (2) fails, after passing to a subsequence take $\Omega(n^3)$ triples $a,b,p$ for which $u_e$ is positive on all but $o(n)$ members of $S_{ab}$, at a uniform vanishing tolerance, where $e=(p,b,z)$. Now $\#\{s:u_e(s)=1\}=n/2+o(n)$ in mean over real edges by cut counting on $f,h$ and the injective projection to $p,z$. Also for almost all $a,b,p$ in this sample,
$$
             |\{s:F(a,s)=1,\ u_e(s)=1\}|=n/4+o(n)
$$
by the cut estimate on $F$ for the fixed set given $b,p$. We may enforce this and the usual size of $S_{ab}$ on the retained sample. Thus $u_e$, restricted to the positive entries of $F(a,\cdot)$, agrees up to $o(n)$ positions with the sign of membership in $S_{ab}$.

Pair two such tests $p,p'$ at the same $a,b$. There are $\Omega(n^4)$ choices by Cauchy–Schwarz. The corresponding products $u_e,u_{e'}$ differ on $o(n)$ positions of $F(a,\cdot)=1$. For fixed $b,p,p'$ the set on which they differ is independent of $a$. By cut discrepancy again, on all but $o(n^4)$ choices the number of differences on this row equals half the total with error $o(n)$. Hence $d(u_e,u_{e'})=o(1)$ on a positive proportion of choices with a uniform vanishing tolerance. Drop $a$ at cost at most $n$. This leaves $\Omega(n^3)$ near-equal pairs with the same label, contradicting (1) by taking a largest ball at each label.

## 3. A necessary mixed correlation

Suppose now $K_5(X,Z;Y)=o(1)$. Then for some constant $\kappa>0$ the relation
$$
     \langle f_s g_c,g_{c'}\rangle\ge\kappa,\qquad
     \langle g_c,g_{c'}\rangle\le 1-\kappa                          \tag{4}
$$
has both properties below. Here $\gamma_F$ is the normalized operator norm of $f$.

* At least $\kappa n^2$ real edges $(r,s,c)$ have **some** $c'$ satisfying (4).
* At least $\kappa n$ letters $c'$ each admit $\kappa n$ distinct $s$ with real edges $(r_s,s,c_s)$ satisfying (4) at $c=c_s$. In this list one can select at least $\kappa/\gamma_F^2$ pairwise $\kappa$-separated columns $g_{c_s}$ in ordinary Hamming distance.

To prove this, fix a typical hole and put $w(p)=Z_p(a,b)$ as in [odd extension](odd-extension.md). In formulas below the errors are averaged over holes. Put
$$
         \mu=\mathbb E_{s\in S_{ab}}g_{c_s},\qquad
         \nu=\mathbb E_{s\in S_{ab}}f_s g_{c_s},\qquad
         q(p)=w(p)\mu(p).
$$
On active tests $w(p)=g(a,z)$ aside from negligible errors. Thus (2) applies to $q$ there. On **all** tests, [odd extension (2)](odd-extension.md) implies
$$
                            \mu+\nu=w+o_{L^1}(1)                  \tag{5}
$$
since $1+f_s$ vanishes outside $F(p,s)=1$ and $\mathbb E_{s\in S_{ab}}f_s(p)=o_{L^1}(1)$ by cut discrepancy. In particular $q$ is bounded above by one and has negative part of vanishing mean, since $w\nu\le1$.

By [signed transfer (17)](signed-transfer.md), the mean over red $(r,s,c)$ and $p$ of
$1-V_p(r,s)g(p,c)$ is bounded below by a positive constant. The same holds in the triangle law, and there it still holds if multiplied by $F(p,b)$. Indeed at a fixed central edge the test function of $p$ is fixed, and each eligible move produces a distinct $b$, since $b$ and $r$ specify $t$. By the cut bound on $F$, averaging over these $b$ and $p$ inserts a factor $1/2$ with absolute error $o(n^2)$ per central edge in the unnormalized count. The central edge has $n/4+o(n)$ moves in mean. Invariance of $V$ gives $V_p(r,s)=w(p)$ in the averaged triangle law. Replacing the triangle law by a uniform hole and then a uniform $s$ costs $o(1)$ in total variation by the mean hole sizes. Consequently
$$
            \mathbb E_{a,b,p} F(p,b)(1-q(p))\gg1.
$$
With (2) and the negative-part estimate, this implies
$$
          \mathbb E_{a,b}\langle \mu,\nu\rangle
             = \mathbb E_{a,b,p}q(p)(1-q(p))+o(1)\gg1.           \tag{6}
$$
In detail take $\lambda>0$ small enough to discard less than half the displayed mass on active tests, then use $q\ge\lambda$ there. The inactive part contributes at worst $-o(1)$.

Expanding (6) gives a positive proportion of ordered pairs $s,s'\in S_{ab}$ at the same hole with $\langle f_s g_{c_s},g_{c_{s'}}\rangle\ge\epsilon$ for some fixed $\epsilon>0$. There are $\Omega(n^4)$ such records. Write $c=c_s,c'=c_{s'}$. For almost all records,
$$
  \epsilon\le |\langle f_s,1\rangle|+2d(g_c,g_{c'}),\qquad
  \epsilon\le |\langle f_s,w g_{c'}\rangle|+2d(g_c,w).
$$
The first absolute term tends to zero in mean by degree concentration. The second does too, since for fixed $a,b,s'$ one has
$\sum_{s\in S_{ab}}\langle f_s,wg_{c'}\rangle^2\le n\gamma_F^2=o(n)$.
Thus we may require both distances at least $\epsilon/4$. We may also require $\langle f_s,wg_c\rangle\ge\epsilon/4$ since $\langle f_s,wg_c\rangle=2d(w,g_c)+o_{L^1}(1)$ by the same sign test as in (5), and any first triangle occurs at most $n$ times in the count.

A real edge at the first centre $(r,s,c)$ costs at most $n^2$ choices, since $t$ determines its triangle and there are at most $n$ choices of $s'$ there. This proves the first assertion. Conversely $\Omega(n^3)$ choices of $a,b,s'$ have $\Omega(n)$ surviving $s$ each. At most $n^2$ such choices have a prescribed $c'$, since the second central edge then has at most $n$ choices and the moving letter at most $n$. Keep one successful $a,b,s'$ for each of the resulting $\Omega(n)$ letters $c'$. The $s$ at this hole are distinct. As in [intermediate columns (5)](intermediate-columns.md), any ball of radius $\epsilon/16$ about one of the first $g_c$ contains at most $64n\gamma_F^2/\epsilon^2$ indices. Indeed all their $f_s$ have inner product at least $\epsilon/8$ with the product of $w$ and the centre of that ball. Greedy selection proves the second assertion.

The packing in this statement holds **at fixed $c'$**. At a fixed first central edge the second letters might all lie close to $w$. The estimate above controls $d(g_c,w)$, not $d(g_{c'},w)$.

## 4. A sufficient condition for positive reversal probability

If at every fixed $\epsilon>0$ only $o(n^2)$ occupied pairs $s,c$ satisfy
$$
                 \max_{c'}\mathbb E_p f_s(p)g_c(p)g_{c'}(p)
                      \ \ge\epsilon ,
$$
then the odd reversal probabilities $K_j(X,Z;Y)$ have positive liminf for every fixed odd $j\ge5$. This follows from the first assertion by subsequences and [odd extension](odd-extension.md). The maximum over $c'$ is important here. Averaging over all $c'$ would already give a small quantity by cut discrepancy. There is also a version testing the incoming lists in the second assertion. None of the implications proves a strict density gap at one half.
