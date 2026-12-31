# A one-percent prime-field bound from two contact estimates

[PROOF mod LIT, provisional hand proof. Independent challenge requested.] This strengthens [horizontal parity](horizontal-parity.md), using its small-degree argument in one range and a second count in the other. We need the cancellation estimate [horizontal envelope §3](horizontal-envelope.md) but neither its residue obstruction nor its results about direction sets. All statements here are for prime $p\ge10^7$ unless otherwise specified.

## 1. Planar stability

For $S$ in the prime projective plane use $t=p+2-|S|$, $k_L=|S\cap L|$ and $h=\sum_{k_L\ge3}\binom{k_L-1}2$. If
$$
             0\le t\le .011p,\qquad h\le .00008p^2,                \tag{1}
$$
then all but at most $2.06h/p$ of its points lie on one nonsingular rational conic.

Delete points with $e_a=\sum_{L\ni a}(k_L-2)_+>p/5$. There are at most $15h/p$ such points. Reset $t,h$ to the retained values and put $s=p+2-t$. Now $t\le.0122p,\ s\ge.9878p$. Use the construction of [horizontal parity §2](horizontal-parity.md) with $l=\lceil .041p\rceil$. It works since $\binom{l+2}2>10h$, and for each retained point
$$
        s-1-l-2e_a>l+2t+2e_a.
$$
This last inequality allows the whole-pencil zeros of the mask. Initially $r\le l,\ D=r+2t\le .065401p$. For the reduced forms $P,Q$, (3) and (4) of [horizontal envelope](horizontal-envelope.md) give
$$
               (s-4D)r\le6h.                                     \tag{2}
$$
Indeed the proof of that inequality uses only the identities on all retained pencils, Bézout and $k-1\le\operatorname{mult}_v Q$ for a rich dual point with $k$ pencils. It does not need the smaller asymptotic range from the beginning of that note. Thus $r\le.000662p$ by the initial $D$ bound, and then $D\le.025062p$ and $r\le.000542p$ by iterating (2). In particular
$$
                 D\le.025p,\qquad 0<f\le D+r\le .0255p.             \tag{3}
$$
Here $F$ of degree $f$ is the product of the odd-multiplicity factors of $PQ$. Positivity follows by the sign obstruction since $\binom s2-3h-Dr>s^2/4$. The even contact property is unchanged.

## 2. Two lower bounds on the contact count

Let $N$ count distinct rational points on $F$ that lie on at least one of the selected pencils. Include singular points. The small-degree estimate in [horizontal parity §§3–4](horizontal-parity.md) says
$$
             2N\ge sf-7 f^2-3\sqrt{2h}\,f-2fD.                    \tag{4}
$$
There is a second bound
$$
                           2N\ge sf-2sr .                          \tag{5}
$$
Indeed on $a^*$ the order of $F$ at any point is at most the order of $PQ$, equal there to $2\operatorname{ord}(Q|_{a^*})+2\operatorname{ord} H_a$. Positive orders of $H_a$ are exactly simple zeros at rational directions carrying just $a$ from the retained set. Each such dual point belongs to only one selected pencil. Sum only over contacts on $F$ and use the degree $r$ on each pencil. This argument allows arbitrary common zeros and multiple concurrence.

Suppose no nonsingular rational conic contains at least $.72p$ retained points. We claim
$$
                            2N\le(.8p+4f) f.                       \tag{6}
$$
For an irreducible component of degree $d\ge3$ use the argument of [horizontal parity §5](horizontal-parity.md) including singular points. The determinant there also has local intersection multiplicity at least five at every rational affine singular point. The four differentiated rows vanish there since the gradient of the component vanishes, and hence the determinant has multiplicity at least four. The multiplicity of the curve is at least two. The same Bézout estimate, now for all rational points, is $d(2p+10d-10)/5+d$. It applies since $2d<p$. For a linear component all contacts must be at intersections with other components by parity, giving at most $f-1$ points. For a conic component at most $2(f-2)$ points are at component intersections. Every other contact gives a distinct tangent pencil. If there are five such rational contacts the conic is rational by comparison with its Frobenius conjugate. Its dual then gives a nonsingular rational conic containing the corresponding retained points. Thus we get at most $.72p+2(f-2)<.8p$ contacts on each conic component. Summing these upper bounds proves (6).

