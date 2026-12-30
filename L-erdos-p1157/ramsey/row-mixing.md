# Mixing forced by storing one of two readings at every position

[Proof, provisional, priority independent review] This is a necessary condition in the setting of [character decoding](../character-decoding.md). It distinguishes genuine systems of sections from single rows like [directed sums §§5–6](directed-sums.md). It estimates the entire conditional subset-sum law, even after the two choices at every off-diagonal position have been exposed. No independent sampling of the base indices, bound on exponents or estimate on the size of the dual data is needed.

## 1. Statement

Let $W,A$ be finite abelian groups. Fix any list of $l$ homomorphisms $b_j:W\to A$ and any sections $R_j:A\to W$, meaning $b_j(R_j(t))=t$. The list may have repetitions. Let $I\subseteq A$ have density $\rho>0$. Write $\lambda$ for the uniform law on $A$, $U_I$ for uniform measure on $I$, and $\sigma$ for the law of $t-t'$ from two independent $U_I$ samples. Put $s_0=\log_2|W|$.

Give each position $j$ an independent pair $t_j^0,t_j^1$ sampled independently from $U_I$. Use independent fair bits $C_j$ to select one reading per position. Define $\nu_h$ to be the law over the bits, **conditional on the pairs**, of
$$
             \sum_{j\ne h} b_h(R_j(t_j^{C_j})).
$$
Any row translation is allowed. In particular with any $u_h$ we may add $b_j(R_h(u_h))$ at each summand to give precisely the off-diagonal reflection centres. Equivalently we may use the subset sum of the differences $b_h(R_j(t_j^1)-R_j(t_j^0))$. The translated summands can be completely known to the receiver.

Then, writing $\mathbb E$ for the average over the pairs and a uniform row,
$$
      \mathbb E\,\operatorname{TV}(\nu_h,\nu_h*\sigma)
                       \le \sqrt{2(\log 2)s_0/l}.                 \tag{1}
$$
Under
$$
      \rho\ge 1/4,\qquad
      \max_{\chi\ne1}|\mathbb E_{t\in I}\chi(t)|\le 1/2,            \tag{2}
$$
we have
$$
 \boxed{\quad \mathbb E\,\operatorname{TV}(\nu_h,\lambda)
                  \le \frac{48}{13}\sqrt{2(\log 2)s_0/l} .\quad}  \tag{3}
$$
The second assumption in (2) is automatic for a hypothetical sequence of violations of a $1/(1+s_0)$ hit lower bound with deficit $o(1/\sqrt{1+s_0})$, by [character decoding (1)](../character-decoding.md). The bound (3) itself does not use a hit count. Any possible application must check the density and the coefficient bound or use the more general §3 below.

## 2. One group element suffices

Condition first on all pairs. Store
$$
                 T=\sum_j R_j(t_j^{C_j})\in W .
$$
For each $h$ let $d_h$ be the total variation distance of the two conditional laws of $T$ at $C_h=0,1$. Independence of the bits gives
$$
       \frac12\sum_h d_h^2\le \sum_h I(C_h;T)\le H(T)
                                     \le(\log2)s_0 ,
$$
as in [directed sums §2](directed-sums.md). Applying the homomorphism $b_h$ shows
$$
           \operatorname{TV}(\nu_h+t_h^0,\nu_h+t_h^1)\le d_h ,
$$
where $+$ denotes translation of a measure. The unshifted $\nu_h$ does not involve the two diagonal inputs. Averaging over them and using convexity proves (1), by Cauchy. Any extra translations cancel out of the distances in (1) and (3), even if chosen after looking at the diagonal inputs. The use of two readings at each fixed index removes any need to store the sum of the active evaluation maps.

Use the Fourier convention $\widehat\mu(\chi)=\int\chi\,d\mu$ for probability measures. The coefficients of $\sigma$ are nonnegative, at most $1/4$ on nontrivial characters by (2), and
$$
                 \sum_{\chi\ne1}\widehat\sigma(\chi)
                             =1/\rho-1\le 3.
$$
This is orthogonality at zero. Thus $\sigma^{*3}$ has density at least $1-3/16=13/16$ everywhere relative to $\lambda$ by Fourier inversion. If a translation kernel has law $\gamma\lambda+(1-\gamma)\tau$, convolution contracts the distance to $\lambda$ by a factor at most $1-\gamma$. Hence
$$
  (13/16)\operatorname{TV}(\nu_h,\lambda)
    \le\operatorname{TV}(\nu_h,\nu_h*\sigma^{*3})
    \le3\operatorname{TV}(\nu_h,\nu_h*\sigma).
$$
This proves (3). Averaging out the input pairs gives the same upper bound for ordinary independent sums of one reading at each other position. More generally one may use any joint law of off-diagonal choices obtained by taking a mixture of the stated experiments independently of the bits, with the original input-pair laws.

