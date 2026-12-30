# Two-step paths with a third occupied corner

[PROOF, provisional hand proof] We work in a dense partial Latin table $U$ on $X,Y,Z$ of order $n$, inside $E$ with $\min(C_X,C_Y,C_Z)=o(n^3)$. A fixed colouring of cells is harmless by first passing to a dense colour class. We use the notation of [correlated six](correlated-six.md). There are two separate conclusions. The first is unconditional in this setting. The growing number of paths at a common pair of endpoints in the second uses $K_3(X,Z;Y)=o(1)$.

## 1. The configuration

Take four vertices $c,d\in X$, $r,s\in Y$. Keep any subset of the three cells
$$
                 (c,r,h),\quad (d,s,j),\quad (d,r,l).             \tag{1}
$$
Attach $k$ lists of the following five cells, where the fifth is optional independently in each list,
$$
      (u,r,x),\quad (c,v,x),\quad (u,s,y),\quad (d,v,y),
                               \quad (w,r,y).                      \tag{2}
$$
All $u,v,x,y,w$ are private to the list, and all variables are distinct within parts except for the indicated reuses. Use only the variables occurring in retained cells. For $k\ge1$ this gives $e=4k+i+j'$ cells on exactly $e+4$ vertices, where $0\le i\le3$ counts the retained cells of (1) and $0\le j'\le k$ counts the fifth cells.

* For $k=1$ the full pattern and each indicated subpattern occur in $\Omega(n^4)$ different sets inside $U$. In particular this covers $4\le e\le8$.
* Assume now $K_3(X,Z;Y)=o(1)$ and work along a subsequence of fixed-mode convergence as in correlated six. Put $J=1+j_U(\kappa)$ for a sufficiently small fixed $\kappa>0$. For fixed $k$ the count for **each** pattern is
$$
                              \Omega_k(n^4 J^{k-1}).               \tag{3}
$$
The rank $J$ diverges. In particular at every fixed $e\ge8$ there are $\omega(n^4)$ different $e$-sets on exactly $e+4$ vertices in this branch, taking $k=\lfloor e/4\rfloor$. The little-omega assertion holds on the original sequence by extraction. There are also common roots supporting a growing number of disjoint lists away from the four root vertices and their three cells.

Here the superscript on $K_3$ specifies the probe as in correlated six. The occupied positions $(c,r),(d,s)$ can be required to have a fixed positive surplus of common probes over the compact contribution there. This is an assertion about the ambient table. The other cells, including the third corner, belong to $U$.

## 2. A consequence of retaining both faces

Choose a dense $D_0\subset U$ by [complete links §2](complete-links.md), so that the sum of its own two-step counts over distinct occupied positions of equal symbol is $o(n^4)$. Use only $D_0$ throughout the construction. Write $M_x$ for its partial matching and $V_x(u,v)=(M_x^{-1}v,M_xu)$.

Use the transitive triples of [binary six §§2–3](binary-six.md), or under the reversal hypothesis the negative transitive triples of [correlated six §§2–3](correlated-six.md). With $a,v$ held fixed the original triangles have vertices $x,u,r$ with $r=M_x u$, the rows $M_x^{-1}v,u,a$ distinct, and the three occupied images under $V_x$ of
$$
                           (u,v),\quad (a,v),\quad (a,r).
$$
Use the graph consisting of their three projections, including any selection into coordinate bins in the correlation argument. Triangle removal supplies $\Omega(n^5)$ tuples $a,v,y,u,r$ summed over $a,v$, with all three faces present. The $u,r$ face recovers $x$. We may take $x\ne y$ since equality costs $O(n^4)$. In the correlation version retain (6) of correlated six at all three slots. Only the **first slot** will now be used. No choice of a light slot is made.

Write
$$
                c=M_x^{-1}v,\qquad d=M_y^{-1}v,\qquad
                s=M_y u,\qquad w=M_y^{-1}r.
$$
The original $x$ triangle supplies $(c,r,h)$ and the first two arms of (2). The face $y,u$ belongs to the original triangle $y,u,s$, supplying $(d,s,j)$ and the next two arms. The face $y,r$ belongs to the original triangle $y,w,r$. Its **first** occupied image is $(d,r)$, supplying $(d,r,l)$, and its real diagonal supplies $(w,r,y)$. This last use of the face is stronger than retaining the third slot mark at $(a,r)$. For clarity, $(a,r)$ itself would only ensure occupation of $(w,M_y a)$ as an image.

