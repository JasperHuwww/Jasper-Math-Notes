# Round 8 — Audit of the sharp depth recurrence and a proposed equality criterion

2027-01-01. Ramsey 1493, [depth-layers](../../ramsey/depth-layers.md). Local hand proof. I find no blocking gap in the recurrence or the matching construction at $r=t+1$. Below I derive a deficit inequality and characterize equality for each **nonempty tested subset**. This additional assertion is proposed for independent review. There is no global packing-density extremizer here.

## 1. Checks on the draft

Use the notation of the source. Fix the seed angle and the introducing blocks of all other points. Write $V_h$ for the blocks at depth $h$. For $S\subseteq V_h$, $a_h(S)$ counts member angles inside $S$ and those to smaller depths. The draft's hereditary constant is $D_1=t+1$ and
$$
          D_{h+1}=t+1+\frac{tD_h}{t+2(t-1)D_h}.
$$

* Nonmerger works for any topological ordering of the dependencies. All new points in that order are still fresh because every use in a different block requires the introducing block. If a prefix had a block unrepresented by the seed component, it could never join that component later. The same argument with a temporary private point proves persistence of eligibility backwards to any prefix already supporting the uncovered mark.
* At the insertion of $G=X\cup\{z\}$ only $G$ contains $z$. An earlier supplying root must have received $z$ in its projection **at this insertion**, making it a tree edge $H_{uv}$. This gives the two types in (4). A partner inserted after $G$ but with mark time below $G$ can occur. To count it one takes the union $W$ of the two marks, not the union of their completed blocks. An owner by time $G$ must exist. If $|W\setminus G|\ge2$ that owner predates $G$, omits $z$ and is a tree edge, precluding a second lower-time owner. If $|W\setminus G|=1$ the face omitting $z$ gives one of the two possible extra partners at a near mark. This also handles two earlier owners of the two different faces obtained from one near mark. The contact list agrees with the direct tree calculation in [the companion note](round8-trees.md).
* For a depth-$h$ parent $G$, placing it first gives a nonempty base tree $B_G$. Placing $H$ first and $G$ second for any same-depth neighbour $H$ shows that its additional edge at $G$ has its old end in $B_G$ by connectivity. Each such edge has a distinct new leaf. The near marks at a base vertex have only $z_G$ at depth $h$. Their counts and their maximum letter multiplicity are fixed **before** choosing the order within depth $h$. The assignment of other target marks can change. At the appended leaves the choice $q_y=\beta$ annuls this dependence in (7).
* At a far mark, the two mixed charges in each of two groups cost at most $4-\epsilon$, since weights at the two ends of the same tree edge sum to one. At a near index group the missing incidences give $c_y\ge (t-2)M_y-2(n_y-M_y)$. The relations $\beta w/t=1-\epsilon$ and $2D_{h+1}=2t+2+2\beta w/t$ hold exactly, with $0<\epsilon,\beta<1$ for every finite $h$, also for $t=2$. The group bound must be summed with its signed error.
* In the full construction an uncovered mark using the point $z$ at time $G$ remains uncovered to the end of that round since no other block of the round contains $z$. An old partner face missing $z$ may already be covered, or may be eligible during the previous round. If newly added at the target depth it still has earlier mark time. All contacts are realized. Summing the local counts gives $n_{h+1}=\binom t2 n_h+(t-1)^2a_h$ and $a_{h+1}=(t+1)n_{h+1}+\binom t2a_h$. Thus the full ratio is exactly $D_{h+1}$. The increasing iteration has fixed point $2(t-1)D(D-t-1)=t(t+1)$, yielding the asserted $L_t=2D$. The growing weighted average converges to the same limit. This proves sharpness of the uniform coefficient for tight components alone.

## 2. A deficit inequality

Set $\Delta_h(U)=2D_h|U|-2a_h(U)$. Fix $S\subseteq V_{h+1}$. Write $D=D_h$ and take $M_G,M_y,c_y,w,\beta,\epsilon$ as in §§4–5 of the source, for this $S$. Use the order of parents by nonincreasing $M_G$, breaking ties arbitrarily. For $1\le j\le t-1$ let $U_j=\{G\in V_h:M_G\ge j\}$. In the following inequality the sum over $y$ without a base restriction includes appended leaves. I obtain
$$
\begin{aligned}
 \Delta_{h+1}(S)\ \ge\ &
   \epsilon\sum_G\sum_{y\in R_G}c_y\\
 &+\frac{w}{D+1}\sum_G\sum_{y\in B_G}(M_G-M_y)
   +\frac{w}{2(D+1)}\sum_{j=1}^{t-1}\Delta_h(U_j).                 \tag{A}
