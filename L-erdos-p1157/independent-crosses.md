# Replacing one pair of opposite crosses using independent labels

[PROOF, provisional hand proof] Only one orientation on one container is needed. This section also gives a quantitative obstruction in a specified shadow of a mark in a host failing the conclusion.

## 1. Statement

Suppose partial Latin tables $T$ of order $n\to\infty$ have
$$
             b(f)\longrightarrow0\quad\Longrightarrow\quad
             L_0^T(f)=\mathbb E_{s,t} b(f f_{s,t})\longrightarrow0      \tag{1}
$$
for uniformly bounded real tests on $X\times Y$, with matching labels in $Z$. Use the conventions of [independent groups §1](independent-groups.md). Given $D\subseteq T$ of density at least $\delta>0$ the conclusions of [compact crosses §1](compact-crosses.md) hold, including all $64^k$ answers when there is a containing table $E\supseteq D$ with $N(E)=o(n^3)$. For the positive assertion, one can take the initial $h$ roles from $D$, complete all $XZ,YZ$ requirements in $D$, and use any chosen $XY$ indicator $F$ containing the $XY$ projection of $D$ for all $XY$ requirements. All limits permit passage to subsequences.

By [independent groups](independent-groups.md) the positive assertion holds for group tables satisfying the bounded-index abelianization condition and all their dense marks. It also holds for the bounded products in [independent products](independent-products.md). In both statements the mark need not be a product. These criteria can hold when uniform trilinear approximation fails even on every dense restriction.

## 2. Transfer

Use a slowly refined $[0,1]$-valued predictor $P$ of $F$ in cut norm, and set $R=F-P$, after subselection as in [six at density §2](six-at-density.md). That section gives a positive lower bound for the integral with $P$ on **all** $XY$ crosses and actual indicators on the two other planes. Recall the proof. Choose a bounded row partition approximating the rows of $P$ in $L^1$ and keep a positive-density row bin with many actual $D$ cells above a fixed positive threshold of both the predictor and its row profile. Take $h$ arms at a common symbol in that bin. Crossed predictor errors are controlled relative to the bin size by choosing one row and a bad column first, then the second row, which determines the label. This gives many common-label stars with all crossed predictors large. Lift by the face projection of [five crosses §1](five-crosses.md), retaining all $XZ,YZ$ hits and both thresholds in every $XY$ pair. The two opposite thresholds may be placed on distinct faces. The positive lower bound depends on the subsequence but stays fixed throughout the next comparison.

Replace both $XY$ factors between any two roles $i,j$ simultaneously. Freeze all other roles, and the two labels $s,t$ of these roles in $D$. Parametrize by $x=x_i,y=y_j$, so $y_i=M_s x,x_j=M_t^{-1}y$ when defined, with the matchings of $T$. Membership in $D$ only adds unary restrictions in $x,y$. The four tests on the other two planes between $i,j$ are unary too, since $s,t$ are frozen. Every remaining test involving a frozen role is likewise unary or constant. The change in the two free variables is therefore an integral against two bounded unary factors of
$$
          F F_{s,t}-P P_{s,t}
                =R R_{s,t}+ R P_{s,t}+P R_{s,t}.                \tag{2}
$$
The two mixed terms are $o(1)$ uniformly in $s,t$. Approximate $P$ to arbitrarily small fixed $L^1$ error by a step function on a bounded number of rectangles. Pullback by the two injections and transposition preserves rectangles and cannot increase the error. The cut norm of $R$ or of its partial pullback tends to zero. This argument also treats any host domain restriction. The first term against the unary tests is at most $b(R R_{s,t})^{1/4}$ in absolute value by the box Cauchy bound. The original denominator gives weight $1/n^2$ to each pair of labels, with all the frozen role masses at most one. Thus in total the change is at most
$$
                       \binom h2 L_0^T(R)^{1/4}+o(1)             \tag{3}
$$
on returning to the actual $F$ in every pair. This proves §1 under (1).

In particular if the conclusion fails along a vanishing-count subsequence, **each** of the three shadows of $D$ after subtraction of its predictor must have independent fourth average bounded below on a further common subsequence. This necessity holds in every container, even $D$ itself. It holds for every fixed choice of the slowly refined predictors after subselection. The moment involves the actual residuals; existence of unrelated tests violating (1) does not show failure of the counting conclusion.

## 3. Reading the obstruction at one step

With $u=b(R)+1/n$, [finite comparison (1)](finite-comparison.md) then gives in each orientation a balanced sign $g$ of the whole grid with $b(g)+L_0^T(g)\le Cu$ and
$$
               \mathbb E_{s,x,y}g(x,y)g(M_s^{-1}y,M_s x)
                                    \ge e^{-1} L_0^T(R)-C\sqrt u.
$$
This has a fixed positive lower bound. If a sequence of positive-density marks fails all-cross counting, the mechanism forcing failure of (H) can therefore be seen in a **positive two-cell** statistic without unary arm tests. Conversely (1) is stronger than needed for (3), which for $F$ the actual projection only tests the particular residual of the mark.

Under $N(D)=o(n^3)$ the same residual has a negative pairing on typical actual stars in the sense used in [ambient moments §§2–3](ambient-moments.md), after a bounded change of scale. This does not immediately conflict with the new positive pairing, whose sign test is different.

[DATA] [Local finite checks](code/check_codex_independent_labels.py) include 360 paired cross expansions and their conditional box inequalities. These test special identities and bounds only.
