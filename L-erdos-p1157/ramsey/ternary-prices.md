# Two occurrences per colour suffice in ternary predictors

[Local proof using a finite integer certificate and multidimensional density Hales–Jewett. Provisional, priority independent review.]

## 1. Statement

Use the binary projective Latin lift, arbitrary private states and **shared** pairwise uniform ternary readings within each state of [ternary repetitions §1](ternary-repetitions.md). Allow a separate three-colour prediction table on the two readings for every ordered pair of distinct fibres and pair of states. Suppose every colour appears **at least twice** among the nine entries of each table. Repetitions in a single row or column are allowed. The most frequent colour may vary with all parameters.

Let $e$ be the mean colour prediction error, and $s$ the probability of a monochromatic sail in the original sample of that note. Then for sufficiently large base dimension,
$$
                              s+3e\ge\eta>0,                            \tag{1}
$$
where $\eta$ is absolute. In particular vanishing error forces $\Omega(M^3b^3)$ monochromatic sails. The statement also allows an $o(1)$ fraction of exceptional tables in the actual ordered pair law by correcting those tables first. As before we can use the more accurate orientation for each pair of states and its transpose, without increasing the mean error. No bound on the number of states is needed.

This covers the count profiles $(2,2,5),(2,3,4),(3,3,3)$. It does not assert a positive count for every individual colour. The separate one-colour conclusion of ternary repetitions (2) uses a common frequent colour. The proof here uses the same binary-line input, a more selective version of the pair test, and a finite inequality that sums over the colours.

## 2. Selecting a repeated column according to both endpoints

Use the notation of ternary repetitions §2 and suppose $s+3e=o(1)$ on a sequence of growing base dimension. The independent variables $h,i,j$ include the base points and their states with the actual weights. For convenience on equal base points use a fixed Latin colour table, with transposition as needed. Its mass is negligible.

For each colour $c$ write $m^c_{hi}$ for the number of entries of this colour, $n^c_{hi}$ for the number of columns it occupies and $r^c_{hi}$ for the number of columns containing at least two such entries, in the orientation with $h$ indexing the rows. Thus
$$
     2\le m^c_{hi}=m^c_{ih}\le5,\qquad
     r^c_{hi}>0\quad\Longleftrightarrow\quad n^c_{hi}<m^c_{hi}.
$$
We have
$$
 L^c_{hi}=\mathbb E_j m^c_{ij}(2n^c_{hj}-3),\qquad
 \mathbb E_{h,i} r^c_{hi}(L^c_{hi})_+=o(1).                            \tag{2}
$$

For clarity, multiply the signed test in [ternary repetitions (4)–(5)](ternary-repetitions.md) by $1_{\{L^c_{hi}>0\}}$, with $i$ the first hit's vertex including its state. This selector depends only on the centre vertex and one hit vertex, so is still measurable in **both** generating pair laws. On the true colour $c$ the signed score is at most the indicator of a repeated column at the first hit and nonempty sets at both other hits. The latter event on a good centre line gives predicted success probability at least $\kappa$ by [ternary changes (1)](ternary-changes.md). Its probability together with colour $c$ is therefore $o(1)$ by the original three error bounds and the uniform exceptional fraction. Replacing just the transversal colour separately in the two generating laws costs at most $e$. Using independent vertices in the resulting expression costs $O(1/M)$. The resulting signed expectation is the left expectation of (2) divided by 81, up to $o(1)$. This proves (2). In particular no positive part was taken inside the average over the other hit $j$.

## 3. Three classes per colour

Choose $\theta\downarrow0$ sufficiently slowly that the sum of the three expectations in (2) is $o(\theta)$. For a fixed colour suppress superscripts. Let $R_h=\mathbb E_i r_{hi}$. Give the colour class $t_h=0$ at $h$ if $R_h\le\theta$. Of the remaining vertices, give class 1 to those satisfying
$$
                    \mathbb E_i r_{hi}1_{\{t_i=0\}}>\theta ,
$$
and class 2 to the rest. The zero class is defined first so there is no circularity. For an independent ordered pair, off probability $O(\theta)$ the following implications hold simultaneously in all colours and both directions:
$$
           n_{hi}<m_{hi}\quad\Longrightarrow\quad
           t_h\ne0,\qquad (t_h,t_i)\ne(2,0).                          \tag{3}
$$
Indeed a repetition in either excluded case has mean at most $\theta$ in that class by the two cutoffs.

Define the score $g_t(n)$ by the table
$$
\begin{array}{c|rrr}
t\backslash n & 1&2&3\\\hline
0&0&0&0\\
1&3&-2&-6\\
2&5&-2&-6
\end{array}
$$
and let $G_h=\mathbb E_j g_{t_h}(n_{hj})$. For every colour,
$$
                           \mathbb E_h(-G_h)_+=o(1).                   \tag{4}
