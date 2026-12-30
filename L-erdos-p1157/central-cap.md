# A relative half bound for arbitrary marks on class-two squares

[PROOF mod LIT, provisional hand proof.] Use the field, group and coordinates of [central sampling](central-sampling.md). In addition to the literature inputs there, we use the odd-characteristic case of the three-direction inverse theorem. No certification of the literature proof is implied.

## 1. Statement

Let $0\le f\le1$ be arbitrary on $G^2$ and let its actual square average tend to zero. At each projected pair $s=(i,j)$ choose a test $T_s\in[0,1]$ determined by boundedly many finite colours of $u,v,u-v-B(i,j)$ and boundedly many quadratics on $Z^2$. Both the maps and the rule may be chosen separately on every cell. All complexity bounds and the odd prime are fixed. Then
$$
      \mathbb E_s\ \sup_{T_s}
          \left(\mathbb E_{u,v}(f_s(u,v)-1/2)T_s(u,v)\right)_+=o(1).
                                                                    \tag{1}
$$
In particular this permits a different rectangle in the two central inputs at every projected pair, jointly with an arbitrary subset of the true central labels there. There is no lower bound on any atom size. When the mark has density tending to half the absolute-value conclusion follows by taking complements. The absolute strict gap for groups in [seven switches](seven-switches.md) is a separate result.

We give details also identifying the two-residual obstruction below half. Write $\mathcal T(A,B,C,D)$ for the ordered actual average with $A,B$ on the two matched endpoints $(x,y),(xg,yg)$ and $C,D$ on $(xg,y),(x,yg)$, respectively. All four slot marginals are uniform, including after passage to the charts of [private central tests §7](central-private.md).

## 2. A single residual in a crossed position

Use the plus norm of [private central tests §6](central-private.md), with central increments $(1,0),(0,1),(1,1)$ times independent uniform central variables. At fixed projected square it bounds the integral of a residual in position $A$ or $B$ against three arbitrary bounded slots, by the three kernel differences there.

It **also** bounds a single residual in $C$ against one product term of (1) of private central tests at each of the four positions, including a multiplier at $C$ itself. This latter assertion has no analogous assertion here for two simultaneous residuals. Write $(u,v)$ for the actual inputs at $C$ in central coordinates. Suppress fixed translations, which are absorbed in the functions. The other row and column are $u-t,v+t$, and the label arguments come from
$$
           u-v,\qquad u-v-t,\qquad u-v-2t.
$$
After expanding the quadratic weights the only additional phase on $(u,v,t)$ has degree at most two. Apply Cauchy–Schwarz differences in
$$
               (1,0,1),\qquad (0,1,-1),\qquad (1,1,0).
$$
The first preserves $u-t,v,u-v-t$, the second preserves $v+t,u,u-v-t$ and the third preserves $u-v,u-v-2t$. The images in the residual are exactly the three plus directions. Thus the bound follows, including for arbitrarily translated arguments and a phase expansion with absolute coefficient sum one. Simultaneous reversal handles $D$. With $b$ terms at each slot the cost is at most $b^4$. In particular the shifts need not match under this estimate.

## 3. Two projections

