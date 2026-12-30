# Persistence of common diagonals under tetrahedron removal

[PROOF, provisional hand proof] This is a limitation on a proposed route to [one diagonal (1)](one-diagonal.md). There is also a deletion consequence. The independent variables here are the **four parameters of a removal argument**. They need not be the coordinates of the table or independent letters within a word.

## 1. Statement

Use any finite product of binary projective Steiner tables, with arbitrary dimensions. At a coordinate the table on nonzero binary vectors is
$$
             B(x,y)=x+y+e(x,y),\qquad e(x,y)=1_{x=y}x .
$$
Call the support of $e$ on a cell word its mask. Let $h\ge1$. On four independent finite probability spaces with variables $a,b,c,d$ and product law $P$ use the four faces
$$
        F_1(a,b,c),\quad F_2(a,c,d),\quad F_3(a,b,d),\quad F_4(b,c,d).
$$
Each face gives a test and an ordered cell word. Only on accepted faces 2 and 3 do we need a bound of $h$ on the mask size. Write $G$ for the event that all four tests pass. A valid tuple has cells
$$
                   (x,y),\ (u,y),\ (x,v),\ (u,v),\qquad
                   B(u,y)=B(x,v).
$$
There need not be pair functions defining $x,y,u,v$ on the full product. Let $T$ be the set of coordinates where all four cells are the same diagonal. Set $T=\varnothing$ outside valid tuples in $G$.

Consider a subprobability measure $\lambda$ supported on valid tuples in $G$. On **each** three-variable face its projection must be dominated by $C$ times the corresponding product law, where $C\ge1$ is fixed. It can be singular on the full space in the limit. The following implication is uniform in the spaces, tests, tables, number of coordinates and $h$:
$$
 \int |T|/h\,d\lambda\ge\gamma>0
 \quad\Longrightarrow\quad
 P(G\text{ and invalid})+\mathbb E_P |T|/h\ \ge\ c(C,\gamma)>0.       \tag{1}
$$
In particular, for a genuine four-face presentation with validity automatic on $G$, common diagonals cannot drop from a positive fraction to a vanishing fraction in this comparison. The conclusion persists if a random environment is fixed before sampling all variables, with domination conditional on that environment and the same $C$. Restrict to environments with conditional left side at least $\gamma/2$.

For $h=1$ the left side is simply the mass of successes with a common diagonal. The intended application would start with all four output cells identical, sampled on the one-diagonal layer, and use partite removal to produce a positive density under an independent parameter law with negligible common diagonals. Equation (1) precludes that argument even with arbitrary latent alphabets. It does not rule out obtaining **both** kinds of successes, or starting from a witness supported away from common diagonals.

## 2. Extending an actual coupled root to a box

We use [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) on a four-partite tetrahedron. For finite probability weights see [pinned transfer §3](pinned-transfer.md). In particular, if a subprobability of mass at least $m>0$ with the four face dominations by $C$ is supported on the intersection of four face tests, then the product probability of that intersection is at least $\eta(m,C)>0$. Otherwise one could cover it by face deletions of total product mass below $m/C$. The assertion permits different spaces and tests on every application.

The following strengthening keeps the original tuple. Start with **any** such subprobability $\sigma$ on the intersection. Sample a fresh independent value of any one of the four variables, requiring the tests on both the original and the changed tuple. The retained mass is bounded below in terms of $m,C$ alone. Indeed let $q$ be the probability of passing all tests on resampling, a function on the opposite face. Restrict that face to $q<\eta(m/2,C)/2$. Its intersection with the tests now has product probability at most $\eta(m/2,C)/2$. Its $\sigma$-mass is less than $m/2$ by the preceding paragraph. Thus the retained mass is at least
$$
                  m\,\eta(m/2,C)/4 .                              \tag{2}