Put $v=f/p$. When $v\le .0085$, (4) contradicts (6) by
$$
                .9878-11\cdot .0085-3\sqrt{.00016}-.05>.8 .
$$
For $.0085\le v\le .0255$ use (5). By convexity it suffices to check
$$
           4v+\frac{2(1+2\cdot10^{-7})\cdot .000542}{v}<.1878
$$
at both endpoints. Thus there is a conic with at least $.72p$ retained points. Every retained point off it would lie on at least $.72p-(p+3)/2>p/5$ secants between retained conic points, impossible by pruning. Therefore all retained points lie on the conic. Each original point outside it lies on at least $.9878p-(p+3)/2$ secants joining retained points. Each such line with $k$ original points pays for $k-2$ of these incidences from its original weight, proving the claim in §1 since $2.06(.9878p-(p+3)/2)\ge p$.

## 3. Proportional gap for partial ovoids

We obtain
$$
                  \boxed{\quad\mu(p)<p^2+1-p^2/100.\quad}           \tag{7}
$$
Suppose $n=p^2+1-b$ is attained and $B=b/p^2\le.01$. For outside poles $z$ use [horizontal pencils §2](horizontal-pencils.md), in particular the two lists of ordinary secants. Recall $D_z=p+1-m_z$ with $m_z$ the size of the section, $h_z$ its weight, $g_z$ the total excess over two on rich lines through $z$, and $W_z$ the combined ordinary secant count. The first two moments give
$$
      S_2=\sum D_z^2\le .00010001p^5,\qquad
      \sum(D_z-Bp)^2\le.02001p^4
$$
by the same expansion as in [horizontal parity §7](horizontal-parity.md). Thus at most $.00201p^3$ poles have $D_z>.011p$. Also $\sum g_z\le H=\sum h_z$ and $(1-16B)H\le55S_2$ as in [horizontal ovoids §3](horizontal-ovoids.md). In particular $H\le66 S_2$. At most $.147 p^3$ poles have $h_z+g_z>.09p^2$.

For the remaining poles, substitute $L_z=p^2-pm_z+\binom{m_z}2-h_z$ into [horizontal pencils (3)](horizontal-pencils.md). It gives
$$
      W_z\ge p^2-b-(p-1)D_z-2(h_z+g_z)\ge .799p^2.
$$
Since $\sum W_z h_z\le p^2S_2/2$, among these poles at most
$$
             \frac{p^2 S_2}{2\cdot .799p^2\cdot .00008p^2}
                      <.783p^3
$$
have $h_z>.00008p^2$. Therefore more than $.06p^3$ outside poles give augmented sections satisfying (1). The pole itself is clean, hence retained. Each conic contains that pole and at least $.9878p-1$ chosen points. As in [horizontal parity §7](horizontal-parity.md), $.06p^3(.9878p-1)>n(p+1)$ forces two poles using a common isotropic line. The [matched pencils](horizontal-ovoids.md) give at least $p/4-5\sqrt p/4-4>2(.0122p+1)$ simultaneous finite secant parameters. This leaves an orthogonal pair of chosen points. The contradiction proves (7).

## 4. Explicit horizontal and group-table consequences

Use [horizontal parity §8](horizontal-parity.md) with $\gamma=.01$ from (7). For the limiting maximum independent fraction of the free horizontal graph,
$$
        \boxed{\quad\liminf_{p\to\infty}
           p^2\left(\frac1{2p}-\lambda_p^\infty\right)\ge .005,
       \qquad \lambda_p^\infty<\frac1{2p}-\frac{.0049}{p^2}
                      \quad(p\ge10^7).\quad}                       \tag{8}
$$
In the explicit calculation set $c=.0049$. In the notation there $r=1/p$ and $C=(1-r)^{-1}$. The change in $c$ leaves $m\le.511r$ since $B-L_0\le (.5+c(1+(1+r^2)C)+1.01r)r$. Also $(1-\gamma)(1+r-r^2)/((1-r)(1-r^2))+c<1.01$ and the new final upper bound is $-.000002r+1.46r^2<0$. These bounds use dimension first for each prime. The graph comparison requires no box inverse theorem.

