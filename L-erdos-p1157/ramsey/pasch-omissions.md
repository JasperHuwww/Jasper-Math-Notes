# Uniqueness and the sail count at the nonsail endpoint

[Local proof, provisional.] Use [Pasch gluing](pasch-gluing.md), including its notation $V=\mathbb F_2^d$, $n=2^d-1$, $G=\mathbb F_2^k$, $q=2^k$, $m=q-1$, $N=nm$, with $k\ge2$ fixed. The actual system has arbitrary full Latin fillings with independent relabellings on one prescribed part per base line, with uniform single images. All conclusions about randomly relabelled systems are simultaneous high-probability statements. The assertions on the potential tables do not use a random host.

## 1. Removing the exceptional lines

Let $\ell_x:A_x\to G$ omit $g(x)$. The rule selects just the transversal triples with label sum zero. Write $b_L=\sum_{x\in L}g(x)$ for each binary line $L$. In the conclusion of Pasch gluing §6 we may impose
$$
                         b_L\ne0\quad\text{for every } L.          \tag{1}
$$
In fact extend $g$ to zero arbitrarily. Use the fixed list of $q^2$ patterns given by the equation $x+y+z=0$ over $\mathbb F_2$ with colours $(a,b,a+b)$ for $a,b\in G$. This equation has complexity one and the induced removal theorem applies to a finite list with this fixed palette. See [Fox, Tidor and Zhao, Example 1.11 and Theorem 1.14](https://arxiv.org/pdf/1911.03427#page=5). Each density is $o(1)$ by the conclusion with exceptional lines, since dependent pairs cost $O(1/n)$. Recolour $o(n)$ nonzero points to avoid every pattern. In the nonzero domain every solution automatically has distinct points. For a changed point translate its injection by the difference of the two omissions. The changed points affect only $o(n^2)$ lines and $o(N^2)$ actual blocks. This use of removal gives no uniform rate as $k$ grows. Under (1) extend $g$ to zero by **any** nonzero value to obtain a sum-free graph on the full domain. Indeed each dependent pair gives the test value $g(0)$.

## 2. Uniqueness of the coordinates

For two such rules satisfying (1) on almost all lines the following are equivalent.

* They differ on $o(N^2)$ actual blocks.
* Their potential tables agree on all but $o(n^2)$ lines.
* There are $D\in GL(G)$ and a linear map $a:V\to G$ such that
$$
                 \ell'_x(t)=D\ell_x(t)+a(x)
                 \quad\text{for every tag at all but }o(n)
                     \text{ points }x.                            \tag{2}
$$

For the first implication the expected actual difference for a fixed pair is the sum of the table differences divided by $m$. The line contributions are independent and bounded by $m^2$. Apply bounded differences and a union bound over at most $(q!)^{2n}$ pairs to obtain error $o(N^2)$ uniformly. The last condition clearly implies the first two because the shifts sum to zero on each line. It remains to prove the deterministic middle implication.

Use the bijections $v_x=\ell_x+g(x)$ and the primed versions, both onto $G^*=G\setminus\{0\}$. Define $\phi_x=v'_x v_x^{-1}$ and extend by fixing zero. On any line with equal tables and both constants nonzero, the three permutations satisfy
$$
   \phi_x(u)+\phi_y(v)+\phi_z(w)=b'_L
     \quad (u,v,w\ne0,\ u+v+w=b_L).                               \tag{3}
$$
For $h\ne0$ take $u,v\notin\{0,h\}$ with $u+v\ne b_L$. Comparing with $(u+h,v+h,w)$ makes the $h$-derivatives of $\phi_x,\phi_y$ agree at $u,v$. For $q\ge8$ any two eligible $u$ have a common such $v$ by excluding at most four values. At $q=4$ the two eligible $u$ form a single $h$-pair and $v=u$ works. Thus each derivative away from zero is constant across the three roles. As in Pasch gluing §2.1, telescoping along three nonzero inputs makes the derivative function additive, and the omitted zero forces the affine constant to vanish. Consequently all three permutations equal a single invertible linear map and $b'_L$ is its image of $b_L$.

Almost every ordered pair of different points now has the same linear permutation at both ends. Fixing one typical end gives a common $D$ outside $o(n)$ points. Put $f(x)=g'(x)+Dg(x)$ and set $f(0)=0$. Then $\epsilon=\Pr_{x,y}[f(x)+f(y)\ne f(x+y)]=o(1)$. For every fixed $x$, two independent draws of $f(t)+f(x+t)$ agree with probability at least $1-2\epsilon$ by applying the test to $(t,t')$ and $(x+t,x+t')$. Hence its mode $a(x)$ has mass at least $1-2\epsilon$. For $6\epsilon<1$ the three modal differences at steps $x,y,x+y$ can be attained together at $t,t+x,t$ by a union bound. Telescoping gives additivity, and $a$ differs from $f$ on at most the fraction $\epsilon/(1-2\epsilon)$. This proves (2). For exact equality on all potential tables with (1), the same proof gives (2) everywhere.

## 3. Sails as a test of the omitted values

Extend $g$ to zero as in §1. Define
$$
 \mathcal E(g)=\Pr_{x,u,v\in V}
       [g(x)+g(x+u)+g(x+v)+g(x+u+v)=0]                            \tag{4}
$$
with independent uniform draws. This probability is unchanged up to $o(1)$ by (2). For any mark at the endpoint in Pasch gluing §6, with corrected omission $g$, the number of unordered marked sails is
$$
            \frac{N^3}{6m^7}
          \big(q^3-7q^2+21q-28+7\mathcal E(g)+o(1)\big).           \tag{5}
$$
Conversely (5) holds for each of the zero-sum rules with (1).

A base sail spans a Fano plane $W$ and uses its seven nonzero points. Its hub and two transversal hits form a basis, with the third hit their two-hit sum. Thus the four zero-sum tests on labels are equivalent to the restriction of one linear map $T:W\to G$. Its values must avoid all seven prescribed $g(x)$. By (1) the set of agreements contains no line. A set without a line in this plane has size at most four, since translation by one of its members yields a disjoint set. A line-free triple is a basis, with exactly one possible fourth point to remain line-free, the sum of that basis. These seven four-sets are the complements of lines. Inclusion-exclusion counts the allowed maps as
$$
 P_W=q^3-7q^2+21q-28+z_W,\qquad
 z_W=\#\{C\text{ a four-set as above}:\ \sum_{x\in C}g(x)=0\}.     \tag{6}
$$
Indeed the $35-7$ allowed triples each determine one map, and a four-set is consistent precisely under the displayed parity. A uniform four-set in a uniform $W$ is the affine plane in (4) conditioned on $x,u,v$ being linearly independent. Therefore $\mathbb E_W z_W=7\mathcal E(g)+O(1/n)$.

Each plane has 28 base sails from seven hubs and four nonincident transversals. There are $n(n-1)(n-3)/6$ base sails. Every one of the $P_W$ assignments succeeds in the four distinct Latin tables with probability $m^{-4}$. The normalization after dividing by $N^3$ is therefore $1/(6m^7)$ to leading order. Changing one relabelling affects $O_m(n)$ such lifts, so concentration at any fixed normalized accuracy has failure probability $\exp(-\Omega_m(n^2))$ with the accuracy held fixed. This permits the union over $(q!)^n$ rules. Sails with projected degeneracies cost $O_m(n^2)$ by [triangle products §8](triangle-products.md). Changing $o(N^2)$ actual blocks costs $o(N^3)$ sails by the one-block bound. This proves (5) even for rules fitted to the observed host. The extension to the remaining lines of a plane is only a potential label extension. Actual occupancy of the remaining blocks is a separate event.

## 4. General bounds on the energy

The derivative $g(x)+g(x+h)$ omits $g(h)$ for each $h$, so its collision probability is at least $1/(q-1)$. Averaging gives this lower bound for (4). A random independent choice at each point in a fixed affine hyperplane avoiding zero gives $\mathcal E=2/q+o(1)$ for some choices, by averaging over independent triples and bounded differences. Constant nonzero omissions give the upper endpoint $1$. Conversely $\mathcal E=1-o(1)$ forces closeness to an affine function. Fix a translate $t$ for which $x\mapsto g(t+x)+g(t)$ passes the additivity test with error $o(1)$, using (4). Apply the modal argument of §2. Its affine constant is nonzero by (1), so by (2) these upper-end rules reduce to constant omissions. No uniqueness of the per-point tag bijections follows from a sail count alone.

