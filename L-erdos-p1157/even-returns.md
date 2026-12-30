# Even returns and the switching on a label

[PROOF, provisional hand proof] Use [neighbour paths §1](neighbour-paths.md) throughout. In particular $E$ is a partial Latin square in the half regime with $N=O(n^2)$, and $D$ is a varying symmetric simple graph on the labels with $\mathbb E DK_3=o(1)$. Write $M_i=M_{D_i}$, $M_{il}=M_{D_i\cap D_l}$, both on $X\times Z$ with full probability normalization. Use the universal switching $\chi_Y$ of [universal switching §§1–6](universal-switching.md) in the label orientation, chosen **once** for the host. Write
$$
      c_i(a)=\chi_Y(a,i,P_i a),\qquad e_i(t)=-c_i(T_i t)
$$
on the respective active sets $A_i,B_i$. Extend them by zero elsewhere for now.

## 1. Two endpoint tests

On two actual edges at $i$ with rows $a,p$ and entries $t=P_i a,w=P_i p$, let $m_i(a,p)$ be the first load of their angle, as in [octahedron angles §1](ramsey/octahedron-angles.md). Fix any $\gamma>0$. Put
$$
      L_i(a,p)=1_{\{c_i(a)\ne c_i(p)\ \text{or}\ m_i(a,p)\ge\gamma n\}}.
$$
Then for every fixed even $m\ge2$,
$$
 \boxed{\quad\mathbb E_{i,a,p}F(a,i)F(p,i)L_i(a,p)
           \big(M_i^{[m]}(t,w)+M_i^{[m]}(a,p)\big)=o(1).\quad}       \tag{1}
$$
This compares both possible pairs of ends of the same two cells. The first-load term can equivalently be replaced by $m_i(a,p)/n$ by a threshold argument.

There is also a test at a second label. With the notation
$$
       \begin{array}{c|cc}
          &i&l\\ \hline
        a &t&u\\
        p &w&v
       \end{array}                                                   \tag{2}
$$
for an actual rectangle, one has
$$
 n^{-4}\sum_{(2)} (L_i(a,p)+L_l(a,p))\,
          \big(M_{il}^{[m]}(t,w)+M_{il}^{[m]}(u,v)\big)=o(1).       \tag{3}
$$
The two endpoint pairs in this sum can be treated separately. The cross test, for example $L_l$ on a path joining $t,w$, will be useful.

For these statements we can first peel $D$ to minimum nonzero degree $\delta n$ for any small fixed $\delta>0$. In (1) the measure before imposing $D$ is dominated by uniform on the starting vertex, $i$ and the word of $m$ labels. In (3) the same holds with $l$ included. The word and starting vertex determine the path, and the indicated matchings determine the two rows. Therefore a deleted pair at any required slot costs at most $2\delta$ in probability. Isolated labels cannot contribute. At the end take $\delta$ to zero.

To prove (3) for $t,w$, use [neighbour paths (4)](neighbour-paths.md) to restrict to rectangles with $q(t,u,w,v)\ge\epsilon n$ at arbitrarily small limiting cost. This is multiplicity among all rectangles. Among ordered pairs of copies, apart from $o(n^5)$ pairs, both vertical angles in the first copy have subthreshold load by [octahedron angles (1)](ramsey/octahedron-angles.md). Also their two cells have equal $\chi_Y$ signs. Indeed the graph on the eight formal cells is the ordinary cube. For the edge joining $(a,i,t)$ and $(p,i,w)$, one bypass uses the two $l$ cells of the first rectangle and the other uses the two corresponding $i$ cells of the second. They pair the row slots to row slots and symbol slots to symbol slots. Deleting the two end cells leaves a connected graph, so [universal switching §6](universal-switching.md) gives equality. The same holds at $l$. Thus $o_\epsilon(n^4)$ of the retained first rectangles can fail either test. Use $M_{il}^{[m]}\le1$ and send $\epsilon$ to zero. Interchange $i,l$ for the second summand. The same argument applies after interchanging $X,Z$ everywhere, counting ordered copies of a **row** array on two symbols and two labels, with the original $\chi_Y$ still tested on the same formal cube. This changes the rectangle. It does not insert a path on $a,p$ into (3) for the original rectangle. The unsigned statistic is unchanged by this interchange, by reindexing its two free arguments and exchanging the two crosses.

## 2. Removing the second label

Suppose the first term of (1) has positive mass. Everything in the following insertion works with $L_i(a,p)$ replaced by any mark in $[0,1]$ depending only on those three indices. We may threshold it to an indicator. Write $\mathbf k=(k_1,\dots,k_m)$ for the word from $t$ to $w$. For fixed $\mathbf k$ let $b(\mathbf k)$ be the mean over $i,t$ of the marked path test, including both active ends and all $k_h\in D_i$. Then
$$
 b(\mathbf k)\le n^{-1}|\{l:\ \forall h,\ k_h\in D_l\}|.
