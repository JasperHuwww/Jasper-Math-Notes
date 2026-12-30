# Two large sets of almost completely interchanging labels

[PROOF, provisional hand proof] The additional input relative to [four returns](four-returns.md) is a common dense set of helpers. Only one odd signing is required. Compare the three-set hypothesis for arbitrary fixed palettes in [three moves](three-moves.md).

## 1. No dense rectangular region of near-perfect intercalate pairs

Suppose partial Latin tables have orders $n\to\infty$ and $h=o(n^2)$ holes. Give their occupied positions signs with product $-1$ on every fully occupied nontrivial matched rectangle in this projection. For labels $a,s$ write $f(a,s)$ for the fraction of all rows in intercalates between them, with $f(a,a)=0$.

For every fixed $\alpha,\beta>0$ there is a constant $\epsilon>0$ such that for any two sets of labels $A,B$ of sizes at least $\alpha n,\beta n$,
$$
              \frac1{|A||B|}\sum_{a\in A,s\in B} f(a,s)
                                      \le 1-\epsilon              \tag{1}
$$
eventually. The two sets may overlap or even coincide. More generally one can require just $h\le\epsilon n^2$ for all sufficiently large $n$, by taking a diagonal sequence if necessary.

This is an obstruction on a specified pair of linear sets. The argument does not assume any intercalates within either set. It gives no assertion here that the graph of near-perfect pairs has density tending to zero.

## 2. A finite list for almost invariant sets

Suppose bipartite graphs on $X\sqcup D$ of part sizes $n$ have minimum degree $\ge\beta n-o(n)$ off a set of $o(n)$ vertices. A family of subsets with $o(n^2)$ boundary edges uniformly for all its members has the following property after passage to a subsequence. There is a bounded list of sets such that every member is within $o(n)$ points of one list entry, uniformly. The sets may vary with the order.

Begin with the trivial partition. If the family is uniformly approximated to $o(n)$ by unions of the current classes, stop. Otherwise pass to a subsequence and select one member staying at linear distance from every union, then split by it. Pass to a further subsequence so all normalized class sizes converge. This increases the number of positive-limit classes by at least one, since the total best error is the sum of minority sizes in the classes. The boundary of each class stays $o(n^2)$ through any bounded number of steps. A positive-limit class has at least $\beta n-o(n)$ vertices in **each** part. Indeed on a side of positive mass select a high-degree vertex with $o(n)$ neighbours outside. This first gives the assertion on the opposite side and then on the original one. There can therefore be at most $\lfloor1/\beta\rfloor$ positive-limit classes and the process terminates. The list consists of unions of the resulting classes.

## 3. Transporting the signs

Assume a sequence violating (1), with the displayed average tending to one. Delete $o(n)$ labels from $A$ so that every remaining $a$ has $\sum_{s\in B}(1-f(a,s))=o(n)$ uniformly. Use the actual graph $G_B$ of the positions carrying labels in $B$. It has the degree property of §2 by the total hole bound. Use the signed matching completions of [four returns §2](four-returns.md).

For every word $w=abcd$ in four distinct remaining labels of $A$, let $U_w^+$ be all vertices of either part fixed by the completed walk with sign $+1$, and $U_w^-$ those fixed with sign $-1$. Both sets have $o(n^2)$ boundary in $G_B$, uniformly in $w$. Indeed on the vertices of each intercalate an interchange preserves the endpoint and negates the path sign. Starting at a vertex, slide $s\in B$ across $w$. At each of the four swaps, the preceding prefix is a bijection on its starting part. Thus altogether $o(n^2)$ choices of the vertex and $s$ fail some swap. With four sign reversals the signed products commute at every other choice. At a fixed start this maps it to a fixed vertex of the same sign. Counting from the end inside the set bounds the entire boundary.

Apply §2 to both families together. Restrict its list to the row side, so each signed fixed-row set differs by $o(n)$ from some $L$ on the resulting bounded list. We can use completed walks in this assertion. The actual row walks and the completed ones differ in domain on $o(n)$ points uniformly, by the high intercalate averages of the four labels.

## 4. A column pair and its exceptional row

