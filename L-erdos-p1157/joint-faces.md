# Simultaneous regions for the two directions of prediction

[PROOF, provisional hand proof] The argument of [positive faces](positive-faces.md) can be localized on a mark depending jointly on the test label and the tested cell. This uses a relative count inside the high tips, followed by a square in the reference count. Only four of the six path labels need the joint mark.

## 1. Statement

Use the hypotheses and notation of positive faces §§1–2. In particular $E$ has half density, $N=O(n^2)$, the symmetric graph $D$ has negligible unsigned reversal mass, and $I\times J$ is a positive rectangle with density of $D$ tending to $1/2$. Take the same arbitrary dense cell mark $B$ with labels in $J$ and approximation $S$ of $Bq_s(k(y,z))$. Here $s\in I$, $y\in X$, $z\in Z$ and $q_s(k)=2D(s,k)-1$. Use probability normalization on the full parts including the zeros, with the index uniform in $I$ unless specified otherwise.

Call a bounded sequence **compact across $s\mid(y,z)$** if at every fixed accuracy in normalized $L^1$ it can be approximated uniformly by bounded step functions on finite partitions of $I$ and $X\times Z$, of bounded complexity at that accuracy. We allow all partitions to vary with the order. The step functions can be clipped to the range interval.

After extraction there are binary selectors $R_X,R_Z$ in $I\times B$ with these properties.

* $R_X$ can be approximated at every fixed $L^1$ accuracy by a bounded union of binary tests $u(s,y)v(y,z)$. For $R_Z$ the tests are $u(s,z)v(y,z)$. Their mean uncertainties vanish,
$$
          \mathbb E (R_X+R_Z) p_s(1-p_s)=o(1),
               \qquad p_s=(1+S_s)/2\text{ on } B.                 \tag{1}
$$
* For **any** binary mark $L\subseteq I\times B$ compact across $s\mid(y,z)$ of positive lower density,
$$
                        \liminf \mathbb E L R_X R_Z>0.             \tag{2}
$$
  In particular the two selectors work simultaneously on positive mass. On either selector or their intersection the original sign can be predicted to arbitrary accuracy by three pair partitions, by the last argument in positive faces §7. We do not assert sign balance on their intersection.
* Take cut models of $R_X,R_Z$ across $s\mid(y,z)$ which are compact in the above sense, as constructed in §6. They are bounded away from zero in probability on the mark, and their product is a cut model of the intersection. This gives a finite-array consequence in §7.

The freedom in $L$ matters. Ordinary positivity against every product of two large sets would allow a compact limit vanishing on a positive set containing no product of two positive sets.

## 2. A path count with four marked letters

Write the six real cells around the parameter circuit as
$$
     (a,i,t),(a,l,u),\quad (a',o,t),(a',o',t'),
             \quad (b',b,t'),(b',b'',u).                         \tag{3}
$$
For a seed $j\in J$ require membership in the six $D$-neighbourhoods and activity at $t,u,t'$. At $y=T_j t$ require also the direct record of [negative faces (4)](negative-faces.md), with middle rows $y,p=T_j u$. This includes the wrong diagonal. Count in denominator $n^7$ on the six formal vertices $\omega=(t,u,t',a,a',b')$ and $j$, using zero for failure. We claim that with an independent test symbol $z$,
$$
    \liminf \mathbb E_{\omega,j,z} 1_{\rm seed}\,
       B(y,z)|S_o(y,z)|\prod_{d\in\{i,l,b,b''\}} L(d,y,z)>0.       \tag{4}
$$
Products over positions always include their multiplicity. There is deliberately **no** restriction by $L$ on $o,o'$.

For a starting choice $(y,z)$ put $I_{yz}=\{s:L(s,y,z)=1\}$. On a positive-density subset of $B$ these lists have size at least $\eta n$ for fixed $\eta>0$. We can also insist that at least $\eta' n$ labels $o\in I$ have $|S_o(y,z)|\ge\eta'$ at each such position, for some $\eta'>0$ after further positive-density restriction. This follows by the nonzero box estimate [label product bands (4)](label-product-bands.md) on that subset. For all but negligible mass of these positions,
$$
                \#\{i\in I_{yz}: F(y,i)=1\}\ge\eta n/3 .
$$
Indeed approximate $L$ by a fixed step function. On every fixed label class the $F$ cut controls the error in mean over the rows. The approximation error in the count is bounded in mean by its $L^1$ error times $n$. Send the fixed accuracy to zero.

