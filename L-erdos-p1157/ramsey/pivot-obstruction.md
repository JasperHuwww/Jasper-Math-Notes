# Three independent cells do not suffice at a randomized pivot

[Provisional local hand proof for independent challenge.] This settles the missing pivot question of [duplicated coordinates §§1,7](duplicated-coordinates.md) in the negative, even for **three** independent cells and full uniform permutation marginals. The three-wise obstruction in §§1–5 concerns the joint colour profile. A separate pairwise law in §6 destroys even the positive-density and four-colour cubic conclusions at that pivot. [Triangle law](triangle-law.md) gives three-wise obstructions to positive counts with eight or sixteen colours under the specified growth hypotheses. None gives a subcubic count summed over the three orientations.

## 1. Statement

Let $G=\mathbb F_2^p$ have size $m$ and $H=\mathbb F_2^r$ have size $h$, with $m\to\infty$ and $h/m\to\infty$. Use the Boolean addition table on $G$, with Boolean addition fillings on $H$. Randomly permute the output fibre separately in each occupied cell. There is a law such that

* on any three distinct cells the permutations are independent full uniform permutations,
* with probability tending to one a colouring by at most **32** colours has a vector of ordered square statistics at the output pivot at positive distance from the entire seven-tag experiment of [lift profiles §1](../lift-profiles.md), including arbitrary tag sizes,
* the other two orientations still obey the joint profile comparison by duplicated coordinates.

The first two assertions alone prove the insufficiency claim. The third uses the cited positive argument. Combined with [overlapping moves §1](overlapping-moves.md) this gives a sharp threshold of four for independence across cells guaranteeing the universal joint comparison in the common-axis full uniform permutation model. The same negative example applies to the more general varying-axis model. We also obtain a fixed large ratio and a four-colour pairwise example below. Section 8 covers every positive lower bound on $h/m$ for profile separation with 37 colours. See [matching traces](matching-traces.md) for positive results at smaller ratios.

In a cell with base row $i$ and base output $s$, the base column is $s+i$. The physical output $a\in H$ corresponds to an old letter $B_{i,s}(a)\in H$, so the permutation used for relabelling old outputs is $B_{i,s}^{-1}$. In an ordered square with matched rows $i,k$ and base output $s$, the crossed cells have base output
$$
                          t=s+i+k .
$$
The two physical row tags $x,x'$ are independent uniform, the matched column tags are $y=x+B_{i,s}(a)$ and $y'=x'+B_{k,s}(a)$. Importantly, the two **old** outputs on the crosses satisfy
$$
                (x+y')+(x'+y)=B_{i,s}(a)+B_{k,s}(a).             \tag{1}
$$
This holds before any consideration of the actual output permutations on the crosses.

Use normalized ordered laws with all $m^3$ base descriptions for convenience. In the model extend the experiment also to $i=k$ with independently sampled endpoint slots and the same tag-sharing rule. One can omit these descriptions on either side at total cost at most $1/m$ per side. Counts otherwise have denominator $(mh)^3$ upstairs and $m^3$ in the model.

## 2. A three-wise independent source of old letters

Write $Q=\mathbb F_2^2=\{0,1,2,3\}$, with addition by xor, and let $q:G\to Q$ read the first two bits, with value $2t_2+t_1$ on $t$. Put $D=\{0,3\}$ and $E=\{1,2\}$. In the statistic we will test only $q(s)\in D$, $q(i)\in D$, $q(k)\in E$. Call the two row classes left and right respectively. Let $e$ be the first coordinate vector, so $e\cdot t=1$ for $q(t)=1$ and zero for $q(t)=2$.

For each $s$ and physical letter $a$ take a fresh uniform binary matrix $A$ of order $p$ and independent uniform $b,c\in G$. All data at different $(s,a)$ are independent. Use the bilinear and linear terms
$$
         L(i,k)=i^{\mathsf T} A k+b\cdot i+c\cdot k.
$$
Define provisional vectors $U_i$ and masking bits $w_i$, suppressing $s,a$ in their notation:
$$
\begin{array}{lll}
 q(i)\in D & U_i=A^{\mathsf T}i+c, &
             w_i=U_i\cdot(s+i)+b\cdot i,\\
 q(k)\in E & U_k=A k+b, &
             w_k=U_k\cdot(s+k)+c\cdot k.
