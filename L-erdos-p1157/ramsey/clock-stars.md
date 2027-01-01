# Logarithmic order simultaneously on all three raw page directions

[PROOF, provisional, 2027-01-01 UTC] This closes the iterated-logarithm gap of [shared vectors](shared-vectors.md) for the untransported success and actually permits arbitrary fixed matching transports. The idea is to enforce equal readings by three binary equations, in the spirit of [three stars](../three-stars.md), while evaluating each vertex's own vector at a position depending on the opposite clock. The three constant errors in a raw comparison have even sum. No array of separately resampled tags is needed.

## 1. Statement

Use the raw masses $S_0(U)$ and $K$ of [letter pages §1](../letter-pages.md), and $H_B,H_*,\eta,r_X,I_X$ of [shared pin §§1–3](shared-pin.md). For any fixed $b>0$ there is a sequence of full Latin tables of order $n$ with two half-regular colours and $K(\log n)^b=o(n)$ such that in **both colours and every ordering of the parts simultaneously**
$$
 \begin{split}
      &\log r_X\sim\log K\sim\log n,\qquad I_X\sim\log_2 n,\\
      &S_0(X)\asymp H_B\asymp H_*\asymp\eta\asymp 1/\log K .
 \end{split}                                                     \tag{1}
$$
This remains valid excluding physically repeated endpoints. In particular the logarithmic order of the lower bound in [letter entropy (6)](../letter-entropy.md) is attained for the **maximum** over all three directions. That result gives the lower bound for each individual direction. Our proof of (1) below uses an actual hit lower bound for the success direction. We do not settle the optimal leading constant.

The example still has cubic unrestricted monochromatic four-set counts on exactly seven vertices. The logarithm concerns a specific sampling law. No general low-witness obstruction follows.

## 2. The table

Use $E=\mathbb F_q$ with $q=2^k$ tending to infinity. Parts have cyclic order $X,Y,Z$. A vertex on part $U$ consists of
$$
      h_U,s_U\in E,\qquad (v_{UV})_{V=X,Y,Z}\in(\mathbb F_2^E)^3 .
$$
Call the first two coordinates clock and slot. The order is initially $n_0=q^2 2^{3q}$. The clocks $x=h_X,y=h_Y,z=h_Z$ and the slots satisfy
$$
                 x+y+z=0,\qquad s_X+s_Y+s_Z=y^3z .                \tag{2}
$$
Write
$$
 i_X=s_X+y,\qquad i_Y=s_Y+z,\qquad i_Z=s_Z+x,\qquad
                   a_{UV}=v_{UV}(i_V).
$$
A pair of vertices knows both addresses corresponding to its two parts since the third clock is determined. All remaining equations are binary. Impose
$$
 \begin{split}
 &a_{XX}+a_{YY}+a_{ZZ}=0,\\
 &a_{XY}+a_{YX}+a_{XX}
     =a_{YZ}+a_{ZY}+a_{YY}
     =a_{ZX}+a_{XZ}+a_{ZZ}=t .                                   \tag{3}
 \end{split}
$$
The bit $t$ is the colour. With $\mathbf 1$ the constant vector and $e_i$ the coordinate vector, impose
$$
 \begin{split}
 v_{XX}+v_{YX}+v_{ZX}&=D_X\mathbf 1+e_{i_X},
                       \qquad D_X=1+a_{XY}+a_{XZ}+a_{ZZ},\\
 v_{XY}+v_{YY}+v_{ZY}&=D_Y\mathbf 1+e_{i_Y},
                       \qquad D_Y=1+a_{YZ}+a_{YX}+a_{XX},\\
 v_{XZ}+v_{YZ}+v_{ZZ}&=D_Z\mathbf 1+e_{i_Z},
                       \qquad D_Z=1+a_{ZX}+a_{ZY}+a_{YY}.
 \end{split}                                                     \tag{4}
$$
At the named coordinates the three equations (4) are just the three pairwise equalities of (3). For a missing vertex first solve (2), read $t$ from the given pair by (3), then solve the missing diagonal by the first line of (3), and its other two active bits by the second line. All other coordinates follow uniquely from (4). This proves the Latin property. In any fixed clock and slot cell the colour at one given vertex and a uniform second one is fair by a free off-diagonal bit of the latter. This gives degree exactly $n_0/2$ at every vertex of either colour. The identity used below is
$$
                           D_X+D_Y+D_Z=1+t.                        \tag{5}
$$
It follows by summing the three readings in (3). Keeping all three vector families in a shift comparison is essential.

## 3. Dispersion of the raw closure slot

