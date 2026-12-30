# Reducing the remaining single-loop coefficients

[PROOF, provisional, priority independent review] Use [outer copies](outer-copies.md) and its notation for ordinary faces, with $e=(v,t),f=(s,v),g=(r,h)$, carrying $a,d,b$ respectively. Let $c$ be the loop input. Work first with four distinct letters. The vertex $v$ is nonzero. We use $m_i$ for the endpoint of edge $i$ with the parity of $v$, and $k_i$ for the other. The hierarchy is by support of faces, so equalities of degree-four coefficients concern the group errors **after** lower omissions.

## 1. Two more internal orders

In addition to $G_v(abcd)=G_v(acbd)=0$, one has
$$
                         G_v(adcb)=G_v(acdb)=0 .                  \tag{1}
$$
This uses the strong dual-pair zero choice in leading loop §1 for $a,d,c$, and the two separate prefix tests for $d,b,c$.

We prove the first equality by comparing with a formal terminal letter $b$ having the same direction but placed on an incoming face of source $s$. In the recurrence for $G_v(adcb)$ the only lower entries involving $b$, apart from its first differences, are $X_i(cb),X_i(dcb)$. The upper endpoint $v$ of $X_i(dcb)$ is pinned by $Y_v(dcb)=0$ because the $d$ face enters at $v$. Through the prefix one may replace $X_i(dcb)$ by its value when $D_i^s(cbd)=D_i^s(cdb)=0$ in the notation of [leading loop (3)–(4)](leading-loop.md). This is only a replacement in the sum. Indeed the shuffle gives
$$
       D_i^s(dcb)=D_i^s(d)D_i^s(cb)-D_i^s(cbd)-D_i^s(cdb).
$$
The last two terms on the path have vanishing signed $K^a$ moments by the two separate tests for $f,g$. In the top recurrence the change is weighted by $-K_i^a$ on $0<i<v$, by summation by parts against $U_i(a)$. The prefix through $v$ differs from the one through $s$ only by the two possible pins, which contribute zero. For the pin at $s$ the row omits $d$, and at $v$ the column does. Thus the effective list is
$$
     X_i(dcb)=
     \begin{cases}
       X_i(d)X_i(cb)&i\equiv s,\\
       G_i(dcb)-Y_i(d)Y_i(cb)&i\equiv v.
     \end{cases}                                                 \tag{2}
$$

With this substitution the expression $G_v(adcb)$ is independent of the list $X_i(cb)$, with its zero initial value. To see this, change that list by $z_i$ with $z_0=0$. The sum $G_i(cb)$ is unchanged, since it is $\sum_{j<i} l_j^c\Delta b_j$ regardless of the initial shift of the ordinary $b$ letter. The change to $G_i(dcb)$ is exactly $\sum_{j<i}(l_j^d-d_s-d_v)\Delta z_j$. Thus (2) changes by $J_i^s(d,z)$, in both parities. The change to the top comparison is the third-order expression for $G_v(ad\beta)$ with loop values $z_i$. It is zero for arbitrary increments by [parity circuit §2](parity-circuit.md). The remaining input involving $b$ is just $\Delta b$. Hence a comparison with an artificial incoming $b$ is legitimate.

For that incoming position the order $adcb$ has the form of [leading loop (3)](leading-loop.md). The first defect is zero since both leading orders on the dual $a,d$ pair are identically zero. For the second defect the path is exactly the one in (2), and
$$
           D_i^s(dcb)=D_i^s(d)D_i^s(cb)=0
$$
there because the artificial $b$ has source $s$. One need not realize both incoming letters as one original input: the comparison-list calculation in leading loop §§3–4 is an identity of the lower entries with those defects deleted. Hence $G_v(adcb)=0$. Exchange row and column to obtain $G_v(dacb)=0$. Shuffling $d$ through $acb$ gives the other equality in (1), since the comparison at $v$ is a Lie component and $G_v(acbd)$ is already zero.

## 2. What the last two orders measure

The two remaining coordinates may be taken to be $G_v(cabd)$ and $G_v(cadb)$. Indeed in the basis of Lie brackets with $a$ first, the orders beginning with $a$ and ending with $c$ have independent coordinates. The two corresponding basis elements are $[[[a,b],d],c]$ and $[[[a,d],b],c]$. On the two displayed orders beginning with $c$ they give negative unit vectors. When the four other coordinates vanish as above, this suffices integrally.

For $w=abd$ or $adb$ there is an exact formula
$$
        G_v(cw)=\sum_{i<v} l_i^c [w]\,X_{m_i}^{-1}(X_{i+1}-X_i). \tag{3}
$$
Brackets on the right mean taking the coefficient of the entire indicated product. For $w=abd$ write $Z_i=X_i(ab)$ and $p_i=X_{m_i}(a)$. In the recurrence use
$$
 U_i(c)=l_i^c,\qquad U_i(ca)=-p_i l_i^c,\qquad
 \Delta G_i(cab)=l_i^c(\Delta Z_i-p_i\Delta b_i).
$$
The only other part involving $X_i(cab)$ comes from $U_i(cab)$, with $X_i(cab)+X_{i+1}(cab)-G_i(cab)$ multiplied by $\Delta d_i$. By the separate prefix moment at source $v$ and its pins one can replace $X_i(cab)$ by $1_{i-v\ {\rm odd}}G_i(cab)$ inside this sum. The displayed three-term combination becomes $\Delta G_i(cab)$ when $i\equiv v$ and zero otherwise. The coefficient remaining after extracting $l_i^c$ is
$$
     \Delta X_i(abd)-p_i\Delta X_i(bd)
                        -(Z_{m_i}-p_i X_{m_i}(b))\Delta d_i .
$$
This is exactly the indicated product by inversion and the shuffle. Interchange the two inner ordinary inputs in the calculation to obtain the other order.

Thus the last conditions are vector moments of the two triple increments
$$
   \sum_{i<v}l_i [w]X_{m_i}^{-1}(X_{i+1}-X_i)=0 .               \tag{4}
$$
The desired third-order row coefficients of the ordinary triple can be set independently in those two orders. Their modifications $q_i$ on row and $-q_i$ on column with all pins and $q_0$ fixed change the corresponding moment by $-\sum_{0<i<v}K_i q_i$. To use this observation also impose the full kernel condition, since a weight-three change affects closure at weight four.

For a prescribed triple of ordinary faces only one nonzero comparison vertex needs to be treated. If there are two, the incidence count forces adjacency and the matched label gives consistency by the common right factor argument of long circuit §7 with the loop included among the variables. If both directions occur on the shared edge, label equality already suffices. For a single direction the two other faces hit the opposite row and column. The common right increments at these two readings omit both other face inputs through weight three, though they can depend on the loop. Thus their common right factor cancels in the label. Each of the two representatives omits one of the other faces separately and hence has zero full-support coefficient. On the other side the lower readings omit the shared face. This is the same proof at the next weight.

In particular for a comparison vertex with a full intact spanning block on **each** side, (4) can be imposed by the two kernel adjustments. First use the earlier block to realize the two required vectors, then the later block to restore the full kernel. The prescribed vertices must be avoided when choosing the two spanning sets. The five-mask end minors or the intact tiling argument of parity circuit gives such sets. This applies to every comparison except possibly those very near the initial or terminal vertex. None of these adjustments involves a loop letter, so the two-loop tests and the internal orders are unchanged.

