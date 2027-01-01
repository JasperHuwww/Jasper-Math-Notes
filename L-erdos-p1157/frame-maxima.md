# Maximal vectors read a single nonzero magnitude

[PROOF, provisional hand proof] Consider the finite real systems of [frame realization §1](frame-realization.md). Write $T$ for the maximum absolute dot product between different parts, and suppose $T<1$. Every vector of greatest squared length $A$ has absolute dot product **zero or $A/2$ with every other class on all three parts**. This applies to every length maximizer, including when not all lengths are the same.

## 1. Two possible readings

Use representatives modulo overall sign, allowing either orientation in computations. The marginal mass of a class $u$ is $p_u$. Call two representatives on different parts neighbours if their dot product is nonzero. On each part
$$
          \mathbb E yy^\top=I/4,\qquad
          \mathbb E_y |u\cdot y|=1/2
$$
where the second assertion is for $u$ on a different part. Thus $1\le\|u\|^2\le2T$, and every cross neighbourhood has mass greater than half. The same-part dot bound on distinct representatives is also $T$, by [frame answers §1](frame-answers.md). Write $x=y+z$ for supported triples, meaning the orientations are chosen so $y\cdot z<0$ and $x\cdot y,x\cdot z>0$. Every nonzero cross reading supplies such a completion after orientation.

Take a first-part representative $x$ of greatest squared length $A$. At every incident triple,
$$
       t=x\cdot y=(A+\|y\|^2-\|z\|^2)/2\ge 1/2,\qquad
       x\cdot z=A-t\ge 1/2 .                                     \tag{1}
$$
Call these the readings of $x$. If $A=1$ all readings are $1/2$ and the marginal second moments imply rank four, so take $A>1$. On each other part $x$ misses some class. Otherwise (1) and the marginal equation would give all readings $1/2$ and then $A=1$.

Orient a different first-part representative $u$ for $c=x\cdot u\ge0$. If $c\ge1/2$ and $v$ on either other part is a common neighbour oriented for $x\cdot v>0$, then
$$
               u\cdot v>0,\qquad x\cdot v=c.                    \tag{2}
$$
Indeed $u\cdot v<0$ would put $u+v$ on the remaining part with reading at least one against $x$. Thus $u-v$ is there, with reading $c-x\cdot v$ of absolute value below $1/2$. This gives zero by (1).

Such $u$ exists. Choose a missed $z$ and a common neighbour $y$ of $x,z$ on the second part by the two neighbourhood masses. Completing $y,z$ gives $u$ with $c=|x\cdot y|\ge1/2$. On **every** $x=y+z$ at least one of $y,z$ meets this $u$, hence by (2) the two readings of $x$ are always $c,A-c$ in some order. Write $h\ge l$ for them. If equal, every cross reading is zero or $A/2$, and decomposing each other row as a signed sum of two cross representatives gives its absolute reading against $x$ in $\{0,A/2,A\}$. The last is impossible by the same-part bound. It remains to rule out $h>l$.

## 2. A possible exceptional partner

Suppose $h>l$, so $h+l=A$, $h-l<1/2$. Each other part has two nonempty sets of neighbours of $x$, of respective masses $1/(4h)$ and $1/(4l)$ at $h$ and $l$. Solve the first and second moment equations for the masses. Orient all neighbours to have positive readings against $x$.

Every $u$ with $c\ge1/2$ has $c=h$ or $c=l$, by (2) and the common neighbour property. On a triple $x=y+z$ it meets exactly the endpoint of reading $c$, since it meets at least one and cannot meet the other. Its reading there is itself $c$.

Now suppose $0<c<1/2$. For any $x=y+z$, some endpoint $v$ has $u\cdot v>0$. Then $u-v$ has negative reading against $x$ of magnitude $x\cdot v-c$. Thus $x\cdot v=h$ and $c=h-l$. At the other endpoint $w$, $u\cdot w$ cannot be positive, and if zero then $u\cdot v=c$ while $x\cdot (u-v)=-l$. In this case $u-v$ meets both $u$ and $x$ with opposite readings. We next show directly that $u$ exists on the full high and low lists.

For each high $v$ the vector $v'=x+u-v$ belongs to the same part as $v$, and $x\cdot v'=h$. In fact $v-u$ is a low neighbour of $x$ on the opposite part and $v'=x-(v-u)$. The map $v\mapsto v'$ is an involution on both finite high lists. Two distinct choices of $u$ would compose to a nonzero translation on a finite list, impossible. Also $v\mapsto v-u$ is injective into the low list. To prove surjectivity, take any low neighbour $w$ and put $v=x-w$. Apply the involution to this high $v$ and obtain $v'=u+w$. Thus $w=v'-u$, with $v'$ high. In particular $u\cdot w<0$, since $v'$ is a genuine neighbour of $u$ and $u-v'=-w$ is its completion.

## 3. Excluding that partner and then the unequal readings

Write $p=p_x$, and let $P_h,P_l$ be the first-part masses at $c=h,l$, excluding $x$. If the exceptional $u$ of §2 exists let $q=p_u$. At each high $v$, take the dot product of $v$ with the frame equation $\mathbb E_k(x\cdot k)k=x/4$ on the first part. This gives
$$
              pAh+P_h h^2+q(h-l)(u\cdot v)=h/4.                 \tag{3}
$$
It follows that $u\cdot v$ is constant over both high lists. The low readings of $u$ are constant as well, by $x=v+w$. On the classes missed by $x$, $u$ has zero readings. Otherwise a completion of $u$ there would require a reading of $x$ of magnitude $h-l$. Thus $u$ and $x$ have exactly the same neighbours. The associated completion bijection sends the high list on one side onto the low list on the other by $v\mapsto v-u$. For $u$, all entries pair a high and a low vertex. Their two conditional masses on the second part are equal because its high mass equals the third part's low mass by completion, and its low mass equals the third part's low mass by the common constant readings and equal marginal list sizes. Thus each is $1/2$. With the stated list masses the absolute readings of $u$ on them are respectively $h,l$. This repeats the unsigned type of $x$, impossible by [two profile gap](two-profile-gap.md) since $A>1$.

Now (3) without its $q$ term gives $P_h h=1/4-pA$, and analogously $P_l l=1/4-pA$. On an entry $x=v+w$ with $v$ high and $w$ low, every first-part $k$ perpendicular to $x$ has equal absolute readings on $v,w$. The total absolute readings from the remaining rows are
$$
               ph+P_h h=1/4-pl,\qquad pl+P_l l=1/4-ph
$$
respectively. These must agree by the two marginal equations, contradicting $h>l$. This proves the assertion.
