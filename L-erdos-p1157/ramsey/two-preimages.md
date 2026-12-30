# Distinguishing moderate correlations from near duplicates at length three

[PROOF, provisional hand argument] Keep the hypotheses and notation of [concentrated pairs](concentrated-pairs.md) including the half regime, and set
$$
      a_0=\Delta_Y+D(g), \qquad a_F=a_0+D(h).
$$
These quantities tend to zero. Write $d$ for normalized Hamming distance. Use two scales $L,K\ge1$ for columns of $f$. Neither is required to stay bounded. Assume the following conditions.

* For every $\eta,\delta>0$, after discarding at most $\delta n$ indices, each retained column has at most $O_{\eta,\delta}(L)$ retained partners with inner product at least $\eta$.
* For every $\delta>0$, after discarding at most $\delta n$ indices, for some fixed radius $r_\delta>0$ each retained column has at most $O_\delta(K)$ retained partners at distance at most $r_\delta$.

The retained sets in different uses need not agree. The second condition only concerns sufficiently close partners. In particular it allows unbounded numbers of partners at every distance larger than the chosen radius. The first condition always holds with $L=nD(f)$.

## 1. Statements

Suppose
$$
                 L^2 a_0/n=o(1),\qquad K a_0=o(1).                \tag{1}
$$
Under $K_3^Y=o(1)$ the following lower tails hold for a uniform triangle $\tau=(a,s,t),(r,b,t),(r,s,c)$ with all outer pairs absent:
$$
 \lim_{\lambda\downarrow0}\limsup_n
        \Pr_\tau(Q_Y(a,b,c)\le\lambda)=0,\qquad
 \lim_{\lambda\downarrow0}\limsup_n
        \Pr_\tau(m(a,b,c)D(g)\le\lambda)=0.                       \tag{2}
$$
Here $Q_Y=(2/n)\sum_{(p,b,z)\in E}g(p,c)g(a,z)$ and $m$ is the number of representations of the outer triple. This sharpens the bound with $a_0$ when the angle error dominates.

If, in addition,
$$
                       L D(g)=o(1),\qquad K a_F=o(1),             \tag{3}
$$
then
$$
                            \liminf_n K_3^Y>0.                    \tag{4}
$$
There is a dual result interchanging $f,h^\top$ and transposing $g$. Unlike [concentrated pairs](concentrated-pairs.md), we do not need $L\Delta_Y=o(1)$ or $L D(h)=o(1)$. For example, if $K=O(1)$, $L=O(\sqrt n)$ and $D(g)=o(1/\sqrt n)$, the result requires no additional rate on the angle error or on $D(h)$. In this example the first hypothesis on partners holds if $D(f)=O(1/\sqrt n)$.

## 2. Resampling within the same outer triple

