# When the averaged return criterion is silent

[PROOF, provisional hand proof] The positive return condition
of [return endpoint (4)](return-endpoint.md) is not automatic,
even at the largest possible ordinary cube density. We give
a uniform way to check this. The example is about a sufficient
condition only.

## 1. The input pair operator

Use the prescribed fillings at a fixed name $j$ and let $A_j$
be the average pushforward of $(u,u')\mapsto(Tu,Tu')$ over $r,a,b$
as in return endpoint §1. It is the average of positive
contractions $A_{rj}$, each the Gram of the averaged forward
action on two copies using the same tag. Let $J$ average separately
on the diagonal and off-diagonal. These are simultaneous
invariant subspaces of constants for every relative move.
For **any** partition into classes of maximum size $\beta h^2$,
using probability normalization,
$$
  \mathbb E_{u,u'}w_j(u,u')
   =\sum_C\langle 1_C,A_j1_C\rangle
   \ \le\ 1/h+\beta+\|A_j-J\|_{\rm op}.                        \tag{1}
$$
Indeed the projection onto diagonal constants costs at most
$1/h$. On the complement of the diagonal the collision probability
conditional on starting there costs at most $\beta h/(h-1)$,
to be multiplied by $(h-1)/h$. The residual costs its norm
times the sum of the squared vector norms, which is one.

## 2. A deterministic sequence via input scramblings

Take any prescribed Latin fillings. Independently relabel the
$U$ inputs inside the boxes by full uniform permutations, before
the later output experiment. Even independence on any three
boxes and four uniform images at each input would suffice.
Then, in probability,
$$
                       \mathbb E_j\|A_j-J\|_{\rm op}=o(1).        \tag{2}
$$
For each $r,j$ the terms with $a=b$ cost $1/h$. At different
tags the two coordinates see the same conjugated derangement.
On the complement of $J$ its simultaneous action has expected
norm **after taking the matrix expectation** $O(1/h)$ by
[image requirements §5](image-budgets.md). Explicitly, on
distinct input pairs either image hits the two inputs with
probability at most $2/(h-1)$, and conditional on avoiding them
the two images are uniform on the remaining ordered distinct
pairs, by four-image uniformity. On the diagonal the single
image avoids its input uniformly. These give absolute row
and column sums $O(1/h)$ after subtracting $J$. Thus the Gram
mean on the complement is bounded by $C I/h$. The three-factor
estimate in dimension at most $h^2$ gives
$\mathbb E\|A_j-J\|^3\le 3/m+C^{3/2}/\sqrt h$. Average and apply
Markov.

Choose a deterministic realization satisfying (2) at each size.
In particular one can start with cyclic addition in every box.
Its ordinary eight-entry cube density is one since the alternating
sum of the output labels on every rectangle is zero, and every
legal word has $h$ realizations. This is unchanged by input
relabelling. Yet by (1) **all** partitions in the return test
give $o(1)$, including choices made after seeing the prescribed
inputs. Hence neither the small ordinary cube criterion of
[image requirements §3](image-budgets.md) nor positive averaged
returns need hold. The claim concerns predetermined fillings.
It does not produce a low-count mark after the output shuffle.
