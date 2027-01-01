# From nonconstant frames to physical intercalates

[PROOF, provisional hand proof] The three shadow cuts can all be nonconstant. The only analytic condition on the signs is near saturation of the **energy** inequality in [shadow frames](shadow-frames.md), on the mark itself. We need binary charts only on one unsigned row class at a time.

## 1. Statement

Use the notation and subsequence of [shadow frames §1](shadow-frames.md), including the minimum positive degree $\kappa n$ and the three unsigned costs. Suppose a distribution on real pair sign tests, each with product one on actual entries, satisfies
$$
          \mathbb E_D\operatorname{tr} A_D B_D C_D=-E/6+o(1).       \tag{1}
$$
This is an extra assumption. Let $D(x,y,z)$ denote the triangle answer. For two $X$ letters let $L(x,x')$ be the probability over the same test and independent uniform physical $y,z$ that both triangles exist and their answers differ, as in [signed tip probes (1)](signed-tip-probes.md). For fixed $\gamma,\tau>0$ suppose at least $\gamma n$ letters have fewer than $b$ letters at $L$-distance at most $\tau$, including self. Then
$$
              b\mathcal N(T) \gg_{\kappa,\gamma,\tau} n^5,        \tag{2}
$$
where $\mathcal N$ counts ordinary ordered octahedra including repetitions. Furthermore if $\Omega(n)$ letters have pairwise $L>\tau$, then $T$ has $\Omega(n^3)$ physical intercalates. This applies also to **any** fixed positive-density subtable on those separated letters, without retesting (1) on the subtable. Bounded $b$ above implies such a separated set by greedy selection. There is no assumption of a triangle counting theorem on the actual entries.

## 2. A binary chart inside one row type

Take one finite limiting system from [shadow frames §§3–5](shadow-frames.md). A row type is an equality class of the two unsigned profiles
$$
          (|\langle u,v\rangle|)_{v\in Y_*},\qquad
          (|\langle u,w\rangle|)_{w\in Z_*}.
$$
Work modulo the overall sign of each representative. Fix one type and let $\mathcal U$ be its distinct row representatives modulo sign. All have the same squared norm $a_0$ by (6) there. We construct maps $I,J,K$ to a finite binary vector space, $I$ injective on $\mathcal U$, with
$$
             I(u)+J(v)+K(w)=0                                   \tag{3}
$$
on **every** supported triple with $u$ in the type. The other two parts need no restriction. All functions below are insensitive to the choice of representative signs.

On a supported triple choose orientations so that $u=v+w$. Put $t=\langle u,v\rangle>0$, $s=\langle u,w\rangle>0$. Then $t+s=a_0$ and $\langle v,w\rangle<0$. For any $u_i\in\mathcal U$ the two readings $\langle u_i,v\rangle,\langle u_i,w\rangle$ have absolute values $t,s$. They have the same sign exactly when $u=\pm u_i$, by equality in Cauchy applied to $\langle u_i,u\rangle$. Therefore for each pair of distinct rows $u_i,u_j$ the two signs
$$
     \operatorname{sgn}(\langle u_i,v\rangle\langle u_j,v\rangle),
     \qquad
     \operatorname{sgn}(\langle u_i,w\rangle\langle u_j,w\rangle)
$$
multiply to $-1$ exactly for $u\in\{u_i,u_j\}$ modulo sign. Use the resulting indicator and the two signs converted to bits as one coordinate of (3). Set unused readings arbitrarily. All such pairs separate the rows when $|\mathcal U|\ge3$. A singleton needs no coordinate.

For two representatives $u_0,u_1$, write $L_0=\operatorname{span}(u_0,u_1)$. On a supported triple neither $v$ nor $w$ belongs to $L_0$. Indeed orient the two representatives so $\langle u_i,v\rangle=t$ for both. Then $(u_0+u_1)/2$ is the orthogonal projection of $v$ to $L_0$, with squared norm $t$. To check this, the actual representative equals $u$, the other has inner product $t-s$ with it, and both have squared norm $t+s$. But $\|v\|^2=t-\langle v,w\rangle>t$. The assertion for $w=u-v$ follows. Choose a real linear form $\phi$ zero on $L_0$ and nonzero on each of the finitely many relevant $v,w$, possible by finite hyperplane avoidance. Now
$$
      \operatorname{sgn}(\langle u_0,v\rangle\phi(v)),
      \qquad
      \operatorname{sgn}(\langle u_0,w\rangle\phi(w))
$$
multiply to $-1$ exactly on row $u_0$, since $\phi(v)=-\phi(w)$. This proves (3) also for two representatives. This last case cannot be handled by the two-row membership bit alone.

## 3. One physical partition for arbitrarily many tests

Select a reference test attaining the energy bound up to $o(1)$, possible by (1) and the uniform lower bound. On a further subsequence take its finite frame approximation. This fixes a finite row partition by unsigned type, with weights bounded away from zero along that subsequence. Each part of the partition is a union of reference vector classes. Isolates are set aside.

For any other sequence of tests attaining the bound, take its own finite frame limit on a further subsequence and pass to limiting joint frequencies of the two systems of labels on each part under $p$. Their two unsigned block kernels on $XY$ agree on every product of positive-mass joint classes. Indeed both approximate the same $P$ in operator norm after the weights $\sqrt{p_xp_y}$ are inserted. Test the difference on the two $\sqrt p$ vectors restricted to those joint classes. The same holds on $XZ$. Consequently inside any fixed reference type, all other row representatives occurring with positive limiting frequency are in a **single** new unsigned type. Every new column or symbol of positive mass occurs in some joint class, so the two whole profiles agree as needed. This argument uses no coupling of the signed frames of different tests.

Fix a reference type $S$. At each order and each test minimize, over binary names in (3) and an arbitrary sign predictor $D'(I(x),y,z)$, the sum of

* the fraction in $n^2$ units of actual entries with $x\in S$ violating (3),
* the fraction in $n^3$ units of shadow triangles with $x\in S$ where $D'\ne D$.

An attained minimum suffices, as the error counts are finite integers. For any near-saturating sequence of tests this minimum tends to zero. Otherwise the preceding joint subsequence argument gives a contradiction by §2. Use the new class maps, putting arbitrary names on the negligible exceptional row classes. The first cost tends to zero by the finite supported triples. For the second, away from $o(n^2)$ occupied pairs each sign is given by the frame scalar product up to vertex gauges. These gauges cancel on every triangle, and the row class is read from $I(x)$ by injectivity. The predictor may use both other physical vertices. Each exceptional pair costs at most $n$ triples.

Thus the mean minimum tends to zero as well. If it stayed positive one could choose tests with error bounded below and energy slack tending to zero, by (1) and (1) of the frame note. The argument works simultaneously for the fixed finite number of reference types, allowing different name systems for each type.

## 4. Physical counts

For each $S$ concatenate its binary names over the test distribution. There are finitely many distinct signings at each order. Use the translation-invariant distance between two names given by the probability of distinct coordinates, identifying distance zero. Markov's inequality deletes $o(n^2)$ entries to achieve distance $e_n=o(1)$ from (3) on every surviving entry with row in $S$. Discard $o(n)$ rows with large conditional prediction error. For all remaining pairs in $S$,
$$
                     L(x,x')\le\operatorname{dist}(I(x),I(x'))+o(1)
