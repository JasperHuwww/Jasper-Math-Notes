# Two sharp palette bounds for sails in binary projective lifts

[Proof modulo finite vector Ramsey, provisional, priority independent review]

Here the witness is specifically a sail, a transversal block together with three spokes through a separate centre. All four blocks have the same colour. This is stronger at the indicated palette sizes than finding some four blocks on at most seven points. Throughout use the selected Latin tables and external sum rule of [slot palettes §1](slot-palettes.md), with arbitrary finite abelian groups allowed. No difference test is used.

## 1. Three colours allowing private data and exceptional inputs

Let a colour depend arbitrarily on the selected profile, including the private data. For each base line require some colour $c$ of frequency at least $1/3$ such that at **each** generating pair of that line
$$
      \Pr_{P_x,P_y}\{\Pr(c\mid P_x,P_y)<1/10\}\le10^{-4}.        \tag{1}
$$
The outer probability is on independent uniform private inputs. The colour can vary by base line. Then there are $\Omega(M^3b^3)$ monochromatic sails. In particular three colours suffice when the colour distribution is unchanged conditional on the two private inputs of each generating pair. There is no condition on the frequency given a difference. All constants are uniform in the private and slot alphabets.

Choose such a colour on each line. At each ordered pair $x,y$ define the directed support for the raw value $Y_x(y)$ at fixed private data of both inputs as in [private slots §2](private-slots.md), using threshold $\theta=10^{-4}$. At any pair of input positions where both support sizes are at most $0.51$, the conditional colour probability at those private values is at most $0.51^2+2\theta$, since the two letters are independent uniform. Thus at least one of the directions has
$$
      \Pr_{P_x,P_y}\{|S_{x,y}(P_x,P_y)|_G>0.51\}\ge 1/25 .
$$
Otherwise the mean colour frequency would be at most
$(1-2/25)(0.51^2+2\theta)+2/25<1/3$.

Use finite vector Ramsey and averaging as in [four lift spectrum §1](four-lift-spectrum.md) to find a positive proportion of nine-spaces with a common chosen colour and a common directed role with this property. Put $h$ in its target role on every spoke. As in [private slots (2)](private-slots.md) choose two specified sources on different spokes so that the probability of both large events over the two independent private sources and their common private centre is at least
$$
                 \lambda=\frac{(1/25)(255/25-1)}{254}.
$$
Their sum is the third hit. Sample the first two actual points and an independent actual centre unconditionally. Form the transversal $B$ by completing the two hits. Before any conditioning, the chance of both large events and the transversal colour is at least $(\lambda-10^{-4})/10$. Indeed the first two private data are exceptional for $B$ with probability at most $10^{-4}$ by (1), and the large events use no slot inputs.

The third hit is an output here. Without conditioning on any successes, it is uniform in its fibre by the Latin property and independent of the centre. Thus the probability that its pair with the centre is exceptional for its own spoke is at most $10^{-4}$ by (1). Discard this loss with the original denominator. The remaining event has probability at least
$$
             (\lambda-10^{-4})/10-10^{-4}>3\cdot10^{-5}.         \tag{2}
$$
On this event the third support size is at least $1/10-\theta$. The event is determined by the selected profile of $B$ and the private centre. The sum constraint at $h$ now gives probability at least $0.02(1/10-\theta)$ of all three directed hits. The other nine raw inputs are independent uniform by the external address check in private slots §3, giving a further factor $\theta^3$. All these constants are positive. Counting successes with denominator $b^3$ per test and the bounded multiplicity per nine-space proves the result.

The assertion remains true if (1) holds only on a subcollection of lines containing all lines of a positive proportion of fixed sufficiently large subspaces. Apply vector Ramsey within those subspaces and average. In particular, if this conclusion fails along a subcubic three-colour sequence, a positive fraction of base lines must violate the hypothesis for **every** colour of frequency at least $1/3$. Otherwise almost all subspaces of the required fixed dimension would avoid the exceptional lines by a union bound.

The three-colour consequence is sharp for the conditional-frequency class. In [Steiner stars §13](steiner-stars.md) four colours give only $O(M^2b^3)$ monochromatic sails even after completion on the explicit subsequence. The selected bits read from two inputs are independent uniform when their two functionals are fixed. Hence the frequencies are unchanged under input-private conditioning. This example does not have a colour of frequency $1/3$ on each line.

## 2. Fifteen colours without private data

With singleton private data, or the assignment hypothesis of [raw slot count §8](raw-slot-count.md), arbitrary selected colours force cubic sail count through 15 colours. For singleton data choose a most frequent colour on each line. It has probability at least $1/15$. At any input pair, all four raw letters are independent uniform and have supports in their own directed roles at cutoff $\theta=10^{-4}$. These roles may include a direction towards the output point. Its support is the same when the line is sampled using that point as one of the inputs, by uniformity of the Latin block law.

At least one support has measure above $0.505$, since $0.505^4+4\theta<1/15$. Record a corresponding directed role and the colour. Use a homogeneous three-space by finite vector Ramsey and put $h$ in the target role throughout. Two chosen large hits determine the third. The third support has measure at least $1/15-\theta$, so the probability of a monochromatic sail is at least
$$
                  (1/15)\cdot0.01(1/15-\theta)\theta^3
$$
by the same raw-slot sampling as in §1. The transfer to assigned private data uses the three independent base inputs of the sail exactly as in raw slot count §8.

Sixteen colours suffice to disprove cubic sail count in this class. In [raw slot count §9](raw-slot-count.md) retain only the $L$ bits and $\ell$, deleting both $A$ bits and $t$. All selected completions and the external last-bit equation still apply. In particular there is no transversal monochromatic sail. An additive padding bit gives full systems with fibre size $2^M$ and only $O(M^2b^3)$ sails using internal blocks. This is again a sharp threshold within the stated class.

## 3. Scope against general sail questions

The two-colour general result has a different proof, see [Davis](https://itsdavis.com/solved-conjectures/results/steiner-triple-system-sail/proof/) and the [local weighted calculation](../audits/codex/round5-sails.md). The [multicolour question](https://itsdavis.com/solved-conjectures/results/multicolor-steiner-sail/) for existence in every large system and typical-host positive density also have different quantifiers. Neither §1 nor §2 establishes cubic sail count in unrestricted three-coloured Steiner triple systems. The conditional frequencies in (1) should not be inferred just from the number of colours.
