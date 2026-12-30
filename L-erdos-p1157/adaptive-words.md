# Fixed word patterns in adaptive marks with unrestricted exponents

[PROOF mod LIT, provisional hand proof for independent review] This is a joint direction with the Ramsey session. The bounded commutator code comes from [adaptive fibres §2](ramsey/adaptive-fibres.md). Its finite word approach to bounded-exponent marks and the present argument were developed concurrently. Here the abelian values and all target exponents are unrestricted. The extra devices are averaging over the derived subgroup of the current list and using **arbitrary translated starts** through the induction. There is no bounded exponent-sum group on the input side.

## 1. Statement

Let $G$ be **any finite group**. Fix an integer $r\ge0$ and a bound $C\ge1$. The membership of $(x,y)$ in $A\subseteq G^2$ can be decided by the following rule.

* Initially one can read the pair modulo $G'$, with no restrictions.
* At each of at most $r$ rounds, depending arbitrarily on the transcript so far, choose a homomorphism $\rho:G\to F$ and read $\rho(x),\rho(y)$. The finite target $F$ has a subgroup of index at most $C$ whose derived subgroup has order at most $C$.
* Any Boolean function of the transcript is allowed.

All maps, target groups and decisions may depend on $G,A$. A fixed number of readings at a node may be combined by taking products and increasing $C$. The number of possible transcripts need not be bounded. In particular at each round one can read any finite abelian image or a fixed-dimensional complex representation, by using its finite image, an invariant inner product and [independent groups §2](independent-groups.md). The representation at a later round can be an arbitrary function of the earlier readings. A list of boundedly many representations chosen independently of the inputs gives only a special case.

For any $\delta>0$ and any finite list of pairs $(U_j,V_j)$ of words in $d\ge1$ variables, there is $c>0$ depending only on the list, $r,C,\delta$ such that for every such $A$ of density at least $\delta$,
$$
       \Pr_{x,y,g_1,\ldots,g_d}
          \{(xU_j(g),yV_j(g))\in A\ \text{for all }j\}\ge c .       \tag{1}
$$
The inputs are independent uniform on $G$. No restriction on the words, including powers, commutators and identities, is needed. The probability counts the inputs, without requiring the resulting word values to be different.

In particular the four pairs $(1,1),(g,1),(1,g),(g,g)$ give the prescribed-pivot cubic theorem for these marks. There are at least $(c|G|^3-|G|^2)/4$ distinct four-cell sets on at most seven points, with the matched diagonal in the table $xy^{-1}$. In the other conventions the hypothesis is on the readings in the corresponding two inputs. The result also applies to an arbitrary mark containing all but $o(|G|^2)$ of such a mark, by the uniform marginal at every slot. There is no assertion about an arbitrary positive-density mark with no transcript hypothesis.

## 2. A finite list lemma

Choose an interval of integers $I=[-B,B]$ containing $0,1$ and every exponent sum of every variable in all the given words. For a list $s=(s_1,\ldots,s_m)$ in a finite group, let $L=\langle s_1,\ldots,s_m\rangle$ and
$$
      \sigma_s(a)=s_1^{a_1}\cdots s_m^{a_m}, \qquad
      \mu_s(A)=\mathbb E_{a,b\in I^m}\mathbb E_{z,w\in L'}
                    1_A(\sigma_s(a)z,\sigma_s(b)w).                \tag{2}
$$
All draws are independent, and here the mark is on $L^2$. No assumption about independence of the generators inside $L$ is made. A tuple of $d$ formal words $D_1,\ldots,D_d$ in the $m$ letters is eligible if for each $i$ there is a letter occurring **exactly once** in $D_i$, with exponent $1$ or $-1$, and not at all in the other $D_j$. Use the actual word readings, before reduction.

For fixed $r,C,\delta$ and word list there exist $m$, a finite set of eligible tuples in the $m$ letters and $\beta>0$ with the following property. For every $s$ and every allowed mark on $L^2$ with $\mu_s(A)\ge\delta$, there is a tuple $D$ in the set and two vectors $a,b\in I^m$ such that
$$
 \Pr_{z,w\in L'}\!\left\{ \big(\sigma_s(a)z U_j(D(s)),
             \sigma_s(b)w V_j(D(s))\big)\in A\text{ for all }j\right\}
                         \ge\beta .                             \tag{3}