$$
uniformly, since on common triangles identical predicted row names give the same answer.

For (2) we may assume $b<\gamma n/2$, since $\mathcal N\gg_\kappa n^4$ by pairing rectangles with themselves. Count the $\gg_\kappa n^4$ ordered rectangles of the $YZ$ shadow by Cauchy twice. No isolated letter qualifies since $L=0$ against all rows. Some reference type retains a positive fraction of the qualifying rows by the uniform bound on the number of types in the frame note. The remaining entries on those rows have positive density by the minimum degree. On a $YZ$ rectangle of this subtable the four row names sum within $4e_n$ of zero. For fixed first three row letters the fourth possibilities have pairwise distances at most $8e_n$, hence fewer than $b$ choices. Cauchy on at most $bn^3$ words gives (2) by pairing rectangles with the same four letters.

For a linear separated set, retain a positive-density restriction in a single type, using the degree condition or the given density of the marked subtable. The surviving row names are separated by $\tau/2$. Apply the four-face argument in [signed tip probes §6](signed-tip-probes.md) to this subtable. It uses only binary names, vanishing entry error and separation on one side. This gives the asserted cubic intercalate count. All the subsequence selections are legitimate by starting on any subsequence where the claimed conclusion fails.

When quoting constants in (2), a uniform bound obtained by compactness in the frame note depends only on $\kappa$. For fixed positive separation the intercalate argument also pays for the chosen positive density.
