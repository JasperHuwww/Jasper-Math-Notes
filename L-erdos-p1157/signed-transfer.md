# Transferring a signed column comparison through actual edges

[PROOF, local draft for audit] Work at half density with subcubic box count, $K_5(X,Z;Y)=o(1)$ and saturation $\mathcal R\to1$. Use [metric completion §2](metric-completion.md) for the signed isometries, and [rigid pairs §1](ramsey/rigid-pairs.md) for the notation and the two angle rules. The two-pivot test below extends the middle column comparison of that note. It applies to near negatives as well as near equals. There is no requirement of opposite signs in $f$ for the paired rows.

## 1. Comparing at every actual edge of the first column

Write $g^x$ for a sign row, $g_t$ for a sign column and
$$
          D_b(x)= f(x,b) g_{\Phi_b x}.
$$
As in the cited notes $\simeq$ for sign vectors denotes vanishing ordinary normalized Hamming distance in probability, also on subevents without renormalization. Diffuse laws in $r$ coordinates have atom bounds $O(n^{-r})$ up to deletion of mass $o(1)$. We use
$$
\begin{aligned}
 d(D_b(x),D_b(p))&=d(g^x,g^p)+o(1),\\
 d(h(b,t)g^{\Phi_b^{-1}t},h(b,v)g^{\Phi_b^{-1}v})&=d(g_t,g_v)+o(1).
\end{aligned}                                                    \tag{1}
$$
In each line the two input pairs with $b$ must separately be diffuse. The comparison also permits multiplying both occurrences of either input vector by $-1$. The two angle rules, for diffuse actual angles, are
$$
\begin{aligned}
 (x,b,t),(p,d,t)&\quad\Longrightarrow\quad
      D_b(p)\simeq -D_d(x),\qquad f(p,b)=-f(x,d),\\
 (x,b,t),(x,d,v)&\quad\Longrightarrow\quad
      g^{\Phi_b^{-1}v}\simeq g^{\Phi_d^{-1}t},\qquad h(b,v)=-h(d,t).
\end{aligned}                                                     \tag{2}
$$
One also has $D_b(x)(p)=-D_b(p)(x)$ for diffuse $(b,x,p)$ by skew symmetry.

**Lemma.** Take a middle column $b$ and an actual edge $(x,c,t)$, assuming $(x,c),(b,x),(b,t)$ separately diffuse and
$$
                          D_b(x)\simeq g_t .
                                                                  \tag{3}
$$
No actual edge at $x,b$ is required. For a fresh row $p$ of conditional atom size $O(1/n)$ given these data, on the event $F(p,b)=1$ we have
$$
                          D_c(p)\simeq D_b(p).
                                                                  \tag{4}
$$
If $c=b$ this is immediate. Otherwise let $(p,b,u)$ be the actual edge. The law of $u$ on this event also has conditional atoms $O(1/n)$. By skew symmetry and (3),
$$
                         g(x,u)=-g(p,t).
$$
The two signs may be tested despite the coupling because $p$ was fresh. We give both cases.

* If $g(p,t)=1$, let $(p,d,t)$ be the actual edge. Apply (2) at $t$ and at $p$. This gives
$$
 D_c(p)\simeq-D_d(x),\qquad
 g^{\Phi_d^{-1}u}\simeq g^{\Phi_b^{-1}t},\qquad h(d,u)=-h(b,t).
$$
By (1) and (3), $h(b,t)g^{\Phi_b^{-1}t}\simeq g^x$. Applying (1) at $d$ gives
$D_d(x)\simeq h(b,t)D_d(\Phi_d^{-1}u)=-g_u$, proving (4).
The two angles are diffuse from $(x,t,p)$ and $(p,b,t)$ respectively, using actual edge decoding. The pair $(d,x)$ is diffuse since $d$ has conditional atom bound $O(1/n)$, and $(d,u)$ is a cross of the second angle.

