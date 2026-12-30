# Incident tests conditioned on one actual cell

[JOINT PROOF, provisional hand proof] Use the unmarked half hypotheses, $N=o(n^3)$ and $K_+=o(1)$ at output $Y$ from [cycle bias §1](cycle-bias.md). In the first orientation use the clipped skew $d_{ij}$ and $D_i=\mathbb E_j |d_{ij}|$ from [vertex signs §2](vertex-signs.md). Write
$$
 z_i=\mathbb E_j d_{ij}|d_{ij}|,\qquad A_i=D_i-z_i .
$$
Here and below the same estimates apply after transposition. All conditional upper bounds hold in mean positive excess under the original laws. For the mixture over the two vertex classes $\langle z_i\rangle=0$ exactly by skew.

## 1. Conditional law

Sample $k\to i\to j\to k$ at $t$, and put $c=(i,b_i,t)$, $u_c(j)=f(j,b_i)g(j,t)$. Write $M$ for the mean of the three signs of [cycle bias §2](cycle-bias.md), $\epsilon_c=\mathbb E[|M|-1/3\mid c]$ and $\epsilon_i=\mathbb E_{c\mid i}\epsilon_c$. Throughout one can replace the cell law by a uniform vertex and then a uniform cell there, since the total variation error vanishes by the degree estimates. Empty fibres carry zero values.

At fixed $c$, in any bounded product test of the incoming and outgoing endpoints, we may remove the closing arc by cut discrepancy as in [vertex signs §2.1](vertex-signs.md). For tests of $i,j$ and $i,k$ the resulting densities against the uniform product are
$$
                 (1+u_c(k))(1-u_c(j)).                             \tag{1}
$$
This means a product test estimate in cell absolute average, with the functions of $i,j$ and $i,k$ allowed to vary with the order. Indeed the full incoming density is $4G(k,t)F(k,b_i)$ and the outgoing density is $4G(j,t)(1-F(j,b_i))$, up to vanishing mean errors. The two linear terms in each expansion vanish by the two shadow cuts at fixed $i$, summed on the actual cells. One may also allow each function to depend on the corresponding value of $u_c$ and take bounded linear combinations with cell-dependent coefficients. Multiplication by $u_c$ only permutes the two linear terms up to signs. The normalization follows from the same estimates with constant tests, using $\mathbb E_j u_c(j)=o_{L^1(c)}(1)$ by the shadow cut on the two diffuse endpoints. In particular this is not a total variation estimate for the conditional pair law.

Let $T_c(j)\in[-1,1]$ be a test of this form. Use $A=-T_c(k)$ and $B=T_c(j)$. Conditional on either full arc including $t$, the cell $c$ is known. Thus by [cycle bias (4)](cycle-bias.md), then the two opposite factors in (1),
$$
     \mathbb E[(A+B)M\mid c]=2\langle T_c,d_{i,\cdot}\rangle+o_{L^1(c)}(1).
$$
Use $|A+B|\le1+AB$, $|A+B|\le2$ and (1) once more. This gives
$$
 6\langle T_c,d_{i,\cdot}\rangle
    \le 1+\langle T_c,u_c\rangle^2-(\mathbb E_j T_c(j))^2+6\epsilon_c.       \tag{2}
$$

## 2. First absolute moment of the Gram matrix

Take $T(j)=\operatorname{sign}d_{ij}$, using any fixed signs at ties. Let $r_i=\mathbb E_j T(j)$, $b_c=\langle T,u_c\rangle$. By [angle Gram (5)](angle-gram.md) with the absolute value test,
$$
     \mathbb E_{c,c'\mid i}|\langle u_c,u_{c'}\rangle|=A_i+o_{L^1(i)}(1).
$$
Here $c,c'$ are independent actual cells at $i$. This use of that lemma needs only the occupied transitive test, as checked in cycle bias §2. By Cauchy against $\mathbb E_{c\mid i}\operatorname{sign}(b_c)u_c$,
$(\mathbb E_{c\mid i}|b_c|)^2\le A_i+o_{L^1(i)}(1)$.

For any constant $q\ge0$ on a cell fibre, if $q\le v_c^2+e_c$ with $v_c,e_c\ge0$, then
$$
             q\le(\mathbb E_{c\mid i}v_c)^2+2\mathbb E_{c\mid i}e_c .
