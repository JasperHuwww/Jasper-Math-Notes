# Partial transpose of the two-move kernel

[PROOF, provisional hand draft] Use the half regime of [five reversals](five-reversals.md). Here the grid is $X\times Z$, with matching labels in $Y$. Write $P_b:X\to Z$ for the partial injection at $b$ and set $T_b=P_b^{-1}$. On this grid write $A$ for the average of the partial moves $(x,t)\mapsto(T_b t,P_b x)$, with missing terms zero. Use the same letter $g$ for the $XZ$ sign matrix and its vectorization on the grid. The normalized inner product on vectors uses the $n^{-2}$ average. All kernels act by ordinary matrix multiplication.

## 1. An exact identity

Let $K=A^2$ and let $B$ be the partial transpose in the symbol coordinates,
$$
                   B_{pz,ru}=K_{pu,rz}.                           \tag{1}
$$
This operation is distinct from the ordinary transpose of a symmetric matrix. For $x,t$ let $N_{xt}$ be the partial matching consisting of
$$
             (T_b t,P_b x)\qquad(F(x,b)H(b,t)=1).
$$
The endpoints on each side are distinct by linearity. On the grid, $B$ is precisely $n^{-2}$ times the sum over $x,t$ of the partial diagonal moves of $N_{xt}$. In particular $B$ is symmetric and nonnegative entrywise, with row sums at most one. For every partial Latin square, even at arbitrary density,
$$
              K_3^Y=\langle G,BG\rangle .                         \tag{2}
$$
Indeed $K_{pu,rz}$ counts choices of the common neighbour $x,t$ of $(p,u),(r,z)$ with weight $1/n^2$. Both belong to $N_{xt}$, so (1) crosses them. On the two arms of [reverse words (3)](reverse-words.md) these are exactly the crossed positions tested there. This includes coinciding arms. Alternatively for the ordinary matrix of the vector $v_{xt}=1_{N_{xt}}$, $A$ has rows $v_{xt}^\top/n$ and $K=n^{-2}\sum v_{xt}v_{xt}^\top$.

## 2. Mixing on a fixed row

For every choice of bounded arrays $d(p,z),e(p,u)$ of absolute value at most one,
$$
 \frac1{n^2}\sum_{p,z,r,u} d(p,z)B_{pz,ru} e(p,u)
       =\frac1{16}\mathbb E_p
           \big(\mathbb E_z d(p,z)\big)\big(\mathbb E_u e(p,u)\big)+o(1).
                                                                    \tag{3}
$$
The error is uniform. In particular with $p$ fixed the transition matrix from $z$ to $u$ after forgetting $r$ has vanishing normalized cut error from $1/(16n)$, in mean over $p$. There is an identical assertion on a fixed starting symbol. Both hold for $K$ too by (1).

To verify (3), write the two arms as
$$
     (p,b,t),\quad (x,b,u),\quad (x,s,z),\quad (r,s,t).
                                                                    \tag{4}
$$
The left side of (3) is
$$
 \frac1{n^4}\sum_{p,x,b,z}
   F(p,b)F(x,b)G(x,z)\ H(s,t)\ d(p,z)e(p,P_b x),
$$
where $t=P_b p$ and $s$ is the unique label of $(x,z)$, on the indicated support. For fixed $p,x$ replace $H(s,t)$ by $1/2$. Indeed $s$ and $t$ are separate injective functions of $z$ and $b$, and all the other weights separate between those variables, so the cost is $o(n^2)$ before normalization for each $p,x$. Next replace $G(x,z)$ by $1/2$ at fixed $p,b$ by the same cut estimate. This leaves
$$
       \frac1{4n^3}\sum_{p,b,u}
               F(p,b)H(b,u)e(p,u)\ \mathbb E_z d(p,z).
$$
The common-neighbour estimate in $b$ proves (3). Both cut estimates use signed weights by splitting into positive and negative parts and integrating level sets. No averaging of a cut error against a weight coupling its two variables is used.

Consequently
$$
             B1=1/16+o_{L^1}(1),\qquad
             Bv= (\mathbb E v)/16+o_{L^1}(1)
                                                                    \tag{5}
$$
for any sequence of bounded one-coordinate functions $v$, on either side. Use $d$ equal to the sign of the desired error and take $e$ independent of $p$ or apply the transpose-side result. These statements also hold in normalized $L^2$ by boundedness.

One can split this kernel according to the central bit $G(x,t)$ in (4). In fact the two bits $g(p,u),g(r,z)$ both equal $-g(x,t)$ apart from $o(n^4)$ choices. This is just the original angle estimate, with the other arm costing at most $n$ choices. Therefore in (3) restriction to $g(x,t)=\sigma$ inserts $1_{\{g(p,u)=-\sigma\}}$ in the second factor on the right, with the same $o(1)$ error. Since $g$ has vanishing cut norm, (5) holds for each restricted kernel with constant $1/32$. In particular almost every input cell receives comparable mass from both kinds of centre.

## 3. Two different sign rules

By (2) and (5),
$$
         \langle g,Bg\rangle=4K_3^Y-1/16+o(1).
$$
Thus $K_3^Y=o(1)$ if and only if $Bg=-g/16+o_{L^2}(1)$, equivalently the $B$-mass of same-sign steps averaged over inputs tends to zero. This uses the row-sum formula to convert near equality of the scalar product into vanishing bad mass, then the bounded row sums. On the other hand $Kg=g/16+o_{L^2}(1)$ by two applications of the ordinary angle flip. In terms of (4), for almost every record
$$
            g(p,u)=g(r,z)=-g(x,t),\qquad g(p,z)=-g(r,u).           \tag{6}
$$
The first identities hold without the short reversal hypothesis. Thus on one of the two diagonals the two signs agree, and on the other they are opposite. For either central bit a random starting row and symbol has outgoing mass $1/32+o_{L^1}(1)$ satisfying (6). In particular there are $\Omega(n^4)$ records in each case.

A useful equivalent operator formulation is obtained with the diagonal matrix $D=\operatorname{diag}(g)$ on the grid. Up to $o(n^2)$ error in entrywise $\ell^1$, $DKD=K$ and $DBD=-B$ under the short reversal hypothesis. For any bounded functions $a$ on $X$ and $c$ on $Z$, with $v(p,z)=a(p)c(z)$,
$$
         \langle gv,B(gv)\rangle
               =-\langle v,Bv\rangle+o(1)
               =-\|Av\|_2^2+o(1).                                \tag{7}
$$
The last equality uses the exact partial-transpose identity for product vectors. There is no assertion of positive semidefiniteness for $B$. In particular (7) alone does not contradict (6). The criterion isolates a second family of partial diagonal moves whose marks must flip when three-step simultaneous definitions are rare.