$$
Group the old and new copies into one larger vertex. The retained measure on the enlarged system still has all four face dominations by **the same** $C$. For faces containing the doubled vertex this follows by adjoining an independent sample, and for the opposite face by projection. Each new face test is the conjunction over its copies. No renormalization is made.

Iterating gives a fixed positive mass of full boxes with one corner sampled from $\sigma$ and every additional vertex sampled independently. Below we double $a,b,d$ once each and keep $c$ fixed. If the root is valid and $P(G\text{ and invalid})=\epsilon$, requiring all eight passing tuples also to be valid costs at most $7C\epsilon$. Every nonroot corner contains at most three old variables and so has law dominated by $CP$ before imposing the extra tests. This reasoning does not condition the original tuple on a typical set for $P$.

## 3. A coordinate forced to reappear

Work on a valid passing box as in §2. Use $a_0=a,b_0=b,d_0=d$ and independent $a_1,b_1,d_1$. Fix one coordinate $i\in T$ of the root. At that coordinate and at fixed $b_1,c$, the four corners indexed by $a_s,d_t$ have rows and columns
$$
                         x_s,\ u_t,\ y_s,\ v_t .
$$
Indeed $F_1$ omits $d$ and $F_4$ omits $a$, and each corner is valid. Write $D_{st}=e(u_t,y_s)$ on $F_2(a_s,c,d_t)$ and $C_{st}=e(x_s,v_t)$ on $F_3(a_s,b_1,d_t)$ at $i$. In the binary vector space
$$
             \sum_{s,t\in\{0,1\}} (D_{st}+C_{st})=0 .              \tag{3}
$$
This follows by summing $B(u_t,y_s)=B(x_s,v_t)$, since each of the ordinary letters occurs twice. The term $D_{00}$ is the nonzero root singleton value, because $F_2$ omits $b$. At least one of the other seven terms is nonzero.

* $C_{00}\ne0$ forces $i\in T$ on changing $b$ alone. The second and third cells there are diagonal with the same symbol.
* $D_{10}\ne0$ forces $i\in T$ on changing $a$ alone, **with the old $b$**. The unchanged fourth cell gives $u=v$ at the root value, and the second diagonal gives $y=u$. Matching gives $x=u$ by Latin uniqueness. The second cell is independent of the choice of $b$.
* $D_{01}\ne0$ forces $i\in T$ on changing $d$ alone, again with the old $b$. Use the unchanged first cell and the same uniqueness.
* In the remaining four cases $i$ is in one of the following masks:
$$
        F_2(a_1,c,d_1),\quad F_3(a_1,b_1,d),\quad
        F_3(a,b_1,d_1),\quad F_3(a_1,b_1,d_1).                    \tag{4}
$$
Each list depends on **at most one** root variable and the fresh samples. This is the reason to use the binary defect in (3). Merely knowing that some other face of the box has a marked letter would allow two root variables in the prediction.

Thus each root coordinate is accounted for by one of three single replacements or one of four lists. This holds simultaneously for the whole root set $T$.

## 4. Counting the predictions

Apply §2 with $\sigma=(|T|/h)\lambda$, of mass at least $\gamma$. Equivalently under $\lambda$ and the new independent draws the expected root fraction times the indicator of a valid passing box is at least $\kappa(C,\gamma)-7C\epsilon$, with $\kappa>0$ from three uses of (2). Write $w=\mathbb E_P |T|/h$. By §3 the three single replacements contribute at most $3Cw$. For each of (4), let $L$ be the indicated mask, taken empty on a rejected face. Its contribution is at most
$$
                  \mathbb E_{\rm fresh}\int |T\cap L|/h\,d\lambda . \tag{5}
$$
We have dropped the box condition for this upper bound. If $7C\epsilon+3Cw<\kappa/2$ then one of these four expectations is at least $\kappa/8$.