$$
Require also that the formal exponent vectors of every $\sigma(a)U_j(D)$ and $\sigma(b)V_j(D)$ lie in $I^m$. Here the ordered products at the starts are included, and the derived-subgroup shifts contribute zero in the abelianization. The finite set depends only on the fixed parameters. In particular its size is independent of every group order. The randomization over $L'$ in (2) and (3) is the same. In the induction the particular subgroup can be much smaller after a restriction.

We use [D. H. J. Polymath, Theorem 1.6, p. 5](https://arxiv.org/pdf/0910.3926#page=5), the multidimensional density Hales–Jewett theorem. A combinatorial subspace has disjoint nonempty variable blocks. At a variable block every position reads the same symbol of the alphabet. Different blocks can take independently chosen symbols. All other positions are fixed.

## 3. Base case

For $r=0$ the mark factors through $L/L'$ on both sides. Take $m$ from that theorem with alphabet $I^2$, density $\delta$ and dimension $d$. In the set of good pairs of vectors in (2) choose a combinatorial subspace with variable blocks $H_i$. Set the variable symbols to $(0,0)$ for $a,b$. Let $D_i$ be the increasing product of letters from $H_i$. This tuple is eligible. Modulo $L'$ the $j$th slot has exponent vectors in this subspace, by taking the symbol at $H_i$ to be the two exponent sums of the $i$th variable in $U_j,V_j$. Thus (3) holds with probability one. One can list all choices of blocks.

## 4. A single compression

Suppose the lemma holds at $r-1$ and density $\delta/4$, with length $k$ and bound $\beta'$. Take $m$ large enough as specified below. In (2) a proportion at least $\delta/2$ of the pairs $a,b$ have conditional density at least $\delta/2$. Call these pairs good. Their initial transcript specifies a first homomorphism $\rho_{a,b}$, since elements of $L'$ have no effect on that transcript. A terminated branch can be padded with trivial readings.

For a fixed good pair let $F$ be the target and $B_0$ its indicated subgroup of index and derived order at most $C$. Put $B_1=C_{B_0}(B_0')$. Its index in $F$ is bounded in terms of $C$, and $B_1'$ is central in $B_1$ of order at most $C$. Choose left coset representatives of $B_1$. With auxiliary $t_1,\ldots,t_k\in\{0,1\}^m$ write
$$
                     \rho_{a,b}(\sigma_s(t_i))=r_i c_i ,
                    \qquad c_i\in B_1 .
$$
Record the indices of the $r_i$ and the indices of all $[c_i,c_j]$ in $B_1'$. Use consistent labels at each node, independently of the $t_i$. The number of codes is bounded by $M=M(C,k)$, even for targets of arbitrary order and exponent.

Choose one code occurring at density at least $\delta/(2M)$ in the full alphabet $I^2\times\{0,1\}^k$ over $m$ positions, among the good inputs. Take $m$ from the multidimensional theorem for this alphabet, this density and dimension $k$. We obtain blocks $H_1,\ldots,H_k$ with all pairs good and all codes equal on the subspace. At the all-zero variable choice write $a_0,b_0,t_1,\ldots,t_k$ for the vectors. Put $h_i=1_{H_i}$ and form the $k$ words
$$
                    W_i=\sigma(t_i)^{-1}\sigma(t_i+h_i).           \tag{4}
$$
Here $\sigma$ is the ordered product on the formal letters. Each letter of $H_i$ occurs just once in $W_i$, and in none of the other words, since every auxiliary vector was zero on all variable blocks. The exponent vector of $W_i$ is $h_i$. Let $s'_i=W_i(s)$ and $J=\langle s'_1,\ldots,s'_k\rangle$.

For **every** $u,v\in I^k$ the pair
$$
            a=a_0+\sum_i u_i h_i,\qquad b=b_0+\sum_i v_i h_i       \tag{5}
$$
is good, and $\rho_{a,b}(J)$ is abelian. To check the second assertion, keep these two vectors fixed and choose each $t_i$ independently as either $t_i$ or $t_i+h_i$. These choices lie in the same subspace by using the auxiliary bits of the variable symbols. The representatives at each $i$ agree at both alternatives, so the images of (4) are $c_i(0)^{-1}c_i(1)$. For $i\ne j$ all four commutators on the two pairs of alternatives are the same. Since the commutators are central, expanding the commutator of the two differences gives the identity. Thus the images of the generators of $J$ commute. It is not necessary to kill their images or to choose a subgroup of bounded exponent.

## 5. Averaging the starts and lifting the success

Take independent uniform $z,w\in L'$ and set
$$
                       X=\sigma_s(a_0)z,\qquad Y=\sigma_s(b_0)w .
$$
On $J^2$ consider the translated mark
$$
                  A_{X,Y}(q,q')=1_A(X q,Y q').
$$
For each choice of $X,Y$, this agrees on the portion used in (2) at the new list $s'$ with a protocol having one fewer round. Indeed first read the two classes in $J/J'$. They determine the original initial transcript since $J'\le L'$. For every reachable transcript in (5), the corresponding $\rho$ is abelian on $J$, so these same classes determine the next two readings after the fixed left translations. Continue with the remaining homomorphisms restricted to $J$, multiplying the resulting readings on the left by the two fixed translation images. At other initial transcripts set the output arbitrarily. This agrees on **all** pairs of $J'$-cosets represented by $(\sigma_{s'}(u),\sigma_{s'}(v))$ with $u,v\in I^k$. This suffices also for every output in the induction if its exponent vectors are in that range.

The extra exponent requirement following (3) holds in §3. Upon substituting (4) into the inductive success, every vector $u\in I^k$ becomes $a_0+\sum_i u_i h_i$ on the first input, and correspondingly on the second. Hence the requirement is preserved. The starts in (3) also remain in the specified range.

For each fixed $u,v$ and fixed $z',w'\in J'$ the translated cells
$$
       (X \sigma_{s'}(u)z',Y \sigma_{s'}(v)w')
$$
are independent uniform in the two $L'$-cosets specified by (5), since $L'$ is normal. Thus the mean of the new density in (2), over the two shifts in $L'$, is at least $\delta/2$. On a fraction at least $\delta/4$ of these shifts the new density is at least $\delta/4$. For each of these choices apply the induction in $J$, with fresh starts randomized over $J'$.

There is a fixed choice of the two new start vectors and the new eligible tuple for which the joint success probability, over $z,w,z',w'$, is at least $\delta\beta'/(4N)$, where $N$ is the bounded number of inductive choices including both start vectors. This follows by summing the success probabilities **before** choosing the index. The test can be the original mark, by the exponent requirement above. For this fixed choice, averaging the starts $X\sigma_{s'}(u)z',Y\sigma_{s'}(v)w'$ gives exactly the independent uniform law on the two indicated $L'$-cosets. This absorbs $z',w'$ even when $J'$ is very small. We do not restrict the final averaging to good translations.

The new directions are the fixed inductive words with the words (4) substituted. Each private letter of an inductive word supplies a private original letter by choosing any element of the corresponding block. Hence the resulting tuple is eligible. All choices of (4) at length $m$ and all inductive words form a finite list independent of the groups. We obtain (3) with $\beta=\delta\beta'/(4N)$. This proves the lemma with its exponent requirement.

## 6. Proof of the probability bound

Sample $s_1,\ldots,s_m$ and independent $x_0,y_0$ uniformly in $G$. On $L^2$ pull back $A$ via $(x_0 q,y_0 q')$. This is an allowed protocol, since the initial abelian data factor through $L/L'$ after the fixed translations, and all later maps can be restricted as in §5. Its expected density (2) is at least $\delta$ by the uniform translations. Use the lemma with density floor $\delta/2$, attained with probability at least $\delta/2$. Summing (3) over every fixed candidate including starts gives total success at least $\delta\beta/2$ in expectation.

For each fixed candidate the two final starting points are independent uniform in $G$, even conditionally on the raw list $s$, since $x_0,y_0$ are fresh and multiply the two starting expressions on the left. The $d$ final directions are independent uniform because each has a private letter occurring once, after conditioning on all letters except one such letter per direction. Each fixed candidate therefore has exactly the input law of (1). Dividing by the fixed candidate count proves (1).

The counts are uniform in all exponents because there was no requirement that every element of a generated subgroup have a representative within a bounded exponent box. Only the finitely many output readings have such representatives in the abelianization. Averaging over the derived subgroup at each stage is what permits this restriction.

## 7. Local checks

[Integer tests](code/check_codex_adaptive_words.py) checked 6000 substitutions and output exponent vectors including inversions and interleaving blocks. The nonabelian examples are $S_4$ with a point stabilizer and a Heisenberg group of order 27 extended by an involution with the Heisenberg subgroup. There were 53298 successful four-corner commutator checks, and 34992 failures of a weaker test keeping just the two diagonally opposite commutator readings equal. All 43656 single-coordinate translation laws for fixed inner shift passed. The two-coordinate law follows by independence. These are checks on the ingredients, without enumerating the subspaces in the density theorem.
