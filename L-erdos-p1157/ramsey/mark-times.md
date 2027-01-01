# Splitting the angle count by the last birth in the two marks

[PROOF, provisional, priority independent challenge] For $r>t\ge2$ write $\ell=r-t$ and $s=\ell+1$. In **every tight angle component** on $m$ blocks with $A$ member angles in a partial $S(t,r,n)$,
$$
                  2A\le 2+s(t+2)(m-2).                              \tag{1}
$$
This strengthens [birth labels (3)](birth-labels.md). The bound holds without a condition on extensions of the component. We use only §§1–2 of that note. A time below is the time of the last point in a mark, which may be earlier than the insertion of the block carrying the mark.

## 1. Preliminaries

Explore from a member angle as in [old points §§2,6–7](old-points.md). Number the initial pair $0,1$, both born at step one, then the remaining blocks by their insertion steps $2,\ldots,m-1$. Each insertion $E$ has a mark $T_E$ of exactly $t$ old points and $\ell$ fresh points. Let $j_E$ be the maximum birth step on $T_E$, and set $j_E=1$ for each initial block. For a noninitial $E$ put
$$
     j=j_E,\qquad G=\text{block with index }j,\qquad h_E=|T_E\setminus G|.
$$
Thus $G$ is block 1 when $j=1$. Packing gives $h_E\ge1$. Call $E$ near if $h_E=1$ and far if $h_E\ge2$. All these definitions refer to one fixed exploration.

Write $\mathcal H_E$ for the member neighbours of $E$ with index strictly below $j$ and $q=|\mathcal H_E|$. If such an $H$ exists then
$$
      T_E=P\cup\{z\},\qquad |P|=t-1,\qquad P\subset H,\quad z\in G\setminus H,
      \qquad |H\cap G|=t-1.                                        \tag{2}
$$
For $j>1$ the point $z$ is the unique latest point in $T_E$, and $G$ introduced it into the projection at $H$. This is [birth labels §1](birth-labels.md), applied to the prefix before $G$. In particular $q\le2$, and $q=2$ forces $h_E=1$. For $j=1$ only block 0 can be $H$. Its intersection with $E$ leaves a point of $T_E$ in block 1 outside block 0, proving (2) also then. In all cases
$$
          |(H\cap G)\setminus E|=h_E.                               \tag{3}
$$
Indeed $|P\cap G|=t-1-h_E$. For $q=2$ the two sets in (3) are disjoint since both blocks contain $P$.

We use one more property. If a $(t+1)$-set $W$ has a member angle between two owners of its $t$-faces, all pairs of owners are member angles. Some owner has index at most the latest birth in $W$. For the second assertion, otherwise the first owner $F$ has its face as its old points, and the omitted point is already present. A later owner ensures that this point belongs to the member projection at $F$. No subsequent insertion can add an already present point to this projection. An earlier neighbour of $F$ must therefore contain the omitted point and $t-1$ points of the face, giving an earlier owner. See [birth labels §2](birth-labels.md) for the nonmerger input.

## 2. Distribution of two units per angle

Assign one unit at each end of the initial angle. For any other member angle with endpoints $E,F$ put $j=\max(j_E,j_F)$.

* If one endpoint has index at most $j$, send two units to the other endpoint. This other endpoint is noninitial with mark time $j$ and index greater than $j$.
* Otherwise both blocks were inserted after $j$. Their common $(t-1)$-set lies in both marks. By packing $W=T_E\cup T_F$ has size $t+1$, and both are owners. If $j_E\ne j_F$ send two units to the endpoint with mark time $j$.
* If both were inserted after $j$ and both marks have time $j$, split equally when both are near or both are far. When one is near and the other far, give both units to the far endpoint.

For a fixed noninitial $E$, with $j=j_E$, the first rule contributes at most $2q+2$ if near and at most $2q$ if far. In the other two rules with positive charge to $E$, write $x$ for the sole point of $W\setminus T_E$. We have $x\notin E$. Call this a late charge at label $x$. Every eligible $F$ has index greater than $j$. At this $W$ some owner of index at most $j$ is a member neighbour of $E$. Hence $x$ belongs to $G\setminus E$ or to $H\setminus E$ for some $H\in\mathcal H_E$. For any fixed label the possible $F$ occupy distinct faces. At most one can have mark time below $j$, since it would have to omit the unique latest point.