Fix the fresh samples and choose a uniform rank from 1 to $h$, independently. Read that rank of $L$ in coordinate order, using a null symbol beyond its length. This gives a random predictor $I$ depending on at most one original variable. For fixed fresh samples and rank, the condition $I\in T$ on valid passing tuples can be imposed by additional **face tests**. Choose the three faces containing the original variable (any three for a constant). Require on each a nonnull index and a diagonal there. Any three diagonal cells in a valid rectangle force a common diagonal. The three faces all read the same predictor.

The mean $\lambda$-mass of this event over predictors is (5). For at least $\kappa/16$ of the draws it is at least $\kappa/16$. For each such draw apply the first paragraph of §2 to the restricted face tests. They have product probability at least $\eta(\kappa/16,C)$. Averaging back over the predictors gives
$$
       \epsilon+w\ \ge\ (\kappa/16)\eta(\kappa/16,C).
$$
Indeed on every valid product tuple in $G$ at most $|T|$ ranks can succeed for each fixed fresh sample. This proves (1), including the uniformity for unbounded $h$.

## 5. A deletion formulation and scope

If the right-hand quantity of (1) is $o(1)$, for each fixed $\xi>0$ all valid successes with $|T|\ge\xi h$ can be covered by face deletions of total product mass $o(1)$. For a direct proof discard points of zero marginal mass. Greedily pack such tuples by assigning the minimum remaining capacity on their four faces, starting with the product probabilities of the faces. Stop when every such tuple contains a saturated face. The assigned mass is at most one, and (1) with $C=1$ makes it $o(1)$. The saturated faces have total product mass at most four times the packed mass. Zero-weight faces, if present, can be deleted for free.

This gives small deletions even when $G$ itself is dense. An ordinary removal argument applied to $G$ would then have no small-count hypothesis. In the other direction, (1) is stable through any fixed number of comparisons of this kind with bounded domination constants, provided the common-diagonal fraction is the same observable passed between stages and the invalid mass at each target stage is negligible.

The result does not treat transfer with unbounded face costs or a variable number of steps. A lift using additional constraints of positive invalid mass among passing tuples has no guarantee here. Neither a counterexample to the finite density assertion nor a bound for unrestricted BES follows.

## 6. Full box and sparse marginal masks

[PROOF, strengthening] There is a version for **one** common coordinate with no bound on the mask sizes. In (1) replace $|T|/h$ on both sides by $1_{T\ne\varnothing}$ and add
$$
          \pi_*=\max_i\Big(P(F_2\text{ accepts with a diagonal at }i)
                        +P(F_3\text{ accepts with a diagonal at }i)\Big)
$$
to the right-hand cost. More precisely, if $\lambda(T\ne\varnothing)\ge\gamma$ then
$$
 15C\big(\epsilon+P(T\ne\varnothing)\big)+\pi_*
                   \ \ge\ \kappa_4(C,\gamma)>0,                    \tag{6}
$$
where $\kappa_4$ follows from four iterations of (2). In particular for spread masks the mere **presence** of a common coordinate transfers, even when its relative size tends to zero.

To prove this, double all four vertices in §2. Use subscripts in the order $a,b,c,d$, with 0 old and 1 fresh. Fix a coordinate in $T$ at 0000, with value $t$. On a valid full box the first row value is $x_{ab}$ since the first and third faces agree on it. Similarly write $y_{ac},u_{cd},v_{bd}$. Put
$$
         D_{acd}=e(u_{cd},y_{ac}),\qquad C_{abd}=e(x_{ab},v_{bd}).
$$
A common diagonal at this coordinate is equivalent to $D_{acd},C_{abd}$ both being nonzero. Assume this does not happen at any of the other 15 corners.

Both arrays have entry $t$ at 000 and vanish at all weight-one indices. For the middle bit change the other array still has its original entry. For the other two changes apply the single-change argument of §3 with both $b,c$ old, using the fixed first or fourth cell to handle **either** middle diagonal. Also both entries at 101 vanish. Indeed at $b=c=0$ we have $x_{10}=y_{10}$ by taking $d=0$ and cancelling against $u_{00}=v_{00}=t$. Likewise $u_{01}=v_{01}$ by taking $a=0$. Hence a middle diagonal at $(1,0,0,1)$ makes that corner common.