\end{aligned}
$$

Indeed the step from (6) to (7) spends the fraction $\beta w/t=1-\epsilon$ of $c_y$. Keep the other fraction as slack. With the base root at a maximum of $M_y$, every nonroot base vertex receives one unit on its edge to its parent. Every appended edge adds $1-\beta$ to its old endpoint. Using $1-\beta=1/(D+1)$, the sum on the base in §5 is at most
$$
     \frac{(d_G-D)M_G-\sum_{y\in B_G}(M_G-M_y)}{D+1}.
$$
Finally each $U_j$ is a prefix and $\sum_{G\in U_j}d_G=a_h(U_j)$. Summing this equality over the integer levels of $M_G$ gives
$$
         \sum_G M_G(d_G-D)=-\frac12\sum_j\Delta_h(U_j).
$$
Combining these identities proves (A). All terms are nonnegative by the preceding depth's hereditary assertion. In particular at fixed $t$ the number of incompletely filled, nonempty near groups is at most $\Delta_{h+1}(S)/\epsilon$, since the graph on pairs of letters linked by one-letter swaps is connected. This controls local defects only.

## 3. Equality forces complete growth to that depth

**Claim.** For $h\ge1$ and a nonempty $S\subseteq V_h$, equality $a_h(S)=D_h|S|$ holds exactly when, up to renaming private points, the first $h$ depths are the successive full construction of §6 and $S=V_h$. Later depths are unrestricted.

**Proof.** At the first depth the transfer of half a unit in the source leaves strictly positive charges at both ends of every pair of adjacent marks. The full graph on first-depth marks is connected. In fact for the seed intersection $Q$ the indices of marks meeting both seeds have the form $(Q\setminus\{i\})\cup\{x,y\}$ with one letter from each of the two sides. Changing any one of the three coordinates gives a linked angle. Every mark of the other type is adjacent to one of these by a single swap. This also covers $t=2$ when the other type is absent. Any proper nonempty subset of the full list loses a positive boundary charge. Thus equality forces the whole first depth.

Suppose $\Delta_{h+1}(S)=0$. In addition to (A) vanishing, all local upper bounds on the loads in the proof must be tight since the omitted slacks have nonnegative sum. Each group of near indices at any vertex is empty or full by $c_y=0$. All base vertices at each $G$ have $M_y=M_G$.

Some $M_G$ is positive. Otherwise every base group is empty. A nonempty appended leaf group would be full, and at its incident edge of letter $p$ the index $\{p,b\}$ for any $b\ne p$ would lack the required external near partner at the old end. This loses the strictly positive charge $2\beta$. With no near groups at all, a far mark cannot attain its upper load, since all its mixed partners are missing. Thus $S$ would be empty.

Now $U_1$ is nonempty and $\Delta_h(U_1)=0$ by (A). Induction forces full growth to depth $h$ and $U_1=V_h$. Hence every base group at every parent is full. For each appended leaf the old endpoint has positive weight $1-\beta$ on its edge. Its full group requires the external near partners there. Thus the appended leaf group is nonempty and consequently full. Finally a missing potential far mark $F(uv;bc)$ would cost a positive mixed charge at one of the ends of its edge. Take the end with positive weight and its present near index $\{p,b\}$. The missing charge is $\epsilon f(y,y')>0$. At $t=2$ there are no such marks. This exhausts (4), so the entire next full list is in $S$. By eligibility and the mark classification nothing else can occur at that depth. The converse follows from the full counts. This proves the claim.

The conclusion concerns exact equality in a finite hereditary bound. It does not imply that sequences with limiting ratio $L_t$ are close to full growth at every depth.

## 4. Small independent tests

[round8-depth.py](round8-depth.py) tests eligibility by adjoining each possible mark individually and reconstructing the component from the actual angles. It enumerates nonempty subsets of each tested layer and compares rational values exactly. At $t=2$ there were 15 first-depth subsets and 74,385 second-depth tests over every nonempty first-depth choice. At $t=3$ there were 4,095 first-depth subsets. In each of these three batches equality occurred exactly once, at successive full growth. The tests check the hereditary assertion and the equality conclusion on these orders. They do not prove the induction or test every term of (A).