Assume $K_3^Y=o(1)$. If the first part of (2) fails, pass to a subsequence and a set of outer triples of positive triangle mass on which $Q_Y\le o(1)$ at a single vanishing tolerance. By [concentrated pairs §1](concentrated-pairs.md), restrict further to $m\ge\lambda_0/a_0$ with $\lambda_0>0$ sufficiently small and fixed, retaining positive mass. Independently resample a second uniform representation of the **same** $(a,b,c)$, with internal index $s'$. Each of the two triangle marginals has bounded density relative to the original law. For $A_b=\{p:F(p,b)=1\}$, on this sample we have
$$
 f(p,s)=g(p,c)g(a,L(p,b))=f(p,s')\quad (p\in A_b)                \tag{5}
$$
apart from $o(n)$ rows in mean. Indeed the middle sign is positive when $F(p,s)=1$ outside negligible mass by [reverse words (6)](../reverse-words.md), and that event has size $n/4+o_{L^1}(n)$ while $|A_b|=n/2+o_{L^1}(n)$. The upper bound on $Q_Y$ leaves $o(n)$ additional positives in mean. The same proof applies to $s'$.

For any prescribed $\beta,u,v$ the key bound is
$$
          \Pr(b=\beta,\ s=u,\ s'=v)\le C a_0/n^2.                 \tag{6}
$$
The pair $b,s$ has atoms $O(1/n^2)$ since it allows at most $n$ choices of triangle. Given the first triangle, the second $s'$ has atoms at most $1/m$ by linearity. The bound includes the possibility of identical representations. The singletons $b,s,s'$ have atoms $O(1/n)$ by their triangle marginals.

Discard at most $\delta n$ indices using the near-duplicate hypothesis, with $\delta$ sufficiently small that requiring $b,s,s'$ all retained leaves positive mass. Fix $0<\rho\le r_\delta$ sufficiently small. The event $d(f_s,f_{s'})\le\rho$ on the retained indices has probability $O_\delta(K a_0)=o(1)$ by conditioning on the first triangle. We thus have a set of positive mass with $|D|\ge\rho n$, where
$$
                     D=\{p:f(p,s)\ne f(p,s')\}.
$$
Trim (5) and the degree estimate to have $|D\cap A_b|=o(n)$ and $|A_b|=(1/2+o(1))n$ uniformly. This already gives $\langle f_s,f_{s'}\rangle\ge-o(1)$.

Use the first partner condition at $\eta=\rho/8$ with a new small deletion, now on $b$ only. For each fixed $s,s'$ the possible $b$ among these records number $O(L)$. Indeed any $l$ such columns have mean vector with squared norm at least $\rho/4$ by Cauchy–Schwarz on $D$, and at most $\rho/8+O(L)/l$ by the partner condition. It follows from (6) that the joint mass at any $s,s'$ on this positive subevent is $O(L a_0/n^2)$.

We claim that $\langle f_s,f_{s'}\rangle=o(1)$ in probability there. For each fixed $\eta'>0$, discard at most $\delta' n$ indices on $s,s'$ using the first condition anew. There are $O_{\eta',\delta'}(nL)$ retained pairs with inner product at least $\eta'$, carrying mass $O_{\eta',\delta'}(L^2 a_0/n)=o(1)$. The lost mass is $O(\delta')$ by the original singleton bounds, so let $\delta'$ decrease to zero. The lower bound on the inner product proves the claim.

Consequently $|D|/n\to1/2$ on the retained event in probability. Since $D$ avoids $A_b$ up to vanishing errors, we now have
$$
                            f_s f_{s'}\simeq f_b                  \tag{7}
$$
in Hamming distance. Trim to a uniform vanishing tolerance. Each fixed pair $s,s'$ now has at most $O_\delta(K)$ possible $b$, since any two such columns are at distance at most $r_\delta$ and $b$ is still in the first retained set. By (6) the total mass of these records is $O_\delta(K a_0)=o(1)$. This contradicts positive mass and proves the first assertion of (2).

To obtain the second assertion, on a putative positive mass with $mD(g)\le\lambda_n\to0$, use the low-singular-value approximation in [concentrated pairs §3](concentrated-pairs.md) with cutoff parameter $L'=\max(1,\lambda_n/D(g))$. That estimate for $Q_Y$ needs only $L'D(g)=o(1)$, with no angle loss. It gives $Q_Y\to0$ in probability there, a contradiction.

## 3. Dispersion on a fixed hole

Under (3), (2) implies $m/L\to\infty$ in probability. Therefore [concentrated pairs §4](concentrated-pairs.md) up to the active agreement applies with the first partner condition. At a uniform eligible hole $a,b$ independently resample $c,c'$ by two triangles there. Now the two outer triples may be different. By [five reversals §4](../five-reversals.md) there is positive mass at some fixed distance $d(g_c,g_{c'})\ge\rho'>0$. Their difference set avoids $A_b$ apart from $o(n)$ positions in mean, by active agreement.

Again require $b$ retained under the near-duplicate condition for a sufficiently small new deletion. At $\eta=\rho'/8$ in the first condition, after a further small deletion the possible $b$ for a fixed pair $c,c'$ number $O(L)$ on the uniformly trimmed event, as in §2. Here the pair $b,c$ has atoms $O(1/n^2)$ with no extra factor $a_0$. Thus the pair $c,c'$ has atoms $O(L/n^2)$. Its mean squared inner product in $g$ on this event is $O(LD(g))=o(1)$. The difference set has asymptotic density one half, so $g_cg_{c'}\simeq f_b$. The near-duplicate bound improves the number of possible $b$ to $O(K)$ after trimming, by the same argument as for (7).

The pair $c,c'$ now has atoms $O(K/n^2)$. Apply the final pairing in [concentrated pairs §4](concentrated-pairs.md) at scale $K$ using $K a_F=o(1)$. The two pairs involving $b$ have always remained diffuse. The $h$ inner products vanish in mean square and the glued lists lose only $O(K\Delta_Y)$ in the parity test. This contradiction proves (4).