$$
Adjoining an independent uniform $l$ subject just to the tests on the right therefore gives mass at least $\mathbb E b^2\ge(\mathbb E b)^2$. No assertion about typical common degrees for a conditioned word is required.

We next insert $F(a,l)$, then $F(p,l)$, retaining positive mass. Here is the full normalization for the first insertion. Freeze $i,p$, with $w=P_i p$. Write $y=T_k t$ for the first step, $k=k_1$. The sum has the following form, with full means and the indicator $F(p,i)$ understood:
$$
 \mathbb E_{y,k,l}
    1_{\{a=T_i P_k y\ {\rm defined}\}} L_i(a,p)D(i,k)
              D(l,k)\,M_{il}^{[m-1]}(y,w).                         \tag{4}
$$
Indeed $t=P_k y$ and the last $m-1$ letters, required to end at $w$, use denominator $n^{m-2}$ once $p$ has been fixed. Even for $m=2$ the last factor is just a single entry. The partial Latin position $(y,k)\mapsto T_i P_k y$ can be restricted by every factor before $D(l,k)$. The two remaining masks are on $(k,l)$ and $(y,l)$. By [moving glue §§1,3](ramsey/moving-glue.md) on the transposed $F$ shadow we can insert $F(a,l)=1$. For a bounded mask use a fixed positive threshold before applying the lemma. If the implication failed in the average we could choose a contrary sequence of fibres with positive initial mass and vanishing final mass.

Now read the same path backwards with $i,a$ fixed. The first activation already inserted depends only on the test $l$ in this fibre. The second insertion goes through unchanged. We have obtained positive mass in (3), a contradiction. Transpose for the second term of (1). In particular the two activations have not been treated as independent, and the path law need not be diffuse on the pair of endpoints after fixing the word.

## 3. A binary split with prescribed active signs

For almost all $i$ with $|D_i|\ge\delta n$, for any fixed $\delta>0$, there exist signs $C_i$ on $X$ and $E_i$ on $Z$ such that
$$
 \begin{split}
 C_i(a)&=c_i(a) &&(a\in A_i),\\
 E_i(t)&=e_i(t) &&(t\in B_i),\\
 C_i(x)&=E_i(z) &&((x,k,z)\in E,\ k\in D_i).
 \end{split}                                                       \tag{5}
$$
The first two equalities can be taken exact and the exception count in the last one is $o(n^2)$ uniformly on retained labels. In particular $C_i(a)E_i(P_i a)=-1$ on **every** actual $i$ edge. The two sign classes have corresponding sizes up to $o(n)$ and each has size at least $(|D_i|/n-o(1))n$ on each part. Each of the two signs is attained on a positive proportion of active edges, in the sense that the fraction of labels of degree at least $\delta n$ for which the smaller count is below $\eta n$ tends to zero as first $n\to\infty$ and then $\eta\downarrow0$.

Here is a preliminary agreement on active ends:
$$
 \mathbb E_{i,x,z} M_i(x,z) F(x,i)H(i,z)
                         1_{\{c_i(x)\ne e_i(z)\}}=o(1).           \tag{6}
$$
Write $z=P_k x$, $a=T_i z$. The triangle $(a,i,z),(x,k,z),(x,i,P_i x)$ has high first load in the iterated lower tail by [triangle overlays §1](triangle-overlays.md) on the row angle at $x$. Its interior $i$ angle therefore has opposite $\chi_Y$ signs by [universal switching (7),(10)](universal-switching.md), permuting the parts. The three angle exceptions have negligible measure since the triangle is keyed by $x,k,i$, or by either of its other two interior angles. This gives (6) with the minus sign in $e_i$.

One detail is needed to pass from (6) to components. Whenever $U_i\subseteq A_i$ are arbitrary, the implication
$$
 \mathbb E_{i,x,z}1_{U_i}(x)M_i(x,z) H(i,z)=o(1)
      \quad\Longrightarrow\quad
 \mathbb E_{i,x,z}1_{U_i}(x)M_i(x,z)=o(1)                          \tag{7}
$$
holds. Use moving glue on $(x,k)\mapsto P_k x$ with test $i$ and masks $1_{U_i}(x),D(i,k)$. The reverse version starts from any $V_i\subseteq B_i$. Thus on typical rows of the family one cannot have positive mass of active starting vertices seeing only inactive ends. More precisely, for each $\eta>0$ the fraction of $i$ admitting a set with right-hand mean at least $\eta$ but left-hand mean at most $\lambda$ tends to zero as first $n\to\infty$ and then $\lambda\downarrow0$. Otherwise select the witnessing sets on offending labels, empty elsewhere, and diagonalize. Here the two individual means omit $\mathbb E_i$.