* If $g(p,t)=-1$, then $g(x,u)=1$. Take the actual edge $(x,e,u)$. Apply (2) at $u$ and at $x$, obtaining
$$
 D_e(p)\simeq-D_b(x)\simeq-g_t,\qquad
 g^{\Phi_c^{-1}u}\simeq g^{\Phi_e^{-1}t},\qquad h(c,u)=-h(e,t).
$$
This time (1) at $e$ gives $h(e,t)g^{\Phi_e^{-1}t}\simeq -g^p$. Thus (1) at $c$ gives $D_c(p)\simeq-h(e,t)D_c(\Phi_c^{-1}u)=g_u$.
The angle at $u$ is diffuse because $(b,x,p)$ determines it and can be recovered. The angle at $x$ is diffuse from $(x,c,u)$. The pairs $(e,p),(e,t),(c,u)$ are covered by these angles, and $(c,p)$ by fresh sampling.

Here and below, the law of any two vertices in different parts of a diffuse actual angle is diffuse whenever that pair leaves at most $n$ choices, as applies to all the pairs used above. This finishes the lemma.

## 2. A signed step through a paired row

Let $I$ index a linear matching of pairs $x_i^+,x_i^-$ with $g^{x_i^-}\simeq -g^{x_i^+}$, uniformly in $i$. For a symbol $t$ write
$$
 a_i(t)=g(x_i^+,t),\qquad
 X_i(t)=x_i^{a_i(t)},\qquad H_i t=b(X_i(t),t),
$$
where $b(x,t)$ denotes the column of the actual edge. Off $o(n^2)$ exceptions there is precisely one active partner at $t$. Ignore exceptions. For each fixed $i$, $H_i$ has fibres of size at most two, and for fixed $t$ the images across $i$ are distinct. On $Y$ use the array
$$
                    B_b(j)=D_b(x_j^+)
$$
of **full** column vectors with the mean normalized Hamming metric.

Suppose $t,t'$ have diffuse one-point marginals with $g_t\simeq \sigma g_{t'}$, $\sigma=\pm1$ allowed to depend on the pair. For fresh uniform $i$ we have
$$
        a_i(t)=\sigma a_i(t'),\qquad B_{H_i t}\simeq B_{H_i t'} .
                                                                  \tag{5}
$$
In particular signed transfer through $H_i$ preserves ordinary closeness of the output arrays and the correct external sign, even when the input columns are nearly opposite.

To prove this choose another fresh uniform $j$. Write $x=X_i(t),x'=X_i(t'),p=X_j(t),p'=X_j(t')$ and $b=H_i t,c=H_i t',d=H_j t,e=H_j t'$. The signs at both indices agree up to $\sigma$ by sampling independent representatives. Hence $g^{x'}\simeq\sigma g^x$ and $g^{p'}\simeq\sigma g^p$. All angle tests at $t,t'$ are diffuse by independence and bounded multiplicity. In particular
$$
 D_b(p)\simeq-D_d(x),\qquad D_c(p')\simeq-D_e(x').
