# Three simultaneous tests on the same pair of matching edges

[PROOF, provisional hand deduction] This concerns partial $S(4,5,n)$ systems. It quantifies one obstruction to improving the local [six-colour rate](joint-rate-five.md). At a full five-block simplex $m=5,A=10,Z_*=0$. Thus any uniform use of [request forest (8)](request-forest.md) alone needs $\rho\ge20/(25-\theta)\ge4/5$. Seven colours by that density argument would need $\rho<5/7$. A new ingredient must constrain components jointly or pay for these components differently. This is a limitation of that sufficient test.

## 1. The square identity

Let $F$ consist of the covered four-sets, and call an angle good if its entire angle component consists of the ten angles of the five owners of a proper simplex, with five distinct private points. Let $B$ be the number of **unordered** other angles. No tightness assumption on the latter components is made.

For each triple $T$, the pairs $E\setminus T$ over its $d_T$ blocks form a matching $M_T$. For distinct such blocks $E,G$ and $u\in T$, form the binary square
$$
     L_u(x,y)=\mathbf 1\{(T\setminus\{u\})\cup\{x,y\}\in F\},
     \qquad x\in E\setminus T,\quad y\in G\setminus T .
$$
On every good angle the **three squares coincide and have exactly one 1**. Indeed $W=T\cup\{x,y\}$ has two covered faces, with owners $E,G$. It cannot be an internal block. If one of the three remaining faces is covered, the three owners are distinct and all their angles link through the omitted points. They therefore lie in this very component. The vertices repeated among these three owners recover $W$, which must be the component's simplex. Conversely that simplex chooses one letter of each pair and supplies all the remaining faces. Thus over *all* triples and unordered matching-edge pairs at most $B$ simultaneous tests fail. Counting only pairwise discrepancies between the three masks would miss failures of the single-entry condition.

On the vertices covered by $M_T$, define $X_T(x,y)$ for distinct vertices to be the indicator that all faces of $Txy$ are covered, and set the diagonal to zero. This graph contains the entire matching. Between two matching edges it is the entrywise product of the three squares. In particular for all good pairs it is given by any of the three compressed shadow graphs separately, with the same unique cell.

## 2. A finite incidence calculation

For a block $E$ and $v\in E$ let $c(E,v)$ count proper simplices containing the four-set $E\setminus\{v\}$, with no restriction on the component. On the matching edge $\{x,y\}=E\setminus T$ the two endpoint degrees of $X_T$ are exactly $1+c(E,y),1+c(E,x)$. The one counts the internal block. Each other completion uses a point of the matching support since its face extending $T$ is covered. With $q(E,G)$ the sum of the four entries of the product square,
$$
 c(E,x)+c(E,y)-(d_T-1)=\sum_{G\ne E:\,T\subset G}(q(E,G)-1).
$$
Hence, writing $b_{xy}=d_{E\setminus\{x,y\}}-1$ separately in each $E$,
$$
  \sum_E\sum_{\{x,y\}\subset E}
        |c(E,x)+c(E,y)-b_{xy}|\le6B.                                  \tag{1}
$$
In fact every bad angle enters in two orientations with absolute error at most three. Set
$$
       \widehat c(E,x)=\frac13\sum_{y\in E\setminus\{x\}} b_{xy}
                    -\frac1{12}\sum_{\{y,z\}\subset E} b_{yz}.
$$
With $b_{xy}$ replaced by $c(E,x)+c(E,y)$ this recovers $c(E,x)$ exactly. Each pair error has absolute coefficient $1/4$ at its two incident letters and $1/12$ at the other three. Consequently
$$
                  \sum_{E,x}|c(E,x)-\widehat c(E,x)|\le 9B/2.         \tag{2}
$$
This uses the actual matching pairs in the five different rows of a block. For example, even with no degree regularity input, the sum of negative parts of the estimated counts is at most $9B/2$.

## 3. Consequence at the older six-block threshold

Assume the hypotheses of [full angle §§1–3](full-angle.md) with $t=4,r=5,k=6$. In particular assume $N_6=o(n^5)$ and $d\ge4/25-o(1)$. The conclusions there give $B=o(n^5)$ and $d_T=2n/25+o(n)$ in root mean square, with $d_T$ counting blocks. Indeed the full components are simplices since the other full family has size at most four. The $L^1$ error of the triple degrees summed over incident blocks is $o(n^5)$ by $d_T\le n/2$. By (2),
$$
               \sum_{E,x}|c(E,x)-n/25|=o(n^5).
$$
Thus the graphs $X_T$ have order $4n/25+o(n)$ and degrees $n/25+o(n)$ in the averaged sense. For all but $o(n^3)$ triples, deleting $o(n)$ exceptional vertices gives these degree estimates uniformly, by Markov with slow thresholds, deleting whole matching pairs. Also the mean number of common neighbours of the two endpoints of a matching edge is $o(n)$, since each common neighbour needs a bad angle and each such angle supplies at most four ordered incidences. Equivalently almost every matching edge has $o(n)$ common neighbours. These conclusions use both the component hypothesis and regularity. Neither follows here for $d=1/7$ under an arbitrary large-target witness deficit. There is no contradiction from the square condition alone.

[Direct check](check_simplex_squares.py) uses 122 partial systems, 2,321 blocks, 30 good and 8,046 other angles. It includes a simplex and two proper simplices sharing a single angle. The latter shows why the product sum on other angles need not be at most one. All component counts, three-square tests, completion errors and inversion bounds are computed directly.

