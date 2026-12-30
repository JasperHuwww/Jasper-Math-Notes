# Counting pairs of representations with too few separating probes

[PROOF, provisional hand proof] The two orders in
[two representation tests §2](two-representation-tests.md)
give a short counting argument once both signs can be imposed
on an arbitrary list of good vertices of size at least a large
constant times $R_0$. We count ordered pairs directly, giving
a first moment bound in place of the fractional moments in
[tip patterns (6)](tip-patterns.md).

## 1. The count

Use half density, $N=o(n^3)$ and $R_0=1+N/n^2$ as in
[negative probes](negative-probes.md). For any $S_b\subseteq A_b$
put
$$
     A_s=\{p\in S_b:F(p,s)=H(s,P_b p)=1\}
$$
where in this note $A_s$ denotes this strip test at the given
$b$, not the matching domain at $s$. Retain any list of
occurrences $\tau=((a,s,t),(r,b,t),(r,s,c))$ with missing
outer pairs and $|A_s|\ge\kappa n$ for fixed $\kappa>0$.
Write $m_\omega$ for its counts at $\omega=(a,b,c)$.
Delete occurrences whose representing label or internal symbol
is outside the good sets of [negative probes §6](negative-probes.md).
This costs $o(n^3)$ since the parameters $b,s,t$ determine the
occurrence.

For two remaining representations $s,j$ at the same tip write
$u=P_j a$. Prescribe either sign $\xi$, a value $i\in\{0,1\}$ and
one of the two bits
$$
                  F(p,j),\qquad H(j,P_b p).
$$
For each choice count the $p\in A_s$ with the chosen bit equal to $i$
and $g(p,u)=\xi$. Define
$$
 \chi_2(x)=x^2/(8+x),\quad v=\chi_2(\kappa)/2,\quad
                       \gamma=\chi_2(v)/2 .
$$
Then
$$
 \boxed{\quad
   \#\{(\omega,s,j):\text{some count is below }\gamma n\}
                              =O_\kappa(n^3 R_0).\quad}           \tag{1}
$$
We include both orders and repetitions throughout. The result
does not require a vanishing sign or a minimum multiplicity.

Indeed, for each first representation and choice of bit,
all but $O_\kappa(R_0)$ good labels $j$ have at least $vn$
probes with the prescribed bit value on $A_s$. Use $P_b A_s$ for the second
bit. At a fixed tip the label $j$ identifies at most one second
representation, giving the required error in total.

For the other pairs **fix $b,s,j$**. The resulting probe set of
density at least $v$ depends only on these three labels. Among
good symbols $u$ at most $O_\kappa(R_0)$ fail the required sign
count on this set, by the same lemma on $G$. Each $u$ determines
at most one ordered pair. Recover $a=T_j u$, $r'=T_b u$,
$c=P_j r'$ and then the first representation from $a,b,s$.
This gives another $O_\kappa(n^3 R_0)$ exceptions as claimed.

If $K_\sigma^Y=o(1)$ for either sign, delete also each first
representation with more than $\gamma n/2$ probes on $A_s$
with $W_\omega=-1$. This costs $o(n^3)$ by centre split (3)
and the flip at $b$. With this further pruning (1) holds at
threshold $\gamma n/2$ requiring $W_\omega=1$ throughout.
No lifting of a single flip error to all its partners is needed.

## 2. Simultaneous subsets and exact patterns

Let $E_\omega$ count the exceptional ordered pairs in (1), with
the additional restriction if used. Let $D=m_\omega/R_0$ and
choose $0<\alpha<1/2$. Outside negligible original mass as
$D\to\infty$ we have
$$
               E_\omega<\tfrac12 m_\omega^2 D^{-2\alpha}.        \tag{2}
$$
Indeed at $D\ge D_0$ the original mass of violations is at most
$O_\kappa(D_0^{2\alpha-1})$. Now any two subsets $R,S$ of
pruned representations with $|R||S|\ge m_\omega^2 D^{-2\alpha}$
have at least half the pairs good. Every specified bit and sign
then has probe density at least $\gamma/4$ on $R\times S$
in full probe units. More generally the same conclusion
holds whenever $|R||S|\ge2E_\omega$ and both sets are nonempty.

For $R=S$ this gives the splitting hypothesis of
[common probe patterns §1](common-probe-patterns.md). For
a kind of positive comparison column one may choose
**either sign** of the second symbol test, independently of
which bit is required to be zero. Here we use $i=0$ so that
the two classes are disjoint. For the negative predictor use
$\xi=\sigma$ with the first bit and $\xi=-\sigma$ with the
second bit. The two requested classes have mean product at
least $\gamma/4$, so a fixed fraction of probes supply both
classes at fixed positive density. Fix the best exact letter
in each class at such a probe. Thus the logarithmic conclusion
there holds at **every $\alpha<1/2$** for the positive kinds
too. Mixed positive and negative kinds still work simultaneously.
This statement permits the two subsets to be chosen without
any further pruning. Section 4 gives a larger range for
splitting after one more deletion.