If $W$ has an owner of index strictly below $j$, no late charge at this label can come from an $F$ of lower mark time. For $j>1$ that early owner already occupies the only face missing the unique latest point. For $j=1$ no mark has a smaller time. This distinction matters. In general an owner omitting the latest point may be inserted **after** it. For instance in the order $012,034,245,236,147,158$ at strength two, the owner $147$ on $W=\{1,4,5\}$ omits $5$ but comes after its birth in $245$. Here $245$ itself is an owner. The rule above includes such a late lower-time charge.

## 3. Near roots

Suppose $h_E=1$. For each of the $s$ labels in $G\setminus E$, the block $G$ owns a face of $W=T_E\cup\{x\}$. In addition to $E,G$ there are at most $t-1$ owners. Thus all late charges at this label cost at most $t$, including at most one extra unit for a lower mark time. For each $H\in\mathcal H_E$, (3) specifies a distinct one of these labels where $H$ is also an owner. There are then at most $t-2$ late partners, none of lower time. The total on these $s$ labels is at most $st-2q$.

There are at most $q(s-1)$ other labels, by (3). At each such label $W$ has an earlier owner $H$ of index below $j$, and $|W\setminus G|=2$. All late partners charging $E$ must have time $j$ and be near. Such a partner's mark must omit one of the two points outside $G$. One of these two faces is already taken by $E$. Thus the charge at this label is at most one. Altogether the load is at most
$$
                2q+2+st-2q+q(s-1)\le s(t+2).                       \tag{4}
$$

## 4. Far roots

Here $q\le1$ and $G$ cannot own a face of $W$ because $|W\setminus G|\ge2$. Every late charge needs $H\in\mathcal H_E$. There are at most $s$ labels from this one block, and at most $t-1$ late partners at each since $H,E$ occupy two faces. All have time $j$. The only extra units come from near partners. They require $|W\setminus G|=2$, hence $h_E=2$ and $x\in G$. There are at most two such labels by (3), and at most two near faces at each. This gives
$$
                    2+s(t-1)+4\le s(t+2)                            \tag{5}
$$
since $s\ge2$. The initial blocks have only their one unit each. Summing proves (1).

## 5. Uniform consequence

Set $B=\binom r{t-1}$, $M=|H|$ and $d=M\binom rt/\binom nt$. With $N_k$ the number of unordered $k$-block subfamilies on at most $\ell k+t+1$ points, [old points (1)](old-points.md) now holds with
$$
 L=s(t+2),\qquad b_k=\min\{k-2,\ L-2(L-1)/(k-1)\}.
$$
Indeed $2A/m\le L-2(L-1)/m$ on each retained component, with $2\le m\le k-1$. The ordered angle sum and discarded terms are unchanged. Explicitly
$$
 k(k-1)N_k\ge M\left[B\left(\frac{(n-t+1)d}{s}-1\right)
                    -(k-2)-\frac{n-r}{\ell+1/b_k}\right].             \tag{6}
$$
For fixed $d\ge d_0>0$ and $1<\lambda<d_0 B(\ell+1/L)/s$, the same sampling and averaging proof gives some $\delta>0$ with $N_k\ge\delta n^{t+1}\lambda^k$ for all $3\le k\le\delta n^t$ and all sufficiently large $n$. Thus in a host covering a fraction at least $1-\eta$ of the $t$-sets, any colouring with $c<(1-\eta) B(\ell+1/L)/s$ has a single largest class with this conclusion, using $d_0=(1-\eta)/c$. In particular for $r=t+1$ the colour condition is
$$
         c<(1-\eta)\frac{t(t+1)}4\left(1+\frac1{2(t+2)}\right).
$$
Examples include eight colours for $S(5,6,n)$ with $\eta<1/225$, eleven for $S(6,7,n)$ with $\eta<5/357$, and 69 for a full $S(16,17,n)$. At $S(4,5,n)$ this still only gives five colours in the growing range. The six-colour [finite result](seventeen-five.md) uses additional arguments.

[DATA] [Checker](check_mark_times.py), seed 1489. It works directly with member angles from the overlap graph. It checked 4,191 tight components and 45,259 angles for $2\le t\le8,\ 1\le\ell\le5$, including 622 late lower-time charges, 904 endpoints in mixed pairs, and 28 equalities in the individual bound $s(t+2)$. These are diagnostic checks. The proof is local and has not been formally verified.