\end{array}
$$
Then $U_i\cdot t+w_i=L(i,k)=U_k\cdot t+w_k$. Shift one class of vectors by setting
$$
       V_i=U_i+1_{\{q(s)=0,\ q(i)=0\}}e .
$$
For each tested ordered pair the consequence is
$$
 w_i+w_k+(V_i+V_k)\cdot t
       =1_{\{q(s)=0,\ q(i)=0,\ q(k)=1\}}.                       \tag{2}
$$

For each fixed $s,a$ the vectors on every three distinct rows are independent uniform. On a single side this holds since any three different binary vectors are affinely independent, so each output bit of the affine map has uniform independent values on the three inputs, with independence over bits. With two left rows and one right row, condition on $A,c$. The remaining $b$ makes the right vector independent uniform, and the two left vectors have their correct joint marginal. The opposite split uses $c$. The deterministic shifts preserve the laws. Hence the **lists** $(V_i(a))_{a\in H}$ on any three cells of a fixed $s$ are independent iid uniform lists. Different $s$ are independent. The masks $w_i$ are not required to be independent of the lists and are never conditioned on in this assertion.

### Balancing to genuine permutations

Independently within each cell, given just its list, change the minimum number of entries to give a balanced list with exactly $h/m$ uses of each value of $G$. Choose uniformly among all minimizers. Complete the balanced list to a uniform bijection $B_{i,s}:H\to H$ conditional on its projection to the first $p$ coordinates being that list. Each list initially has a law invariant under all permutations of its input positions, and both steps are equivariant in law under those permutations. Thus the resulting bijection is full uniform. The independent cell kernels preserve three-wise independence. Write $\eta$ for the overall fraction of positions where the projection changed. In a single cell, if $N_v$ is the initial count of vector $v$,
$$
  \mathbb E\eta=\frac1{2h}\sum_{v\in G}\mathbb E|N_v-h/m|
                          \le \frac12\sqrt{m/h}.                 \tag{3}
$$
The equality holds for the mean over cells since excess entries are moved to deficits one for one. The overall mean of the cell losses differs from its expectation by $o(1)$ in probability already by pairwise independence between cells. One may also use Markov when $h/m\to\infty$.

## 3. The actual colours

In each physical cell record $(I,J,\sigma)\in Q^2\times\{-1,1\}$, where $I=q(i), J=q(j)$ on base endpoints $i,j$, so $S=I+J=q(s)$. At its physical row and column tags $x,y$ with actual output $a$ use
$$
     \sigma =
     \begin{cases}
       (-1)^{w_i(s,a)},& S\in D,\\
       (-1)^{s\cdot \operatorname{pr}_G(x+y)},&S\in E .
     \end{cases}                                                \tag{4}
$$
Here $\operatorname{pr}_G$ takes the first $p$ bits and the second sign uses the old output in this cell. The matched and crossed roles in our test lie in different base-output classes, so just one sign is recorded. Although the masks can use latent sampling data, this proves existence of a colouring on the realized table. An event that the sampled table and auxiliary data supply such a colouring projects into the event that the table admits one. No online recovery of the latent masks is needed.

Denote the two matched slots by $1,2$ and the crosses by $3,4$ in the order $(i,j),(k,l),(i,l),(k,j)$. Consider the event
$$
 S_1\in D,\quad I_1\in D,\quad I_2\in E,\qquad
 \sigma_1\sigma_2\sigma_3\sigma_4\ne
          (-1)^{1_{\{S_1=0,\ I_1=0,\ I_2=1\}}}.                  \tag{5}
$$
Write $T$ for its probability. On the first three conditions $q(t)\in E$. Thus (1) and (2) give the prescribed sign product except when a projection was changed at one of the two matched slots. In particular $T\le2\eta$. The row roles of slots 1 and 3 coincide, the column roles of 1 and 4 coincide, and $S_1=S_2$ identically. The first row role is uniform.

## 4. Reading the roles in any close model

In a seven-tag model let
$$
      e_0=\Pr(I_1\ne I_3)+\Pr(J_1\ne J_4)+\Pr(S_1\ne S_2).
$$
Suppose $e_0<1/100$ and the law of $I_1$ is within $1/8$ in total variation of uniform on $Q$. We prove
$$
                         T+54e_0\ \ge\ 1/64 .                    \tag{6}
$$
This step is needed because none of the base labels are given to the observer of the colour profile.