$$
The pairs $(b,x'),(b,t')$ are diffuse. For the first use at most two choices of row given $i$, and bounded fibres of $H_i$ in $t$. For the second vary $i$ given $t,t'$. Thus $D_b(x')\simeq\sigma D_b(x)=\sigma g_t\simeq g_{t'}$ by (1).

If $F(p,b)=1$, apply (4) to $b,(x',c,t')$ and $p$. Otherwise $F(x,d)=1$ and the same argument with $i,j$ interchanged gives $D_d(x)\simeq D_e(x)$. By (1) at $c,e$, this implies $D_b(p)\simeq D_c(p)$ as well, since the factors $\sigma$ cancel. In both cases replace the active representative $p$ by $x_j^+$ with (1), paying the same sign at both columns. Their pair laws with $x_j^\pm$ are diffuse by the fresh choice of $j$. Averaging proves (5).

This step uses real arrows in the direction $Z\to Y$. It does not assert that the $H_i$ are invertible. In particular a separate argument is needed for comparisons starting on $Y$.

## 3. Testing a specified red row

Say that $b,c$ agree on $A_c=\{x:F(x,c)=1\}$ if for a fresh uniform $x$ on the unconditioned event $x\in A_c$ we have $D_b(x)\simeq D_c(x)$. Take any joint law of $b,c$ with diffuse individual marginals. If they agree on $A_c$, then they also agree on $A_b$. In fact we have the following stronger statement. Take a possibly dependent row $p$ with $(b,p),(c,p)$ both diffuse. Then
$$
          F(p,b)=1\quad\Longrightarrow\quad D_c(p)\simeq D_b(p).
                                                                  \tag{6}
$$
This includes the former assertion by taking $p$ fresh.

To prove (6), draw a uniform $x$ independently of $b,c,p$, requiring $F(x,c)=1$ and $G(p,t)=1$ at the actual $t=\Phi_c x$. For all but negligible probability of $c,p$ the chance of success is $1/4+o(1)$, since it is the fraction of $t$ with $H(c,t)=G(p,t)=1$, by the common-neighbour estimate from cut discrepancy and diffuseness of $c,p$. By agreement on $A_c$ we have (3) on the success event. Apply **just the first case** of the proof of (4). It never needs to evaluate (3) at $p$ or apply skew symmetry to a dependent triple. Indeed $(x,c,p)$ and $(p,b,t)$ are diffuse since $x$ is fresh and $t$ has conditional atom bound $1/n$. This covers both angles including the pair $(d,x)$ of §1 as a cross of the first angle. The pairs $(b,x),(b,t)$ are diffuse for the same reason. We obtain (6) on success. Its conclusion does not depend on $x$, so the lower bound on success proves it without the extra draw.

## 4. Extending agreement to every paired direction in mean

The following reverse step is convenient. For $b$ and $i$ select one of $x_i^\alpha$, $\alpha=\pm1$, with probability $1/2$ each. At $x=x_i^\alpha$ take $t$ with weight $w_b(x,t)/4$, where $w$ is one at a real edge and $4m(x,b,t)/n$ at a missing outer triple, zero otherwise. Call this step $Q_i b$. It has exterior sign
$$
                          \lambda=\alpha f(x,b).
$$
We will use these as bounded measures, with no row-by-row normalization. Each of the three pair marginals of $w$ is at most four, with mean absolute error $o(1)$ from one by the common-neighbour count in [large classes §1](ramsey/large-classes.md). Thus the mass per $i,b$ is at most one and is $1/4+o(1)$ in mean absolute error. At fixed $i$ each $t$ has incoming mass at most one summed over $b$. At fixed $b,t$ the sum over $i$ is bounded by an absolute constant. Under any diffuse $i,b$ law the pairs $i,t$ and $b,t$ are diffuse. By the actual and missing triple comparison from [metric completion §2](metric-completion.md), and (1) at the paired rows, we have
$$
          \lambda g_t\simeq D_b(x_i^+),\qquad \lambda=a_i(t).
                                                                  \tag{7}
$$
For the second assertion use $g(x,t)=f(x,b)$ on the support of $w$, and the diffuse $i,t$ law. In particular with $z=X_i(t)$ one has $D_b(z)\simeq g_t$.

**Extension lemma.** If $b,d$ with diffuse one-point marginals agree on $A_b$, then $B_b\simeq B_d$.

By (6) they also agree on $A_d$. For fresh $i$ draw $t$ by $Q_i b$ and put $c=H_i t$. The pairs $i,b$ and $i,c$ are diffuse by the marginal bounds and the fibres of $H_i$. The pair $b,t$ is diffuse as well. Consequently $b,(z,c,t)$ satisfy §1, and $b,c$ agree on $A_b$. Furthermore
$$
                    D_c(x_i^+)\simeq a_i(t) g_t\simeq D_b(x_i^+)
                                                                  \tag{8}
$$
by (1) and (7).

Fix a small $\rho>0$. If $|A_b\cap A_d|<\rho n$, then $A_b\cup A_d$ misses at most $(\rho+o(1))n$ rows in mean on this event, by the degree estimates. Hence testing $D_d,D_b$ at $x_i^+$ fails by more than any fixed tolerance with mass at most $O(\rho)+o(1)$, by the fresh choice of $i$.

On the remaining event take a fresh $x$ uniform in $A_b\cap A_d$. The atom bound conditional on all data is $1/(\rho n)$. The agreements on $A_b$ show $D_c(x)\simeq D_d(x)=g_v$, where $v=\Phi_d x$. Now (4) applied to $c,(x,d,v)$ proves agreement of $c,d$ on $A_c$. Its pair hypotheses hold because $x,v$ both have bounded conditional atoms of order $1/n$ and $c,d$ have diffuse marginals. By (6) this gives agreement on $A_d$ too. Apply (6) **again**, with $p=z$, at the actual edge $(z,c,t)$, using diffuseness of $(z,c)$ and $(z,d)$ from the bounds on $i,c$ and the original fresh $i$ with $d$. It follows that $D_c(z)\simeq D_d(z)$. Use (1) in $c,d$ to replace $z$ by $x_i^+$, then (8).

This proves $D_b(x_i^+)\simeq D_d(x_i^+)$ on the remaining event. The conclusion is independent of the sampled reverse step, whose conditional mass tends in mean to $1/4$. We may drop this step, then send $\rho$ to zero. This proves the extension lemma. In particular (3) with the hypotheses of §1 now implies
$$
                              B_b\simeq B_c.                        \tag{9}
$$
Taking $c=H_i t$ as in (8) gives $B_{H_i t}\simeq B_b$ for a reverse step, under diffuse $b,i$. The statement about (8) itself follows directly from (7), even before use of the extension lemma. There is no circular use of (9).

## 5. Both swaps

Use the signed value $e\,g_t$ at $(t,e)$ on $Z$. On $Y$ the signed value is $(e,B_b)$ at $(b,e)$, with the sign kept separately. Near equality on $Y$ requires equal signs and near arrays. The actions $H_i,Q_i$ multiply the exterior sign by $a_i(t),\lambda$ respectively. Write $L_i$ for either action in traversal formulas, composing from right to left.

For a fresh uniform letter, both actions preserve near equality for any coupled inputs with diffuse individual marginals. For $H_i$ this is (5), which now also follows directly from (9). For $Q_i$ sample the index in the two arrays and apply (7) to both steps. Choices of reverse outcomes may be made independently given the inputs. We will use the estimates on samples dominated by constant multiples of their given measures, including restrictions to prescribed actual edges, each of which has reverse mass at least $1/8$.

For independent uniform $i,j$ and a uniform starting point $v$ on either side we have
$$
                         L_j L_i v\simeq -L_i L_j v .              \tag{10}
$$
On $Z$ the two values are $a_i(t)D_{H_i t}(x_j^+)$ and $a_j(t)D_{H_j t}(x_i^+)$. They are opposite by (2) at the active rows and (1) for the representatives. The symbol sign in (7) includes any occurrence of a blue assignment.

On $Y$ start at $y$, sampling $Q_i y=(t,\lambda)$ and $Q_j y=(u,\mu)$ independently in the stated bounded measures. Put $b=H_j t,c=H_i u$. By (7), skew at $y$ and fresh sampling of the other index,
$$
                   \lambda a_j(t)=-\mu a_i(u).                    \tag{11}
$$
The pair $(H_i t,y)$ agrees in the array metric by (9) applied to the reverse step at $i$. Testing this agreement at the fresh index $j$ gives $D_{H_i t}(x_j^+)\simeq D_y(x_j^+)\simeq\mu g_u$. The $Z$ swap at $t$ now yields
$$
          a_j(t)D_b(x_i^+)\simeq
                    -a_i(t)D_{H_i t}(x_j^+)\simeq-\lambda\mu g_u .
$$
Hence $D_b(X_i(u))\simeq g_u$ by (11) and (1). Apply (9) to $b,(X_i(u),c,u)$ to get $B_b\simeq B_c$, proving (10).

Here are the additional atom checks for this application. The law of $i,j,t$ is diffuse by the marginal bounds of §4, as is that of $i,j,u$. This gives the pairs $b,i$ and $c,i$ by bounded fibres. For $b,u$, fix $y,j,u$ before summing over $i,t$. The mass at any $t$ in that sum, including the uniform factor on $i$, is $O(1/n)$ by the fixed $y,t$ index bound. The map $H_j$ has bounded fibres. Summing out $y,j$ gives the required diffuse law. All tests with a fresh index in this argument allow the extra reverse outcome on that index, since its total mass is at most one.

## 6. Collisions using actual arrows

For an independent audit and a direct four-letter calculation see [paired collision](ramsey/paired-collision.md). We give the sampling details of the [two-step contradiction](ramsey/rigid-pairs.md) in this setting. Both kinds of step can be used as probability kernels. For $Q_i$ divide by the total mass if it is at least $1/8$, and declare failure otherwise. This normalization costs at most eight in any atom or error estimate. Fixed $i$ has total incoming mass at most eight at each point. A real edge in $H_i$ always permits the prescribed reverse choice with probability at least $1/8$, with equal sign. For $H_i$ declare failure if the pair of rows did not have exactly one positive. The failure sets of both kernels have size $o(n^2)$ in letter and input. At a fixed letter each kernel therefore carries an atom bound on vertices to at most eight times that bound on successful outputs.

For independent uniform $r,a,b,l$ on either starting side we get
$$
                   L_l L_b L_a r\simeq L_b L_a L_l r .             \tag{12}
$$
First swap $l,b$ at $L_a r$ by (10), then swap $l,a$ at $r$ under the fresh letter $b$, using the transfer rules. The two negatives cancel. All tests are diffuse by the incoming bounds and independence. Reverse outcomes are sampled using the kernels, sharing the intermediate path $L_b L_l L_a r$ between the comparisons. The two external paths can use independent kernel samples. Any failure to have a defined intermediate step costs $o(1)$ by the same bounds. If $l=a$ and the start is in $Z$, then (12) holds with a **minus**, since only the first swap is needed. Its input $H_a r$ together with $a,b$ is diffuse. The step $Q_a(H_a r)$ on the right can use the prescribed reverse outcome $r$, or be sampled from the kernel. These tests are valid on any law dominated by a constant times the test laws just given.

Take the graph of actual arrows $t\to H_i t$ between $Z$ and $Y$, with the letter as edge label. It has $(1-o(1))n|I|$ edges. Each pair of vertices specifies at most one label. Sample uniformly the labelled four-cycles with repetition
$$
                   p=H_a t=H_b z,\qquad q=H_c t=H_d z.            \tag{13}
$$
There are $\Omega(n^4)$ by two applications of Cauchy–Schwarz. Given $t$ and any three of $a,b,c,d$, the remaining data have bounded multiplicity, since one complete two-step path gives at most two choices of $z$, and each known label has at most two preimages at a specified point. Thus $t$ together with any three formal letters is diffuse, and collisions of letters between formal positions cost $o(1)$. The same holds for $p$ together with either pair $a,b$ or $c,d$, using the fibres of $H_a$. The pair $t,p$ is diffuse by the index bound.

Prescribe $z$ as the reverse outcome on both paths in (13). This gives an exact signed equality $L_b L_a t=\epsilon L_d L_c t$ for some $\epsilon=\pm1$ depending on the sample. Applying $L_a$ to it and using (12) once with the repeated letter and once with three different letters gives
$$
                L_b L_a p\simeq -\epsilon L_d L_c p .              \tag{14}
$$
The sign of the edge from $t$ to $p$ cancels. In contrast, using an independent uniform $i$ gives
$$
                L_b L_a(H_i t)\simeq \epsilon L_d L_c(H_i t).      \tag{15}
$$
The signs in parentheses are omitted from the starts. The compared outputs are on $Y$. Each application of (12) has a diffuse initial tuple of the indicated type. Any prescribed reverse choice on a path of (13) costs a factor of at most eight, even conditional on the other cycle data. The final paths on the two sides of (14) or (15) may be sampled with independent kernel outcomes at the new start.

From either comparison move the start by one fresh reverse letter, $k$ at $p$ or $j$ at $H_i t$. The sign of comparison stays the same. In fact apply the fresh step to the two outputs using the transfer on $Y$ and use (12) on both paths. The old start is diffuse with each pair of path letters, also after the fresh $H_i$ by bounded fibres. Hence the compared outputs have diffuse single marginals and the tests of (12) are legitimate. The reverse step at the new input of each word uses the same outcome for both words. This is allowed because each invocation uses only the marginal of that one outcome, and because its exterior sign cancels. For any specified start after that step, sample the two words by their kernels. All statements so far are in unconditioned mass, without imposing a rare coincidence.

Finally count labelled bridges
$$
                        H_i t=H_j w,\qquad p=H_k w                 \tag{16}
$$
with weight $1/n^2$ per choice of $i,j,k,w$ given (13). The mean total weight is bounded below. For fixed $t,p$ the number of bridges equals the number of completions of (13) with that $t,p$, since labels on actual edges are unique. Sum the squares of the completion counts and use Cauchy–Schwarz over the at most $n^2$ pairs. This gives $\Omega(n^6)$ joint choices. At given $i,j$ there are at most two choices of $w$ and then at most one $k$. At fixed $k$ there are at most two choices of $w$ and at most $|I|$ choices for $i,j$. Thus the two projections of (16) have bounded density in the fresh $i,j$ and fresh $k$ laws respectively, also prescribing $w$ as the reverse outcome at cost at most eight. We can use both transported comparisons at $w$, using the **same samples of the two words** in each. The two outputs in $Z$ would be near with both comparison signs, contradicting distance one from a signed column to its negative. This rules out a linear matching of nearly opposite $g$ rows.

## 7. Consequence

The argument is symmetric after (1)–(2). Indeed replacing $\Phi_b$ by its inverse, the skew formula for $h(b,t)g^{\Phi_b^{-1}t}$ follows by changing the two coordinates in the original skew formula by $\Phi_b^{-1}$. The second angle of (2) with its opposite marks is exactly the signed first rule in the dual coordinates, and conversely. The triangle comparison for a blue assignment in the other direction follows by the inverse isometry on two negative positions, as in [rigid pairs §1](ramsey/rigid-pairs.md). The weights and the cut bounds are symmetric. Thus nearly opposite columns in a linear matching are excluded as well. This contradicts [metric completion §1](metric-completion.md).

**Conclusion, provisional hand proof.** In the half-density regime with $o(n^3)$ boxes, $K_5(X,Z;Y)=o(1)$ implies
$$
                         \limsup_n \mathcal R<1 .                 \tag{17}
$$
In particular $\liminf K_j(X,Z;Y)>0$ for every fixed odd $j\ge5$ if
$n\|f\|_{\rm op}^2\|g\|_{\rm op}^2=o(1)$, by the saturation implication in [metric completion §1](metric-completion.md) and the equivalence in [odd extension](odd-extension.md). This uses no separation of nearby vectors, no quotient, and no density Hales–Jewett step. No exclusion of small $K_5$ at intermediate correlation or of positive $K_5$ is inferred.