Begin with such $i,o$ and require $F(y,j)D(i,j)D(o,j)=1$. This keeps positive mass. At each $y,z$ each of the two label lists has the half count into almost all $j$ in absolute mean by the uniform cut estimate on $D-1/2$. Also $F(y,j)$ has half density on $J$ for typical $y$. For $t=P_j y$ insert $H(i,t)$ and $H(o,t)$ in turn by [moving glue §§1,3](ramsey/moving-glue.md). Freeze $z$ and the other label. At each insertion the position is $(y,j)\mapsto t$, and the two masks on the test label use $y$ and $j$ separately. The other test if already imposed is a position mark. Thus in denominator $n^5$ we have positive mass of starts $(y,z,j,i,o)$ with the real triangle
$$
                 (a,i,t),(y,j,t),(y,i,v)
$$
and $a'=T_o t$ defined. The three outer holes of the triangle hold off negligible mass by the flips, since $o,z$ are free in that charge.

## 3. Choosing a partner at the same tip

We need the second inner label $l$ in the **original** list $I_{yz}$, even though its own middle row will be $p$. Use the full family of real triangles as above with $i\in I,j\in J,D(i,j)=1$ and the three outer holes. An occurrence is keyed by $y,j,i$. At a fixed tip $(a,j,v)$ the lists of $i$ and of $y$ are both injective. By [word repetitions (2)](word-repetitions.md) or the own-list application of [pair Gram (3)](ramsey/pair-gram.md), all but an arbitrarily small fraction in $n^3$ units have tips of multiplicity at least $\alpha n$ for sufficiently small fixed $\alpha>0$. This loses as little as desired in the starts since $o,z$ are free. The retained tips number at most $n^2/\alpha$.

At any fixed partition of $I$ into cells $C$, discard from each retained tip the occurrences in classes with fewer than $\lambda |C|$ occurrences there. This costs at most
$$
                 (n^2/\alpha)\lambda \sum_C |C|\le(\lambda/\alpha)n^3.
                                                                    \tag{5}
$$
Choose $\lambda$ small after $\alpha$, **before** choosing the partition. Approximate $L$ by a binary step function on such a partition and on the tested cells, with error sufficiently small in terms of $\lambda$ and the surviving start density. At all but a small fraction of starts we then have
$$
                |C(i)\setminus I_{yz}|\le\lambda |C(i)|/10.        \tag{6}
$$
To check this, at fixed $y,z$ write $r_C=|C\cap I_{yz}|/|C|$. The total $\sum_C|C|r_C(1-r_C)$ is bounded by the number of errors of the step prediction there. Count first labels with $1-r_C>\lambda/10$ and use the bounded marginal on $i,y,z$ before restrictions.

Now the partition is fixed. Drop classes of size below a sufficiently small fixed multiple of $n$, costing arbitrarily little in start density by that same marginal. In each remaining tip and class with at least $\lambda |C|$ occurrences, for all but $o(n)$ first labels $i$ at least a third of the partner rows $p$ there have $F(p,i)=1$. Indeed the partner rows are distinct and the cut bound on $F$ is uniform over their set. This exceptional count is uniform at these fixed parameters, so its sum over the retained tips and classes is $o(n^3)$. By (6), at least $\lambda|C|/5$ choices still have $l\in I_{yz}$ after removing the diagonal for large $n$. The flip at $i$ gives the wrong diagonal $G(y,w)=0$, $w=P_i p$, up to negligible loss by the usual $i,y,p$ charge with free $j,o,z$. This gives positive mass in denominator $n^6$ of a record and first reference step, with $i,l\in I_{yz}$ and $|S_o(y,z)|\ge\eta'$.

## 4. Closing the reference without changing the label test

At fixed $j,t,u,z$ let $R$ be the number of admissible direct records divided by $n$ and $A$ the number of admissible first reference steps $a'$ divided by $n$. Here use the restrictions in the conclusion of §3, dropping all auxiliary class tests. These two choices are now independent given $j,t,u,z$. We have $\mathbb E RA\gg1$ and can restrict to $R\ge\kappa$ for some fixed $\kappa>0$. Each available record uses a different $a$, with both incident labels at $a$ in $I_{yz}$.

