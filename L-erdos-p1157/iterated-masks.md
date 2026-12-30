# Iterating the returned mask on successive logarithmic scales

[PROOF, provisional hand proof] Use [returned masks §§2–4,6](returned-masks.md) throughout. At a fixed constant density of missed entries one can price the next mask again, with all labels chosen in the original host. The error need only vanish at each fixed depth.

## 1. Sizes and conclusions

Use the half regime and put $L_0=v=n/(1+N/n^2)$, $L_{j+1}=\log L_j$ with natural logarithms. We use only fixed $j$ as the order tends to infinity. Let $(s,U)$ have $s$-atoms at most $C/n$ marginally, for any fixed $C$, and $K$ possible values of $U$. At independent uniform $x$ put $W(U,x)=\mathbb E[f(x,s)\mid x,U]$.

For $K\le L_j^{1/256}$, each row of the following table gives $\mathbb E W^2\le b_j+o(1)$ and the same bound for the energy of the first $\lfloor L_{j+1}/2000\rfloor$ singular values of $f/n$. There is no assumption on a centre.

| $j$ | $b_j$ |
|---|---|
| 2 | $.232$ |
| 3 | $.208$ |
| 5 | $.182$ |
| 8 | $.163$ |
| 12 | $.153$ |
| 18 | $.146$ |

In the score notation of [timed probes §4](timed-probes.md), at remaining multiplicities $m\le L_j^{o(1)}$ each absolute score is at most $b_j$ up to vanishing errors in surviving mass. For example $m\le(\log\log v)^{o(1)}$ implies all three absolute scores are at most $.232$ in this sense. No lower bound on mass in such a range is intended.

There is also a distributional consequence. Suppose $K=L_j^{o(1)}$ for **every** fixed $j$. For any fixed $0\le e\le1/4$,
$$
     \limsup_n\Pr(|W|\ge1-e)\le\frac{8\mathrm e}{2-e}\,e^2.         \tag{1}
$$
Here $\mathrm e$ is the base of natural logarithms. The reversal of limits is not asserted. A fixed depth alone will give an additional term linear in $e$.

**Scope clarification.** Under the assumption in (1) for every fixed depth, [sampled angles (8)](sampled-angles.md) already gives a zero left side for each fixed $e<1$. See [height distance §§1–2](height-distance.md) for the conditioning and a quantitative estimate. At a single fixed depth the iterated logarithm distance may stay bounded, so the fixed-depth estimates above have a separate use.

## 2. A linear lower bound for the missed mass

A mask of level $j$ is an indicator depending on a row and a column class in a deterministic partition of size at most $L_j^{1/2}$, or the transpose of such an indicator. Write $D=\mathbb E R$, $\ell=\mathbb E R(1-F)$, $a=D-\ell$. Call $(p,b)$ valid at this level if all such masks have
$$
                          \ell\ge p D-b-o(1).                     \tag{2}
$$
At level zero [returned masks (3)](returned-masks.md) gives
$$
                  (p,2(1-\sqrt{1-p})^2),\qquad 0\le p<1 ,
$$
by taking the tangent to $D^2/(2+D)$ at $D=2/\sqrt{1-p}-2$.

Let $(s,b)$ be valid at level $j-1$ with $0\le s<1/2$. Every $0\le p<1$ gives a valid pair at level $j$,
$$
              \boxed{\quad\left(p,\,
              \frac{b+(p-s)^2/(2(1-2s))}{1-p}\right).\quad}       \tag{3}
$$
Indeed, in [returned masks §§2–3](returned-masks.md) take $I_S$ from $R$. Write $B$ for the second activation moment and $\ell'$ for the dropped miss term in that note, so $B\ge a^2$. The new mask uses at most $(2+C'K/\eta)^K$ classes in the opposite direction for each fixed $C',\eta>0$. At $K\le L_j^{1/2}$ this is $\exp(o(L_j))\le L_{j-1}^{1/2}$. Apply (2) to this new mask. Average first and then remove the two fixed sampling cutoffs, giving
$$
                      \ell'\ge s(a-B)-b-o(1).
$$
The original miss bound (2) of returned masks and Jensen now imply
$$
      \ell\ \ge\ \ell^2/D+B/2+\ell'-o(1)
            \ \ge\ \ell^2/D+(1-2s)a^2/2+sa-b-o(1).