As in four returns, use $P,Q$ for the row and column actions, with respective signs $u_x,v_z$. At a row $x$ with a genuine closed $w$ put $z$ equal to its first column and $y=Qz$. Except for $o(n^4)$ records $(x,w)$, the column walk is actual and all paired positions through time four are occupied. Indeed the three paired positions after the initial edge are exactly times 2,3,4 in the table of [four returns §4](four-returns.md), costing $3n^2h$. For the column walk itself, start with $z$ and the three labels $b,c,d$. The row $x$ is recovered backwards from $z$ via $b,c,d$ on the genuine row cycle, and then $a$ is recovered. The column walk after the common edge starts at $x$. To count failures more directly, for each fixed $b,c,d$ use $x$ as the parameter instead, since closure determines $a$. The three remaining steps have injective prefixes from $x$, costing at most $3n^2h$ in total.

There is just the first collision, by [four returns §3](four-returns.md). Hence
$$
                        H(x,z)H(x,y)=-u_x v_z.                    \tag{2}
$$
Fix a small $\lambda>0$ and count words with $k_w\ge\lambda n$. There are at most $n^3/\lambda$ such words. For each of their two signed row sets, let $L$ be the corresponding approximating set. Discard $o(n^4)$ records with $x\notin L$ using the uniform approximation. Discard also records using an $L$ of size below $\lambda^2 n$, costing at most $2\lambda n^4+o(n^4)$. On a retained record, except at $o(n)$ rows $t$ of $L$, we have
$$
                         H(t,z)H(t,y)=u_x v_z .                   \tag{3}
$$
Here we also discard columns $z$ with any intermediate vertex of the column walk having more than $o(n)$ incident holes, taking a uniform tolerance tending to zero slowly. For each fixed word the bad starts $z$ number $o(n)$ by prefix injectivity and the global hole bound, hence the further discard is $o(n^4)$ by the word count. In (3) the row sign at $t$ agrees with that at $x$ by §3 except on $o(n)$ rows. The paired positions fail at most $o(n)$ times by the degree condition on the column walk and injectivity along the row walk. At most four rows have a collision.

For each fixed $L,z$ there are only $O_\lambda(1)$ eligible columns $y$ in (3). Their filled columns are pairwise orthogonal up to $o(n)$ by (5) of four returns, since the final vertex $y$ also has small missing degree. To check the bound, take $j$ such columns, changing their signs so that each agrees with $H_z$ on all but $o(n)$ rows of $L$. For fixed $j$, the squared norm of their sum is at most $jn+o(n)$ and at least $j^2|L|-o(n)$. This precludes $j>1/\lambda^2$. The sign choice for a given $y$ is unique for large $n$.

Thus at fixed $L,z$ all the possible rows $x$ from (2) lie in a union of boundedly many $o(n)$-sets of exceptions to (3). Indeed for each possible $y$ the exceptional set is intrinsic to $L,z,y$ and the unique sign. This gives only $o(n^2)$ possibilities for $(x,z)$ over the entire bounded list. Each determines $a$ and leaves at most $n^2$ choices for $b,c$, with $d$ forced. There are $o(n^4)$ retained records.

## 5. Forcing many heavy words

It remains to justify the heavy-word restriction. The surviving $A$-graph has density at least $\alpha-o(1)$. Two applications of Cauchy give at least $(\alpha^4-o(1))n^4$ ordered genuine rectangles, ignoring repeated rows, columns or labels at cost $O(n^3)$. Each gives one of the rooted records. A uniform helper $s\in B$ can be moved across the four letters starting at $x$, except on $o(n^4)$ records in mean over the helper. To check the load, fix a word position, its starting vertex and its letter. At most $n^2$ genuine rectangles contain that specified oriented edge in that position, and the total interchange failures over letters, starting vertices and helpers are $o(n^3)$. On success the $s$-image is a fixed column of the completed word, and the helper edge itself is genuine. Distinct successful helpers give distinct columns. Thus apart from $o(n^4)$ records there are at least $\beta n/2$ fixed columns per occurring word.

Slide $s$ back from the fixed columns. The total swap failures per word are $o(n^2)$ by §3. Hence at some fixed column at least $\beta n-o(n)$ helpers give genuine edges to distinct fixed rows. All but $o(n)$ are genuine closed rows of $w$ by §3. We can therefore take any fixed $\lambda<\beta/2$ in §4. Taking also $2\lambda<\alpha^4$ gives the contradiction.

## 6. A majority of helpers suffices