Let $r(i,x)$ predict $I$ by its most probable value at a single slot conditioned on the base row and its model tag. Given these data the two row-sharing roles are conditionally iid. Indeed $j,l$ are independent uniform given $i$, and the output tags of the two slots are independent, with fresh tags at the crosses. Even in the auxiliary extension to repeated base positions the slots use the stipulated independent draws. Thus the prediction error is at most $\Pr(I_1\ne I_3)$, using $\sum p_j^2\le\max p_j$. Similarly use $c(j,y)$ to predict $J$ and $p(s,a)$ to predict $S$, the latter using two iid slots given the matched pivot. All three are single-slot estimates. Since $S=I+J$ for each colour,
$$
          \Pr\big(r(i,x)+c(j,y)\ne p(i+j,a)\big)\le e_0
$$
under independent uniform endpoint names and independent model tags. The tags here can have any finite sizes.

Replace each predictor by its mode in the tag conditional on just its name, writing $R(i),C(j),P(s)$. Each change costs at most $e_0$. For instance the prediction $p(i+j,a)-c(j,y)$ for $r(i,x)$ is independent of $x$ given $i$, so the mode cannot have greater error. Therefore
$$
            \Pr(R(i)+C(j)\ne P(i+j))\le\delta,\qquad
                                \delta=4e_0 .