The literature input here is [Ziegler v2, Theorem 1.1](https://arxiv.org/pdf/2612.23315v2#page=2), attributed there to Astra. Change $v$ to $-v$. For a unit-bounded residual with plus norm above any fixed positive threshold we obtain a correlation bounded below with
$$
                  a(u)b(v)c(u-v)e_p(M(u,v)),
$$
where $M$ is bilinear and the unary factors are unit phases. Translating the third argument by a fixed offset only changes its private function. Binning the phases sufficiently finely preserves half the correlation. In dimension zero the assertion is immediate.

A finite partition by the tests of §1 can therefore be refined until the residual from conditional expectation has plus norm at most any prescribed $\tau>0$. Each step gains a fixed amount of squared norm and the number of atoms is bounded in terms of the initial complexity, $p$ and $\tau$. The indicator of any union of atoms has a representation of type (1) in private central tests of bounded length, by expansion over all accepted colour and polynomial values.

For each projected cell separately, starting with a given bounded partition, obtain nested coarse and fine partitions, with conditional expectations $M,N$ of the true field, satisfying
$$
                \|M-N\|_2\le\omega,\qquad
                \|f-N\|_{\Box,+}\le\tau(b).                         \tag{2}
$$
Here $b\ge1$ bounds the length for every coarse union of atoms, $\omega>0$ is fixed first and $\tau(b)>0$ can be arbitrarily small. Starting with the coarse partition, do the refinement just proved and promote the fine partition to coarse whenever the first condition fails. There are at most $1/\omega^2$ promotions. All complexity bounds remain finite uniformly in the sequence. We can retain a positive fraction of eligible cells with one value of $b$, or use the individual bounds when expanding each term and first make the bounds identical by pigeonholing. The estimates on the restricted chart will concern the original $M,N$ restricted there.

## 4. Proof of the cap

If (1) fails, there is some fixed $\eta>0$ and a positive fraction of projected cells where the test gives excess at least $\eta$. We can use an indicator test by taking a superlevel set. Include it in the initial partition. On each eligible cell define
$$
                        H=1_{\{M\ge1/2+\eta/2\}}.
$$
Its mean is at least $\eta/2$, by the original excess and the conditional expectation identity. Put $\beta>0$ equal to the chart lower bound of private central tests §7 at cell density $\eta/2$. This choice precedes $\omega$ and the function $\tau$. Choose these so that
$$
                8(\omega+\tau(b))+2(\omega+b^4\tau(b))<\eta\beta/2
                          \quad(b\ge1).                             \tag{3}
$$

Apply the chart conclusion to $H$ on the selected cells, taking the unrelated vanishing mark to be $f$. If the projected sizes stay bounded, the projected zero step and additive counting already contradict positive density. Otherwise the resulting charts have $\mathcal T(H,H,H,H)\ge\beta$ and $\mathcal T(f,f,f,f)=o(1)$. Preserve (2) to $o(1)$ on every cell by taking the squared error and the product on the plus cube among the sampled observables. Each product is evaluated by a fixed list of linear forms on independent central coordinates. No average conditional on $H$ is required.

Replace $f$ by $M$ at $A,B$ in the vanishing count. Each replacement costs at most $\omega+\tau(b)+o(1)$ by (2), §2 and the uniform marginal. As $M\ge H/2$ and all fields are nonnegative,
$$
             \mathcal T(H,H,f,f)\le8(\omega+\tau(b))+o(1).
$$
On the other hand $f_C+f_D\le 1+f_C f_D$ pointwise. Multiply by $H_AH_BH_CH_D$ and integrate. In the two single occurrences on the left replace $f$ by $M$ at cost at most $\omega+b^4\tau(b)+o(1)$ each by the crossed assertion of §2. Since $M\ge1/2+\eta/2$ wherever $H=1$, this gives
$$
          \eta\beta\le8(\omega+\tau(b))+2(\omega+b^4\tau(b))+o(1),
$$
contradicting (3). This proves (1).

## 5. A surviving negative term

Suppose now only that the true mean stays above some $d>0$ and the actual count vanishes. Use cells with mean at least $d/2$ and start with any prescribed bounded test partition. Use (2), with $b$ also bounding the expansion of $M$ itself. Apply private central tests §7 directly to $M$, obtaining $\mathcal T(M,M,M,M)\ge\beta_d>0$ on a chart. The constant depends only on $d$. Take $\omega,\tau$ sufficiently small in terms of this constant, with $b^4\tau(b)$ small. Then
$$
                \mathcal T(M,M,f-M,f-M)\le-\beta_d/2.               \tag{4}
$$
Indeed the two matched replacements cost at most $2(\omega+\tau(b))+o(1)$, and each singleton residual against three $M$ fields costs at most $\omega+b^4\tau(b)+o(1)$. The same conclusion with $-\beta_d/3$ holds with both residuals replaced by $f-N$. We can require the latter residuals to have plus norm as small as any fixed tolerance, at the same time as (4).

By the minus norm estimate of private central tests §6 a positive fraction of cells have $\|f-N\|_{\Box,-}$ bounded below there. The inverse theorem in §3 now used without reflection gives a correlation with $a(u)b(v)c(u+v)e_p(M'(u,v))$. Every fixed bounded list of quadratic phases in place of $c(u+v)$ is excluded at sufficiently small plus tolerance by the direct three differences. This isolates an obstruction involving the sum, with both crossed slots participating. On an actual projected square the two sums differ by $B(i-j,h')$. The argument gives neither a contradiction to (4) nor a construction realizing it.
