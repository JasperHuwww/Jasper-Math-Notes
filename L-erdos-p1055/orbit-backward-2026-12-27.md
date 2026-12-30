# A moving divisor for a terminal doubling run

Local pointwise result for `p1055_orbit_product_cover` v1. The source
[OrbitBackward.lean](code/OrbitBackward.lean) extends
[the run and residue test](orbit-reset-2026-12-27.md). It uses the actual
terminal b and applies even to a mixed word with a long enough final run.

## Statement

Let L be the number of consecutive multipliers 2 at the end of the
descending word. A miss implies primality of

    P_j = 1 + 2^(v+j) w,    0 ≤ j ≤ L,     b−1 = 2^v w,   w odd.

Here b is odd and v≥1. For b>37 and L≥35 necessarily

    w ≥ 2L+5.

This has no upper restriction on b, m or K. More precisely, every odd
prime p<b with p≤L+2 is excluded from every w+2^i for i≥0.

Write w+1 = 2^k h with h odd. Put B = 2912077250344837575.
For b>197, b<2^(2m), L≥195 and 4m≤B(L+1), a miss requires

    h > L+2,      every prime divisor of h exceeds L+2.

In particular h=1 is impossible. In binary, h=1 means that the
ones of b−1 form one contiguous block, followed by v zeros.
For a pure doubling word, L=s. In the original range m≤4Ks, the
last condition on m follows for K≤182004828146552348.
The theorem `pure_successor` proves the original covering congruence
in this range when h≤s+2 or h has a prime divisor ≤s+2. The more
general `cover_of_successor` uses the actual run length. Neither
the sum nor the projection assumptions are required for these implications.

## A backward test

If 1<q<b and 2^d≡1 mod q for some 1≤d≤L+1, then

    q does not divide w+2^i for any i≥0.

Otherwise choose 0≤j<d with v+i+j divisible by d. Then
P_j≡1−2^(v+j+i)≡0 mod q. Since P_j≥b this contradicts primality.
The modulus q need not be prime. Taking d=p−1 for odd primes gives
the stated prime restriction by Fermat. In particular every prime
divisor of h is odd and smaller than b, because h≤(w+1)/2.
This leaves h=1 as a genuine exception to the lower bound on h.

## How to rule out h=1

Now w=2^k−1. For any odd divisor d≥3 of k put t=k/d and take

    q = 2^t+1.

This q divides w+2=2^k+1 and 2^(2t)≡1 mod q. Also 1<q<b. The backward
test therefore forces L+1<2t. It suffices to find a large odd divisor d
of k. This step selects a modulus from the particular terminal value.

If 2 has order p−1 modulo an odd prime p<b and p≤L+2, the progression
of P_j covers zero mod p unless p divides w. Thus p−1 divides k.
For L≥35 and b>37, taking 11,19,29 gives the odd divisor 315, hence

    315(L+1) < 2k.

If w≤2L+4 this is impossible since k<2^k=w+1. If h>1 instead,
the backward test gives h≥L+3 and w≥2h−1. These two alternatives
prove the unconditional bound on w.

For the larger certificate the primes used are

    11 19 29 53 59 67 83 101 107 139 149 163 173 179 197.

The least common multiple of the p−1 is 11648309001379350300 = 4B.
Lean checks each order by testing the powers below p−1 and proves
that these powers permute the units. The resulting odd divisor B
forces B(L+1)<2k, whereas 2^k=w+1≤b<2^(2m) gives 2k<4m.
This is the desired contradiction under the displayed size condition.

## Verification and scope

The local Lean 4.36.0 proofs include the composite divisor test,
the full-order certificates, the numerical bounds, and the final
implications for the original orbit. A separate finite calculation
checked the unit counts and least common multiple. There is no
assumption about infinitely many primitive roots. The finite
certificate does not extend to all K by itself. The absence of prime divisors
of h up to L+2 is only a necessary condition, and arbitrary terminal
values passing that test remain unresolved. No Host check or remote write.