Work initially in the full uncoloured table. A key on $U$ is a uniform ordered triple on that part. Follow the three matching steps through its letters from a uniform input on another part. Close the path by the unique fourth letter on $U$. Two independent starts with the same key give a pair of outputs. Imposing the chosen colour on all eight slots gives exactly the raw measure of mass $M_0\ge2^{-8}$ at density half, by the rectangle inequality. Thus the uncoloured law dominates that measure.

The two outputs have the same clock, the sum of the three key clocks. In either rectangle let the two other parts' clocks be $r,r+a$ and $l,l+d$ with $r+l$ fixed by the first key clock. The increments $a,d$ are the respective sums of two consecutive key clocks, so are independent uniform as the key varies. The output slot is the sum of the three key slots plus the mixed difference of $y^3z$ on these four corners, by (2). Given the key, the free starting clock is uniform and determines both $r,l$. Either orientation gives the same argument by exchanging the two axes and the increments. For clarity write $\Delta_a f(u)=f(u+a)+f(u)$ and $P_a(u)=a u^2+a^2 u+a^3$.

* On a key in $X$ the other axes are $(y,z)$. The mixed difference with increments $a,d$ is $dP_a(y)$. Unless $ad=0$ it is at most two-to-one in $y$.
* On a key in $Z$ take $(y,x)$ and use $y^3z=y^4+y^3x$. The mixed difference is again $dP_a(y)$.
* On a key in $Y$ take $(x,z)$, so the function is $(x+z)^3z$. The difference in $x$ is $zP_a(x+z)$. Taking the difference in $z$ gives
$$
                  dP_a(x+z)+(z+d)(ad^2+a^2d).
$$
  The initial $x+z$ is fixed, so the expression is bijective in $z$ unless $ad(a+d)=0$.