Sum the matching relation over $a,d$ with $b=1,c=0$ and then with $b=0,c=1$. The argument of (3) gives
$$
            C_{110}+C_{011}+C_{111}=t,\qquad
            D_{110}+D_{011}+D_{111}=t .                           \tag{7}
$$
Neither $C_{110}$ nor $C_{011}$ can equal $t$. The first would give $v_{10}=t$ and the second $x_{01}=t$. In either case matching at $(0,1,0,0)$ forces the other letter to be $t$ too. If $C_{111}=0$, both $C_{110}$ and $C_{011}$ are therefore nonzero. Then $D_{110}=D_{011}=0$ by excluding a common diagonal at $(1,1,1,0)$ and $(0,1,1,1)$. Now (7) gives $D_{111}=t$. In particular **at least one of the two opposite faces has a diagonal at the original coordinate**.

Take $\sigma=1_{T\ne\varnothing}\lambda$ and choose the first common coordinate from the root alone. The 15 invalid passing or common nonroot corners cost at most $15C(\epsilon+P(T\ne\varnothing))$. In the remaining boxes the selected coordinate must be in the second or third mask with all its arguments fresh. Drop every other condition. The probability of that prediction is at most $\pi_*$ because the fresh draws were independent of the root. This proves (6).

In (1) one can likewise replace §3 by the full box and use only a **constant** predictor, with no remaining root variable. This is stronger structural information when $\epsilon+\mathbb E_P |T|/h$ is small. A single-variable predictor in §4 already suffices for (1).

## 7. A sharp distinction for large masks

[COUNTEREXAMPLE to dropping the added cost in (6)] Use the order-three binary table with letters $1,2,3$ in binary notation. These four matrices, indexed in the order of §6, give a valid box with the **only** common diagonal at 0000:
$$
 x=\begin{pmatrix}1&2\\2&3\end{pmatrix},\qquad
 y=\begin{pmatrix}1&3\\2&1\end{pmatrix},\qquad
 u=\begin{pmatrix}1&3\\2&1\end{pmatrix},\qquad
 v=\begin{pmatrix}1&3\\3&2\end{pmatrix}.
$$
Indeed $B(y_{ac},u_{cd})$ and $B(x_{ab},v_{bd})$ both give the matrix with rows $(1,2),(3,1)$ in $a,d$. The diagonal conditions on faces 1,2,3,4 are respectively
$$
       b=c=0,\qquad acd\in\{000,111\},\qquad
       abd\in\{000,011,110\},\qquad b=c=0 .
$$
Here the three-bit strings denote patterns.

For $m\ge3$ use four independent uniform residues modulo $m$ as the vertices of the product experiment. Take $\lambda$ uniform on the $m^3$ solutions of $a+b+c+d=0$, so $C=1$. Use one coordinate for each solution. In that coordinate send each input vertex to bit zero if it equals the corresponding vertex of that solution, and bit one otherwise. Apply the four matrices. Accept all faces. Then $|T|$ equals the indicator of the equation. It is always one under $\lambda$ and has mean $1/m$ under $P$.

Every input has deterministic mask sizes
$$
               m,\quad 1+(m-1)^3,\quad 1+2(m-1)^2,\quad m
$$
by the three-wise uniformity of the solution set. If desired, take $h$ the maximum of these numbers and pad with fixed coordinates of types $A,D,C$ to raise all four sizes to $h$. Each type is a valid constant choice of the four face functions and has no common diagonal. Thus even a common exact layer with no invalidity does not allow the unnormalized conclusion of (1) when $h$ grows. In this example the typical individual second mask probability at a given original coordinate tends to one. The example is not an independent set in [one diagonal §1](one-diagonal.md).