On the remaining positive mass restrict the lists $I_{yz}$ to a bounded number of classes such that two lists in a class differ on at most $\kappa n/8$ letters. Approximate $L$ in $L^1$ by a step function and drop the exceptional $(y,z)$ with error exceeding $\kappa n/16$ in their column. The law of $(y,z)$ in the preceding count is bounded relative to product by injectivity at fixed $j$, so this costs little. In some one class there is positive mass of choices $j,u,z,a',t$ with all these requirements and $R\ge\kappa$. Square over $t$ at fixed $j,u,z,a'$, giving positive mass of choices with a second $t'$. In particular $o'=M_{t'}a'$ exists, is in $I$ and is adjacent to $j$.

Take a direct record at $t$ and choose $b'$ from the at least $\kappa n$ direct rows at $t'$. The two labels $b,b''$ of $b'$ at $t',u$ belong to $I_{T_j t',z}$. As $b'$ varies each of those two label maps is injective. Thus at most $\kappa n/4$ rows fail one of the two tests with the original list $I_{yz}$. This proves (4). In this last square the labels of $a'$ may change freely with the starting symbol. No relative cut estimate on a list of vanishing density was used.

Write
$$
     L_\omega(y,z)=\prod_{d\in\{i,l,b,b''\}} L(d,y,z),\qquad
     W_\pi=B(S_o+S_{o'})_+^2/4 .
$$
Then (4) also holds with its integrand replaced by $1_{\rm seed} W_\pi L_\omega$. To see this, on seeds the first moments of $S_o,S_{o'}$ and the mixed moment $S_o S_{o'}$ against $B L_\omega$ in the $z$ variable vanish in absolute mean. Approximate $L$ by a fixed binary step function. Each of the four marginal laws on $y,d$ at a seed is bounded by a constant times product. Indeed choose $j$ to fix $t=P_j y$, and fixing $d$ determines its row once the incident symbol is specified. The remaining free choices give the required $n^5$ bound at fixed $y,d$ in denominator $n^7$. Thus the approximation costs little. Now there are only a bounded number of possible cell tests, so [negative faces (10)](negative-faces.md) applies using the same joint load of $y,o,o'$. First let the order grow, then improve the accuracy. By (4) the weighted second moment of $S_o+S_{o'}$ is positive by Cauchy. The mean is negligible and the sum bounded by two, so the second moment of its positive part is positive too.

## 5. Localizing the resampling argument

Let $C_X$ be the slow diagonal $C^*$ for (2) of positive faces, computed once from the uncertainty, independent of $L$. After extraction its law on $B$ converges. Take a slowly decreasing threshold $\delta_n$ so that
$$
                  R_X=B\,1_{\{C_X\le\delta_n\}}
$$
captures the limiting atom at zero in mass. More explicitly use fixed continuity thresholds decreasing to zero, moving down them slowly enough for the finite masses to differ from their limits by $o(1)$. Then $R_X$ is approximable by the row tests in §1. Indeed a small fixed continuity threshold loses little against $R_X$, then (10) of positive faces allows replacement by a fixed earlier level and Chebyshev on each side of the threshold. This proves uniform $L^1$ approximation. Also $\mathbb E R_X(A-C_X)=o(1)$ by the rowwise cut estimate (9) there on these approximants, where $A=p(1-p)$. This gives (1) on this side.

We claim that for every compact binary $L$ as in §1,
$$
                        \liminf \mathbb E L R_X>0 .               \tag{7}
$$
Replace $L$ by any sufficiently accurate **fixed** binary step approximation $L^0$ across $s\mid(y,z)$. In the last estimate of §4 the loss is at most a constant times the approximation error by the four one-letter seed loads. Use the resulting weight $W_\pi L^0_\omega$ and retain positive mass of parameters with a fixed positive density of seeds of fixed positive row degree. All three lower bounds can be chosen independently of the complexity, once the error is small enough.

In positive faces §§2–6 use $B L^0_\omega$ as the cell mark for this comparison. The following details ensure uniformity.

* It is one of finitely many submarks, known given the reference and the two partition classes of $i,l$. The disagreement bound (3) there follows by domination. For (4) use the bounded union of nets at each reference, one for each pair of direct classes. Pass to one choice only **after** fixing both the accuracy and the positive retained mass. The strip stays fixed in that choice. Hence $c_0$ in (4) can be taken independently of the number of classes.
* Include the full finite cell partition in the resampling classes. At fixed accuracy this only increases the finite number of classes. In the conditional estimates (7),(11) there one may sum over all finite cases, dropping the label-class constraints with the scalar factors after taking absolute values. The cell predicates are fixed in each case. All estimates use the original $C_X$.
* For every position $d\in\{i,l,b,b''\}$ both sampled rows belong to $L^0(d,\cdot,z)$. No such statement is required at $o,o'$. In the limiting contradiction only the eight uncertainty coordinates at those four tested positions need be considered. If all eight were positive on positive mass with $P_o+P_{o'}>1$, the successive tests of positive faces §6 would give the same contradiction. Thus one of these eight coordinates is zero on mass at least $c_0/8$ for some choice of slot and copy.

On a subsequence realizing the liminf for $L^0 R_X$, one-row domination now gives a limiting atom of mass at least $c_0/(8C_1)$ for $C_X$ on $L^0$, extracting also for convergence of the restricted law. Our original thresholds capture this atom too. Indeed any loss between a fixed continuity threshold and $\delta_n$ is bounded by the unrestricted loss on $B$, which tends to zero as the fixed threshold decreases. Here $C_1$ is the single-letter bound of positive faces, independent of the complexity. This proves a fixed positive lower bound for $L^0 R_X$ for all sufficiently accurate fixed approximations. Send their error to zero to get (7).

Transposing gives $R_Z$ and the same assertion, with the subsequences chosen successively. These arguments apply also after any further extraction and with new compact marks on that extraction.

## 6. The two cut models multiply

For each selector take a sequence $W_X,W_Z$ of $[0,1]$ cut approximations on $I$ versus $X\times Z$, compact across this split and with cut error $o(1)$. Include the mark $B$ in the cell partition and set the approximations to zero outside. This is the ordinary nested partition energy argument of positive faces §5 on a single bipartite graph. Pass to further subsequences to arrange compact approximation at every fixed accuracy and convergence of the scalar laws on $B$.

Both approximations are bounded away from zero in probability on $B$. Otherwise take a positive limiting atom at zero and the compact indicator of this atom by the slowly decreasing threshold argument of §5, now across $s\mid(y,z)$. It is a valid $L$ in (7) or its transpose. Against this indicator the selector and its cut model have the same limiting mean, by fixed step approximation of the indicator. The latter mean vanishes, a contradiction.

We have
$$
          \|R_X R_Z-W_X W_Z\|_{\square(s\mid yz)}=o(1).             \tag{8}
$$
In the term with $R_X-W_X$ first approximate $R_Z$ by its bounded tests $u(s,z)v(y,z)$ from §1, expanding the finite union. At fixed $z$ an extra product test on $s$ and $(y,z)$ can be absorbed in those two functions. In fact
$$
       \mathbb E_z \|R_X(\cdot,\cdot,z)-W_X(\cdot,\cdot,z)
                           \|_{\square(s\mid y)}=o(1).            \tag{9}
$$
Here a justification is needed, since a global cut estimate alone allows the testing set on $s$ to be independent of $z$ only. Approximate $R_X-W_X$ in $L^1$ to fixed accuracy by a finite sum $a_j(s,y)b_j(y,z)$ with bounded factors. For each fixed $a_j$, the functions $\mathbb E_y a_j(s,y)v(y)$ for $|v|\le1$ have uniform finite $L^1$ nets by Hilbert–Schmidt approximation. Thus for the finite sum, the optimizing functions of $s$ for **all** $z$ can be taken from a fixed bounded list up to arbitrarily small additive error, by taking signs of net points for the inner sums. Return to the true difference before summing the errors in $z$. This costs at most twice the original $L^1$ error, with no factor for the list length, since at each $z$ only one test is used. On the true difference each fixed test on $s$ contributes $o(1)$ in mean over $z$ even with a free $(y,z)$ test, by the global cut estimate. This proves (9). It handles the first term. In $W_X(R_Z-W_Z)$ approximate $W_X$ by a fixed step function across the global split and apply the cut bound directly. This proves (8).

Consequently (2) follows by testing (8) on the compact $L$ and using the lower tails of both models. In fact the lower tail persists for their product by the union bound. The selected region can therefore be used with further tests on one of the two axes separately.

## 7. A simultaneous test on independent cells

Let $H$ be a fixed finite simple bipartite graph. On the left take independent uniform indices $s_i\in I$ and on the right independent uniform actual cells $(y_j,z_j)$ of $B$. Keep any positive-density mark on the **whole left tuple** and any positive-density mark on the **whole right tuple**. Then there is positive mass with both selectors equal to one at every incident pair of $H$, even retaining the two tuple marks.

Indeed replace the product selector at each incidence by $W_X W_Z$ using (8). Fixing the other variables, the other tests separate on the two free variables by simplicity. Normalization on $B$ costs only a bounded factor. Below a sufficiently small fixed threshold the total loss for any one occurrence of the model is arbitrarily small by the lower tail. Taking a union bound over the incidences leaves positive mass. This works also after removing a negligible proportion of the selected triples at each incidence, for instance where $|S_s|$ stays bounded away from one by (1).

In particular, at positive density of the record fibres in [fourth lists §3](fourth-lists.md), take the left tuple from any dense list in $I^h$ and the right tuple from the cells marked by membership of their labels in that fibre. Use a fixed lower bound on the density of these cells. The conclusion is uniform over these fibres and over the marks, by the same proof. This attaches simultaneous tests to actual marked cells. It does not impose a rectangle on independently sampled test cells, prescribe the signs of the predictions, or replace a correlated law on all six circuit labels by the independent law.

## 8. Finite accounting

[DATA] [Checks](code/check_codex_joint_faces.py) include 3,240 mark error charges, 7,296 relative class counts, 2,160 closing squares, 39,760 distinct reference joins and 128 cut product inequalities. The reference checks keep the two incident real cells at each row of the closure and allow arbitrary thinnings of these paths. They count the closing operation given its input sets. They do not prove the initial triangle lower bound, limiting cut replacements or a reversal estimate.