$$
For each fixed $d\in G$, comparing $(i+d,j)$ with $(i,j+d)$ gives $\Pr(\Delta_dR(i)\ne\Delta_d C(j))\le2\delta$. Here $\Delta$ is the binary difference. The two sides are independent. If $\phi(d)$ is the mode of the first, the first and second differ from it with probabilities at most $2\delta,4\delta$ respectively. For any $d,d'$ apply the first estimate to $\Delta_d R(i),\Delta_{d'} R(i+d),\Delta_{d+d'}R(i)$. Since $6\delta<1$ there is an $i$ where all three agree with their modes, proving additivity of $\phi$. Now average over $d$ to find constants $r_0,c_0$ with
$$
          R_*(i)=\phi(i)+r_0,\qquad C_*(j)=\phi(j)+c_0
$$
agreeing with $R,C$ up to errors $2\delta,4\delta$. For example two independent evaluations of $R+\phi$ disagree with probability at most $2\delta$, so take its mode. In either matched slot the joint probability of any incorrect endpoint role using $R_*,C_*$ is at most $3e_0+6\delta=27e_0$, counting the two original role errors together and then both mode changes. In particular $\phi$ must be onto, since a proper image has size at most two and $27e_0+1/8<1/2$.

## 5. Eight simultaneous tests

Replace the three roles in (5) by $R_*(i), R_*(k)$ and $S_*(s)=\phi(s)+r_0+c_0$, keeping the actual model signs. Write $T_*$ for the resulting probability. We have $T_*\le T+54e_0$. Sample one model tag for every base vertex in each part, independently. For a base cell $(i,s+i)$ with $S_*(s)\in D$, sample its sign using these three tags. For one with $S_*(s)\in E$, use the two endpoint tags and an independent fresh pivot tag for this cell. Draw the colours conditionally independently across cells and keep only the signs. In every tested square the two matched signs and two crossed signs have exactly their required model law since the four base cells are different, their matched label belongs to the first group and the crossed label to the second. Joint independence between different tested squares is neither required nor asserted.

Independently choose $u,v$ uniformly from $R_*^{-1}(0),S_*^{-1}(0)$ respectively and choose a random linear section $L:Q\to G$ of $\phi$ by choosing $L(1),L(2)$ independently uniformly in their respective fibres. Put
$$
          i_a=u+L(a),\quad s_b=v+L(b),\qquad a,b\in Q .
$$
For each $b\in D$, take all four ordered edges $(a,c)\in D\times E$ between row roles. The matching label is $s_b$ and the crossed label is $s_{b+a+c}$. Each test has the prescribed conditional law of uniform independent $i,k,s$ given the three roles $(a,c,b)$. Indeed $L(a+c)$ is uniform on the fibre of $a+c$ since $a+c$ is 1 or 2. Given the section, the independent translations make $i_a,s_b$ uniform in their own role fibres, with laws independent of the section. Now $i_c=i_a+L(a+c)$ gives the assertion.

In the product of the eight sign tests each matched sign is used twice by the degrees of the four-cycle. Each crossed sign is also used twice. For fixed $a\in Q$ and crossed label index $d\in E$, the other row index is $a+b+d$ for each of the two $b\in D$, and is on the other side. Thus the product of the eight left sides is $+1$. Exactly one prescribed right side is negative, at $(a,c,b)=(0,1,0)$. At least one test fails in every realization. The eight distinct role triples each have mass $1/64$ in the full name law. Taking expectations gives $T_*\ge1/64$, proving (6).

In particular, if the full four-slot distribution in the model has total variation distance $\epsilon$ from the actual one, $e_0\le3\epsilon$ and $T\le 2\eta+\epsilon$. For $\epsilon<1/300$ the hypotheses of §4 hold. Thus
$$
                         163\epsilon+2\eta\ge1/64.               \tag{7}
$$
This is a fixed separation also in maximum coordinate distance since the palette is fixed. It holds uniformly over all model tag sizes. At $h/m\to\infty$ the loss $2\eta=o(1)$ in probability. Already $h/m\ge 2^{16}$ gives $2\eta\le1/256+o(1)$ in probability by (3), a positive margin. Dropping repeated base slots does not change either conclusion.

## 6. With only pairwise independence, four colours suffice

Here the output-pivot count itself can fail. The orders $m,h$ can be as in §1. Let $d\le p$ tend to infinity slowly enough that
$$
                 L=2^d-1+p-d,\qquad 2^L=o(h).
$$
This is possible since $\log_2(h/m)\to\infty$. Write $q_d$ for the first $d$ bits. Set $\lambda(g)\in\mathbb F_2^L$ to the indicators of all **nonzero** values of $q_d(g)$ followed by the remaining $p-d$ bits of $g$. This map is injective. The functions $1,\lambda_1,\ldots,\lambda_L$ form a basis for the sums of an arbitrary function on the first $d$ bits and a linear function on the remaining bits. This space is translation invariant. Consequently $\lambda(g+u)=M_u\lambda(g)+b_u$ with $M_u$ invertible.

For each $s,a$ independently take a uniform symmetric binary $L$ by $L$ matrix $A$ and an independent uniform vector $b$ of dimension $L$. Put
$$
             P(i,k)=\lambda(i)^{\mathsf T}A\lambda(k)
                         + b\cdot(\lambda(i)+\lambda(k)).
$$
For each $i$ define $V_i,w_i$ to be the unique coefficients in the identity in $t$
$$
  V_i\cdot\lambda(t)+w_i
       = P(i,t+s+i)+1_{\{q_d(i)<q_d(t+s+i)\}} ,                \tag{8}
$$
using any fixed total order of quotient labels. The comparison term belongs to the space since the first $d$ bits of its argument are determined by those of $t$. The linear coefficient $V_i$ is an invertible linear transform of $A\lambda(i)+b$ plus a deterministic vector. For distinct $i,k$ the vectors $A\lambda(i)+b,A\lambda(k)+b$ are independent uniform. Indeed for nonzero $v=\lambda(i)+\lambda(k)$ the vector $Av$ is uniform. Choose $j$ with $v_j=1$, use the entries $A_{ij}$ for $i\ne j$ to specify all other outputs, then the diagonal $A_{jj}$ to specify the last. The independent $b$ gives uniformity conditional on the difference. Thus the lists of $V$ are pairwise independent uniform, both for a common pivot and across different pivot names.

Apply the same balancing coupling to the first $L$ bits of the old letter, now with $\mathbb E\eta\le \tfrac12\sqrt{2^L/h}$. Give every physical cell the two signs
$$
       W=(-1)^{w_i(s,a)},\qquad
       F=(-1)^{\lambda(s)\cdot\operatorname{pr}_L(x+y)} .
$$
At $t=s+i+k$ the symmetric terms in the two copies of (8) cancel. Equation (1) gives
$$
 W_1 W_2 F_3 F_4=(-1)^{1_{\{q_d(i)\ne q_d(k)\}}}
$$
unless a projection was changed at a matched slot. The probability of a positive product is at most $2^{-d}+2\eta$. In particular
$$
        \mathbb E W_1 W_2 F_3 F_4=-1+o(1)
$$
in probability, without any role colours. A monochromatic square must have a positive product. Hence the sum of the four monochromatic counts at this pivot is $o(n^3)$ with high probability. A largest colour gives a mark of density at least $1/4$ with the same upper bound. This contradicts transfer of the fixed positive-density lower bound from Boolean bases for this orientation under pairwise independence. See [product steps §2](product-steps.md) for the base input. It does not contradict the other two orientations, where the endpoint theorem still applies. Compare [three stars](../three-stars.md) for a different unrestricted Latin construction that addresses all three pivots.

In the model the same expectation is at least $-13/15-o(1)$. To prove it, sample independent endpoint tags at all vertices, one common pivot tag per name for the $W$ signs and independent pivot tags per cell for the $F$ signs, with separate colour draws in the two roles. Every individual nontrivial tested product has exactly its specified law.

For $i,k,s$ in the following list use the product $W(i,s)W(k,s)F(i,t)F(k,t)$, $t=s+i+k$. Here $W(i,s)$ indicates the sign in the cell with row $i$ and output $s$, and similarly for $F$. Integers denote vectors in $\mathbb F_2^4$ in binary.
$$
\begin{array}{c|l}
s &(i,k)\\\hline
0 &(1,2),(1,6),(2,9),(6,9)\\
1 &(0,2),(0,6),(2,8),(6,8)\\
2 &(0,1),(0,9),(1,4),(4,9)\\
3 &(0,4),(0,8),(4,8)
\end{array}
$$
Each $W$ and $F$ occurs an even number of times, so at least one of the fifteen products is positive. Embed the row names by an independent uniform translation plus a uniform injective linear map to $G$. Use the same linear map and a second independent uniform translation on the output names. Each tested triple is uniform on $i\ne k$ with $s$ uniform independent. Averaging proves the bound, allowing $O(1/m)$ for the omitted base repetitions. Only pairwise independence is claimed here.

## 7. Reproducible finite checks

[Integer checker](check_pivot_obstruction.py), seed 11571361. The eight-test and fifteen-test products have respectively 16 and 30 distinct formal signs, all with even multiplicity. For the eight-test argument the small projection fibres were also enumerated at orders 4, 8 and 16. The checker verifies 47,244 full three-input ranks for the two-sided construction, and 1,020 surjections on single differences for the pairwise construction.

After the balancing step 13,306 of 139,776 tested role products failed their prescribed sign and 28,210 of 165,888 tested two-sign products did so. Every failure involved a changed matched projection, with 24,963 and 69,038 such tests respectively. The comparisons use one sample of the two physical endpoint letters per tested base pair and matched letter. These checks test the identities and the accounting on finite examples. They do not prove a distributional or asymptotic assertion.

## 8. Profile separation at every positive lower bound on $h/m$

[Provisional strengthening with a direct proof.] For Boolean orders $m,h\to\infty$ with $\liminf h/m>0$, the three-wise obstruction to **profile comparison** holds with at most **37** colours. The separation may depend on the lower bound. This section does not claim subcubic monochromatic counts at these sizes. It also gives an alternative to the approximate homomorphism argument for the original 32 colours.

Choose a subspace $G_0\le G$ of fixed codimension $b$ with $\alpha=2^{-b}$ so small that $h/|G_0|\ge 2^{16}$ eventually. Apply §§2–3 on the subtable with both endpoints in $G_0$, identified with $\mathbb F_2^{p-b}$. Use independent full uniform output permutations outside it, independent also of the subtable. This preserves three-wise independence on the entire base. Write $\eta$ for the edited fraction **inside** this subtable. By (3) and pairwise independence of the edit counts,
$$
                             2\eta\le 1/256+o(1)
$$
in probability. In the full base, define three observed roles as follows, with $*$ a single null value.

* $I$ is the two-bit value of the row inside $G_0$, and $*$ outside.
* $J$ records only the column values 0 and 2 inside $G_0$, using $*$ otherwise.
* $S$ records only the output values 0 and 3 inside $G_0$, using $*$ otherwise.

Use the sign from (4) on the subtable, and $+1$ elsewhere. For each non-null $I$ there are just four possible $(J,S)$ pairs, since $(*,*)$ already occurs for each such $I$ on the subtable. For null $I$ there are at most five pairs since $J,S$ cannot both be non-null. The total is at most $4\cdot4\cdot2+5=37$. At $\alpha=1$ the original palette also supplies all the observations by forgetting some roles.

Retain the test (5) with these new roles, and put $\tau=\alpha/4$. The actual failure probability is at most $2\alpha^3\eta$, since the three required non-null roles place the whole square in the subtable. In a model at total variation distance $\epsilon$, use the extended experiment of §1. The three role-sharing errors defining $e_0$ in §4 are each at most $\epsilon$. Use just the single-vertex predictors $R(i,x),C(j,y),P(s,a)$ of §4, with their tags retained. Each corresponding single-slot error is at most $\epsilon$. Thus each non-null value of $R$ or $P$ has probability between $\tau-2\epsilon$ and $\tau+2\epsilon$. The following four implications hold for an independent uniform base cell and its three independent tags with error at most $3\epsilon$ each, since all palette entries satisfy them exactly.
$$
\begin{array}{c|c}
 \text{premise}&\text{conclusion}\\\hline
 R=0,\ P=0 & C=0\\
 R=2,\ P=0 & C=2\\
 R=1,\ C=2 & P=3\\
 C=0,\ P=3 & R=3
\end{array}                                                       \tag{9}
$$
In a single model square replace the roles in (5) by the predicted roles at the two rows and the matched label. The predicted failure probability $T'$ satisfies
$$
                         T'\le 2\alpha^3\eta+4\epsilon.           \tag{10}
$$

Now sample four independent uniform names $u,v,w,t\in G$. Set
$$
 i_0=u,\quad i_1=v,\quad i_2=w,\quad i_3=u+v+w,\qquad
 j_a=t+i_a,\quad s_0=t,\quad s_3=t+v+w.
$$
Assign independent tags to the four formal rows, the four formal columns and the two formal matched labels. For a formal cell $(i_a,j_c)$ the output is $t+i_a+i_c$. If $a+c\in D$, give it the matched tag at $s_{a+c}$. Otherwise give it a fresh pivot tag for this cell. Draw one model sign per formal cell using its three tags, independently given the tags. Here the index sum is binary addition in $Q$. Even if names coincide, distinct formal vertices have independent tags. Each one of the eight squares has the extended model law. Indeed the names $i_a,i_c,s_b$ for $a\in D,c\in E,b\in D$ are independent uniform since the first two are independent linear forms in $u,v,w$ and the third involves $t$. The matched columns are $j_{a+b},j_{c+b}$.

Let $U$ require the predicted values $0,1,2$ on the first three rows in order and 0 at $s_0$. Its probability is at least $(\tau-2\epsilon)_+^4$. On $U$ apply (9) in succession at the four formal incidences
$$
          (i_0,j_0,s_0),\quad (i_2,j_2,s_0),\quad
          (i_1,j_2,s_3),\quad (i_3,j_0,s_3).
$$
Each has an unconditional uniform slot law. Outside an event of mass at most $12\epsilon$, this gives $C(j_0)=0,C(j_2)=2,P(s_3)=3,R(i_3)=3$, suppressing the tags. All eight predicted tests are now active. By the same even multiplicities as in §5 at least one fails.

The extra row factor is needed when estimating the failure probability. For any one of the eight tests there is a row among $u,v,w$ whose linear form is outside the span of $i_a,i_c$. It is independent of the three names $i_a,i_c,s_b$ since the latter label involves $t$. Its tag is also unused in the test. The four cell kernels and the predicted test use only those three names, their induced columns and crossed label, and the tags and draws on the tested square. Thus requiring the unused row's value in $U$ costs a factor at most $\tau+2\epsilon$ even after restricting to this test's predicted roles and failure. The eight specified predicted role triples are disjoint in the single-square distribution. Summing and applying (10) gives
$$
       (\tau-2\epsilon)_+^4\le
           12\epsilon+(\tau+2\epsilon)(2\alpha^3\eta+4\epsilon).  \tag{11}
$$
If $\epsilon\to0$, this would force $2\eta\ge 1/64-o(1)$ since $\tau^3/\alpha^3=1/64$. This contradicts the edit bound with high probability. Equivalently (11) gives a positive separation depending only on the chosen fixed $\alpha$. Omitting base repetitions costs $O(1/m)$ as before. No post-selection of a model conditioned on a rare subtable is used.

[Finite checker](check_subtable_profiles.py) tests the four implications on orders 4, 8, 16 and 32 with subtable order 4, obtaining palette sizes 32, 37, 37 and 37. It verifies all four incidence ranks and the 16 even cell multiplicities. Across the eight tests at orders 2, 4, 8 and 16 it enumerates 559,232 joint atoms of the tested names and the unused row, each with multiplicity one.
