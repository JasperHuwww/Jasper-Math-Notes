# One arbitrary private bit in each fibre

[Proof, provisional, priority independent review]

## 1. Sharp results

Take the projective binary base, independent slots, selected Latin tables and external sum rule of [slot palettes §1](slot-palettes.md). Each actual point has one additional private bit $P_p$ and no other private variables. Its fibre size is $b=2|G|^{M-1}$. On a base line, the colour can be any function of the selected profile including all three private bits. The output private bit can depend arbitrarily on both input bits and all four selected input slots, subject to the Latin requirement. In particular no conditional frequency hypothesis is made.

* Seven colours force $\Omega(M^3b^3)$ monochromatic **sails** with arbitrary growing finite abelian slot group. Eight colours can have $O(M^2b^3)$ monochromatic sails even on full completions.
* Twenty-four colours force $\Omega(M^3b^3)$ monochromatic **four-sets spanning at most seven actual points**, uniformly for growing finite abelian slot groups.
* With bounded slot group, the latter positive result extends to **31 colours** with a constant depending on the order bound. There are examples with **32 colours** and $O(M^2b^3)$ such four-sets, using $G=\mathbb F_2^3$ and full completions.

Here and below the positive results concern the transversal tables alone. The examples on full systems use one common point in the completion. Nothing is assumed about the colours of newly added internal blocks.

## 2. A diagonal private assignment at half the original frequency

On one line sample a uniform block. The joint law of the three private bits has pairwise independent uniform marginals since any pair generates the block. The law is therefore
$$
     \Pr\{P_1=x,P_2=y,P_3=z\}
                  =\tfrac18(1+\rho(-1)^{x+y+z})                 \tag{1}
$$
for some $\rho\in[-1,1]$, by expansion on the binary cube. There is a value $a$ for which the triple $(a,a,a)$ has probability at least $1/8$. With $l$ colours choose one colour $c$ whose joint probability with this triple is at least $1/(8l)$. For **any** input pair fixed to have private data $(a,a)$, its independent uniform four slots give the event
$$
            \mathcal E=\{\text{third bit is }a,\ \text{colour is }c\}
$$
with probability $p\ge1/(2l)$. The value of $p$ and the law of the whole selected profile restricted to this event are the same in each input order, including the unnormalized law with total mass $p$. Record $(a,c)$ before taking a homogeneous space.

Here is why one can use this restricted law even though there need not be a Latin operation on the slots alone. In all support definitions count the event $\mathcal E$ on the four independent input slots at fixed input bits. For a directed slot read from a different generating pair the measure **on successes** is exactly the same by (1) and the uniform block law. Its support is defined with denominator the uniform mass of that slot letter as an input. An input pair always produces the correct constant private output on success. Thus the loss of successes at a nonheavy letter is bounded by the chosen cutoff in the same denominator as before.

In a sail or an angle test first fix the three free actual points' private bits to $a$ at cost $1/8$. A successful transversal in a sail ensures all three hits have the required bits, and two successful matched blocks ensure the same at all four crossed leaves. All subsequent spoke or cross successes in this proof also require the private output bit $a$. The proofs of [private slots §§3–4](private-slots.md) use the external sum equations only after fixing the successful selected profiles. The free external slots still have exactly those laws. Two input profiles on lines meeting in a pivot with its bit fixed use disjoint slots there and are independent. In particular the simultaneous fixed-profile selection in [raw slot count §2](raw-slot-count.md) still works for the event $\mathcal E$. The small error hypothesis on the three-input law is multiplied by at most eight when the bits are fixed. All these assertions use the same $a$ on the homogeneous space.

For sails, [raw sails §2](raw-sails.md) uses only $p>1/16$ by a fixed margin. For $l\le7$ we even have $p\ge1/14$. For the four-set tests, raw slot count §§2–6 preclude $p\ge1/48$ in the subcubic regime, giving $l\le24$. Section 7 there precludes $p>1/64$ by a fixed margin for bounded alphabets, giving $l\le31$. The two separate approximation hypotheses of raw slot count §7 and [shared frequencies](shared-frequencies.md) can also be used if stipulated for supports of the restricted events at **both** possible fixed input bits, with uniform constants.