The path $u,v,x,y$ leaves only the choice of $a$. Hence $\Omega(n^4)$ different paths remain. The rows $c,d,u$ are distinct by the first two triangles and $x\ne y$, and so are the columns $r,s,v$. Necessarily $w\ne u,d$. We have $w=c$ precisely if $h=y$, which costs $O(n^3)$ paths by prescribing $u,v,x$. Likewise $j=x$ costs $O(n^3)$. The symbols $h=x$ and $j=y$ are impossible. The third symbol $l$ differs from $x,y,h,j$ by the Latin property at $r,d$. Finally $h=j$ costs $o(n^4)$ by the initial choice of $D_0$. This last estimate uses both arms of each move in $D_0$. It avoids any need to place an upper bound on the ambient multiplicity at this particular slot. This proves the first assertion by bounded descriptions.

## 3. Multiplicity and the count

In the second assertion the two endpoints have $C\ge\gamma^2/2$ by the retained comparison. Apply [correlated six (2)](correlated-six.md) to retain the surplus over $B$ up to a fixed factor. In the estimate (7) there use the occupied rows of **$U$**, which contain all our endpoints. The restricted two-step law here is dominated by that in $U$, so the contribution where $|C_0|\ge\gamma^2/4$ is at most $4\kappa/\gamma^2$ in $n^4$ units. The number of endpoint pairs with $|C_1|\ge\gamma^2/4$ is at most $16n^4/(\gamma^4 J)$. Thus pairs carrying fewer than $\eta J$ paths **of our selected family** cost at most $16\eta/\gamma^4$ more in these units. Choose $\kappa$ and then $\eta$ sufficiently small. A positive mass remains with at least $\eta J$ paths per pair. All the quantities tested in this last step are functions of the endpoint pair.

At a fixed pair of endpoints, each one of $u,v,x,y,w$ specifies the entire list. For instance $u$ gives $x,y$ at columns $r,s$, while $v$ gives them at rows $c,d$. A specified $x$ or $y$ gives both $u$ and $v$, and $w$ determines $y$ at column $r$. Each chosen list therefore excludes at most nine others including itself by the two row roles, one column role and two symbol roles. In particular even across the two different letter roles the exclusion has bounded cost. Starting with any retained path we have at least
$$
             \prod_{a=1}^{k-1}(\eta J-9a)_+
$$
ordered choices of the other $k-1$ lists. This holds before discarding optional cells. The retained first four arms in each list determine its omitted fifth cell, and the root vertices determine every omitted cell of (1). Thus a set of $e$ cells has at most $e!$ descriptions for a fixed choice of the optional roles. This proves (3). For $1\le k\le\eta J/18$ the same argument gives at least $c n^4(\eta J/2)^{k-1}/e!$ sets, with fixed $c,\eta$ independent of $k$.

The reverse possibility $K_3$ bounded below already gives $\Omega(n^4)$ signed six-cell relations by [signed six §4](signed-six-spectrum.md) under the box hypothesis. If a sequence alternates between the two regimes, the assertion about the growth of (3) is along vanishing subsequences only.

## 4. Limit of the formal pattern

The full pattern with any number of lists contains neither four cells on at most seven vertices nor a signed relation on four or six distinct cells with equal numbers of plus and minus signs and boundary zero or one vertex difference. For this purely finite assertion at most six lists can meet a proposed support. Rename them as a subset of the first six. For the four-set test enumerate all four-subsets of the resulting 33 cells. For a signed test sort the two or three cells of each sign by the **multisets** in two parts of their projection, with each choice of omitted part. For two disjoint lists agreeing in these multisets check that the positive multiset in the remaining part has at least two unmatched entries, counted with multiplicity. This exhaustive verification is given by the function formal in the linked script. It also covers omitted optional cells by containment.

[DATA] [Checks](code/check_codex_chord_fans.py) on 44 partial and full tables included 73,412 traded triangles, 24,604 injective paths after the exceptional cases, 6,636 equal-symbol prism paths and 419,584 two-list subpatterns. The formal test verified 40,920 four-sets and 129 disjoint balanced projection pairs. On finite boards $w=c$ can indeed occur before the $h=y$ exclusion. The checks do not prove the triangle removal or limiting estimates.
