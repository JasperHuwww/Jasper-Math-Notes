# Reducing arbitrary finite same-set hitting to one binary mask

[REDUCTION, provisional hand proof] This concerns [Hązła, Conjecture 4](https://arxiv.org/pdf/1811.09947#page=3), in the common-marginal formulation. It uses no cancellation theorem and no complex estimate. The reduction does not prove the conjecture. Compare [dihedral words §4](dihedral-words.md), which treats the stronger algebraic question.

## 1. Statement

For a fixed $M\ge2$ take a uniform word $x\in[M]^n$ and an independent uniform subset $I\subseteq[n]$. For $\sigma\in S_M$ let $\sigma_I x$ apply $\sigma$ on $I$ and fix the other entries. The following family of assertions is equivalent to the full finite common-marginal conjecture:
$$
 \forall M,\delta>0\quad \exists c(M,\delta)>0\quad
 \mathbb P\{\sigma_I x\in A\ \text{for every }\sigma\in S_M\}
       \ge c(M,\delta)
       \quad\text{if }|A|\ge\delta M^n.                           \tag{1}
$$
Here $M$ ranges over integers at least two. The same mask is shared by all permutations. It even suffices to prove (1) with any fixed positive activation probability below one depending on $M$, independent of $\delta$. For a fixed number $p$ of slots, the corresponding family with just $p$ arbitrary prescribed permutations is equivalent to the arity-$p$ assertion. The identity can be prescribed as the first permutation.

The forward implication follows by taking the one-coordinate law of the experiment, including its positive diagonals. The reverse implication uses the next two elementary steps.

## 2. Amplification with the original coordinate split

Let $\nu$ be any finite law with common marginal $\pi$, not necessarily positive on the diagonal. Set $\nu_a=(1-a)\Delta_\pi+a\nu$. Say that $a$ works if every fixed positive-density threshold has a positive all-hit bound for the powers of $\nu_a$ independent of length. Denote any such bound at density $\delta$ by $c_a(\delta)\le1$, including length zero.

If $a,b$ work then so does $a+(1-a)b$, with bound
$$
     \tfrac12 c_a(\delta)\ c_b\big(\tfrac12 c_a(\delta)\big).       \tag{2}
$$
Indeed draw the first mask $I$ by activation $a$ and sample independent $\nu$ columns there. On the complement take the **intersection** $B$ of the completion sets for all partial rows to belong to $A$. Its expected $\pi^{\otimes I^c}$-mass is the hit probability for $\nu_a$, since a single random completion is shared by all rows. With probability at least $c_a(\delta)/2$ this mass reaches $c_a(\delta)/2$. Conditional on these data, independently sample $\nu_b$ on the complement and require all its rows to belong to $B$. Each row then completes its own partial word. The unconditioned columns are independent with the stated parameter, proving (2).

If $a$ works, every $0\le s\le a$ works. For $a>0$ use $\nu_a$ on coordinates selected independently with probability $s/a$, fixing each remaining column to a fresh common letter from $\pi$. Conditional section densities average to at least $\delta$, so the bound is at least $(\delta/2)c_a(\delta/2)$. Thus **one** working $a>0$ implies all parameters strictly below one by finite iteration. The hypothesis on $a$ is simultaneous in all density thresholds. A small activity depending arbitrarily on the current density would not give this conclusion.

## 3. Real weights and a shared finite alphabet

Let $\mu$ be the target law on $\Omega^p$ with common marginal $\pi$ and positive diagonal at all used letters. Choose $0<t<1$ strictly below every positive ratio $\mu(z,\ldots,z)/\pi(z)$. Remove unused letters. Write
$$
                  \mu=t\Delta_\pi+(1-t)\nu .
$$
The residual law has the same margins. Decompose $\nu=\sum_l w_l \nu_l$ into vertices of the finite rational polytope of probability laws on $\Omega^p$ with equal slot margins **not fixed in advance**. This distinction allows arbitrary real $\pi$. Each vertex has rational masses by linear elimination and its own common marginal $\pi_l$, so $\pi=\sum_l w_l\pi_l$.

For each $l$ realize $\nu_l$ as uniform on a list of $m_l$ tuples with repetitions. Write $f_l:[m_l]\to\Omega$ for its first column of letters. Equality of marginal counts gives permutations $\sigma_{l,i}$ with $\sigma_{l,1}=1$ such that the tuple at index $u$ has slot $i$ equal to $f_l(\sigma_{l,i}u)$. Take the single alphabet
$$
       X=\prod_l[m_l],\qquad \sigma_i=\prod_l \sigma_{l,i}
                             \quad\text{acting coordinatewise on }X.
$$
One may double the alphabet by an ignored bit if it is a singleton. Use (1) at $M=|X|$ with activation $1-t$ via §2, retaining the $p$ slots $\sigma_i$. The fixed-arity version only needs those slots. For each column $j$ independently choose $l_j$ with probabilities $w_l$, independently of the source. In that column decode **all slots by the same map** $x\mapsto f_{l_j}(x_{l_j})$. With an active mask bit this gives $\nu_{l_j}$ and with an inactive bit it gives $\Delta_{\pi_{l_j}}$. Averaging gives exactly $\mu^{\otimes n}$.

For any target test $A$ of mass at least $\delta$, its common pullback to $X^n$ after fixing the index sequence has expected uniform density at least $\delta$, hence density at least $\delta/2$ with probability at least $\delta/2$. Apply the assumed assertion to that one pullback for each such sequence. This proves the equivalence. The slot permutations are fixed over all columns. It would be insufficient to choose a new set of permutations separately at every column after pulling back the event.

## 4. A regular-action version

One can replace (1) by the same assertion for the group alphabet $S_M$ and **all right multiplications** masked at probability $1/2$. To recover (1) on letters, fix $o\in[M]$ and decode $g$ by $g^{-1}o$. At the slot of right multiplication by $\sigma^{-1}$ this gives $\sigma g^{-1}o$ on active coordinates. The decoded unshifted letter is uniform. The other direction follows directly from (1) at alphabet size $M!$. This gives the regular-action test independently of whether cancellation is necessary for hitting. Restricting the acting groups to the families of [dihedral words](dihedral-words.md) does not give the unrestricted equivalence.

The implication for a fixed alphabet $M$ uses a single activation value and every density threshold. There is no lower bound uniform in $M$ here, and no removal assertion for different target tests.

## 5. A sufficient finite statement on balanced words

This is closely related to the block permutations of [Leader, Russell and Walters, Conjecture D and Proposition 2.2, pp. 7–8](https://arxiv.org/pdf/1012.1350#page=7). In particular their Proposition 2.2 already uses the inverse-permutation readout of §4 in the colouring setting. Here both the distribution of the variable blocks and the density quantifier matter. Compare also [Ivan, Leader and Walters](https://arxiv.org/abs/2406.01459) on block sizes. Neither a fixed-colour conclusion alone nor a degree depending on the colouring suffices in the following proof.

For every fixed $M$ suppose there are $\alpha\in(0,1)$ and an integer $K\ge1$, independent of the tested density, with the following property. For every $\epsilon>0$ there are some $d$ and a list of at most $K$ integers in $[\alpha d,d]$ such that in the uniform slice of words of length $Md$ containing each letter exactly $d$ times, any subset of relative size at least $\epsilon$ contains a block permutation set with **all** $M$ blocks of one size $k\ge\alpha d$. In other words, there is a word $v$ and a set $J$ selecting $k$ occurrences of each letter in it, such that all $\sigma_J v$ belong to the subset. The value of $k$ must belong to the list but may depend on the subset. Then (1) follows.

For a test $A\subseteq[M]^n$ of density at least $\delta$, take this finite slice at $\epsilon=\delta/2$. Sample $n$ indices independently uniformly in $[Md]$, reading these positions in a slice word to produce a word of length $n$. Each fixed slice word produces a uniform word, so with probability at least $\delta/2$ the pullback has density at least $\delta/2$. Sum over the **finite** set of possible pairs $(v,J)$ in the source. For each fixed pair the tuple of images has exactly the mask law at activity $k/d$. Indeed in each column the read letter is uniform and independent of membership of the sampled position in $J$ because the selected counts are equal. Consequently for at least one of the possible rates the hit probability is bounded below by $\delta/2$ divided by the number of source pairs.

To make this uniform, fix a desired density $\eta>0$ and use the preceding argument with $\delta=(\eta/2)^K$. Denote its positive bound by $c$. One of its at most $K$ rates works at density $\eta/2$ with bound $c$ for **every** test and length. Otherwise take a bad test for each rate and use their Cartesian product, whose density is at least $\delta$. Its hit probability at each candidate rate is the product of those for the separate tests at that rate, thus below $c$ by the designated factor. This is impossible. By freezing columns as in §2 the single rate $\alpha$ therefore works at density $\eta$ with bound $\eta c/2$. This works at every $\eta$, so §2 applies. A list growing arbitrarily with decreasing $\epsilon$ has not been justified by this argument.

## 6. Checks

[DATA] [check_permutation_masks.py](check_permutation_masks.py) checks all 766 nonempty binary length-three or ternary length-two tests. It computes the first intersection mass exactly and checks that the two-stage sufficient event is covered by the final hit event in total mass, with first and second activations $1/2,2/3$. It also checks a product of two different list alphabets with unequal mixture weights and nonuniform decoded marginal, both symmetrization examples in dihedral words §5, and 720 balanced presentation pairs in §5 here. The finite counts do not verify a bound uniform in word length or the existence of the slice patterns.