Here and below take $G$ to be any graph of label pairs with $f\ge1-\theta_n$, where $\theta_n=o(1)$. Fix $\beta,\kappa>0$ and let $B$ be an arbitrary set of at least $\beta n$ labels. We claim that only $o(n^4)$ genuine rooted records $(x,w)$ in four distinct labels have
$$
          |B_w|>(1/2+\kappa)|B|,\qquad
          B_w=B\cap N(a)\cap N(b)\cap N(c)\cap N(d).              \tag{4}
$$
This is uniform in $B$. Here $N$ refers to $G$. No restriction to a common label set $A$ is needed.

For each such word use just $B_w$ for the swaps in §§3,5. The total swap errors per word on this list are at most $8\theta_n n^2$, summed over starts on either side and helpers in $B_w$. The corresponding rooted load in §5 stays $o(n^5)$ by the same edge count. Thus except for $o(n^4)$ records these words have $k_w\ge\beta n/4$, and each signed fixed set $U$ has $o(n^2)$ boundary edges in its **own** helper graph. Each letter of such a word is missing at most $\theta_n n$ edges.

We give a new uniform list proof. On $X\sqcup D$ use the symmetric operator $J$ of the actual $B$-graph divided by $|B|$, with all norms of functions normalized by the domain size. For $r_U=2\,1_U-1$, except on $o(n)$ vertices uniformly,
$$
                     r_U(v)(Jr_U)(v)\ \ge\ \kappa .               \tag{5}
$$
Indeed at most $o(n)$ incident edges in $B_w$ per typical vertex are missing or cross the cut, by the total hole and boundary bounds. These helpers already form a strict majority. Every other label costs at worst minus one.

The images $Jr_U$ have bounded packing numbers at every fixed separation, uniformly in $n$. In fact $\|J\|_{\rm op}\le1$ by the degree bound and $\|J\|_{\rm HS}^2\le2n/|B|\le2/\beta$ by counting entries. At distance tolerance $t$ one can project to singular values at least $t/4$, of rank at most $32/(\beta t^2)$, with error at most $t/4$ on the unit ball. A bounded-dimensional unit ball has a bounded $t/4$-net.

Two sets $U,U'$ have symmetric difference with $o(n^2)$ boundary in the graph on $B_w\cap B_{w'}$, containing at least $2\kappa\beta n$ labels. If that difference has positive limiting size in units $n$, it therefore has size at least $2\kappa\beta n-o(n)$ in each part, as in §2. By (5) such a pair has image distance at least $2\kappa\sqrt{2\kappa\beta}-o(1)$. Take a maximal image packing at half this separation. The corresponding bounded list of sets approximates all the others to $o(n)$ points uniformly, since any failure has a subsequence of positive relative differences. The argument includes sets belonging to different words.

With this list §4 applies unchanged for any fixed sufficiently small $\lambda$. Its discard of at most $2\lambda n^4+o(n^4)$ records can be made arbitrarily small. This proves (4).

## 7. A rectangular density bound

Put $\rho=2^{-1/4}$. For every fixed $\beta,\zeta>0$ and all $|B|\ge\beta n$,
$$
             |\{a: |N(a)\cap B|\ge(\rho+\zeta)|B|\}|=o(n).       \tag{6}
$$
In particular for arbitrary linear sets $A,B$ the high graph has ordered edge density at most $\rho+o(1)$ between them.

Otherwise let $A$ be the set in (6) along a subsequence on which it has linear size. Use the zero-one position matrix $M$ of labels in $A$, and for each $s\in B$ retain just the labels in $N(s)$ to give $M_s$. Write $C(R)$ for the four-cycle count with repetitions of a nonnegative matrix $R$, normalized by $n^4$. Then
$$
        \mathbb E_s C(M_s)\ \ge\ C(\mathbb E_s M_s)\
                       \ge\ (\rho+\zeta)^4 C(M).                  \tag{7}
$$
For the first inequality write $C(R)=\mathbb E_{x,x'}(\mathbb E_d R(x,d)R(x',d))^2$. By Jensen it suffices to compare the squared norms of the average row Gram and the row Gram of the average. Their difference before squaring is positive semidefinite by scalar variance, so the trace of the square cannot decrease on passing to the average Gram. The second inequality is entrywise.

The left side counts the same ordered rectangles with weight $|B_w|/|B|$, up to $O(1/n)$ from repetitions. Since $C(M)$ is bounded below, (7) would give $\Omega(n^4)$ distinct-label records passing (4) for a fixed $\kappa>0$, impossible. This proves (6). The threshold refers to the graph of near-perfect pairs, not to the average of $f$.

## 8. Two fixed middle letters improve the threshold

