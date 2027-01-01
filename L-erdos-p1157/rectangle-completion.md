# Completing a table from the label differences of its rectangles

[PROOF, provisional hand proof] The following repair uses a near-full partial Latin table and a test at two random columns. It allows unrelated sparse exceptional sets for different row pairs. All estimates are in the limit along a sequence. Bounded orders are allowed.

## 1. Statement

Let $B$ be partial Latin of order $m$ with $m^2-o(m^2)$ occupied cells. Label its symbols $z$ by one-separated points $c_z$ of a group with bi-invariant distance. It is enough to label the symbols actually used. Put
$$
     D_{ij}(t)=c_{B(i,t)}c_{B(j,t)}^{-1}.
$$
Suppose that for independent uniform $i,j,t,u$ the four entries exist and
$$
                         d(D_{ij}(t),D_{ij}(u))\le h              \tag{1}
$$
with probability $1-o(1)$, where $2h<1$. Then there is a finite group $L$ of order $(1+o(1))m$ and there are injections $\alpha,\beta,\gamma$ into it, defined outside $o(m)$ exceptions on each axis, with
$$
                  \alpha(i)\beta(t)=\gamma(B(i,t))               \tag{2}
$$
on all but $o(m^2)$ cells. If the original group is abelian, $L$ can be taken abelian. When $h=0$ we will give a direct subgroup formulation separately.

## 2. A random fit

Complete each row arbitrarily to a bijection $R_i$ from columns to symbols. Put $D^*_{ij}=R_iR_j^{-1}$, an actual permutation on symbols. Use normalized Hamming distance $\rho$ on bijections of like types. Choose a set $I$ of $(1-o(1))m$ rows each having $o(m)$ missing positions, uniformly. Their mutual distances for distinct rows are $1-o(1)$ uniformly, by Latin uniqueness.

For independent uniform $i,j,k,t$ we show that with probability $1-o(1)$ there is $l\in I$ such that
$$
                      \rho(D^*_{ij}R_k,R_l)=o(1).                \tag{3}
$$
To perform the fit, solve on original positions
$$
 B(j,v)=B(k,t)=z,\qquad B(i,v)=B(l,t)=z'.                       \tag{4}
$$
All evaluations and both inversions exist except on $o(1)$ of draws. Indeed the successful records inject into $(i,j,k,t)$ and also into $(i,j,v,t)$ by inverting at column $t$. Alternatively start from $(i,j,v,t)$, keeping $B(i,v),B(j,v)$ in the range of column $t$. Each of the four possible failures costs $o(m^4)$ since a single available symbol from a uniform cell has subprobability at most $1/m$ per value. This proves the claimed supply in the original coordinates.

In these records $(i,j,v)$ and $(l,k,t)$ each have sublaw bounded by uniform. For the latter, given also $v$, recover $i,j$ by column inversion. Thus, by (1) and Markov, for all but $o(1)$ of records each of $D_{ij}(v),D_{lk}(t)$ is within $h$ of its own difference at all but $o(m)$ other columns, with uniform errors. The two displayed values coincide by (4). The discarded rows of $I$ cost $o(1)$ as well. For $1-o(1)$ of symbols $w$, using the two columns $R_j^{-1}w,R_k^{-1}w$, the two ratios at $w$ therefore agree to distance $2h$. By right invariance and separation the two output symbols themselves agree. This gives (3). The two tests need only be typical under their individual three-coordinate marginals.

## 3. Short products and an exact group

By averaging (3) and using thresholds tending slowly to zero, there is a symmetric set $\mathcal D\subseteq I^2$ of $(1-o(1))m^2$ pairs for which $D^*_{ij}$ sends all but $o(m)$ members of $(R_k)_{k\in I}$ to within $o(1)$ of members of this same list. Include all diagonal pairs in $\mathcal D$. The induced partial map on the list is injective by separation in Hamming distance. Shrink the set of row indices to $I_0\subseteq I$ of size $(1-o(1))m$ so each member has all but $o(m)$ partners in $\mathcal D$. The almost-action property for $\mathcal D$ continues to hold on $I_0$, by injectivity. All these estimates are uniform.