Suppose (5) fails at a fixed tolerance on a positive fraction. As in [neighbour paths §6](neighbour-paths.md), choose a contrary sequence of labels with degree fraction tending to $d\ge\delta$, active density tending to $1/2$, and the errors of (1),(6) tending to zero individually for every fixed length. Also ensure for every fixed $\eta>0$ a positive lower bound in (7) on both sides whenever its antecedent mass before insertion is at least $\eta$. This is possible by assigning summably small exceptional fractions to $\eta=1/j$ and using a slow diagonal. Include all four unary marks (the two active signs on each side) when taking a bipartite cut limit $W$ of $M_i$. They converge as sets. The limit has degrees $d/2$ and $0\le W\le1/2$.

Split the limit into its finitely many maximal corresponding components, as in neighbour paths §6. On either side, within a component at most one active sign has positive mass. Otherwise (1) would permit no even walk from one sign to the other at any fixed positive even length. These path counts pass to the limit by the cuts. After scaling $W$ by $2/d$ and sending the length to infinity the even kernel tends in operator norm to averaging on the components, giving strictly positive mass. The very same convergence in Hilbert–Schmidt norm and the first-load term of (1) show, on each side, that pairs in the same component of the original finite grids have negligible high-angle mass. Indeed use any fixed long even length first, whose kernels converge in $L^2$ by telescoping with one Hilbert–Schmidt factor and one operator error. The limiting component kernel is at least one within each component. This last assertion concerns any prescribed fixed $\gamma>0$ included in the diagonal selection.

If there is active mass on one side of a component, (7) applied to its pulled-back active portion gives positive mass of edges to the active portion on the other side. There is negligible leakage to other components by cut convergence. Thus by (6) the two prescribed signs agree. A component inactive on both sides may receive either sign. Transfer these assignments to the finite sets and correct any $o(n)$ active errors individually. The cross-component leakage is $o(n^2)$, proving (5). Both signs occur on both active parts, since the total active mass is $1/2$, the two active counts exchange under $P_i$, and (7) transfers positivity in both directions. Each component has size at least $d$ on both sides by the degree bound. This proves the size claims and rules out any contrary sequence for the active lower tail by the same selection.

The proof also gives a refinement of [neighbour paths (14)](neighbour-paths.md). One may keep its component partition, with the two signs constant on corresponding components up to negligible error, and with negligible total normalized first load inside each component on either side. To obtain the uniform version choose all fixed length tests and a sequence of positive load thresholds tending to zero by diagonalization. A fixed failure would have produced the contrary sequence just analysed.

## 4. Four components at the connected endpoint

Assume now the connected case of [neighbour paths §7](neighbour-paths.md), with limiting graph density $1/4$. Use the cleaned bipartition $I,J$ there. In this section and the next, $i,l\in I$, with the reverse statement on exchanging $I,J$. In (5) take $C_i,E_i$ to be the component signs used in (16) of that note. These choices agree up to a common reversal and negligible changes. Indeed there are exactly two components of mass $1/2$ each, the active signs are constant on each by §3 above, and they take both values. Thus, with the displayed convention on the active signs,
$$
       C_i(x)E_i(z)=q_i(k)=2D(i,k)-1\quad ((x,k,z)\in E,\ k\in J)   \tag{8}
$$
apart from $o(n^3)$ errors. All errors below use full denominators. For any fixed number of independently sampled labels in $I$, we can exclude a vanishing fraction of tuples.

For typical $i,l$, the two row bits $C_i,C_l$ and the two symbol bits $E_i,E_l$ give the four aligned components of $M_{il}$, in the following strong sense. With $U_\omega,V_\omega$ denoting the classes of a word $\omega\in\{\pm1\}^2$ on the two sides,
$$
 \lim_{h\to\infty}\limsup_n
 \mathbb E_{i,l\in I}
 \left\|(16M_{il})^{[2h]}-
     4\sum_\omega 1_{V_\omega}\otimes 1_{V_\omega}\right\|_{L^1(Z^2)}
       =0.                                                        \tag{9}
$$
There is the analogous row formula. In particular this is a limit at fixed path lengths first.

Here are details. In the fixed coordinates of the cut limit $W_J$ from neighbour paths, all four $U_\omega$ converge weakly to the constant $1/4$ on typical sequences, and likewise $V_\omega$. To see this, for any fixed bounded symbol test $u$,
$$
    \mathbb E_{i,l\in I}\|(M_{il}-M_J/4)u\|_1=o(1).
$$
At each $x$ use the cut of $D-1/2$ on $I\times J$, first fixing $l$ and retaining $D(l,k)$ in the test on $k$, then removing that factor. Use the transpose for the other side. Also $|D_i\cap D_l|/n=1/8+o(1)$ and the four class masses tend to $1/4$ by (8) and [neighbour paths §8](neighbour-paths.md). For any weak limits $a,b$ of corresponding classes after a slow diagonal over a dense set of tests, the degree $1/16$, agreement on $M_{il}$ and the last display give $a=4W_J b$, $b=4W_J^* a$. Connectedness proves the assertion. This argument also applies to a single bit, giving weak limit $1/2$ for either sign of $C_l$ or $E_l$.

