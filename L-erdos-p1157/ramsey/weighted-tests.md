# Moving tests with an additional matrix weight

[PROOF, provisional hand proof] This gives a second treatment of the first insertion in [two-path count §5](../two-path-count.md). The version of that proof using a diagonal selection and a list lemma has an independent way to avoid comparing incompatible errors. We give a transfer for arbitrary pre-existing positive counts. The two crossed tests can be arbitrary bounded matrices in the indicated coordinates.

## 1. Two messages and an inner product

Use the half case of [moving glue §§3–4](moving-glue.md). Take a partial Latin table $(o,y)\mapsto u$ as input, a test $j$, the tested bit $H_E(j,u)$ in the half host with $N=o(n^3)$, and masks on $(o,y),(o,j),(y,j)$. All variables have the full product denominator. All masks may depend on additional frozen variables with their own probability law. Both bit values occur on a mass bounded below if the accepted mass has positive lower limit. This follows by freezing those variables and then using moving glue, or by selecting one contrary fibre with positive total and negligible mass of one bit. We may include bounded nonnegative mask factors by truncating to positive levels.

Multiply the acceptance by $W(o,y,j)\in[0,1]$ which can also vary with the frozen variables. Suppose for each fixed $\epsilon>0$ a **pointwise** approximation within $\epsilon$ has the form
$$
          \langle a(o,y),b(o,j)\rangle,\qquad
                   \|a\|,\|b\|\le C_\epsilon .                    \tag{1}
$$
Arbitrary real Hilbert spaces may be used, varying with $o$ and the frozen variables. Then positive lower-limit mass after weighting still forces positive lower-limit mass of each bit after weighting. The two arguments of (1) may instead be any two allowed messages independent after conditioning on their common variables in the original product law. One may impose finitely many such weights jointly, even with different pairs of messages.

**Proof.** Suppose some bit has vanishing weighted mass along a subsequence but the total weighted mass stays positive. For fixed small $\eta>0$ there is positive unweighted accepted mass with all the weights $\ge\eta$. In (1) take error $\eta/10$. For one weight form the covariance operator $\mathbb E_y a(o,y)\otimes a(o,y)$ at each $o$ and frozen index, in decreasing eigenvalue order, padding with zeroes. The eigenvalues have sum at most $C_\epsilon^2$. The squared mean of the tail pairing beyond index $s$ in the full product law is at most
$$
                         C_\epsilon^4/(s+1).                      \tag{2}
$$
Indeed at fixed $o,j$ the remaining operator norm of the covariance is at most $C_\epsilon^2/(s+1)$.

Pass to a further subsequence where the mean eigenvalues at each fixed index converge. Their limits have summable series. Choose $s_n\to\infty$ so slowly that the partial sum of the mean eigenvalues through $s_n$ differs from its limiting series sum by $o(1)$. By (2) the pairing beyond $s_n$ is $o(1)$ in mean. For a sufficiently large **fixed** $r$, the vector block $a_{(r,s_n]}$ has arbitrarily small squared mean, by summability. Discard the first messages with $\|a_{(r,s_n]}\|>\eta/(10\max(1,C_\epsilon))$. This costs arbitrarily little mass and is a single allowed restriction. The middle pairing is now pointwise at most $\eta/10$ in absolute value. Quantize the first $r$ coordinates of each message with boundedly many names so their pairing is accurate within $\eta/10$, using the common eigenbasis on the fibre.

Repeat for each weight, making all the deletions cost less than half the positive mass. Keep names with every quantized pairing $\ge\eta/2$. This retains positive unweighted accepted mass and forces every true weight to be $\ge\eta/10$ outside a set of $o(1)$ full mass by (2). The names use finitely many allowed masks. Apply moving glue on a positive part of the finite split. The formerly vanishing bit now has positive weighted mass too. This contradiction proves the claim. In particular no rate of removal in terms of the number of names is needed. The tail deletion depending on just one message is important here.