$$
At zero density use zero for the ratio. Substitute $\ell^2/D\ge2p\ell-p^2D$ and $(1-2s)a^2/2\ge(p-s)a-(p-s)^2/(2(1-2s))$. Since $a=D-\ell$, this is exactly (3). The level changes at each application. No independence of masks across the levels is assumed.

## 3. Hinge comparisons

For the uniform label prior and a deterministic grouping of level $j\ge1$, take $I_S=\{W>t\}$ at $0\le t\le1$, $r=(1-t)/2$. For any valid pair $(p,b)$ of level $j-1$ with $0\le p<1/2$ use $\ell'\ge p(a-B)-b-o(1)$ in the calculation of [returned masks §4](returned-masks.md). It gives
$$
       2\mathbb E h_t(W)\le
                  \frac{4(r-p)^2}{1-2p}+8b+o(1),\qquad
                  h_t(w)=(1+w)(w-t)_+ .                          \tag{4}
$$
Here $8ra-4B-8\ell'$ is the intermediate upper bound.

For general data of §1, use [returned masks (8)](returned-masks.md) with $l=10$ accepts and $\rho=1-2^{-10}$. The largest deterministic partition used by the two successive transfers has at most $O(K^{100})\le L_j^{1/2}$ classes for sufficiently large $n$. Thus if $U_j(t)$ is the minimum over a fixed finite collection of right sides of (4) without the error,
$$
 \mathbb E (1+|W|)(|W|-t)_+
                  \le(\rho^{-1}+\rho^{-2})U_j(t)/2+o(1).           \tag{5}
$$
To reproduce the table take $p_i=1-(1-i/200)^2$, $0\le i\le58$. Initialize $b_{0,i}=2(i/200)^2$. For each new level $k$ use the minimum in (3) at $p=p_i$ over $s=p_d$, $b=b_{k-1,d}$ with $0\le d\le i$. In (4) take the pairs $(p_i,b_{j-1,i})$. Integrate (5) with the 32 equal chords of $(x^2-h^2)_+/(1+x)$ on $[h,1]$ for $h=.14$ exactly as in returned masks §5. The rational upper bounds are below the displayed constants even after adding $.0001$. This covers the spectral application with radius $.005$, since $401^{256}<\exp(2000)$.

For the score consequence take $M=\lfloor L_{j+1}/(256\log 2)\rfloor$ exact bit reports as in timed probes §4. On a contrary list keeping one sign, $I(A;B,C),I(C;A,B)=o(L_{j+1})$ by the same atom bounds. The two terminal errors on the active matching tend to zero in mean square. Thus $|[x_A y_C]|=|[uw]|+o(1)\le b_j+o(1)$ in that notation.

## 4. A cubic hinge near one

For $0<r\le1/4$ take $k=\lceil 1/r\rceil$. Start from $(0,0)$ and apply (3) successively at slopes $p_i=ir/k$ for $1\le i\le k$. The last intercept has upper bound
$$
    \frac{r^2}{2k(1-2r)}\prod_{i=1}^k(1-p_i)^{-1}
            \le \frac{r^2}{k}\exp\left(\frac{r(k+1)}{2(1-r)}\right)
            \le \mathrm e\, r^3 .
$$
Use $k\le1/r+1$ and $r\le1/4$. At level $k+1$ in (4) take $p=r$, eliminating the squared term. With $K=L_j^{o(1)}$ for every fixed $j$, the public transfers permit any fixed number of accepts, using $K^{l^2}$ times a constant at level $k+1$. Letting $l\to\infty$ after the order tends to infinity gives
$$
            \limsup_n\mathbb E(1+|W|)(|W|-1+2r)_+
                          \le 8\mathrm e\,r^3.
$$
Take $r=e$ to obtain (1) at positive $e$ and send $e\downarrow0$ for the endpoint. If the iteration is stopped after $k'\le k$ steps, use $p_i=ir/k'$ instead. The last bound becomes $8\mathrm e\,r^2/k'$ at level $k'+1$, provided the data admit the same transfers. The hypotheses permit very slowly growing data spaces but do not cover fixed small positive powers of $v$.

## 5. Checks

[DATA] [The rational calculation](code/check_codex_returned_masks.py) evaluates 31,860 transitions including one extra level, 11,328 hinge prices and 64 examples of the cubic comparison. The unrounded energy bounds before adding the spectral allowance at levels $2,3,5,8,12,18$ are respectively below $.231032,.207150,.180915,.162805,.152013,.145571$. These tests check the scalar arithmetic alone.
