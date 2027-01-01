# Three simultaneous shifts and the conditional label scale

[PROOF, provisional hand proof] Use [fifteen rank](fifteen-rank.md), with cut convergence to half, $K=o(n)$ and $U_{15}=o(n^3/K)$. No extra bound on the number of four-sets is needed until §4. In particular the statements about labels use the absence of many short **three-owner** targets, without requiring an extra edge.

## 1. Signs on one true entry

Choose a uniform actual entry $(x,y,z)$. Given it, choose the three independent posterior keys $D,E,L$ and second draws $s,t,v$ on $X,Y,Z$ respectively, using [short triangles §3](short-triangles.md) with fixed private threshold below $1/16$. For distributional statements involving an ordinary key law we may equivalently use the uniform page conditioned on the first output. The keys on exceptional vertices can be defined arbitrarily.

Put $a=f(s,y)$, $b=f(x,t)$, $c=g(x,v)$. Up to $o(1)$ probability, the three signed two-by-two arrays, with original coordinates first, are
$$
      f:\begin{pmatrix}1&b\\a&ab\end{pmatrix},\qquad
      g:\begin{pmatrix}1&c\\-a&-ac\end{pmatrix},\qquad
      h:\begin{pmatrix}1&-c\\-b&bc\end{pmatrix}.                 \tag{1}
$$
This follows by (7) of fifteen rank on each axis, then (2) there on each pair of axes. For the latter the distribution on the pair of original vertices is pointwise at most $(2+o(1))$ times the uniform product, and the two draws given those vertices are unchanged. Each individual error is charged before intersecting the three tests. The original triple law need not be dominated by a constant times uniform on triples.

The three bits are asymptotically independent fair signs, even in mean total variation conditional on the actual entry. Indeed they are conditionally independent by construction. For $a$, average the conditional signed degree at key $D$ given $x$ and use Jensen. Averaged over uniform $x,y$ this tends to zero in mean absolute value by (7)–(8) there and the posterior comparison. Pass to the actual edge by bounded pair density. This applies to the other two bits as well.

At the eight triples formed by keeping or changing each original coordinate, the product of the three signs is $(-1)^j$ for $j$ changes. In particular every **two** changes give three owners with probability $1/4+o(1)$ and exactly one occupied pair otherwise. The probability of an actual entry at any changed position is $o(1)$. Given the original and the other changes there is at most one required value of the remaining changed variable. Use the trimmed kernel bound of [short triangles (7)](short-triangles.md), with arbitrarily small trimming loss. With three changes the all-negative case has probability $1/4+o(1)$ and the other cases have two owners. The common event $a=b=c=-1$ does not give three simultaneous two-change successes. For example $XY$ needs $a=b=-1$ while $XZ$ needs $a=1,c=-1$. In fact the three two-change events are disjoint up to $o(1)$.

## 2. A score on two keys

For independent uniform $D,E$ and the ordinary normalized page laws set
$$
    R_{DE}(z)=\sum_{s,t}\sigma_D(s)\sigma_E(t)f(s,t)g(s,z)h(t,z).
$$
Under the actual entry and posterior sampling,
$$
                    R_{DE}(z)=1-o_{L^1}(1),\qquad
                    R_{DE}(v)=-1+o_{L^1}(1).                     \tag{2}
$$
These are precisely the two-change and three-change signs. Replacing the two conditional draws by the normalized page laws costs $o(1)$ by the single-key posterior comparison and bounded density on the original pair. The key marginal is also $o(1)$ in total variation from the independent uniform key pair. Indeed with independent posterior experiments, conditioning on $F(x,y)=1$ weights the keys by their conditional occupancy, $1/2+o_{L^1}(1)$ by (7) of fifteen rank. This last assertion is about **two** keys.

At a uniform $z_0$ independent of both keys, $R_{DE}(z_0)=o_{L^1}(1)$. To see this use (5) of [short triangle parity](short-triangle-parity.md) on $g$ against $s\mapsto f(s,t)$ for each fixed $t$, and use (8) of fifteen rank to remove the mass bias. This is uniform in $t$, so the remaining average is harmless. Hence the lists
$$
                       I_{DE}=\{z:R_{DE}(z)>1/2\}
$$
have mean size $o(n)$ and capture the actual label with probability $1-o(1)$. Yet a fresh shift at the label misses the same list with probability $1-o(1)$. In particular the conditional law of an actual label given the two keys and that of its shift are asymptotically singular on average. By (3) and (9) of fifteen rank, the open path $P_D y$ with input drawn from $\sigma_E$, on definition, also misses this list except with $o(1)$ probability.

## 3. No list of size $O(n/K)$ captures positive mass

