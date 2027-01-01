# Looking through a maximal letter

[PROOF, provisional hand proof] We work in a nonconstant finite system as in [frame realization §1](frame-realization.md), assuming for contradiction that the original maximum cross dot magnitude is strictly below one. This note reduces all such systems to three lists of possible lengths. See [frame exclusion](frame-exclusion.md) for the final counting argument.

## 1. Scale and notation

By [frame maxima](frame-maxima.md), if $A$ is the greatest original squared norm then the absolute readings of any such maximizer against **all other classes** are zero or $A/2$. Multiply all vectors by $\sqrt{s}$, $s=2/A$. Thus $1<s<2$, and the following hold in this scale. Write $a_v=\|v\|^2$.
$$
  s\le a_v\le2,\qquad
  \mathbb E_v vv^\top=sI/4,\qquad \mathbb E_v |u\cdot v|=s/2,       \tag{1}
$$
where the last average uses either of the other parts. For cross neighbours of absolute reading $t>0$, the mass identity remains
$$
                   p_u(a_u-t)=p_v(a_v-t).                       \tag{2}
$$
Indeed the pair mass is $2p_up_vt/s$ and comparing the pairs with the third class gives (2). All distinct representatives up to sign, even within a part, have absolute dot less than $s$ by [frame answers §1](frame-answers.md). We call squared-length-two classes maximal. The rest are called shorter. Every maximal class has only readings $0,1$ in absolute value against distinct classes. Its neighbours on each other part have total mass $s/2$. Any two classes have a common neighbour on a third part because all cross neighbourhood masses exceed $1/2$ by the original cap.

Fix a maximal $x$ on $X$ of mass $p$. Label the neighbours in the other parts by the supported triples through $x$, choosing orientations
$$
       y_i=x/2+e_i,\qquad z_i=x/2-e_i,\qquad
       a_{y_i}=a_{z_i}=1+d_i,\quad p_{y_i}=p_{z_i}=p/d_i .
$$
Here $e_i\perp x$, $\|e_i\|^2=1/2+d_i$, $0<d_i\le1$. Call classes orthogonal to $x$ inactive. On $X$ itself the nonorthogonal classes other than $x$ have representatives
$$
           k=x/2+K,\qquad K\perp x,\qquad
           \|K\|^2=1/2+d_k,\quad a_k=1+d_k .
$$
The indices $i$ and classes $k$ use two separate lists. From (1),
$$
       \sum_i p_{y_i}e_i=0,\qquad
       \sum_i p_{y_i}=s/2,\qquad
       \sum_k p_k=s/2-4p,\qquad p\le s/8 .                         \tag{3}
$$
For instance, take the second moment in direction $x$ on $X$, including the self reading two. The list of $k$ is nonempty, since a class missed by $x$ on $Z$ shares some neighbour on $Y$ with $x$, and completing that pair gives a $k$. The vector frame equation on $X$ also gives $\sum_k p_k K=0$.

## 2. One or two completions

For every $k,i$ put $\beta=K\cdot e_i$. The two dot products $k\cdot y_i,k\cdot z_i$ are $1/2+\beta,1/2-\beta$ respectively. Both are nonnegative, since a negative reading would produce a vector on the remaining part with reading two against $x$. At a **single** ($|\beta|=1/2$) the one completion of $k$ with a member of this pair is inactive with squared norm $d_i+d_k$. By (2) we have
$$
            p_k=p/d_k,\qquad p_{\rm inactive}=p/(d_i d_k).        \tag{4}
$$
At a **double** ($|\beta|<1/2$) we obtain two inactive vectors $K-e_i$ on $Z$ and $K+e_i$ on $Y$. They are orthogonal. Otherwise their signed sum or difference required by completion is $2K$ or $2e_i$ up to sign, both of squared norm above two. Hence
$$
    d_k=d_i=d,\quad p_k=p/d,\quad
      s\le 1+2d\pm2\beta\le2,\quad d\le1/2 .                     \tag{5}
$$
Here the masses agree by (2). In particular $p_k=p/d_k$ in all cases.

If a $k$ sees only singles, its inactive completions as $i$ varies are distinct in each part by pair uniqueness with the fixed $k$. Their total mass is $s/(2d_k)$ by (3),(4), at most $2-s$. Thus $d_k\ge s/[2(2-s)]>1/2$. We make no such inference for an $i$ seeing only singles. Conversely parameters above $1/2$ allow only singles by (5). A pair of parameters at most $1/2$ cannot be a single, since the completion would have squared norm at most one. Hence if any double occurs, the doubles are exactly the product of two nonempty sublists, on all of which the parameter has one common value $d\le1/2$.