The same argument permits an approximation within fixed $\epsilon$ outside a set of mass tending to zero. If the approximating factors have bounded **mean square** lengths, truncate both lengths to a fixed bound on their respective messages before the argument, losing arbitrarily little original mass. For example, a uniform bound on the mean over $o$ of the nuclear norm of $W(o,\cdot,\cdot)/n$ suffices by splitting its singular values equally between the factors. Mere approximation in $L^1$ with a complexity depending arbitrarily on the desired error is not used.

## 2. Integrating out a pair of free labels

Freeze any external data including $o$. Let $j,k$ run over two copies of an $n$-set. Take arbitrary functions $A(j,i),B(k,l),D(i,l)$ in $[0,1]$ and two matrices $U,V$ with entries in $[0,1]$. At every $j$ let $i\mapsto d_j(i)$ be a partial injection defined on the support of $A(j,\cdot)$, and likewise $l\mapsto e_k(l)$ on the support of $B(k,\cdot)$. Define
$$
 W(j,k)=\mathbb E_{i,l} A(j,i)B(k,l)D(i,l)
                          U(d_j(i),k)V(e_k(l),j).                 \tag{3}
$$
Then $W$ has (1) on the two messages $j,k$ with a bound depending only on accuracy. No regularity or positivity on a particular diagonal of any of the five arrays is assumed.

Indeed approximate $D$ in normalized cut norm within $\epsilon$ by its conditional mean on boundedly many row and column classes. To see the bound, start with one class on either axis and refine by both sides of any rectangle witnessing error above $\epsilon$. The squared normalized $L^2$ norm of the conditional mean increases by at least $\epsilon^2$ at each step by Cauchy and orthogonality. For each fixed $j,k$ this approximation costs at most $\epsilon$ in (3) by layer cake in the two separate factors. For each class pair the resulting term, apart from a coefficient in $[0,1]$, is
$$
 \left(\mathbb E_i 1_I(i) A(j,i)U(d_j(i),k)\right)
 \left(\mathbb E_l 1_L(l) B(k,l)V(e_k(l),j)\right).
$$
The first parenthesis is the inner product in probability norm of a vector depending only on $j$ and one depending only on $k$, by reindexing along $d_j$ and filling unused coordinates by zero. Both lengths are at most one. The second parenthesis works the same way using $e_k$. Take tensor products and then the direct sum over class pairs. This proves the claimed approximation with a uniform length bound. Equivalently a single arbitrary bounded matrix $D$ connecting the two integrated indices is allowed.

## 3. Application to the path test

Use the notation of [two-path count §§1–5](../two-path-count.md). At fixed $x,o,t$ take $A(j,i),B(k,l)$ to indicate any two selected families of single paths (1)–(2) there. In (3) above choose
$$
  D(i,l)=H(i,v_l),\quad d_j(i)=L(x,P_i y_j),\quad
  e_k(l)=L(x,P_l y_k),\quad U(d,k)=H(d,u_k),\quad V(e,j)=H(e,u_j)
$$
where $y_j=T_o P_j x,\ u_j=P_j x,\ v_l=P_o T_l t$. Undefined values give zero terms. All projections in this display are marked. The injections follow from the Latin property at $y_j$ or $y_k$ and then at $x$. The mass of the crossed paths (3) of that note is exactly the mean of $W(j,k)F(y_k,j)$.

If this mass stays positive, impose either value of $H_E(j,u_k)$ at positive cost. In fact at fixed $x,t$ use position $(o,y)\mapsto u=P_o y$, $k=L(x,u)$, and $j$ as test. The additional position restriction that $k$ exists is allowed. The map between used $k$ and $y$ is injective both ways. The two vector arguments of §2 can now be supplied by $(o,j)$ and $(o,y)$ respectively, and $F(y,j)$ is the third mask. Section 1 applies directly. This proves the first insertion for **any** two selected families giving positive crossed mass. For the other two insertions in (7) of that note use its actual families and its changes of variables after dropping auxiliary restrictions. This shorter first insertion does not need to prescribe the regularity classes of either path.

This argument allows arbitrary crossed tests of the form (3) simultaneously with the first inserted bit. It does not show that an additional mask depending arbitrarily on $(j,k)$ at each $o$ survives that insertion. In particular it gives no way to require an arbitrary pair in the small-reversal graph on precisely that pair of inputs.