## 3. Hiding one of the two incoming bits

For each nonzero base point $h$ choose a fixed binary linear functional $a_h$ on the ambient vector space with $a_h(h)=1$. On a line through $h$ the other two points $x,y$ have $x+y=h$, so exactly one of $a_h(x),a_h(y)$ equals one.

First use a single binary slot $Y_p(w)=L_p(w)$. Order every base line by a fixed rule. Use three colour bits $s_1,s_2,s_3$, one per target position. On a base line $B$ require
$$
           L_p(h)=s_{\operatorname{pos}_B(h)}+a_h(p)P_h
                         \qquad(p,h\in B,\ p\ne h).              \tag{2}
$$
To complete two inputs $x,y$ with missing point $h$, use $L_x(y),L_y(x)$ and the known private bits to obtain the two colour bits at $y,x$. Of $L_x(h),L_y(h)$ the unmasked one gives the remaining colour bit, and their sum gives $P_h$. The two outgoing slots at $h$ now follow from (2). This works from every pair.

For an external address $h$ on a line $B$ set
$$
     \sum_{p\in B}L_p(h)
          = 1+\sum_{p\in B}s_{\operatorname{pos}_{\{p,h,p+h\}}(h)}.       \tag{3}
$$
This completes the third slot at each such address. A sail with centre over $h$ and transversal over $B$ necessarily has $h\notin B$. If all four blocks have the same colour, summing (2) on the spokes differs from the right side of (3) by one, since the common private term is
$P_h a_h(\sum_{p\in B}p)=0$. This forbids every monochromatic transversal sail. In particular we need neither two independent evaluations at $h$ nor a full random functional there. The joint law in (1) here has $\rho=0$. Each of the eight colours given a fixed private pair and a specified private output has unnormalized frequency $1/16$, since the three colour bits and the third private bit are a bijective recoding of the four selected slots.

## 4. All four-block configurations

Enlarge the alphabet to $Y_p(w)=(A_p(p+w),L_p(w))$ with $A_p(u)$ a pair of bits. Add the common two-bit reading $t=A_x(y)+A_y(x)$ on all three pairs of a line, and impose the four different external labels of [raw slot count §9](raw-slot-count.md) on the $A$ part. These equations use disjoint coordinates from (2)–(3) and determine the remaining two-bit slots from any pair. The colour is $(s_1,s_2,s_3,t)$, so there are 32 possibilities. The argument for sails remains unchanged. The two crossed completions of an angle above different projected lines cannot both succeed in the same colour as that angle, by cancellation of the two $t$ values against different lift labels. Thus the exhaustion and exceptional counts in [Steiner stars §§1,5](steiner-stars.md) apply. Here the unnormalized frequency at fixed private bits and any specified colour is $1/64$.

In both examples $b=2^{1+e(M-1)}$ for $e=1$ or $3$, so the exponent is odd. Using one common point one can fill each enlarged fibre by a Steiner triple system of order $b+1\equiv3\bmod 6$. Internal blocks cost only $O(M^2b^3)$ four-sets. Thus both claimed sharp bounds are achieved in the corresponding restricted classes of completed systems.

The diagonal argument also works with any bounded private alphabet of size $q$ when on every line some diagonal triple has conditional probability at least $\kappa$ given the matching two inputs, with these private values identified across the fibres. Use frequency $\kappa/l$ and pay $q^{-3}$ to fix three inputs. Binary private data force $\kappa=1/2$ by (1). Larger alphabets need a hypothesis for this inference. For example $P_1+P_2+P_3=1$ over $\mathbb F_3$ gives pairwise uniform data with no diagonal mass.

## 5. Checks

[Checker](check_one_bit_slots.py) verifies the two rational margins in raw sails and the diagonal bound in 170 integer pairwise uniform laws. For each of the eight possible choices of which incoming coefficient is masked at the three positions, it tests every selected input and recovers the block and its colour from all six ordered pairs. This gives 3,072 ordered reconstructions for size two and 786,432 for size eight. The test also checks the count at every combination of three private bits and colour. Testing the masks arising from all actual functionals in dimensions three through five gives 1,166,592 sail sum comparisons. The two-bit part uses the same external offsets as [the preceding checker](check_raw_slot_count.py).