In that case every parameter above $1/2$ is one. For instance let $d_i>1/2$ and take a double $k,j$. The two inactive vectors $K\pm e_j$ have dot products with $e_i$ of absolute value either zero or $d_i$. Indeed any nonzero reading of the appropriate $y_i$ or $z_i$ against an inactive class completes to a $k'$ on $X$ with reading one against $x$ up to sign. It gives a single, where the residual dot magnitude is $d_i$ by the length formula or direct subtraction. Yet the sum of the two dot products is $2K\cdot e_i=\pm1$, forcing $d_i=1$. For a $k'$ with $d_{k'}>1/2$ use the **difference** of its readings against $K\pm e_j$. Any hit by $k'$ on an inactive vertex completes to an active second- or third-part vector, again a single with residual magnitude $d_{k'}$. The difference is $\pm1$, giving $d_{k'}=1$.

## 3. If all turns are single

Suppose first this anchor has no double. We show that all $d_i$ belong to $\{1/2,1\}$. Otherwise take $i$ with $0<d_i<1$ and $d_i\ne1/2$. For each $k$ put $\sigma_j=2K\cdot e_j\in\{\pm1\}$. By the frame equation on $X$, $\sum_k p_k K=0$, so the set of $K$ with $\sigma_i=1$ is nonempty. Use only this set for now.

For $j\ne i$ put $\tau=e_i\cdot e_j$. The following three alternatives also hold for $d_i=1/2$. The inactive vector $K-e_i$ on $Z$ has dot product $\sigma_j/2-\tau$ against $y_j$.
* If positive, completion gives a new residual $K'=e_j-K+e_i$ on $X$. Then $K'\cdot e_i=\tau+d_i=\pm1/2$. The value $\tau=-1/2-d_i$ is impossible. Indeed $e_i+e_j$ would be a row by the positive reading of $y_i,z_j$, and its squared length $d_j-d_i$ is below one. Thus $\tau=1/2-d_i$ and $\sigma_j=1$.
* If negative, the new residual is $e_j+K-e_i$, giving $\tau-d_i=\pm1/2$. We have $\tau\le1/2$, since a negative reading of $y_i,z_j$ for $i\ne j$ would give another row with reading two against $x$. Hence $\tau=d_i-1/2$ and $\sigma_j=-1$.
* At zero $\tau=\sigma_j/2$.

As $0<d_i<1$ and $d_i\ne1/2$, these alternatives determine every $\sigma_j$ independently of the chosen $K$. There is some $j$ in the positive case by $\sum_j p_{y_j}e_j=0$ and the negative value at $i$. For this $j$ the new $K'$ has $\sigma_i=1$ as well. Therefore $u=e_i+e_j=K+K'$ is a row, with $u\cdot e_l=\sigma_l$ for every $l$. Also $u\cdot e_j=1$ gives $d_i=d_j$ from $\tau=1/2-d_i$, and $\|u\|^2=2$. This maximal row has the entire neighbour lists of $x$ with absolute reading one. Their masses already exhaust its two marginals, and $u\perp x$. This is a repeated unsigned type, excluded by [two profile gap](two-profile-gap.md) after undoing the scale.

We still have to treat $d_i=1/2$. For such an $i$ the preceding three alternatives show $\tau\in\{0,\pm1/2\}$ against every other index. There is a $K$ with $\sigma_i=1$ by the nonempty list and its zero mean. In particular two distinct indices of parameter $1/2$ cannot have $\tau=-1/2$, for then $y_i,z_j$ would give the row $e_i+e_j$ of squared length one. Thus some index is maximal. Otherwise all the $e_i$ have pairwise nonnegative dot products, violating their positive weighted zero sum.

Assume now there is **no double at any maximal anchor**. We have just shown that every maximal letter has a maximal neighbour on each other part, and all its cross neighbours have squared length two or $3/2$. Every $k$ meets a maximal neighbour of $x$ by a single at a maximal index. Applying the same dichotomy to that neighbour and using $d_k>1/2$ from §2 shows $k$ is maximal as well.

Consequently every maximal letter is perpendicular to every shorter one on its own part. Suppose a short $i$ remains at $x$. For every maximal $j$ we have $y_i\cdot y_j=0$, so $\tau=-1/2$. The three alternatives above still hold for $d_i=1/2$ by the same calculation. They imply $\sigma_j=-1$ whenever $\sigma_i=1$. Both signs have mean zero separately under the weights $p_k$, so $\sigma_j=-\sigma_i$ for **every** $K$. This holds for every short and maximal pair. Since both lists are nonempty, fixing $\sigma_i=1$ again fixes all signs. The positive case exists by the same zero-sum argument and gives $K'$ with $\sigma_i=1$. The row $K+K'$ therefore repeats the unsigned profile of $x$ exactly as above. This excludes the last short index.

It follows that in the absence of doubles everywhere, all cross neighbours of every maximal letter are maximal. Every other letter shares a cross neighbour with a maximal letter, hence is maximal too.

## 4. The short sublists at a double

Now fix an anchor with a double, and call the indices of parameter $d\le1/2$ short. Put $b=1+d$. For a short $k$ fix $K$ and write $\beta_i=K\cdot e_i$ for each short $i$. We will show that
$$
 \begin{array}{c|c|c}
       d & \beta_i & e_i\cdot e_j \quad(i\ne j\text{ short})\\ \hline
       1/2 &0&0\\
       1/3 &\sigma_i d/2 &-\sigma_i\sigma_j d/2,\quad \sigma_i=\pm1 .
 \end{array}                                                     \tag{6}
$$
The signs in the second row may depend on $K$.

For two distinct short indices put $\tau=e_i\cdot e_j\le1/2$ as in §3. The two inactive vectors $K+e_i,K-e_j$ have dot product $1/2+d+\beta_i-\beta_j-\tau$, and exchanging $i,j$ gives the other sign of $\beta_i-\beta_j$. One of these is strictly positive, giving the row $e_i+e_j$. Hence
$$
                 r=(1/2+d)+\tau=\|e_i+e_j\|^2/2\le1 ,
$$
so $\tau<1/2$ and the same row completes $y_i,z_j$. Put $c_i^\pm=1/2+d\pm\beta_i$, which are half the squared lengths of $K\pm e_i$. The two dot products just computed are $c_i^++c_j^--r$ and $c_i^-+c_j^+-r$, both positive since $c_i^\pm\ge s/2$. Thus **both** triples occur.

For the three numbers $R,C,D$ equal to $r,c_i^+,c_j^-$ in any order, the corresponding three class masses are given by the same function
$$
                        w(R)=\frac p d\frac{b-R}{R} .
$$
This follows by (2) for the row at $y_i,z_j$ and for the inactive classes at their defining doubles. The mutual reading of classes of squared lengths $2R,2C$ on this triple is $R+C-D$. Equation (2) after clearing denominators becomes
$$
                 (R-C)\{b(R+C-D)-2RC\}=0 .                       \tag{7}
$$
Three different values would force one equal to $b>1$ by subtraction. If exactly two values agree, the repeated value must be $b/2$ by (7). The same holds for $r,c_i^-,c_j^+$.

If $r\ne b/2$, in each triple the two other numbers coincide and are either $r$ or $b/2$. As the two values at $i$ sum to $1+2d>b$, either both are $r$ giving $\beta_i=\beta_j=\tau=0$, or one is $b/2$ giving $\beta_i=-\beta_j=\pm d/2$ and $\tau=d/2$. If $r=b/2$, each triple needs another occurrence of $b/2$. Then $\beta_i=\beta_j=\pm d/2$ and $\tau=-d/2$. This proves the reading patterns in (6) for at least two short indices, before determining $d$.

For the zero pattern, $K+e_i$ is orthogonal to all the other short $e_j$ but not to $e_i$. For the sign pattern, use $K+\sigma_i e_i$ instead, with the same conclusion. By (3) this vector has nonzero reading against some maximal index. Thus its squared length is either $1+d$ or two. Indeed it completes with that maximal letter to a $k'$ since it is inactive, and a maximal letter reads one on both sides, so the two other squared lengths agree. In the zero pattern the squared length is $1+2d$, forcing $d=1/2$. In the sign pattern it is $1+3d$, forcing $d=1/3$.

If there is just one short index use both $K+e_i$ and $K-e_i$. Neither is orthogonal to $e_i$, so both squared lengths belong to $\{1+d,2\}$ by the same argument. Their sum $2+4d$ gives precisely the two cases of (6).

## 5. All remaining classes

In either case of (6), the **entire system** consists of squared lengths $2,1+d$ with respective masses per class $p,p/d$. On the active lists and $x$ this is already known. Every inactive second- or third-part letter has a common cross neighbour with $x$ in the remaining part. Its completion there is a $k$. Thus these are exactly among the inactive classes of §2. Singles have their stated masses and lengths by (4), and doubles by (5)–(7) or by substituting $c_i^\pm$ in $w$. An inactive first-part letter likewise meets some $y_i$ and the completing $Z$ class has reading of magnitude one against $x$, so is some $z_j$. This gives the row $e_i+e_j$ up to sign with $i\ne j$. If one index is maximal the other two lengths agree by maximality and (2) gives the mass. Otherwise (6) gives $r=1$ or $b/2$ and hence the claimed mass from $w(r)$. This last argument uses the physical support of the limiting class law, not any independence of the three class labels.