For clarity, let $K=4W_J$. By (8) and cut convergence, $16M_{il}$ differs in operator norm by $o(1)$ from
$$
             4\sum_\omega 1_{U_\omega} K 1_{V_\omega}.
$$
Here and below the one-variable indicators in an operator product act by multiplication. The restrictions of the cut error are harmless in operator norm since the ambient kernels are bounded. In any fixed power of length at least two the change is $o(1)$ in Hilbert–Schmidt norm. Between two $K$ factors, either orientation, each internal class indicator may be replaced by $1/4$ with $o(1)$ Hilbert–Schmidt error. Approximate both kernels by finite sums of bounded separated functions and use weak convergence between them, then take the approximation errors to zero. Disjointness leaves a single common $\omega$ in the product. Thus for fixed $h$ the symbol power is within $o(1)$ in that norm of
$$
             4\sum_\omega 1_{V_\omega} (K^*K)^h 1_{V_\omega}.
$$
The middle power tends in Hilbert–Schmidt norm to the constant kernel one. These arguments hold along any selected typical sequence and boundedness at each fixed $h$ gives the averaged statement (9).

Applying (3) at fixed $h$ and then (9), we obtain, on all but $o(n^4)$ rectangles (2) with $i,l\in I$,
$$
      C_i(a)=C_i(p),\quad E_l(P_i a)=E_l(P_i p)
               \quad\Longrightarrow\quad C_l(a)=C_l(p).           \tag{10}
$$
Indeed $E_i(P_i a)=-C_i(a)$, and for fixed $i,l$ the map $(a,p)\mapsto(t,w)$ is injective. This is the cross test in (3). Testing only the first column by (1) would give no such conclusion.

## 5. Removing the common domain

For almost all $i,l\in I$ there are signs $\alpha_{il}(+),\alpha_{il}(-)$ with
$$
 \boxed{\quad C_l(a)E_l(P_i a)=\alpha_{il}(C_i(a))
                     \qquad(a\in A_i).\quad}                      \tag{11}
$$
The error is $o(n^3)$ over $i,l,a$. In particular no $F(a,l)$ test remains.

First, (10) gives a function $u_{il}:\{\pm1\}^2\to\{\pm1\}$ with
$$
       C_l(a)=u_{il}(C_i(a),E_l(P_i a))                            \tag{12}
$$
apart from $o(n^3)$ choices on $A_i\cap A_l$. Take a majority on each fibre. The number of ordered pairs in the fibre disagreeing is twice the product of the two counts, at least twice the square of the minority count. Use Cauchy over the four fibres and $i,l$.

By [neighbour paths §9](neighbour-paths.md) the retained $l$ lie in $o(n)$ classes of $q_l$ profiles of vanishing diameter. For $l,l'$ in a common class their $C$ and $E$ signs are close up to a **common** sign. This is (19) there on two rows, projected to the top space of the connected operator. We can make the errors uniform by first discarding $o(n)$ labels where the one-label estimate (8) is inaccurate. Choose representative signs $\bar C_B,\bar E_B$ for each remaining class $B$. For $l\in B$, correct $u_{il}$ by its common reversal, so that (12) reads
$$
        \bar C_B(a)=\bar u_{il}(C_i(a),\bar E_B(P_i a)).
$$
The error remains negligible since $a\mapsto P_i a$ is injective. For each fixed $i$, refine each class according to the at most sixteen corrected functions. Discard refined classes of size less than $L_n\to\infty$ sufficiently slowly, at a total cost $o(n^2)$ in pairs, since the original class count is $o(n)$.

In the uniform law on retained pairs, condition on $i$ and the refined class. The label $l$ is uniform there and has unconditional atoms $O(1/n)$. The set of $a\in A_i$ violating the corrected identity is now fixed given the conditioning. Its mean intersection with $A_l$ has size $o(n)$ by (12). Apply [fresh flip (4)–(5)](fresh-flip.md) with $R=O(1)$ to remove $A_l$. Reversing the corrections gives (12) on $A_i$ in full mean. It would be insufficient to use the cut norm of $F$ directly on these small classes.

Finally for any moving sets $S_i\subseteq X$,
$$
            \mathbb E_{i,l\in I}|\mathbb E_a 1_{S_i}(a)C_l(a)|=o(1).
                                                                    \tag{13}