## 3. Linear tail and entropy

On the pruned rows at each tip complete the $11$ versus
prescribed zero-and-sign test to a binary array as in
tip patterns §5. In particular with the appropriate sign this
may be the actual prediction on the strip. Give constant values
outside the strip. Any good pair in (1) has Hamming distance
at least $\gamma n/2$ in **each** such completion. Write $Z_s$
for the number of pruned rows at this tip within $\gamma n/4$
of row $s$, including itself. The conclusions, simultaneously
for arbitrary completions, are
$$
       \sum_{\omega,s} Z_s=O_\kappa(n^3 R_0),\qquad
       n^{-3}\#\{(\omega,s):Z_s\ge L\}=O_\kappa(R_0/L).           \tag{3}
$$
The nearby neighbours for a row may even be taken in the union
over completions and the finite set of tests. Each such pair is
exceptional.

For example, sample $q_\omega=\lceil(8/\gamma)\log(2m_\omega)\rceil$
independent probes in each nonempty fibre, uniformly in $X$.
In a fixed completion the expected number of rows with the same
sampled string as row $s$ is at most
$Z_s+m_\omega(1-\gamma/4)^{q_\omega}\le Z_s+1$.
On a pruned list of at least $\delta n^3$ rows this gives expected
conditional entropy at most $\log R_0+O_{\kappa,\delta}(1)$
in nats for a uniform surviving row, conditional on its tip,
the sampled probes and its revealed string. This is Jensen
applied to the matching class size. For an error bound instead,
at most $O_{\kappa,\delta}(1/A)$ in expectation need more than
$A R_0$ candidates.

The square cutoff in (2) is not needed in (3). Neither statement
proves sublinear exceptional degree at every single tip.

## 4. Pruning by degree

Let $H\ge 1$. Delete the first representations with more than
$H R_0$ exceptional partners. By (1) their total original mass
is $O_\kappa(1/H)$. One can symmetrize the exceptional relation
before this deletion at the cost of a factor two. Now **each**
remaining first representation and **every** second set of at
least $2H R_0$ pruned rows have at least half the pairs good.
In particular on its $11$ probes every such first row sees
both values of the specified bit jointly with both symbol
signs in all but $H R_0$ individual second rows. All four
counts are bounded below by $\gamma n/2$ on the same pair.
The argument works simultaneously for every fixed finite
collection of the original strips.

Take any $0<\alpha<1$ on a tail $D\ge D_n\to\infty$.
Use $H=D_n^{(1-\alpha)/2}$ and discard tips losing over half
their rows to the combined prunings, which costs $o(n^3)$
occurrences. Now
$$
          L=m_\omega D^{-\alpha}=R_0D^{1-\alpha}\ge 2HR_0
$$
eventually, and $\log(m'_\omega/L)\ge\alpha\log D-\log 2$
where $m'_\omega$ is the remaining size. The splitting argument
of §2 and [common probe patterns §1](common-probe-patterns.md)
therefore give the logarithmic conclusion for **any fixed**
$\alpha<1$ with $\alpha>0$, for all the kinds together.
This exponent refers to the minimum number of rows witnessing
each word. It gives no growth estimate for $D$ itself.

For a fixed loss budget one can instead fix $H$ large enough.
Even if the minimum allowed second set has size a constant times
$R_0$, the first-representation conclusion still holds outside
that loss. No assertion is made for singleton second sets at
bounded $R_0$.

## 5. More sets for the second probe

In the second charge of §1, the strip after the first bit could
be replaced by **any** family $U_{bsj}\subseteq A_b$ indexed by
the three ordered labels. For each fixed $\delta>0$, except for
$O_\delta(n^3R_0)$ ordered pairs after the initial good-vertex
deletion, when $|U_{bsj}|\ge\delta n$ both signs of $g(p,u)$
each occur there at least $\chi_2(\delta)n/2$ times. Indeed
the same $b,s,j,u$ key applies to this set directly. The second
test cannot read $u$ in its probe mark.

As an example take all sixteen sets specified by the four bits
of $s,j$ on $S_b$. Prune the internal symbol in both positions
as above. Use the same argument with the roles reversed. Thus
on every large atom of those four bits, **both** internal signs
$g(p,t)$ and $g(p,u)$ have both values separately up to the
same order of pair exceptions. The statement does not give a
joint prescription of the two internal signs on that atom.
