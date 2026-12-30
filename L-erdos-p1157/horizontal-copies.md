# Several independent centre coordinates over one projected row

[PROOF mod the earlier graph results, provisional hand proof.] The construction here concerns a finite auxiliary graph. In [the four-mark application](horizontal-mixed.md) the copies are coupled over their readings, not sampled independently after the graph has been fixed. This is important even when there are just two copies.

## 1. The graphs

Let $D>1$ be fixed and coprime to six. Write $R=\mathbb Z/D$ and $Z_m=\bigwedge_R^2 R^m$. As in [ring product §§1–2](horizontal-product-rings.md), let $b=\Lambda_D$ be the maximum of the limiting primitive independence fractions of the primary horizontal graphs. All averages on finite groups use uniform probability. Put $a=\lambda_{3,l}$ for the analogous ring with modulus $3^l$, $l\ge1$ fixed. Fix $j\ge1$.

Consider the following walk $N_m$ on $R^m\times Z_m^j$. From $(r,z_1,\ldots,z_j)$ choose $s$ uniformly, choose $h$ uniformly in $[j]$ and take
$$
                  z'_h=z_h+r\wedge s.
$$
All other $z'_k$ are independent fresh uniform. The new row is $s$. This is symmetric and transitive by common translation of rows by $d$ and addition of $d\wedge r+c_k$ to each centre coordinate with arbitrary $c_k$. Its vanishing threshold is
$$
                              b^j.                                 \tag{1}
$$

We first verify a local fact for the ordinary $R$ walk ($j=1$). For marks $U_m(r,z)\in[0,1]$ with vanishing walk average, write $\mu_m(r)=\mathbb E_z U_m(r,z)$. Then
$$
                  \mathbb E_r(\mu_m(r)-b)_+=o(1).                   \tag{2}
$$
In bounded dimensions the holding probability suffices. For growing dimension suppose a positive fraction of rows have mean $>b+\epsilon$. Fix $k$ so large that on the product of the primary graphs of dimension $k$, retaining only steps nonzero modulo every prime, the independence fraction is $<b+\epsilon/2$. Such $k$ exist by the ordinary product walk bound and the $o(1)$ mass excluded at large $k$. Take independent uniform $d\in R^m$ and linear $L:R^k\to R^m$. The probability all $d+Lr$ lie in those high rows, $r\in R^k$, is bounded below independently of $m$ by the abelian counting input of [integer charts §2](ramsey/integer-charts.md), applied with the homomorphisms from the $k$ column variables. The statement also follows from the blocked density Hales–Jewett argument by sampling a fixed larger affine grid first.

Pull back by
$$
    (r,z)\longmapsto
           (d+Lr,c+d\wedge Lr+(\textstyle\bigwedge^2 L)z)
$$
with independent uniform $c\in Z_m$. Conditional on $d,L$ in the preceding event the expected pullback mean exceeds $b+\epsilon$. Consequently with positive unconditional probability the mean exceeds $b+3\epsilon/4$. On the finite graph this forces a positive edge product bounded away from zero (threshold the marks at $\epsilon/8$). Yet each primitive edge, before imposing that event, has exactly the full walk law under the map. Indeed its projected difference has entries generating the unit ideal, hence uniform image under $L$, and $d,c$ randomize the first vertex. A union bound contradicts vanishing. This proves (2).

Now let $f$ be a mark with vanishing $N_m$ average. For each $h$, $U_h=\mathbb E(f\mid r,z_h)$ has vanishing ordinary walk average by the independent other coordinates on the two ends. Threshold $U_h$ at a level tending to zero sufficiently slowly to keep this property for $F_h=1_{\{U_h>\tau\}}$. The original mark loses at most $j\tau$ outside the intersection. Apply (2) to each $F_h$ and use conditional independence given $r$ under the original vertex measure. This proves the upper bound in (1). Conversely multiply $j$ copies of a primitive independent indicator pulled back from a maximizing primary factor. The excluded step mass is $o(1)$ and the mean is at least the $j$th power of its mean by Jensen. Thus (1) holds.

## 2. A finite list of labelled edges

Tensor the ternary horizontal walk at precision $l$ with $N_m$ in (1), with the same growing dimension. The vanishing threshold is
$$
                      c=\max(a,b^j)                                \tag{3}
$$
by [soft products §§1–2](ramsey/soft-products.md) and the separate lower examples. For every $\eta>0$ there is a finite simple graph $J$ with an edge, independence ratio $\sigma\le c+\eta$, and projected vectors and centre labels
$$
       (r_{i,3},b_{i,3}),\qquad (r_{i,R},b_{i,1},\ldots,b_{i,j})
$$
at each vertex $i$. Every edge $ik$ carries an index $h(ik)$ satisfying
$$
     b_{k,3}-b_{i,3}=r_{i,3}\wedge r_{k,3},\qquad
     b_{k,h}-b_{i,h}=r_{i,R}\wedge r_{k,R}.                          \tag{4}
$$
Here and below the subscript $3$ on the first *group* labels means the ternary component. It is separate from index $h=3$ in the $R$ component. At each vertex the incident projected differences reduce to independent vectors modulo each prime in the corresponding component.

Indeed, the $o(1)$ mass of steps nonprimitive at some prime can first be discarded. Above any fixed density strictly between $c$ and $c+\eta$ the remaining edge probability has a uniform positive lower bound in large dimension, by (3). Apply the random thinning of [horizontal squares §2](horizontal-squares.md) to this labelled walk, retaining $O(|V|)$ independent samples for vertex set $V$ and storing the chosen $h$. The union bound against all subsets works at a sufficiently large fixed sampling rate. Conditional on the number of incident samples at a vertex, the projected differences are independent uniform primitive vectors, by symmetry and the sampling law. The counts are tight. Hence isolating the vertices with a dependence costs $o(|V|)$ in the independence bound and removes all repetitions. This proves the assertion, taking a smaller margin as necessary. The label $h$ singles out only one required equality in the second part of (4).

## 3. Coupling over readings

Here is the probability observation used later. Fix any common environment. For each of $j$ laws $\mu_h$ on finite spaces take a finite-valued record $\Sigma_h$ on a common alphabet, with laws $\pi_h$. Denote by $\omega(s)=\min_h\pi_h(s)$ their common submeasure and $d=1-\sum_s\omega(s)$. Then $d\le\sum_{h>1}\|\pi_h-\pi_1\|_{\rm TV}$. Use the following joint experiment.

* On mass $\omega(s)$ take the inputs independently from $\mu_h$ conditioned on $\Sigma_h=s$.
* On the remaining mass couple the remainders by a normalized product, omitted if $d=0$.

Every marginal is exactly $\mu_h$. Denote the first branch by $B$. Suppose a flag $D(s)\in[0,1]$ and weights $w_i(s)\in[0,1]$ are prescribed. If $U_{ih}\in[0,1]$ are observations with
$$
 e_{ih}=\mathbb E_{\mu_h}
    \left|\mathbb E_{\mu_h}(U_{ih}\mid\Sigma_h)-w_i(\Sigma_h)\right|,
$$
then
$$
 \mathbb E\,1_B D(\Sigma_1)\prod_h U_{ih}
        \ \ge\ \mathbb E_{\mu_1}D(\Sigma_1)w_i(\Sigma_1)^j
                     -d-\sum_h e_{ih}.                             \tag{5}
$$
This follows by multiplying conditional means on the common branch, telescoping and using $\omega\le\pi_h$. There is no minimum atom assumption. Any cost involving just one input $h$ is charged at its original marginal by dropping the branch indicator and other restrictions on a nonnegative integrand. All statements can be averaged over the environment.
