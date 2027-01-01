# Physical crossings after the seven-slot tests

**Local checkpoint, 2027-01-01.** These are provisional hand
proofs. The unrestricted BES(7,4) conjecture is open here.
The ten-letter and fixed-exponent work is indexed in
[twisted fields at three pivots](twisted-all-pivots.md).
The present continuation concerns transfer to partial Latin
tables. It does not require the seven-slot discrepancy in
[seven fibres §9](seven-fibres.md).

## 1. Which number is counted

On three $n$-sets, at the label pivot $Z$ take two actual entries
$(x,u,z),(w,y,z)$ and require the positions $(x,y),(w,u)$
both to be occupied. Write $q$ for this ordered count divided
by $n^3$. For $d n^2$ entries,
$$
 \#\{\text{unordered four-sets using at most seven letters}\}
                  \ \ge\ (q-d/n)n^3/12 .
$$
Some sets can have six vertices. No equality of the two new
outputs is required. The counts in this checkpoint refer to the
given table, without adding an entry.

## 2. Deterministic routes

1. **Any density.** In an order-$m$ Latin base with order-$h$
   fibres, $n=mh$, average four physical shadows on name squares
   using four independent input tags. Denote the result by $q_0$,
   [centered output words (4)](centred-output-words.md). Center
   each of four output arguments in the physical rectangle word
   count separately. Use its transposed correlation $V_{\rm tr}$.
   [Base compression (4)](base-compression.md) gives
   $q\ge q_0-((V_{\rm tr}-c^2)/\kappa_\infty)^{1/4}$, retaining a
   diagonal contribution. The coefficient uses just the base.
   [Three centered coordinates (3)](three-centred-pivot.md)
   separates off two more measured errors and gains a factor at
   most $1/4$ on the new fourth root. At $m=1$ the base is trivial
   and $q_0$ is an ordinary rectangle density.
2. **Half density.** On an individual board, a low count puts
   simultaneous constraints on the normalized nuclear norm and
   the tail of the singular energies, by [polar pivots (4),(6)](polar-pivots.md).
   On lifts, [shared polar tests](polar-fibres.md) and
   [polar scales](polar-scales.md) compare *opposite* physical
   boards through the two matched boxes.
3. **Group lifts.** With vanishing mean local shadow cut errors
   from half, $h\to\infty$ and $q=o(1)$, the ordinary cube
   normalized by $n^4$ satisfies
   $K\ge m s_4^2+1/16+k(D_\tau-o(1))/256$ for $k$ conjugacy
   classes. See [scale returns](scale-returns.md) for definitions
   and the direct proof, then [all three projections §4](three-centred-pivot.md)
   for the stronger localization. The first term uses the measured
   ordered rectangle density $s_4$, not its limit. One interval of
   singular values costs one unit in $D_\tau$. Two intervals
   separating on the logarithmic axis with masses at least $\tau$
   cost at least two on those boards. This extends
   [crossed name trace](ramsey/crossed-name-trace.md) in the exact
   balanced case. A violation yields a cubic count with the cuts.
   If only global density at least $1/2-o(1)$ is supplied, use
   [polar scales §3](polar-scales.md) to obtain the alternative
   $\Omega(n^3/m)$ with the orientation unrestricted.

## 3. Random relabellings on one prescribed axis

The following table concerns comparison with $q_0$, including
arbitrary bounded tests on the two crosses chosen afterwards.
In each box a permutation of the label fibre has uniform images
of any two distinct letters. The independence column refers to
the joint law on distinct boxes. The two matched arms must obey
the last column.

| Base | Growth | Independence | Matched fillings |
| --- | --- | --- | --- |
| Any partial Latin | $m,h\to\infty$ | Six-wise | Choose after exposure from fixed lists, $r^6=o(h)$ |
| Any partial Latin | $m\to\infty$ | Twelve-wise | Fixed before exposure |
| Full Latin, $\kappa_\infty\to\infty$ | $m\to\infty$ | Eight-wise | Fixed before exposure |

