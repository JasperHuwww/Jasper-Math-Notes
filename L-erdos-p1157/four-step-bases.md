# A four-step test for the remaining positive matrices

[PROOF, provisional hand proof] The positive matrices of
[two-step bases §2](two-step-bases.md) also admit a different
bound. No condition on the names is needed when $h=o(m)$.
The more general version uses an average over four consecutive
boxes of the prescribed data and the individual shuffle laws.

## 1. One channel in each box

As there, write $S=(j;s,t)$, $D=(l,k;z)$ with $s\ne t,l\ne k$.
A partial edge is present if $Q_r(j)=z,\ Q_r(l)=s,\ Q_r(k)=t$.
At fixed $j,z$, $r$ is forced by the Latin property. This edge
relation matches a subset of the $(s,t)$ to a subset of the
$(l,k)$ bijectively. Different choices in this submatching use
the **same** channel from box $j,z$.

On real $h$ by $h$ matrices with unnormalized Frobenius norm put
$$
     \Phi_{jz}(P)=\mathbb E_a H_{jz,a} P H_{jz,a}^*,\qquad
     L_{jz}=\Phi_{jz}-J,\qquad
     J(P)=\mathbb E_{\pi\text{ uniform}}\pi P\pi^* .
$$
Here $J$ averages the diagonal entries and the off-diagonal entries
separately. It is an orthogonal projection fixed on both sides
by every permutation conjugation. Two-image uniformity gives
$\mathbb E_{\rm host}\Phi_{jz}=J$ even for arbitrary prescribed Latin
fillings. Thus $L_{jz}$ is a mean-zero contraction. Moreover
$$
                \|L_{jz}\|_{\rm HS}^2=h-2 .
$$
Indeed the $h$ conjugation matrices are pairwise orthogonal in
Hilbert–Schmidt inner product, with squares of the norms $h^2$,
since the relative permutation of two different matchings has
no fixed point. The projection removed has rank two. Use $h\ge2$.
For missing boxes set $L=0$.

Let $\mathcal T$ have block $m^{-1} L_{jz}$ from $S$ to $D$
on the indicated edges and zero elsewhere. For positive matrices
of trace at most one with each $P_S$ centered,
$$
  0\le \mathbb E_{D,j}1_{\rm valid}\langle Q_D,\Phi_{jz}(P_S)\rangle
                      \le (h-1)^{-1}+\|\mathcal T\| .             \tag{1}
$$
In fact $J(P_S)$ is the orthogonal projection onto the centered
vectors times $\operatorname{tr}P_S/(h-1)$. The direct-sum field
norms in uniform full units are at most one. Equal scaling on both
sides leaves the operator norm unchanged.

## 2. Pruning before the square

Expand $(\mathcal T^*\mathcal T)^2$ over alternating walks of
length four. Track only the first names $j_0,z_1,j_2,z_3,j_4$.
Every successive first name and the current full state determine
the next full state if defined. The same holds in reverse. Delete
all walks with a repeated first name within one side. This changes
the operator norm by at most $4/m$. Indeed at most $4m^3$ walks
per start or end have one of the four possible coincidences.
The scalar matrix of block norms has both row and column sums
at most $4/m$. Call the remaining operator $\mathcal B$.

For a simple first-name path $\alpha$ in this sum put
$$
     Z_\alpha=L_{j_4z_3}^*L_{j_2z_3} L_{j_2z_1}^*L_{j_0z_1}.
$$
Define the deterministic parameter
$$
          \Xi=\frac1{m^5}\sum_{\alpha}
                     \mathbb E\|Z_\alpha\|_{\rm HS}^2
               \le h-2,                                        \tag{2}
$$
where the sum is over simple first-name paths and each
expectation needs only four independent box laws. There is
no condition on the extra two names in the state for (2).

The useful bound is
$$
           \mathbb E\|\mathcal B\|_{\rm HS}^2\le\Xi/m .           \tag{3}
$$
Indeed cross terms in the squared norm require equal initial
and terminal full states. If two simple paths use different
sets of boxes, a box occurs just once in their union counted
with multiplicity. Conditioning on the remaining at most seven
boxes of the term gives zero. Otherwise the simple path with
specified initial name and that set of edges is unique, and
so are its other two coordinates throughout once the initial
state is given. There are at most $m^2$ choices for these
initial coordinates, and the normalization is $m^{-8}$.
This proves (3). In particular
$$
         \mathbb E(\|\mathcal T\|^4-4/m)_+^2\le\Xi/m .
$$
Using the Hilbert–Schmidt norm **after** deleting the repeated
first names avoids charging their potentially large dimensions.

## 3. Application

If $\Xi=o(m)$ then (1) gives the comparison (2) of
[two-step bases](two-step-bases.md). The rest of §3 there applies
without any change. Thus two uniform images and eight independent
boxes suffice at either unshuffled pivot with this test, and
jointly if it holds at both, for an arbitrary partial Latin base.
In particular $h=o(m)$ works without a test. Neither $h=o(m)$
nor a small $\Xi$ is needed for the name criterion in that note.

The bound on $\Xi$ from dimension can have the correct order.
For elementary binary additive fillings on a common vector space
and a uniform affine shuffle, averaging the pivot tag in
$\Phi$ averages the two arguments over a common translation,
then applies the linear part to their difference. Thus on
functions of the difference with zero value at zero and mean
zero on the nonzero differences, $L$ acts isometrically onto
the analogous space at the other end. This space has dimension
$h-2$. Every four-step product has squared Hilbert–Schmidt norm
$h-2$ on it. On a full base $\Xi=(1-O(1/m))(h-2)$.
This example only concerns the four-step test.
