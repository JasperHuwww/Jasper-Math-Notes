# Two unequal long parts in the thin-table problem

[PROOF, provisional hand proof] This extends [thin tables §§1–5](thin-tables.md) to arbitrary aspect ratios. The new point is a simultaneous coupling of the two integer degree roundings. The construction still needs large replication of both long parts.

## 1. Sharp region

Let the part sizes be $a,b,c$ on $X,Y,Z$ and let the number of entries be $M>0$. Use $Q_Y^\circ,Q_Z^\circ$ for ordered occupied crossings at those pivots, excluding repetitions. Put
$$
      u=M/b,\qquad v=M/c,\qquad
      D(t)=(2j+1)t-j(j+1)\quad(j=\lfloor t\rfloor),\qquad
      A(t)=D(t)/t .
$$
Thus $D$ interpolates the integer squares and $A(t)=1$ on $(0,1]$. Then
$$
 \begin{split}
 Q_Y^\circ/M &\ge (A(u)+2A(v)-2a-1)_+,\\
 Q_Z^\circ/M &\ge (2A(u)+A(v)-2a-1)_+.                        \tag{1}
 \end{split}
$$
For **every** $1\le a\in\mathbb Z$, $b,c,M$ positive integers with $u,v\le a$, there is an integer $l\le\exp(O(a))$ such that at sizes $(a,lb,lc)$ with $lM$ entries equality holds in both inequalities and $Q_X^\circ=0$. One multiplier depending only on $a$ is not asserted. All further multiples of $l$ work too.

In particular the exact zero-witness region up to this replication is
$$
          A(u)+A(v)+\max(A(u),A(v))\le2a+1.                     \tag{2}
$$
For $a$ growing, write $p=M/(ab),q=M/(ac)$. The limiting region irrespective of the sizes allowed for the long parts is $p,q\ge0$, $p+q+\max(p,q)\le2$. Indeed $0\le A(t)-t\le1$ and one can approximate interior points by rationals, then approach the boundary. This does not describe the attainable region when all three parts must be comparable.

## 2. Lower bounds

Regard the entries as edges $yz$ properly labelled by $x$. At $y$ with label set $S$, $s=|S|$, draw an arrow $i\to j$ for distinct $i,j\in S$ if the other endpoint of port $i$ has label $j$ too. If the opposite degree at $i$ is $t_i$, the number of outgoing arrows is at least
$$
                    L_i=(s+t_i-a-1)_+ .                          \tag{3}
$$
The ordered count of reciprocal pairs is at least $2\sum_i L_i-s(s-1)$, hence at least $\sum_i(s+2t_i-2a-1)$. Sum over $y$. The endpoint degree sums over edges are $\sum_y d_y^2\ge bD(u)$ and $\sum_z d_z^2\ge cD(v)$ by integer convexity. This proves (1), including its reversed version.

## 3. Coupling the endpoints

Take counts of vertices of degrees $\lfloor u\rfloor,\lceil u\rceil$ giving mean $u$ on $Y$ and the analogous degrees for $v$ on $Z$. Isolated vertices stay isolated. Each list of **ports** has length $M$. Match the increasing list of endpoint degrees on $Y$ against the decreasing list on $Z$, retaining only the resulting counts $m_{st}$ of ordered degree pairs.

At any one degree $s>0$ on $Y$, divide the ports of each opposite type as evenly as possible among its vertices. Equivalently assign to each vertex one of the two adjacent integer counts of the higher opposite type, with the required total. Do this independently on $Z$ as well. If the opposite degree is constant there is just one type. We claim
$$
  \sum_{y}\left(2\sum_{i\text{ at }y}L_i-d_y(d_y-1)\right)_+
                       = M(A(u)+2A(v)-2a-1)_+.                  \tag{4}
$$
The same claim holds on $Z$ for this same coupling.

For the proof put $w(s,t)=s+2t-2a-1$. At a single vertex of size $s$, if any raw $s+t_i-a-1$ is negative then all are nonpositive since the $t_i$ differ by at most one. Both the positive part in (4) and the positive part of the sum of $w$ vanish there. Otherwise these two positive parts are identical by expansion.

We need to show all the vertex sums of $w$ have a common weak sign. In a fixed degree class the only case of mixed strict signs on its ports is $-1,1$. This requires $s$ even by parity. The balanced division above puts all vertex sums on the same side of zero since the transition count $s/2$ is integral. This settles the case of one positive row degree. If there is one opposite degree, successive values of $w$ differ by just one, so there is no sign crossing.