Let a letter be any $D^*_{ij}$ with $(i,j)\in\mathcal D$. Include the empty word. Every word of length at most 12 sends all but $o(m)$ members of the $I_0$ list to within $o(1)$ of other members, by composing the partial injections. This yields two facts.

* Any two such words are either at distance $o(1)$ or at distance $1-o(1)$. Choose one row on which both comparisons work and use right invariance of $\rho$ and the separation of the target list.
* Every such word $W$ is within $o(1)$ of a word of length at most two. Choose a comparison $W R_k\simeq R_l$ in $I_0$ and choose $a$ with $(l,a),(a,k)\in\mathcal D$. Then $W\simeq D^*_{la}D^*_{ak}$. This step allows $(l,k)$ itself to be exceptional.

Here $\simeq$ means distance $o(1)$ uniformly. On the words of length at most two identify those at distance below $1/2$. This is an equivalence for all sufficiently late boards by the first fact and the triangle inequality. Multiply classes by concatenation and replace by any nearby word of length at most two using the second fact. Bi-invariance gives well-definedness. Both bracketings of three representatives are within $o(1)$ of the literal six-letter product, hence equivalent. The empty word gives an identity and reversing and inverting gives inverses. This constructs $L$.

Each element has a representative acting by a partial injection on $(1-o(1))m$ list members. Two different elements cannot have even one common source-target pair by the first fact. Counting these pairs gives $|L|\le(1+o(1))m$. For a fixed $o\in I_0$, put
$$
                      \alpha(i)=[R_i R_o^{-1}]\qquad(i\in I_0).
$$
These are classes of literal two-letter words, by inserting a common regular partner. They are distinct, giving the reverse bound. Also $[D^*_{ij}]=\alpha(i)\alpha(j)^{-1}$ for $i,j\in I_0$, using their two-letter expressions.

## 4. Recovering the other axes

For every $g\in L$ fix a symbol permutation $U_g$ representing it. Uniformly $U_g U_h\simeq U_{gh}$ and $U_{\alpha(i)} R_o\simeq R_i$. For a uniform column $t_0$ the two lists
$$
                       U_g R_o t_0,\qquad R_i t_0
$$
agree on $g=\alpha(i)$ for all but $o(m)$ indices with high probability. The second list is injective on its original positions there. Also $U_g U_h R_o t_0=U_{gh} R_o t_0$ for all but $o(m^2)$ pairs with high probability. Fix such a column with $o(m)$ holes.

Thus $\theta(g)=U_g R_o t_0$ is injective on a subset of $(1-o(1))|L|$ elements. Take $\gamma$ to be its inverse there and $\beta(t)=\gamma(R_o t)$ on its domain. For a uniform $i\in I_0$ and a uniform $t$, outside probability $o(1)$ we have
$$
 R_i t=U_{\alpha(i)}R_o t
      =U_{\alpha(i)}U_{\beta(t)}R_o t_0
      =\theta(\alpha(i)\beta(t)).
$$
The last product lies in the injective subset with high probability by independence and the near-full injections. This proves (2) on the original positions.

## 5. Abelian input

Draw independent uniform $i,j,k,l$ and independent uniform symbol $w$. Set $P=D^*_{ij}$ and $Q=D^*_{kl}$. With probability $1-o(1)$ the ratio for $P$ at $w$ and at $Qw$ differs by at most $h$. Indeed $(w,Qw)$ has law within $o(1)$ in total variation of two independent uniform symbols, independently of $i,j$. To see this, condition on $l,w$, take the column $R_l^{-1}w$ and use the nearly full column of original entries under random $k$, with the missing fraction small in mean. Apply (1) after $R_j^{-1}$ to both inputs. Similarly the ratios for $Q$ at $w,Pw$ differ by at most $h$. All used positions are original with high probability.

In an abelian group this compares $c_{PQw}$ and $c_{QPw}$ to distance at most $2h<1$, so $PQw=QPw$. Thus independently sampled differences commute in normalized Hamming distance up to $o(1)$ in mean. The corresponding classes are independent and asymptotically uniform by the size of $\alpha(I_0)$. Distinct classes are far apart, so the commuting probability in $L$ tends to one. In a nonabelian group at least half the elements are noncentral and each of these commutes with at most half the group. Hence $L$ is abelian for all sufficiently late boards.