The set $B$ in (4) may in fact depend arbitrarily on the **middle two letters** $b,c$ of the ordered word. We still require $|B(b,c)|\ge\beta n$ wherever the test is used. To check this strengthening, the edge load of §5 only increases if all $s$ are allowed, with each interchange still charged only on high pairs. Thus the discharge to words with $k_w\ge\beta n/4$ is unchanged. For the list construction in §6 work separately at each $b,c$. Both the packing bound and the $o(n)$ approximation are uniform over these choices. Otherwise one could take a sequence of offending pairs and apply the same proof to that one sequence of graphs. The approximation losses are still charged **per heavy word**, and all the errors of §4 through (3) have the same bounds.

In the last count of §4 we get $o(n^2)$ possible $(x,z)$ **per** $b,c$, since the list now depends on this pair. But each such choice specifies $a$ on $(x,z)$ and then $d$ by closure. Hence the total is still $o(n^4)$. This justifies the strengthened (4). Conditioning on three letters would not give the same argument.

We claim (6) and its rectangular consequence with
$$
                               \rho=1/\sqrt 2 .                   \tag{8}
$$
In the setting of §7 apply §8 to the pools $B(b,c)=B\cap N(b)\cap N(c)$, ignoring pools of size below $\beta' n$. Each ignored pool costs at most $\beta'/\beta$ in units of $|B|$. Taking $n$ to infinity first, then $\beta',\kappa$ to zero gives
$$
        U=\mathbb E_s C(M_s)
                      \ \le\ \tfrac12\mathbb E_s C_{23}(M,M_s)+o(1).
$$
Here $C_{23}$ counts rectangles of $M$ in which the two middle edges must lie in $M_s$. These two edges meet at the other row, so $C_{23}$ is the normalized inner product of the column Gram matrices of $M$ and $M_s$. Thus by Cauchy twice
$$
                             U\le\tfrac12\sqrt{C(M) U}+o(1).
$$
Consequently $U\le C(M)/4+o(1)$. Now use (7) for a contradiction with (8).

## 9. Consequence for the intercalate fraction

Assume the inputs [triangle overlap §§1–3](triangle-overlap.md) and [odd row sums §5](ramsey/odd-row-sums.md). They give respectively triangle density $o(1)$ in every graph of near-perfect pairs and a dichotomy between near-perfect pairs and $f\le1/4+o(1)$, with $o(n^2)$ exceptions. The triangle conclusion uses tetrahedron removal. Neither input is used for §§1–8.

For every set $V$ of $\Omega(n)$ labels,
$$
          \limsup \mathbb E_{a,s\in V} f(a,s)
                 \ \le\ \tfrac14+\frac{3}{8\sqrt 2}
                 \ =\ 0.515165\ldots .                            \tag{9}
$$
In particular this bounds the limsup of $4I/n^3$ for the whole table, where $I$ counts intercalates. Take $\theta_n\to0$ sufficiently slowly to capture the near-perfect class and work on $V$ with probability measures. The bound will follow if the high graph has density at most $\rho/2+o(1)$.

Here are elementary details of that last graph step. At fixed $\epsilon>0$ take a finite vertex partition into at most $4^{\lceil\epsilon^{-2}\rceil}$ parts such that the within-block edge averages $J$ approximate the graph indicator to unnormalized cut error at most $\epsilon$ in probability units. Start with one part and whenever there is a violating pair of sets refine by both. The squared norm of the block averages increases by more than $\epsilon^2$ by orthogonality and Cauchy, and is at most one. Replacing the three edges of a triangle one by one costs at most $3\epsilon$, by fixing the other vertex and averaging level sets of its two incident functions. Thus the triangle density of $J$ is at most $3\epsilon+o(1)$. By (8) the excess of $J$ above $\rho$ is $o(1)$ in mean at each fixed $\epsilon$. Indeed only a bounded number of blocks occur, and a block of positive limiting mass cannot have a fixed positive excess.

Write $K=\min(1,J/\rho)$. For any symmetric $[0,1]$ kernel of mean $d$, the triangle density is at least $2d^2-d$. This follows by bounding a common neighbourhood below by the sum of the two degrees minus one and integrating against the edge. For $K$ the upper bound is $(3\epsilon+o(1))/\rho^3$, whence $d\le1/2+O(\epsilon)+o(1)$. This proves the claimed density bound on sending $\epsilon$ to zero. The dichotomy gives (9).