$$
Indeed for class 2, $L_{hi}\ge-G_h$ for every $i$ by $2\le m_{ij}\le5$. Multiply the positive part by $r_{hi}$ and average, using $R_h>\theta$ and (2). For class 1 restrict the partner $i$ to class 0. For such an $i$, $m_{ij}>3$ implies $r_{ij}>0$, hence has probability at most $\theta$ over $j$. Replacing the bound five by three only when $2n_{hj}-3=-1$ gives $L_{hi}\ge-G_h-2\theta$. The restricted mean of $r_{hi}$ exceeds $\theta$, giving (4) in this class as well. Class 0 is automatic.

## 4. At least two active colours

Write $t(h)=(t_h^0,t_h^1,t_h^2)$ and call a nonzero class active. The probability of exactly one active colour tends to zero. On such a vertex with active colour $c$, in all but $O(\theta)$ of its tables both other colours have no repeated column. Each then occupies at most three cells. If $n^c_{hi}=1$, all three counts must equal three. Each other colour then occurs once per column, forcing the same for $c$, a contradiction. Thus $G^c_h\le-2+O(\theta)$ and (4) applies.

The probability of no active colour also tends to zero. Otherwise take a positive-mass set $J$ of these vertices along a subsequence. For every $h\in J$ all but $O(\theta)$ of the partners give one occurrence of every colour per column. For $h,i\in J$ these are permutation matrices for each individual colour outside $O(\theta)$ unconditional exceptions, using the reverse orientation too. Apply the proof of [ternary repetitions §4](ternary-repetitions.md) to one fixed colour. Its only change is the lower factor $2/9$ in place of $1/3$ in (8) because now $m^c_{ij}\ge2$. The limiting pair supports are still the full products, the first marginal is full, and the same impossible disjoint Latin support follows. This proves that $t(h)$ has at least two active colours off mass $o(1)$.

## 5. Integer certificate for the remaining types

In the following table $p$ is the sorted triple of classes. The columns specify a scalar $a_p$, two nonnegative weights $w_{p,1},w_{p,2}$ and two coordinates $b_{p,1},b_{p,2}$. Put $w_{p,0}=b_{p,0}=0$.
$$
\begin{array}{c|r|rr|rr}
p&a&w_1&w_2&b_1&b_2\\\hline
011&1&36&0&-19&0\\
012&6&35&34&-16&-10\\
022&7&0&40&0&-12\\
111&-15&40&0&0&0\\
112&-11&43&40&-7&0\\
122&-5&40&37&-8&0\\
222&-4&0&33&0&0
\end{array}
$$
For an **ordered** class triple $t$ with sorted type $p$ define
$$
 v(t)=\left(a_p,\ \left(b_{p,t_c}-\tfrac13\sum_d b_{p,t_d}\right)_{c=0}^2\right),
 \qquad
 A(t,n)=\sum_c w_{p,t_c} g_{t_c}(n^c).
$$
The three coordinates after the scalar keep the actual colour alignment, even for different sorted types. For a table on a pair with class triples $t,u$, let $x,y$ be its column and row occupation counts respectively in actual colour order. When (3) holds both ways,
$$
                 A(t,x)+A(u,y)+v(t)\cdot v(u)\ \le\ -7.               \tag{5}
$$
This is a finite integer assertion after multiplying by nine. Here is a complete reproduction algorithm.

1. Enumerate the $3^9$ strings in row order, retaining the 11,508 with each count at least two. Store the 276 distinct records $(m,x,y)$ with their multiplicities.
2. Enumerate the 20 ordered class triples with at most one zero independently at each end. For each record require (3) with $(t,u,x)$ and then $(u,t,y)$. This retains 34,896 record and type assignments, or 1,555,656 with multiplicity.
3. Compute $9A(t,x)+9A(u,y)+(3v(t))\cdot(3v(u))$ in integers. Its maximum is $-63$, attained for example at $t=022,u=122,m=(3,4,2),x=(3,2,1),y=(1,2,2)$.

The [standalone checker](check_ternary_prices.py) implements these steps. The table of weights was found by numerical search. The proof depends only on its displayed integer entries and the exhaustive finite test.

## 6. Averaging the certificate

For exceptional vertices with too few active colours set all weights and vectors to zero. All quantities are bounded, so the exceptional mass of §§3–4 costs $o(1)$. Average (5) over two independent vertices $h,i$. Because the matrix on the reverse pair is transposed, the two directed terms have the same expectation. Because the vertices are independent, the vector term gives a squared norm. Hence
$$
        2\mathbb E_h\sum_c w_{p(h),t_h^c}G_h^c+
                  \|\mathbb E_h v(t(h))\|^2\le-7+o(1).
$$
This contradicts (4) and the nonnegative bounded weights. This proves (1).

The use of the unrestricted ordered pair law in (2) and the class-0 restriction in §3 are important. Pointwise positivity on arbitrary triples of prediction tables fails even with balanced counts. The case where a colour can occur just once is not covered, since then an occupied single column need not repeat and the estimates in (4) change.