$$
Indeed the mean absolute inner product of $C_l,C_{l'}$ is $o(1)$ by the two-bit frequencies in §4. Hence the covariance operator of $C_l$ has vanishing Hilbert–Schmidt norm, which gives (13) uniformly in the test. Use $S_i=A_i\cap\{C_i=s\}$ for $s=\pm1$. A constant function of the second bit in $u_{il}(s,\cdot)$ would have error at least half the mass of $S_i$ up to the deviation in (13). These constant branches therefore have negligible total mass. On every other branch the Boolean function is a signed copy of its second input. This proves (11).

Combining the two orientations, give each row $a$ the sign vector $(C_l(a))_{l\in I\cup J}$ and each symbol $t$ the sign vector $(E_l(t))_{l\in I\cup J}$. Their coordinatewise product on an actual edge $(a,i,t)$ is predicted to vanishing mean normalized Hamming error by the **label and its single switching sign**. On the other half of labels the prediction is $2D(i,l)-1$. On its own half use (11). The common reversal chosen for a profile class in the proof never changes the product. We do not obtain equality of the two values of $\alpha_{il}$.

## 6. Which rectangles repeat

In the same connected case, among all actual rectangles (2) put
$$
   \mathcal R=\{i,l\text{ in the same half},\
                      c_i(a)=c_i(p),\ c_l(a)=c_l(p)\}.
$$
Let $q_Z$ count occurrences of the ordered array of entries $t,u,w,v$ on rows versus labels. Let $q_X$ count occurrences of a row array in the transposed host, on symbols versus labels. For the latter the elementary rectangle has two **symbols** as its row indices. Thus in the $q_X$ assertion one must also transpose the definition of $\mathcal R$ and the base rectangle. In either orientation, with $q$ denoting the respective multiplicity,
$$
 \lim_{\epsilon\downarrow0}\limsup_n n^{-4}
       \#\{\mathcal R,\ q\le\epsilon n\}=0,\qquad
       n^{-4}\#\{\mathcal R^c,\ q\ge\gamma n\}=o_\gamma(1)
                  \quad(\gamma>0\text{ fixed}).                   \tag{14}
$$

For the forward assertion with $q_Z$, (11) gives $E_l(t)=E_l(w)$ on $\mathcal R$ apart from negligible error, and $E_i(t)=E_i(w)$ by definition. Thus $t,w$ are in the same symbol class of §4. Use (9) first at a sufficiently large fixed $h$ to minorize their unweighted count by the path count scaled by $16^{2h}/4$, up to arbitrarily small error. Then use [neighbour paths (4)](neighbour-paths.md) at that fixed length and let $\epsilon$ decrease. For the transposed case one can either repeat the proof or use (11) with the two coordinates exchanged, since $C_i(a)=-E_i(P_i a)$. The sign on an active symbol is allowed a global reversal. The transposed rectangle in this argument is a new array.

For the converse, the cube test of §1 already implies both colour equalities. A horizontal angle between different halves also prevents linear multiplicity. Indeed at each row $a$ the switching $\chi_X$ has opposite signs on almost every coactive pair in $D$, averaged with full denominator, by [universal switching §7](universal-switching.md). Replace $D$ by $1/2$ on $I\times J$ against the two same-sign rectangles of active labels at each $a$. Thus almost no coactive cross-half pair has equal $\chi_X$. On an ordinary cube the two cells at a horizontal angle must have equal $\chi_X$ up to $o(n^5)$ errors, by the same two bypasses as in §1. A bad horizontal pair has at most $n$ choices of the other row in the first array. Apply the same proof at a symbol in the transposed case.

In particular $\mathcal R$ has positive mass. At typical $i,l$ in the same half their common row set has size $(1/4+o(1))n$ by the cut, and a pair of rows in that set has probability at least $1/4$ of equal two-bit words by Cauchy. No unweighted assertion about individual rectangles is implied.

## 7. The change between the two predictions has large fibres

Keep the connected case and put
$$
          A_{il}=\alpha_{il}(+),\qquad
          B_i(l)=\alpha_{il}(+)\alpha_{il}(-) \qquad(i,l\in I).
$$
Use the analogous definition on $J$. Thus the other prediction on $I$ in (11) is $A_{il}B_i(l)$. These new $A_{il}$ are signs, unrelated to the domains $A_i$. Measure distance of profiles by normalized Hamming distance on the indicated half.

There is a sequence $\lambda_n\to0$ such that
$$
 \lim_{\eta\downarrow0}\limsup_n
 \Pr_{i\in I}\big[|\{s\in I:d(B_i,B_s)\le\lambda_n\}|<\eta n\big]=0. \tag{15}
$$
In particular at the slowly vanishing radius $2\lambda_n$ all but any prescribed small fraction of rows are covered by a bounded number of balls, with the bound depending only on that fraction along the sequence. This does not imply a bound on the number of $q_i$ profiles.

Use triangles
$$
       (a,i,t),\quad (x,j,t),\quad(x,i,v),
       \qquad i\in I,\ j\in J,\ D(i,j)=1                           \tag{16}
$$
with all three outer pairs missing. They have linear **own** load in the iterated lower tail by the argument of [word repetitions (2)](word-repetitions.md). Also $c_i(a)=-c_i(x)$ up to negligible error by (6). Multiply the three sign identities on the cells in (16), testing a uniformly sampled $l\in I$. The two $i$ occurrences use (11) and the $j$ occurrence uses (8). This gives
$$
           C_l(a)E_l(v)=B_i(l)q_l(j)                              \tag{17}
$$
except on $o(n^4)$ choices. Each cell has at most $n$ extensions to (16) and $l$ was free, so this error estimate does not evaluate the sign approximations on a singular law. In particular apart from $o(n^3)$ occurrences the profile $B_i$ is within $\lambda_n/2$ of the vector $(C_l(a)E_l(v)q_l(j))_{l\in I}$ determined by the outer triple alone, for some $\lambda_n\to0$.

Restrict to these good occurrences. Again use the own-load lower tail on the restriction. All inner labels of representations at a given tip are distinct since $a,i,j$ determine the rest. Hence the number of good occurrences whose inner label fails the test in (15) is negligible in the iterated limit. Finally **every positive fraction** of the $I$ labels contributes positive normalized mass to (16). For such a set $U$, sum over $i\in U,j\in J,x$ with $D(i,j)F(x,i)F(x,j)=1$. This has positive mass by the cross cut and common degrees. Insert $H(i,P_j x)$ by moving glue on $(x,j)\mapsto P_j x$ with test $i$. The three flips give (16) off negligible errors. This proves (15), since otherwise a diagonal would give a positive fraction $U$ with negligible contribution. For the covering choose centres greedily from the surviving indices at mutual distances greater than $2\lambda_n$. Their $\lambda_n$-balls are disjoint and each has at least $\eta n$ points.

## 8. Balanced binary additions on the whole host

For every fixed $h\ge1$ there are maps
$$
      u:X\to\mathbb F_2^h,\qquad v:Y\to\mathbb F_2^h,\qquad
      w:Z\to\mathbb F_2^h
$$
such that
$$
          u(x)+v(i)=w(z) \quad\text{on all but }o(n^2)
                                  \text{ actual cells}.          \tag{18}
$$
Each map has asymptotically uniform frequencies. Furthermore $v$ is asymptotically uniform **on both halves separately**. This last assertion distinguishes (18) from a partition that only identifies the label half. Every fixed pair of quotient vertices in $X,Z$ sees asymptotic density $1/4$ of the $I$ subtable and $1/4$ of the $J$ subtable, measured inside the corresponding rectangle. Both sets of cells have the predicted label class up to negligible error.

Here is the selection argument. Fix $\xi>0$. By (15) approximate the matrix $B_i(l)$ on $I^2$ in mean absolute error less than $\xi$ by a matrix with a bounded number of row types. Its columns therefore have boundedly many types too. Choose $h$ pairs $(l_b,l'_b)$ independently, sampling $l_b$ uniformly and $l'_b$ uniformly in its column type. The two marginals of each pair are uniform. The mean over the sampling and $i$ of $1_{\{B_i(l_b)\ne B_i(l'_b)\}}$ is at most $\xi$, by comparison to the approximant. For fixed $\xi$ this sampling charges every $o(n^{2h})$ exceptional tuple set with probability $o(1)$. Indeed types of mass below $\tau$ have total mass at most the fixed type count times $\tau$, while on the other types the likelihood ratio against independent sampling is at most $\tau^{-h}$. Let $\tau$ decrease after taking the limit.

Identify signs with bits using $+1\leftrightarrow0$. At coordinate $b$ take
$$
 \begin{split}
        u_b &= C_{l_b} C_{l'_b},\qquad
        w_b = E_{l_b} E_{l'_b},\\
        v_b(j) &= q_{l_b}(j)q_{l'_b}(j) &&(j\in J),\\
        v_b(i) &= A_{i l_b} A_{i l'_b} &&(i\in I).
 \end{split}                                                       \tag{19}
$$
Use the signs in this display multiplicatively. The $J$ test in (18) is (8) twice. On the $I$ subtable the dependence on the switching bit cancels in (11) wherever the two $B$ entries agree. Thus the mean error in (18) is $O(h\xi)+o(1)$. On a typical tuple the row, symbol and $J$-label strings of the original $2h$ signs are asymptotically uniform by [neighbour paths §8](neighbour-paths.md). Consequently the paired products have uniform frequencies too. Choose a tuple satisfying these conditions with error $O(h\xi)+o(1)$ and diagonalize as $\xi\downarrow0$. In particular no rate of cut convergence relative to the type count is used.

The cut of $G$ gives the independent uniform law of $u,w$ on a random actual edge. Hence $v$ is uniform there by (18), and therefore on all labels by their degrees. Subtract the $J$ law to obtain the assertion for $I$. On a random $J$ edge the codes $u,v$ are independently uniform in the limit by the $F$ cut, so $u,w$ also are by (18). The same holds for $I$, proving the rectangle counts. The same proof gives the corresponding statement on the other two projections with the label half retained.

This is an approximate quotient at every fixed dimension. It does not assert an actual addition subsquare or give any rate of growth of the dimension. In particular an entire binary orbit may be represented by classes of many vertices. The disconnected alternative of neighbour paths §7 is not covered by §§4–8.

## 9. A criterion on the original table

For a partial Latin table in the half regime define its balanced sign correlation
$$
      b(E)=\max_{u,v,w}
            \frac{1}{|E|}\sum_{(x,i,z)\in E}u(x)v(i)w(z),
$$
where each of the three signs on its full part has the two level sizes differing by at most one. For each fixed $C<\infty$ and $\kappa>0$ there exist $c,\eta>0$ such that in the half regime with $N\le Cn^2$ and $b(E)\le1-\kappa$,
$$
          \limsup_n\Pr_{i,j}[K_3(i,j)\le c]\ \le\ 1/4-\eta.       \tag{20}
$$
This criterion is invariant under relabelling and the same test $b(E)$ applies in each orientation.

Indeed if no such constants exist, take a diagonal sequence with thresholds decreasing to zero and pair fractions at least $1/4-o(1)$. Ignore the diagonal pairs. By [pair cycles (2)](pair-cycles.md) the limit is $1/4$. Apply [neighbour paths §7](neighbour-paths.md). Its disconnected case supplies the three balanced bits directly, the label bit distinguishing $I,J$ with the sign chosen according to which labels go across. In the connected case use (18) with $h=1$. In both cases correcting $o(n)$ signs on each part to make the level sizes exact loses $o(n^2)$ cells by Latin uniqueness. Thus $b(E)\to1$, a contradiction. This argument also proves uniformity in the choice of the near-half tables by taking the order sufficiently large and the density error sufficiently small at each step of the diagonal.

If the host admits no asymptotically balanced $\mathbb F_2^2$ relation of the form (18) on any subsequence, a pair fraction tending to $1/4$ at vanishing threshold forces the label cut of the bad graph itself to be the label bit of an approximate binary addition. Indeed the connected case is excluded and the first case identifies this bit. By contrast in the connected case the arbitrarily many fixed bits from §8 are balanced within both label halves.

All these approximate additions also hold in full mean on the completed maps of [word repetitions §2](word-repetitions.md) for the corresponding positive-degree labels. For a represented hole, add the three identities on the representing triangle. The repeated internal coordinates cancel. Failures cost $o(n^3)$ on the occurrences, since each cell has at most $n$ extensions in each role. The maximizing-tip law is uniformly integrable on these occurrences, proving the assertion. This does not require the completions to be exact Latin squares.

The conclusion (20) concerns a statistic of six prescribed cells. It does not improve the unconditional density cap for four-edge avoidance, nor exclude all dense graphs of small reversal pairs.

## 10. A quantitative test away from the endpoint

There is a simpler, non-asymptotic-in-the-correlation consequence of (5). For any graph $D$ under §1, putting $d_i=|D_i|/n$, we have
$$
     \boxed{\quad\mathbb E_i
       \left(d_i-\frac{\sqrt{b(E)}}{1+\sqrt{b(E)}}\right)_+=o(1).\quad} \tag{21}
$$
In particular for every $\lambda_n\to0$ the fraction of pairs with $K_3(i,j)\le\lambda_n$ is bounded above by
$$
        \min\left(\frac14,\frac{\sqrt{b(E)}}{1+\sqrt{b(E)}}\right)+o(1).
$$
For $b(E)=o(1)$ this gives the individual-pair lower tail. The qualitative case also follows from [comparison components §1](comparison-components.md) by expansion on every positive-density label subset. The numerical bound in (21) is useful below $b(E)=1/9$.

Indeed work at $d=d_i\ge\delta$ with the split (5). Denote the smaller row class by $U$ and its matching symbol class by $V$, of proportions $\mu\le1/2$ and $\mu'=\mu+o(1)$ respectively. We have $\mu\ge d-o(1)$. Write $r=1_U-\mu$, $s=1_V-\mu'$, $l=1_{D_i}-d$. On an actual uniform edge $(x,k,z)$,
$$
     \mathbb E_E r(x)s(z)l(k)=d\mu(1-\mu)+o(1).
$$
The constant part uses the $G$ cut. The remaining part uses agreement of the two indicators on $M_i$ and the $F,H$ cuts for each marginal. The errors are uniform on the retained labels. Divide each function by its maximum absolute value. Each resulting centered vector in $[-1,1]^n$ is in the convex hull of the signs in the definition of $b(E)$. To see this, an extreme point of the centered cube can have at most one coordinate strictly between the endpoints, since otherwise two coordinates can move oppositely. For even $n$ all its coordinates are signs. For odd $n$ the one remaining coordinate is zero and can be averaged from the two choices of sign with imbalance one. Apply the three convex combinations independently. Therefore
$$
        b(E)\ \ge\ \frac{d}{1-d}\frac{\mu}{1-\mu}-o(1)
                  \ \ge\ \left(\frac{d}{1-d}\right)^2-o(1)
$$
on the retained labels, using $d\le1/2+o(1)$. This proves (21) by taking $\delta$ down to zero. A useful variant for $\mu$ near $1/2$ keeps the first bound instead of the second.

## 11. Checks

[DATA] [Finite checks](code/check_codex_even_returns.py), seed 1157284. Thirty small partial Latin tables in both input orientations gave 10,004 marked walks, 96 common-word estimates, 69,928 insertion terms and 19,636 joint activations. Marks were allowed to be nonsymmetric, so reversing the path had to retain the original endpoint order. Other tests included 256 two-bit count bounds, 37,898 paired prediction comparisons and 593 column-type budgets. The script also checks the three-edge sign and binary cancellation, 1,190 centered indicator averages for even and odd orders and 14,280 degree comparisons. These do not verify the uses of removal, compactness, spectral limits or the approximate labelling theorem.

An initial version put a row-path term on the original rectangle in (3). Transposition changes the base rectangle, as indicated in §1. The proof of (1) on rows uses the entire transposed argument. The cross test in §4 uses only the symbol-path term of (3).

## 12. Descent preserving a spectral gap

There is a useful minimization consequence restricted to the connected alternative. Normalize the two row-symbol matrices $M_I,M_J$ by $4/n$ in ordinary matrix notation. Their top singular values tend to one by the cut limits, and connectedness gives a gap below one for their second singular values. Fix $\theta<1$. Consider sequences at the one-quarter endpoint, with bipartition $I,J$ as in §4 and
$$
     \limsup_n\max_{L\in\{I,J\}}\sigma_2(4M_L/n)\le\theta.
$$
Assume this collection is nonempty, and take $\Lambda$ to be the infimum of $\liminf N/n^2$ in it. A sequence with $N/n^2\to\Lambda$ exists by diagonalization. Indeed all requirements are asymptotic numerical tests on single finite instances, including the cut on $D$ and the singular bound. Use orders tending to infinity. We claim that on this minimizing sequence, after extraction, for every fixed $h$ one can take the balanced additions of §8 with the following property.

For $Q=2^h$ and each $a,b\in\mathbb F_2^h$, restrict to
$$
                u=a,\qquad v=b,\qquad w=a+b.
$$
With padding to a common order $n/Q+o(n)$ each restricted table is again in the collection and has
$$
                    N_{a,b}=(\Lambda+o(1))(n/Q)^2 .
$$
Only $o(n^2)$ four-edge sets on at most seven points of the whole table fail to lie entirely in one of these $Q^2$ subtables. This includes any lost sets meeting erroneous cells. No bound per erroneous cell is needed.

To see this, choose the coordinates in §8 so that their row and symbol classes are weakly uniform in the same cut coordinates used in §4. For a fixed bounded test on rows and any fixed nonempty subproduct of independent $C_l$ signs, its pairing tends to zero in absolute mean by freezing all but one factor and applying (13). The same holds for $E_l$ on symbols. Expand each class indicator. The fixed-$\xi$ sampling of pairs in §8 preserves these conclusions because it charges vanishing exceptional sets by vanishing probability. Keep a countable dense list of bounded tests by a slow diagonal together with $\xi\downarrow0$. This gives weak limits $1/Q$ for the indicators. The same selection can preserve every fixed initial segment of the bit sequence by taking the dimension to infinity sufficiently slowly.

On the selected rectangle the $J$ projection of the subtable agrees with the restriction of $M_J$ up to $o(n^2)$ entries by (18), since the required label bit string is determined by the two endpoint strings. The degree and colour frequencies of §8 give half density and balanced label halves. Restrict $D$ to the retained labels. Its cut estimate restricts with a fixed factor, and its weighted $K_3$ mean is still negligible. Indeed each unsigned reversal in the subtable uses six actual cells of the full host and the denominator changes by a bounded factor at fixed $h$. The same holds with isolated padding. The bound $N_{a,b}=O_h((n/Q)^2)$ follows by containment.

For the singular test let $R_n,S_n$ multiply by the selected row and symbol indicators. In probability operator notation the normalized subtable on its nonzero singular spaces has the singular values of $4Q R_n W_J S_n$ up to $o(1)$, by the cut-to-operator estimate, the vanishing entry error and the order ratio. These singular values converge individually to those of $4W_J$. For a fixed finite singular expansion of $4W_J$, the left functions multiplied by $\sqrt Q R_n$ have Gram matrix tending to identity by weak uniformity, first truncating any unbounded functions in $L^2$. Likewise for the right functions with $\sqrt Q S_n$. Thus the finite expansion has the asserted limiting singular values by ordinary matrix continuity. The remaining operator error is at most $Q$ times the original tail, arbitrarily small at fixed $Q$. The proof for $I$ is identical. In particular the **same** bound $\theta$ survives.

Finally each subtable has limiting lower normalized count at least $\Lambda$ by the definition of the collection. Their edge sets are disjoint, so the sum of their four-edge counts is at most $N$. The lower bounds already sum to $(\Lambda-o(1))n^2$, proving all assertions. This gives a necessary concentration property in a minimizing sequence. It does not show that the total count increases with the number of bits.
