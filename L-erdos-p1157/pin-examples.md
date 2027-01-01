# Two limits of the averaged matching test

[PROOF, provisional hand proof] We use the notation of [pin fourth](pin-fourth.md). The first example separates the two hypotheses on the same pair of transitions. The second shows that the logarithm is needed in the conclusion localized to the support of $B+B^2$.

## 1. No common mass for the averaged pair, even at arbitrary positive powers

Let $r=2^b$ tend to infinity and $E=\mathbb F_r$. Take $n=r^3$, with points
$$
       x=(i,v_0,v_1),\qquad y=(j_0,j_1,w)
$$
over $E$. Use any fixed binary basis of $E$. Put $B$ uniform within the $k=r^2$ classes $j=(j_0,j_1)$, and use the label
$$
       z=(i+j_0,\ v_0+w,\ v_1+j_0 v_0+j_1).
$$
Given $x,z$ one solves for $j_0,w,j_1$ in this order. Given $y,z$ one solves for $i,v_0,v_1$. This gives a full Latin table. Retain the positive sign of
$$
      f(x,y)=(-1)^{i\cdot w+v_0\cdot j_0+v_1\cdot j_1},
$$
where the dots are binary coordinate pairings. Thus $d=(1+1/n)/2$, and the shadow is cut-uniform about half up to $O(n^{-1/2})$ by orthogonality of the sign rows. In a common matching and column class the two rows have the same $i$. For any other class the relative sign of these two rows is constant through that class. Consequently $\eta=0$ in (1), and the new test supplies $\Omega(n^3/k)$ actual same-class hits.

Compute the averaged $A$ first on the full board as $A_0$. At fixed $x$, choosing $z$ uniformly is equivalent to choosing a uniform column, then changing $w$ by an independent uniform increment $u$. The row increment is $(0,u,j_0u)$. The diagonal mass is $1/r$ and every off-diagonal atom is at most $1/r^2$. The actual $A$ is entrywise bounded by $A_0$. For every $a\ge1$ each atom of $A^a$ is at most $1/r$ and each off-diagonal atom at most $2/r^2$. Indeed these bounds follow for $A_0^a$ from its stochasticity and, for $a\ge2$, splitting the final convolution at zero increment. At any positive power $B^b=B$. For each matched arm there are at most $r$ arms in its column class. The sum of the minima of $A^a$ and $B^b$ on this row of the matching is at most $3/r$. Hence the hypothesis of [transported fourth §3](transported-fourth.md) fails for this particular pair even allowing arbitrary power lengths. The estimate does not exclude other choices of transitions for that test.

## 2. Optimal logarithmic order for the localized hits

For any positive function $g(k)=o(\log k)$ there are partial Latin tables of density $1/2$ and partitions into $k=o(n)$ equal classes with
$$
          k\longrightarrow\infty,\qquad
          \eta\, g(k)\longrightarrow0,\qquad
          q_B=o(n^3/k).                                           \tag{1}
$$
Thus the factor $\log(2+k)$ in the sufficient test for the order $n^3/k$ of the **same-class** hit count cannot be replaced by such a function uniformly. This says nothing against a bound on all hits regardless of class.

Use a partial Latin table $T_0$ of order $h$ on three copies of $H=\mathbb Z/h$ with density $1/2$. Let $q_0$ be its ordered distinct hit count at the output pivot. One may take $h\to\infty$ with $q_0/h^3\to0$ by [three stars §§1–3](three-stars.md), relabelling the parts bijectively. Only the last ratio at one pivot is used.

For an integer $m\ge2$, take the three parts of order $n=m h^m$ given by
$$
              x=(i,v),\quad y=(j,w),\quad z=(s,u)
       \quad\text{in } (\mathbb Z/m)\times H^m.
$$
The vector coordinates are indexed by $\mathbb Z/m$. Use
$$
             s=i+j,\qquad u_l=v_l+w_l\ \ (l\ne j),\qquad
             (v_j,w_j,u_j)\in T_0 .
$$
Each pair fixes $i,j,s$ and has at most one completion by the coordinate rules. The density is that of $T_0$. Partition columns by $(j,w_{\ne j})$, so $k=m h^{m-1}$, and $B$ refreshes just $w_j$. At a fixed $z$ the two rows in a step of this partition agree off coordinate $j$ and have the same $i$. Their shadow signs agree identically on every column of first index other than $j$. Thus the independent query can incur an error only with probability $1/m$ and $\eta\le1/m$.

For a fixed $j$, the freely chosen variables of a same-class hit outside the active coordinate are $s,w_{\ne j},u_{\ne j}$. The pair of different columns in that class and the occupied crosses are exactly an ordered distinct hit of $T_0$ at the remaining coordinate. Consequently
$$
               q_B=m^2h^{2(m-1)}q_0,\qquad
               kq_B/n^3=q_0/h^3 .                                 \tag{2}
$$
Take $h$ through the sequence above. For each fixed $h$ choose $m$ as large as needed, tending to infinity so that $g(m h^{m-1})/m\le1/h$. This is possible since $\log(m h^{m-1})/m\to\log h$ as $m\to\infty$ at fixed $h$. Then (1) follows with $k/n=1/h$.

At any fixed $h$ giving a nonzero inner independent error the error on the larger table is exactly that inner error divided by $m$. The endpoint law has the same uniform first index at both ends, and the two vectors agree outside at most one coordinate. The marginal of either vector divided by uniform is at most $1/\alpha\le4$. Hence $I\ge\log_2 n-2-\log_2(1+m(h-1))$ by the conditional support bound. These observations locate the information loss on genuine Latin matchings.