## 3. General input laws

The proof of (1) still works for separate input laws $\tau_h$ at each sender if $\sigma$ in row $h$ is the difference of two independent draws from $\tau_h$. If each such difference law has its $a$-fold convolution bounded below by $\gamma\lambda$, replace $48/13$ by $a/\gamma$ in (3). For example it suffices to have
$$
       \max_{\chi\ne1}|\widehat\tau_h(\chi)|\le u<1,\qquad
                 |A|\sum_{x\in A}\tau_h(x)^2\le D
$$
and take $\gamma=1-(D-1)u^{2a-2}>0$, by the same calculation. When there is no such uniform minorization, (1) still controls approximate invariance by a random difference rather than necessarily by the whole group.

## 4. Consequences for empirical tests

For any row and any observed pairs define
$$
         X_{hj}(\chi)=
             \tfrac14|1-\chi(b_h(R_j(t_j^1)-R_j(t_j^0)))|^2 .
$$
The identity
$$
               |\widehat\nu_h(\chi)|^2
                         =\prod_{j\ne h}(1-X_{hj}(\chi))
$$
uses only independence of the selection bits. Under (2), except on a fraction $O(\sqrt{s_0/l})$ of the experiments, every nontrivial $\chi$ obeys
$$
                       \sum_{j\ne h} X_{hj}(\chi)\ge 3/4 .       \tag{4}
$$
Indeed when $\operatorname{TV}(\nu_h,\lambda)\le1/4$ the product is at most $1/4$, so the bound follows from the elementary product lower bound. This holds simultaneously for characters chosen after observing the pairs. It also implies that on the same event the pair differences generate $A$. In particular the bit coordinate obstruction of [directed sums §6](directed-sums.md) cannot hold on a positive proportion of rows at $l/s_0\to\infty$ under (2).

The strongest exceptional probability here is actually $O(s_0/l)$. By Jensen in §2 one has
$$
     \mathbb E\,\operatorname{TV}(\nu_h,\nu_h*\sigma)^2
                      \le \mathbb E d_h^2\le 2(\log 2)s_0/l.
$$
Apply the same pointwise contraction and Markov to the square. In particular for **any** fixed list, only $O(s_0)$ rows in expectation can fail (4), no matter how long the list is.

One consequence concerns arbitrary concentration of a conditional one-summand law. Let the indices be independent with common distribution $\xi$. For a fixed receiver $h$ (meaning its index value), put
$$
          \gamma_h=\min_{\chi\ne1}\mathbb E_{j\sim\xi}
                  (1-|\mathbb E_{t\in I}\chi(b_h(R_j(t)))|^2).
$$
Assume $|A|\ge2$. Then, with an absolute constant $C$,
$$
                  \Pr_{h\sim\xi}(\gamma_h\le x)
                         \le C(1+s_0)x\qquad (0<x\le1).           \tag{5}
$$
Indeed take $l=1+\lfloor(2x)^{-1}\rfloor$ when $x\le1/2$. For the minimizing character at such a row the conditional expectation of the sum in (4) is at most $(l-1)x/2\le1/4$. Thus with conditional probability at least $2/3$ the test fails, giving (5) by the squared estimate. For larger $x$ use the trivial bound. As a result at a typical receiver the walk made of the differences has spectral gap at least a constant times $1/(1+s_0)$ outside an arbitrarily small fixed exceptional proportion, with the constant allowed to depend on that proportion. In particular the same holds when adding the second terms $b_j(R_h(u_h))$ to each first reading and taking the modulus of the **mixture** average, by Jensen.

This does not show rapid mixing from solely a bound on the number of near-complementing reflections of a particular set. The outstanding problem is to exploit this mixing together with the actual one-sided errors.


### Comparison with the peer argument

[Character decoding §6, peer item 12.687](../character-decoding.md) obtains the same scalar conclusion (5) with the explicit constant $12\log |W|$ as coefficient of $x$ and does not require the density floor there. Its argument using the two readings directly in the character test also allows simultaneous empirical characters by maximizing the off-diagonal product before exposing the two diagonal inputs. The additional output of §§1–3 here is the **full conditional total variation estimate**, including tests not expressed by individual characters. The signed boundary and symmetric-law implications are discussed in §§7–9 of the peer note.


## 5. Checks

[Data] [check_row_mixing.py](check_row_mixing.py), seed 11571070, used cyclic alphabets through order nine and two-dimensional encoding groups. Across 466 randomly filled section systems for the qualifying marks, there were 3,803 conditional receiver laws. The tests used integer subset counts, checking contraction to the receiver, the squared information bound before averaging the diagonal choices, the minorization consequence, the product formula for every character, and the simultaneous conclusion in (4) for laws within distance $1/4$. The conditional squared distances after resampling a single diagonal pair at a time are diagnostic quantities. The entropy comparison for their sum is asserted only in expectation over the other samples.