Thus outside key mass at most $3/q$ the closing slot has conditional atoms at most $2/q$. On every part
$$
              \Pr(s_U=s'_U)\le 5/q.                               \tag{6}
$$
In particular the uncoloured probability of identical output vertices is at most $5/q$.

## 4. A cancellation on each pair of pages

Sum (4) separately in each vector family over the four edges of one page. On the other two parts the two vertices of each part are used twice. This expresses each output vector as the sum of its three key vectors, plus a constant vector and at most four coordinate vectors. Thus for two outputs on $U$ in one colour we have
$$
       v'_{UV}+v_{UV}=d_V\mathbf 1+e_V,\qquad
       |\operatorname{supp}e_V|\le8,\qquad
                         d_X+d_Y+d_Z=0.                          \tag{7}
$$
Here $e_V$ denotes a sparse vector, possibly zero. The last identity follows from (5) on all eight entries of that colour. This holds pointwise on the actual coloured support. It need not hold on an unrestricted pair of pages.

Take $U=X$ and complete the first endpoint with a fresh uniform vertex on either of the other parts, calling the resulting full entry $(X,Y,Z)$ for this calculation. Require it to be in the chosen colour. For the second endpoint $X'$ the address $i'_X=s'_X+y$ is the same in both pair readings with $Y$ and $Z$, since the endpoint clocks agree. Also $i_Y,i_Z$ are unchanged. Add the two new readings from (3). Their sum is
$$
 \begin{split}
  &v'_{XY}(i_Y)+v_{YX}(i'_X)+v'_{XX}(i'_X)
                  +v_{ZX}(i'_X)+v'_{XZ}(i_Z)+v_{ZZ}(i_Z)\\
  &\hspace{8mm}=1+[s_X=s'_X]+e_X(i'_X)+e_Y(i_Y)+e_Z(i_Z).           \tag{8}
 \end{split}
$$
In fact the three unprimed terms in family $X$ after (7) give $D_X+[i_X=i'_X]$ by (4). The remaining original bits sum to $D_X+1$ and the three constants cancel by (7). The other two parts work by cycling (3)–(5). This does not require cyclic symmetry of (2).

Conditional on the endpoint pair and a fixed representation (7), the probability of one of these three address errors is at most $24/q$ **before any colour test on the fresh vertex**. The first address is uniform from the fresh clock. At either other address use the uniform fresh slot, which enters the completed slot with coefficient one by (2) given the clocks. No independence of the three addresses is needed. By (6), if both new readings have the prescribed colour, the total mass is at most
$$
                           S_0(X)\le29/q.                          \tag{9}
$$
For the independent error $\eta$, draw independent raw pairs of rows and columns. In the $XY$ reading the diagonal term cancels, since the column clocks agree. The change in $v_{XY}$ contributes only its sparse part evaluated at the two $Y$ addresses, and likewise for $v_{YX}$. Given one pair, either endpoint marginal of the other is bounded by the uniform law, so each evaluation costs at most $8/q$. This gives $\eta\le32/q$.

## 5. Genuine weighted hits and the scale of the information

Take the experiment $\Pi$ of [shared pin §1](shared-pin.md), with two outputs on $Y$ using the very same key and the same open path. It already requires both actual owners through the pivot $Z$. Conditional on the original key and open path the outputs are independent subprobabilities. The one-draw total has mean at least $2^{-8}$. Splitting into $q$ classes by $s_Y$, Cauchy in the classes and then in the original conditioning gives $\Pi$-mass at least $2^{-16}/q$ on equal slots.

On this event (8) makes the two shifted readings equal outside its error set. One reading is already occupied by the second owner, hence both are occupied. Exchange the endpoints to obtain the other cross. The two error costs on the equal-slot event sum to at most
$$
                          2(24/q)(5/q).
$$
Indeed the projection onto the two endpoints and the pivot is dominated by the raw pair law times a uniform pivot, by path injectivity. Apply (8) in both orders at a fixed pair and use (6). In particular this is a relative saving on the equal-slot test. By the same projection bound the remaining hit mass is bounded above by $H_*$, giving
$$
                 2^{-16}/q-O(q^{-2})\le H_*\le H_B\le S_0(Y).
                                                                    \tag{10}
$$

To remove repeats, append $l$ independent copies of just the scalar table (2) without any binary vectors. Use the direct product and keep colour on the principal table. All raw costs and the above projection argument persist by fullness of the extra factors. The order is
$$
                        n=q^{2+2l}2^{3q}.
$$
Each extra factor pays at most $5/q$ for identical outputs by (6). Since the same bound holds on the principal factor, $K/n\le(5/q)^{l+1}$. Choose fixed $l>\max(1,b)$ to make repeats $o(1/q)$ and to get the claimed cube bound.

At a fixed first endpoint the number of partners is at most
$$
                    q^{l+1}\left(2(1+q)^8\right)^3
$$
by the common clocks and (7). Hence the support is polynomial per row in $q$, giving $\log r_X\sim\log K\sim\log n$ by Cauchy on the raw pair law of mass at least $2^{-8}$ and $r_X\le K\le n$. Its normalized marginal atoms are at most $256/n$, so $I_X\sim\log_2 n$ by the same conditional support bound. Finally the weighted information test [shared pin (5)](shared-pin.md) gives $\eta\gg1/q$ since $H_*\to0$. Together with (9)–(10) and the upper bound on $\eta$ this proves (1). All endpoint diagonal costs are bounded by $O(K/n)$ by substochasticity. In fact $\log_2 K=3q+O_l(\log q)$.

## 6. Matching transports, including survival conditioning

Let $M_j$ be the mass of pairs surviving $j$ simultaneous transports through fresh matching letters, on a prescribed sequence of parts. Write $S_j$ for the final one-shift success in this experiment, in the unconditioned denominator. Scale each new step by two including the final test, to pay for the first endpoint's survival. The following holds uniformly in all prescribed paths, with the extra scalar factors as in §5:
$$
 \begin{split}
     2^{j+1} S_j &\ll 1/q \quad(j\ge0),\\
     2^{j+1} S_j &\asymp_C 1/q,\qquad
     2^j M_j\asymp_C 2^{-j}+1/q \quad(0\le j\le Cq).
 \end{split}                                                     \tag{11}
$$
In particular for $2^j/q\to\infty$ with $j=O(q)$, the conditional probability $2S_j/M_j$ tends to one. The scaled *unconditional* success still tends to zero.

Under any simultaneous matching the common clock persists and the difference of the two slots is unchanged by (2). Given different slots, the two matching colours are independent and fair, even given the fresh clocks and slots. For a source $X$ each colour reads a bit in the $X$ vector of the fresh letter at one of two different addresses, and no other term of those two readings uses this vector. Thus this class has exactly $2^{-j}$ times its initial mass on the scaled law. Its total scaled mass is at most $2^{-j}$. The shifted comparison (7) persists with support at most $8+2j$ per family. Indeed the matching letter cancels in (4), and the two colours are equal, preserving the parity of the three constants by (5). By (8) the final scaled success here is at most $6(8+2j)2^{-j}/q$. Equal slots already cost at most $5/q$, and the scaled moves are substochastic by regularity. This gives both upper bounds.

There is a useful exact update at equal slots. Keep the representation (7) as part of the record. For a source $X$ call the pair good when $d_Z=0$, so $d_X=d_Y=g$ for some bit $g$. Apply the same convention cyclically at other sources. Initially equal slots and good masks occur on mass at least $2^{-8}/(2q)$. At a fixed key split the page law by slot and by the sum of the four $D_Z$ bits in the page. Equal classes give the required pairs. Apply Cauchy over the $2q$ classes and then over the key. Bad equal-slot pairs can still be counted in the upper bound.

In the equal-slot class the sparse vectors are unchanged by every simultaneous transport, since all three addresses agree for the two completions. Call a step clean when the addresses avoid their three sparse supports. At any history the loss from the other steps in scaled measure is at most $48/q$. At a clean step both shifted pair readings differ from the first colour by the **same** bit $d_Z$ at source $X$, since the changes in the readings are $d_X+d_Y$ and $d_Z$. Thus a bad pair can survive a transport only at an unclean step. For a good pair the colours agree and the final shift succeeds whenever the first entry has the chosen colour. If the matching letter is on $Y$, the output on $Z$ changes in active positions by $(g,0,g)$ in order $X,Y,Z$, by (3). For a matching letter on $Z$, the output on $Y$ changes by $(0,g,g)$. These are the new constants, since the sparse supports avoid the addresses. Both pairs are good in their new parts. This proves persistence on clean paths.

Consequently up to $j\le Cq$ a scaled mass at least $2^{-8}(1-48/q)^{j+1}/(2q)$ survives through a successful shift for large $q$. For $M_j$ add the different-slot contribution $(M_0-O(1/q))2^{-j}$. This proves (11). Further, for $j\ge1$ any bad equal-slot survivors have scaled mass $O(q^{-2})$ by the last-step error against the equal-slot bound. The next unclean loss there is also $O(q^{-2})$. Hence
$$
             0\le 2^j M_j-2^{j+1}S_j\le 2^{-j}+O(q^{-2}) ,
$$
which proves the conditional assertion. Repeats through any length have scaled mass $O(K/n)$ by injectivity and may be removed from all these conclusions.

## 7. Unrestricted genuine hits

Fix any pivot part, named $Z$ after cyclic relabelling. In the full table take a uniform $Z$ vertex, two independent $X$ vertices, and solve for their matched $Y$ vertices. Write $x_1,x_2$ for the two $X$ clocks, $y_1,y_2$ for the $Y$ clocks and $d=x_1+x_2=y_1+y_2$. The matched $X$ addresses are $i_1,i_2$, independent uniform given the clocks. The cross between $X_a,Y_b$ with $a\ne b$ has $X$ address $i_a+d$. With probability $1-O(1/q)$ the four addresses $i_1,i_2,i_1+d,i_2+d$ are distinct. Also $d\ne0$ there.

Condition on all clocks and slots, the pivot vectors, all input $X$ vectors in the families $Y,Z$, and the two input diagonal vectors at $i_1,i_2$ only. The original two colours and all matched active bits and constants (4) are fixed. At the cross $X_a,Y_b$ the reading in (3) uses the bit
$$
                    v^{(a)}_{XX}(i_a+d)+v^{(b)}_{YX}(i_a+d).
$$
By (4) the second term is the other input's diagonal bit at this coordinate plus known data. The remaining cross term uses family $Y$, also known. Thus the two cross colours are independent fair given the conditioning. The original two colours themselves were independent fair given just the pivot and scalar data. Hence each colour occurs on all four positions with probability $1/16+O(1/q)$.

The two cross labels both have clock $z+d$, different from the pivot. To ensure they are distinct use one of the ignored scalar factors. In that factor the two new slots differ by the mixed difference of $y^3z$ on the $X,Y$ rectangle of increments $d,d$, using the clocks of that factor. Returning to the original names in §3, the mixed difference for every choice of pivot is $dP_d(y)$ at the first corner, with $y$ the original $Y$ clock there. The additional term at a $Y$ pivot vanishes for equal increments. The increment and this clock are independent uniform since the first matched clock triple is uniform and the second input clock is fresh. Except on probability at most $3/q$ this is nonzero. Thus the ordered successes on exactly seven vertices have count $(1/16+O(1/q))n^3$ per colour in every pivot orientation. Only a bounded number of such orders can yield the same four-set.

## 8. Checks and further consequences

[DATA] [Component checks](check_clock_stars.py) exhaust all 65,536 full cells at $q=2$ with Latin inversion on all axes and regularity, test every starting clock for 11,776 generic keys through $q=16$, and check (8) on 8,331 comparisons from 300 same-colour pairs and 1,316 successful transports at $q=32$. There are 451 clean equal-slot cases and 41 direct checks of the good-constant update. The tests do not certify an asymptotic probability.

The same example has small seven-slot and shifted fifteen-slot tests, and a sharp change in positive certificate density at seventeen for the spherical diagrams, by [clock diagrams](clock-diagrams.md). The parallel [letter clock](../letter-clock.md) note independently checks the scalar dispersion and the cancellation mechanism and gives a different compression. It uses a common mask on all three families. The diagram calculation here refers to the original separate masks (4).