See [three centered steps](three-centred-steps.md) and
[product compression](product-compression.md). All three give
$q=q_0+o(1)$ in probability. They apply also to arbitrary
post-exposure restrictions to rows and columns. A strictly
positive lower bound on $q_0$ is necessary for this application.
For the first line a sufficient example with all choices is in
§6 of three centered steps. There is no assumption here that
independent images within a permutation are possible. The law
of two images is uniform **without replacement**.

## 4. Local checks and limitations

[DATA] The following checks are finite diagnostics, not proofs of
the limiting estimates.

* [Polar tests](code/check_codex_polar.py) use 80 fillings,
  1,056 symmetric-part identities, 5,056 mixed tests, 4,635
  integrated offset comparisons, 130,464 frame rows and 120
  common-list bounds. The word and walk counts use integers.
  The SVD and its consequences use floating point with independent
  reconstruction and orthogonality checks.
* [Centered outputs](code/check_codex_centred_outputs.py) use 54
  lifts and 108 compressions, with 344,135 physical word indices,
  including the nonabelian group of order six and a nongroup
  order-five Latin table. The two tables have different return
  regularity. At order five four different third-power entries
  occur on the support.
* [Three projections](code/check_codex_three_centred.py) use 29
  fillings, 106,041 nonzero signed entries and 25,846 unary
  support classes. The nearly full order-16 example keeps the
  diagonal allowance positive.
* [Paths](code/check_codex_centred_steps.py) use 5,250 good paths,
  5,532 ordered coincidences of their box sets, 15,016 pairs of
  permutations, 1,956 covariance entries and 1,000 product steps.
  The last three scripts use integer or rational comparisons.

The deterministic criteria have not forced their hypotheses
on all positive-density tables. The centered moment and polar
overlap may both be large. The random result allows only the
specified dependence on the random permutations. None of these
arguments proves a strict general gap below half.

## 5. Adaptive marks after eight independent boxes

All results below use arbitrary relative growth in the positive
theorem or a chosen sequence in the examples. Each individual
permutation has uniform ordered pairs of distinct images. We
randomize the output.

* [Three centered steps](three-centred-steps.md) permits six
  independent boxes at growing sizes and prescribed menus of
  $r$ arm choices with $r^6=o(h)$. It compares against resampling
  the two matched pivots independently within their common name.
* [Six affine boxes](six-affine-boxes.md) gives a Boolean example.
  [Eight affine boxes §§1–7](eight-affine-boxes.md) gives a
  cyclic odd-order base where even **eight** independent boxes
  permit a fixed separation from **all** seven-tag models, using
  one linear objective in the ordered four-slot probabilities.
  Its matched signed test also separates the independent-pivot
  calculation, using menus of $2h$ choices.
* [Affine half marks](affine-half-colours.md) uses just two
  colours on a different base. On the very same mark one obtains
  $3/64$ in the actual output count and $1/16$ in the
  independent-pivot count, in limiting ordered units. All three
  global shadow cuts vanish after centering. The two-colour
  argument compares the specified calculation only.
* [Lift profiles §8](lift-profiles.md) allows arbitrary adaptive
  colours with twenty independent boxes when both sizes grow.
  It keeps a common model tag on the matched arms and asks for
  some model, without identifying it with the original mark on
  independently resampled pivots. For general two-image laws
  the sufficient threshold for the universal profile result in
  this regime is therefore between nine and twenty inclusive.
  The rank obstruction at nine in the example concerns the
  construction only. It does not decide the threshold.

The examples give no sparse-witness or zero-witness construction
for BES(7,4).

## 6. Varying the image requirement

[Binary completion](binary-completion.md) gives all the examples
of §5 with **three** uniform images, reserving a last group of
coordinates to complete the sampled linear maps. The enlarged
binary affine law is triply transitive. In the other direction
[image requirements §§1–7](image-budgets.md) give the full
adaptive comparison for **six** uniform images at eight independent
boxes with a common axis, or four uniform images at twelve
independent boxes with arbitrary prescribed axes. At fixed eight
independent boxes and a common axis the universal image threshold
is thus in $[4,6]$. At two images a mean ordinary octahedron test
on the individual fillings suffices with sixteen independent
boxes even for varying axes.