$$
Indeed $q\le\sqrt q\,v_c+e_c$ holds in both ranges of $v_c$ and one can use Young's inequality. Apply this to $q=(6D_i-1+r_i^2)_+$ and $v_c=|b_c|$ in (2), including its positive excess in $e_c$. We obtain
$$
  \boxed{\quad 5D_i+z_i+r_i^2\le 1+12\epsilon_i,\qquad
          \langle D_i\rangle\le 1/5+(12/5)\langle\epsilon_i\rangle+o(1).\quad}  \tag{3}
$$
The order of conditioning is material here. Applying Cauchy to the mean of $b_c^2$ would give only the Hilbert–Schmidt comparison of vertex signs. The slope in (3) is relatively expensive when many cycles have equal signs.

## 3. Erasing part of the test

Choose an arbitrary array $W_{ij}\in[0,1]$ on input pairs. Put $L_i=\mathbb E_j W_{ij}$ and $h_i=\mathbb E_j W_{ij}|d_{ij}|$. With $T$ as above use
$$
        T_c(j)=(1-W_{ij})T(j)+s_c W_{ij} u_c(j).
$$
Choose $s_c\in[-1,1]$ to minimize the absolute inner product with $u_c$. Writing $b_c^*=\langle(1-W_{i,\cdot})T,u_c\rangle$ gives the minimum $(|b_c^*|-L_i)_+$. The loss in the left hand inner product of (2) is at most $2h_i$. Now $(\mathbb E_{c\mid i}|b_c^*|)^2\le(1-L_i) A_i$ in mean positive excess by the same Gram argument. Since $|b_c^*|\le1-L_i$, we have
$$
    (|b_c^*|-L_i)_+\le \frac{(1-2L_i)_+}{1-L_i}|b_c^*|
$$
with zero extension at one. Use the scalar inequality in §2 with $q=(6D_i-1-12h_i)_+$. Writing $\phi(L)=1-(1-2L)_+^2/(1-L)$ with $\phi(1)=1$ gives
$$
        P_i:=5D_i+z_i\le1-\phi(L_i)A_i+12h_i+12\epsilon_i .          \tag{4}
$$
A linear consequence is
$$
         \boxed{\quad P_i\le 1-5L_i/18+12h_i+12\epsilon_i.\quad}      \tag{5}
$$
In fact $\mathbb E_j(|d_{ij}|-1/3)_+\le\epsilon_i$ by the two incident tilts and conditional Jensen. The row mean of $d$ is negligible in absolute mean. Hence $z_i\le D_i/6+\epsilon_i$, by keeping the positive entries and using $u^2\le u/3+(u-1/3)_+$ there. Thus $A_i\ge(5P_i-36\epsilon_i)/31$. Substitution in (4) gives a saving at least $5\phi/(31+5\phi)$ against $1+12h_i+12\epsilon_i$. For $L_i\le1/2$, $\phi(L_i)\ge2L_i$, proving (5). For $L_i\ge1/2$ use $D_i\le(1-L_i)/3+h_i+\epsilon_i$ and $P_i\le31D_i/6+\epsilon_i$, since $31(1-L_i)/18\le1-5L_i/18$ there.

For instance if $\langle D_i\rangle\to1/5$ and $\langle\epsilon_i\rangle\to0$, then the fraction of input pairs with $|d_{ij}|\le t$ tends to zero for each fixed $0\le t<5/216$. Apply (5) with this indicator and cancel $\langle z_i\rangle$. For an actual omitted occurrence mask $D$ of mean $e$ and score $S_D=\mathbb E DQ$, put
$$
 W_{ij}=\tfrac12\big[(1-d_{ij})\mathbb E(D\mid i\to j)
                       +(1+d_{ij})\mathbb E(D\mid j\to i)\big].
$$
Use the original arc law averaged over the matching, with zero at empty fibres. The load formula of cycle bias §2.1 and [threshold signs §6](threshold-signs.md) give $\langle L_i\rangle=e+o(1)$ and $\langle h_i\rangle\le(e-S_D)/2+3\langle\epsilon_i\rangle/2+o(1)$. Consequently
$$
       \langle D_i\rangle\le 1/5-e/18+6(e-S_D)/5+6\langle\epsilon_i\rangle+o(1).
$$
This bound helps for a mask with almost full score and little monochrome excess. It has not been used to claim an arbitrary quarter-deletion result.

