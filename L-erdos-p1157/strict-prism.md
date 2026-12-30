# A strict prism moment gap at subcubic count

[PROOF, joint local consequence, provisional hand proof, 2026-12-28] For partial Latin squares of order $n$ assume $|E|=(1/2+o(1))n^2$ and $N=o(n^3)$ four-edge sets on at most seven points. For a triple $\omega$ in the three parts let $m(\omega)$ be the number of loose triangle representations with those tips. Then there exists an absolute $\eta>0$ such that
$$
                  \limsup_n P\le 1/128-\eta,\qquad
                  P=n^{-4}\sum_\omega m(\omega)^2 .              \tag{1}
$$
This is a strict improvement for the *second moment*. The argument does not bound the density strictly below one half.

**Update.** [Linear prism](linear-prism.md) and [cycle charges](cycle-charges.md) give the stronger asymptotic gap $2^{-92}$ under the same hypotheses.

The short route is [universal switching](universal-switching.md), [switching moment](switching-moment.md), [the completed sign law](rectangle-labels.md) including the mixed-angle calculation it cites, [block transpose §§1–4](block-transpose.md), and the opposite-centre argument below. The final counting step uses [prism overlap](prism-overlap.md) and the parallel [octahedron diamonds §§1–3](ramsey/octahedron-diamonds.md). We include the count directly, so the treatment of the centre sign can be checked without any spectral or higher reversal hypothesis.

## 1. Opposite crosses at an occupied centre

Suppose along a subsequence $P\to1/128$. Use the near-completion $Q$ and its binary blocks as in block transpose. For an actual angle at $x$ write
$$
      t=Q_i x,\quad u=Q_j x,\qquad a=T_i u,\quad b=T_j t ,
$$
where inverses in this paragraph use the **completed** matchings. Take any $r$ with
$$
            G(x,r)H(i,r)H(j,r)=1.
$$
Then, apart from $o(n^4)$ choices in the full denominator,
$$
                    g(T_i r,u)=-g(T_j r,t).                      \tag{2}
$$

Indeed $g(a,r)=g(b,r)$. For opposite label halves this holds because $a=b$ by the mixed entry rule of switching moment §4. For equal label halves use block transpose (3) and (6), according as $r$ belongs to the opposite or original symbol half. The latter is the step that needs the second transposition. The completed skew at $i$ and $j$ gives
$$
 \begin{aligned}
   g(T_i r,u)g(a,r)&=-h(i,r)h(i,u),\\
   g(T_j r,t)g(b,r)&=-h(j,r)h(j,t).
 \end{aligned}
$$
Here $h(i,r)=h(j,r)=1$ and $h(i,u)h(j,t)=-1$ by the ordinary flip at $x$. This gives (2). For an erroneous sign rule at $i,r,u$, the choice of $x$ determines $j$ at $(x,u)$. The analogous charge holds on the other side. The ordinary flip and entry errors at $x,i,j$ each leave only $r$ free. Thus none of the sign rules has been evaluated on a prescribed exceptional diagonal. Both inverses in (2) are now actual ones. In particular $K_+=o(1)$ in [centre split §1](centre-split.md), in every orientation.

## 2. Why (2) entails a vanishing prism moment

We only need (2) in one orientation. From now on all maps are actual matchings, written $P_s,T_s$. On the active rows at $s$ put $S_s(x,y)=g(x,P_s y)$. A directed arc $x\to y$ of colour $i$ at $s$ means $P_i x=P_s y$. For two such arcs $x\to y,x'\to y'$ of the same colour, we have
$$
                        S_s(x,x')=-S_s(y,y')                      \tag{3}