This is a lower scale for the same prediction problem. Write $\lambda_D,\lambda_E$ for the **unnormalized** page laws and put
$$
             m_{DE}(z)=\sum_{x,y:T(x,y)=z}\lambda_D(x)\lambda_E(y).
$$
Then
$$
             \boxed{\quad\mathbb E_{D,E}\sum_z m_{DE}(z)^2
                                      =o(K/n).\quad}              \tag{3}
$$
The expectation is over independent uniform keys. There is no trimming in (3).

Indeed $\max_z m_{DE}(z)\le\|\lambda_D\|_2\|\lambda_E\|_2$ with counting norms since each label is a matching. Also $\mathbb E\|\lambda_D\|_2^2=\mathbb E\|\lambda_E\|_2^2=K/n$ by the two ordinary cube identities. Drop $t$ with $\lambda_E(t)>B K/n$ for a fixed large $B$. The mean mass lost is at most $1/B$. Since the two keys are independent the mean loss in the left of (3) is at most $2K/(n\sqrt B)$ by Cauchy, bounding the difference by twice the maximum times the discarded mass.

At each key pair choose a closest sign product in the $XY$ matrix under the original laws. By (2) of fifteen rank the mean error mass is $o(1)$. Dropping all its errors costs $o(K/n)$ by exactly the same maximum bound and Cauchy. The remaining actual entries lie in two positive rectangles of the product. Bound the total square by twice the sum of the squares for the two rectangles.

In one rectangle take two actual entries $(x,y,z),(s,t,z)$ of the same label, with weight $\lambda_D(x)\lambda_D(s)\lambda_E(y)\lambda_E(t)$. If $F(s,y)=0$, then $(s,y)$ is a product approximation error. At this fixed pair sum first over $z$, with the other two coordinates then specified by matchings. The resulting bound is the error mass times $\|\lambda_D\|_2\|\lambda_E\|_2$, since the $x$'s and $t$'s are separately distinct. Its mean is $o(K/n)$.

Otherwise $F(s,y)=G(s,z)=1$ on the actual entry $(x,y,z)$. Use $\lambda_E(t)\le B K/n$, then average $\lambda_E(y)$ over its independent key, giving at most $1/n$. Dropping the rectangle and the other restrictions leaves at most $BK/n$ times (6) of fifteen rank with no transport. This is $o_B(K/n)$. Taking $B$ arbitrarily large proves (3). The loss at repeated entries is included.

For any lists $J_{DE}$ of mean size $O(n/K)$, even chosen after seeing all entries and all keys, the mean mass $\mathbb E\sum_{z\in J_{DE}}m_{DE}(z)$ tends to zero by Cauchy. By (8) of fifteen rank, changing to normalized page laws costs only the fixed limiting normalization and $o(1)$ in this bounded test. Restricting to actual pairs and using the posterior comparison as in §2 proves the list assertion. In particular $|I_{DE}|/(n/K)$ tends to infinity in probability. Otherwise on a positive fraction of key pairs one could keep the whole list and discard it elsewhere. Thus the useful prediction scale is strictly between $n/K$ and $n$, if (1) of fifteen rank holds. A family of lists on any one pair with mean size $O(n/K)$ and a positive lower bound on success forces $U_{15}=\Omega(n^3/K)$ under the other assumptions.

## 4. Direction of the fourth test

Use $A_z,B_z,C_z,D_z$ from [short triangle reversal §1](short-triangle-reversal.md). Let $M,R,L,W,V$ have the meanings there, with $L$ now the signed order discrepancy. By (1) above,
$$
             M=1/8+o(1),\qquad R=M+o(1),\qquad
             V=o(1),\qquad W+L=1/8+o(1).
$$
Indeed the outer arms of a two-step path are present precisely when both displacements have negative signs at the original row and column up to $o(1)$ mass. The forward test there is then positive. This derives saturation of the forward test without imposing it.

Put $I=n^{-2}\sum_{z,i,j}\min(C_z(i,j),C_z(j,i))$. On this common mass either orientation failing costs at most $M-R$, so $W\ge I-2(M-R)$. If the number $N$ of actual four-sets on at most seven vertices is $o(n^3/K)$, the trimming argument of short triangle reversal §2 gives $W=o(1)$. Consequently $I=o(1)$ and $L\to1/8$. Thus all three pairs of ordered two-step laws separate in total variation after normalization. Conversely a positive lower limit of $I$ in even one orientation forces $U_{15}+N=\Omega(n^3/K)$. The implication uses the hypotheses of fifteen rank other than its small-target assumption by taking a contradicting subsequence. This does not show that the common mass is positive.