With two degrees on each port list the matrix of $w$ in increasing order is
$$
                   \begin{pmatrix}d&d+2\\d+1&d+3\end{pmatrix}.
$$
Only $d=-1,-2$ need consideration. At $d=-1$ the higher row has entries $0,2$. If the $2$ occurs, the $-1$ cannot occur by opposite sorting. If it does not, just the lower row needs balancing. At $d=-2$ the lower row has entries $-2,0$. If the $-2$ occurs the $1$ cannot occur. Otherwise just the higher row needs balancing. This proves (4) since the sum of all raw $w$ is the claimed expression before taking positive parts. Opposite sorting is unchanged when exchanging endpoints, proving the simultaneous assertion.

## 4. Local directed graphs and gluing

For each size $s$ and its prescribed multiset of opposite degrees, the desired outdegrees (3) differ by at most one. If their total is at most $\binom{s}{2}$ realize them by a directed subgraph of a regular or near-regular tournament. Indeed for odd $s$ all demands are at most $(s-1)/2$ unless the mean exceeds it. For even $s$ those needing $s/2$ can be assigned to the high half, and there are at most $s/2$ such demands. All others fit the low degree. Take subsets of the available outgoing arrows. For total above $\binom{s}{2}$ do this with the missing degrees $s-1-L_i$ and complement among directed pairs. In either case the ordered reciprocal count equals the positive part in (4).

Choose each active $s$-set $S\subseteq X$ equally often. For port $i$ requiring size $t$ let $T$ consist of $i$, its outgoing neighbours and $t-1-L_i$ points outside $S$. This last number is available by (3). Thus $T$ is the desired opposite active set. Symmetrize so each port type $(S,i,T)$ is equally frequent among those with the same $s,t$ and $|S\cap T|=\max(1,s+t-a)$, $i\in S\cap T$. Full permutations suffice without a size bound. The support rule is symmetric and the total numbers on the two sides are equal by the common coupling. Clearing denominators and matching reversed port types gives a labelled bipartite multigraph. Each vertex sees precisely its own prescribed arrows, with each label at most once.

Apply the shift lift of [thin tables §4](thin-tables.md) to make the graph simple and free of four-cycles. Explicitly label by $0,\ldots,a-1$, put $b_i=i+2ai^2$, and lift edge $i$ from copy $r$ to $r+b_i$ modulo $8a^3+1$. Parallel edges separate, and a four-cycle requires equal sums of opposite pairs of shifts. The ordinary sums and sums of squares must agree, forcing equal label multisets in the opposite pairs, impossible with consecutive labels distinct. The graph therefore gives a partial Latin table with $Q_X^\circ=0$ and no Pasches. The two other counts per edge are preserved. In particular (2) follows by the tripartite witness classification in thin tables §2.

## 5. Replication bound

Here are details avoiding the factorial cost of full symmetrization. At a fixed vertex profile, use the regular or near-regular tournament multiset of thin tables §5 of length $\exp(O(s))$. At each vertex its outgoing set is uniform conditional on its size, and the number of appearances in the high half is independent of the vertex. Work with the demands for the subgraph, either arrows or misses, as in §4.

Assign the two possible opposite sizes uniformly with the required multiplicities, except that if some demand requires the high half, assign that type to a uniform subset of that half of the required size. In this exception only one of the types can require the high half by the mean bound. The probability for one port to be assigned either type depends at most on its initial degree. Choose a uniform subset of the prescribed size from each available out-set. A common list index for all vertices of the same initial degree and assigned type suffices since only single-port marginals are needed. There are at most four such groups. Thus this step and the type assignment cost a product of boundedly many binomial coefficients at most $2^s$ each. At a fixed port, conditional on its assigned type, the chosen set is uniform among sets of the required size by the conditional outgoing-set property. Taking complements when required preserves uniformity.

Finally take the external subsets uniformly, independently of these readings, again using just one common index per size. Including the choice of $S$, this multiset has length $\exp(O(a))$ and has exactly the required individual marginals. On each side there are at most four nonempty profiles (two sizes, two balanced roundings per size). Replicate the entire input by the product of their list lengths and the polynomial shift modulus. Isolated vertices need no additional choices. This proves §1.
