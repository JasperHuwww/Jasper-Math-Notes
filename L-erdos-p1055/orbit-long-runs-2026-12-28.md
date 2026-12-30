# Cost of consecutive runs with at least four doublings

Local theorem for P1055, 2026-12-28. The aligned-tree example from the
independent Copies investigation suggested looking directly at short
transitions between real runs. The following argument requires no
alignment, prescribed upper lengths, density input or global price cap.

## Results

Use the upward representation x ↦ 2dx−1, d≥1. Group steps with d=1
into runs. There are n jumps with d≥2 between n+1 runs. E denotes
the product of those n values d. Run length counts edges.

* [LongRuns](code/OrbitLongRuns.lean) proves 4096·11776ⁿ ≤ 279841·E³
  on any interval of runs with every length ≥4, using 11 and 13 as
  the two state moduli. Screening the possible d values also uses
  primes 3, 5 and 31.
* [LongRuns.Seven](code/OrbitLongSeven.lean) adds 7 and proves

      8·27ⁿ ≤ 49·E,       2^(19n) < 2^11 E^4.

  Both statements apply to nonempty jump intervals in Runs and Marked.
  The second module proves n≤3 if E<2^(4n+1), and E>2^35 for n=8.
  The budget E<2^(4n+1) forces every d to equal 16, because the next
  possibility is at least 46. In particular it excludes four consecutive
  jumps of price 16 under this minimum run length.
* For arbitrary lengths let F be a product over jumps. Use a factor
  83 when the arriving run has length <4, a factor 14 when only the
  departing run is short, and 1 otherwise. Seven.miss proves that
  any Uncovered (2^m) (2^m) s b P A with m≥2 gives an actual run
  decomposition starting at b with s=n+∑Lᵢ, 2ˢE≤P, and

      2ˢ · 8 · 27ⁿ ≤ 49 · P · F.

This is a necessary condition on actual misses. Many short runs
can absorb the gain. A very long single run has few jumps.

## Local inequalities

At a run start write r=x−1. The next run starts at offset

    r' = 2d·2^L r + 2(d−1).

Both offsets are divisible by 15 if both runs have length at least
four, by FiniteCost.fifteen. The optional initial vertex 1 also
satisfies this. Thus d≡1 mod 15. For d=31 the arriving vertex at
doubling index four is a multiple of 31 greater than 31. This rules
out the second possible price. All real run starts exceed 13.

In the first module a state is r mod 143. For 4≤L≤8 the kernel table
tests that 1+2^j r avoids zero modulo 11 and 13 for 0≤j≤L, then that
the next state passes its first five tests. For L≥9 the starting r
is divisible by 11, and prices 16,46,61 fail at j=2,4,0 respectively
in the arriving run. A six-valued potential W gives

    11776 W(r) ≤ d³ W(r'),     max W / min W = 279841/4096.

The cycle with states 18,113,80,18 and (L,d) pairs (7,16),(6,16),
(4,46) attains 11776=16·16·46 over three jumps in this residue test.
Theorem local_cycle only certifies the finite residues. There is no
claim that primes realize this cycle.

In the second module states are reduced modulo 1001=7·11·13.
For L≥11, r is divisible by 143. Reducing L by three when L≥14
preserves the next state because 2³−1=7, and all required shorter
run tests still hold. Thus only lengths 4 through 13 are needed.
The integer potential W ranges from 64 to 392. The table checks

    27 W(r) ≤ d W(r')

for each permitted d<166 and every allowed transition. For d≥166
the extreme weights suffice. Multiplying along the interval and
cancelling proves the bound. Taking W=64 at short runs gives the
correction factors above. The proof uses the kernel for the finite
entries and algebra for all larger lengths and prices.

## Reproduction and limits

[orbit_long_runs.py](code/orbit_long_runs.py) reconstructs the first
potential with exact rational arithmetic and checks 236 transitions.
[orbit_long_seven.py](code/orbit_long_seven.py) starts at 64 and
repeatedly increases W(r') to at least ceil(27 W(r)/d) along each
edge. It checks 1004 finite edges, 26 weight values, and the packed
Lean integer after 13 rounds of changes. Iterating only d=16 gives
reachable state counts 48,24,14,7,1,0 in the first graph and
192,48,14,1,0 in the second. The latter counts give an independent
finite check of the four-jump obstruction.

The constants above apply to an identified subfamily. In particular
the cost per jump does not control the lengths of the intervening
runs. Neither the estimates nor the residue cycles settle OrbitCover.