$$
apart from $o(n^4)$ arc pairs in all. To see this, first take $G(x,P_s y')=1$. At centre $(x,P_s y')$ with labels $i,s$ the two signs in (2) are $S_s(x',x)$ and $S_s(y',y)$. Apply the skew at $s$ twice. Otherwise $G(x',P_s y)=1$ by the flip at $i$ and we may use the reversed centre directly. A bad flip at $i$ leaves $s$ free. A bad skew at $s$ leaves $i$ free since either both tails or both heads determine the other endpoints for that colour. Each tested centre with its two labels recovers the arcs, up to ordering. This is the occupied-centre part of the diamond comparison.

Count ordered pairs of rectangles on $X\times Z$ with identical ordered entries from $Y$, allowing repetitions. Let $\mathcal N$ be their number. A rectangle with rows $y,x$, columns $u,w$ and label array
$$
                           \begin{pmatrix}s&c\\b&d\end{pmatrix}
$$
is active if $F(x,s)H(s,w)=1$. For each ordered array $\lambda$ write $r_\lambda,a_\lambda$ for its numbers of rectangles and active rectangles. Then
$$
       \sum r_\lambda a_\lambda=\mathcal N/4+o(n^5),\qquad
       \sum a_\lambda^2\ge\mathcal N/16-o(n^5).                  \tag{4}
$$
For the first equality group by $u,w,u',w'$ and use the list $J$ of synchronized row pairs $(y,y')$ with identical entries $s,c$ at the two column pairs. Each of $y,y',s,c$ is injective on the list. There are $|J|^2$ ordered pairs of its elements. In their activation test, $F(x,s)$ can be replaced by $1/2$ by the cut at fixed columns with weight $H(s,w)$ on the first element. For $|J|\ge\epsilon n$ this costs $o_\epsilon(|J|^2)$ uniformly, and shorter lists cost at most $\epsilon n\sum |J|\le\epsilon n^5$ since $y,y',s,c$ recover the four columns. Also $|J|\le n$, so $\mathcal N\le n^5$. Interchanging both column orders replaces $H(s,w)$ by $H(c,u)$, whose sum with the former is one by the flip at $y$. Its errors have at most $n^2$ lifts, choosing $y'$ and $x$. This proves the first relation. For the second expand $\sum(a_\lambda-r_\lambda/4)^2\ge0$.

Each active rectangle supplies the three arcs at $s$
$$
         x\ \xrightarrow{b}\ y,\qquad y\ \xrightarrow{c}\ z,\qquad
         x\ \xrightarrow{d}\ z,\qquad z=T_s w.
$$
In a pair of active rectangles of the same ordered array, applying (3) three times makes each of $S_s(x,x'),S_s(y,y'),S_s(z,z')$ the negative of both others. Hence at least one error occurs. A prescribed bad arc pair has at most $n$ extensions in each slot. In the first slot choose $z$ and use the colour at $y\to z$ to determine $z'$. In the second choose $x$ and recover $x'$ via $b$. In the third choose $y$ and recover $y'$ via $b$. Thus $\sum a_\lambda^2=o(n^5)$, giving $\mathcal N=o(n^5)$.

Finally apply [prism overlap (2)](prism-overlap.md) with $X,Z$ as the rectangle axes and **$Y$ as the entry part**. Permuting the axes is a bijection on triangle representations with their tips. Hence
$$
                        P^2\le\mathcal N/n^5=o(1).
$$
This contradicts $P\to1/128$. A diagonal choice of orders with density errors and normalized configuration counts tending to zero rules out a sequence of gaps tending to zero, proving the absolute gap in (1). The separate [quantitative audit](prism-constant.md) gives $\eta=2^{-6144}$ by tracking the same proof.

## 3. A check using only one block

An alternative to the last prism inequality is useful for localization. Already in a single block (2) would imply $o(n^5)$ repeated actual rectangles there, by the same calculation with the block as a half host. But [block transpose (2)](block-transpose.md), with the axes permuted to use $Y$ as entries, sends typical actual rectangles of that block to linearly many missing rectangles in the opposite row and column halves, with transposed entries. The original block has $\Omega(n^4)$ actual rectangles by Cauchy twice. There are $\Omega(n^5)$ linked original and image rectangles. Each link has a unique transposing letter, since one original vertex and its image recover it. The image has $O(n^4)$ choices, so there are $\Omega(n^6)$ pairs of links with the same image. Both originals have the same ordered entries. A pair of originals has at most $n$ common images since the first original and one letter determine the image. This gives $\Omega(n^5)$ repeated rectangles inside the original block, another contradiction. This check uses no claim that missing rectangles are actual.

## 4. Finite accounting

[DATA] [Checks](code/check_codex_strict_prism.py), seed 12236, used 128 masked Latin tables of orders 2 through 9. There were 85,509 eligible centres, 83,125 same-colour arc pairs and 587,843 ordered repeated rectangles, of which 541,385 were active twice. The code checks the parity retaining all four possible errors in §1, both centre orientations in §2, the centre and skew loads, the synchronized-list regrouping, the square inequality, the three error lifts and the finite prism inequality. It does not test the asymptotic cut and removal arguments. For the two earlier transpositions see the separate [finite audit](code/check_codex_block_transpose.py).