Assuming [the separate product transfer](../horizontal-product.md) with its cited inputs, the palette for $j=1,2,3$ specified pivots and $p\ge10^7$ is now
$$
          \left\lfloor(2p)^j (1+.0098 j/p)\right\rfloor .
$$
This gives $2p$, $4p^2+\lfloor.0784p\rfloor$ and $8p^3+\lfloor.2352p^2\rfloor$, respectively. Alternatively use $(2p)^j$ colours and permit any blank fraction up to $1-(1-.0098/p)^j$. At sufficiently large fixed primes $.0098$ can be replaced by any positive number below $.01$. These are sufficient guarantees for $\Omega_p(|G|^3)$ distinct monochromatic four-sets on at most seven points at some tested pivot on tables $ABC=1$ of finite groups of nilpotency class at most two with derived exponent dividing $p$. Neither a uniform bound for growing primes nor a claim about unrestricted Steiner hosts is intended.

## 5. A robust form of the prime arc threshold

There is another consequence of (4) and (5). Allow $|S|\le p+2$ and $h\le .00004p^2$ in the original notation. Suppose
$$
                |S|\ge 44p/45+2+100h/p .                           \tag{9}
$$
Then some nonsingular rational conic contains all but at most $2.1h/p$ of the points. This is a perturbation statement for sets with rich joins. The coefficient $44/45$ for ordinary arcs is classical, see the Voloch bound cited in [horizontal envelope §6](horizontal-envelope.md). No priority claim is made.

Write $\rho=h/p^2$ before pruning. After the same pruning,
$$
       s\ge44p/45+2+85\rho p,\qquad
       0\le t\le p/45-85\rho p.
$$
The mask degree $\lceil.041p\rceil$ suffices as before and $D\le .086p$ at first, so $s-1-l-2e_a>D+2e_a$. By (2) first $r\le10\rho p$, then $D\le .045p$ and $r\le 8\rho p$. The sign obstruction still applies. Write $v=f/p$. Then $v\le 2/45-154\rho$. If no conic has $.72p$ retained points, (6) applies with the same proof since $f\le 2p/45$ and $.72p+2(f-2)$ may now exceed $.8p$ but is always less than $.8p+4f$.

For $v\le .005$ we get a contradiction from (4) because $44/45-11\cdot.005-3\sqrt{2\cdot .00004}-.09>.8$. For $v\ge.005$, (5) and (6) require
$$
             s/p\le .8+4v+16(1+2\cdot10^{-7})\rho/v .
$$
The right hand side is convex in $v$. At $.005$ it is at most $.949$. At $v_*=2/45-154\rho>.038$ it is at most $44/45+(-616+422)\rho$. Both contradict the retained lower bound including its additive two. Thus the conic exists. As in §2 it contains the whole retained set. The final incidence count costs at most $h/(44p/45+2-(p+3)/2)\le2.1h/p$ deleted points outside the conic.

In particular for $|S|=p-o(p)$ and $h=o(p^2)$, one conic misses at most $(2+o(1))h/p$ original points. This last leading constant is sharp. Take a nonsingular conic and add an off-conic point. The rich lines are the secants through that point, each contributing one, so $h=p/2+O(1)$ and the minimum number of points off a conic is exactly one.

## 6. Check and dependencies

The [exact comparison script](check_horizontal_percent.py) checks the endpoints, residual costs and palette conversions including the two different upper bounds for the reduced denominator degree in §§1 and 5. In §5 the second bound is $8\rho p$. The preliminary value $7\rho p$ did not follow from the displayed denominator estimate. This correction leaves (9) unchanged.

A shorter dependency path for (7) and the spatial supersaturation variant is [polar pairs](horizontal-polar-pairs.md). Start with horizontal parity §§2–5, horizontal envelope §3, and §§1–2 here. Then use only the global support count and the matched conics. The Frobenius determinant in horizontal parity §5 is required. The direction sets and the earlier prime arc threshold theorem are not required. The fixed-prime horizontal comparison and the actual-mark transfer remain separate checks.
