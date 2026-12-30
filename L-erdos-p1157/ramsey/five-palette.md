# The whole-host palette problem in powers of a Steiner triple system

[PROOF, provisional, dependent on the four-position hitting lemma] This addresses the endpoint left by [five entropy §4](five-entropy.md). The only hitting input needed is the fixed four-position statement of the [round 5 hand audit](../audits/codex/round5-four-hit.md), also a special case of [general hitting §1](general-hitting.md). No uniformity in a growing number of colours is assumed.

## 1. Host and answer

Let $T$ be a Steiner table of fixed order $m$ such that each off-diagonal ordered cell is the first slot of exactly $z>1$ intercalate descriptions, counting its constant description. Use the notation of [five entropy §2](five-entropy.md). The binary projective systems of orders $m=2^s-1$, $s\ge3$, satisfy this with $z=m-2$. In fact for distinct nonzero $x,y$ there is the constant choice $u=x$ and every $u$ outside their binary span works with $v=x+y+u$. The other two nonzero elements of the span are excluded by the six-point property.

In the one-set Steiner system of $T^d$ on $n=m^d$ points, colour **all** blocks with a fixed palette of $r\ge1$ colours. Write $M_r(d)$ for the minimum number of monochromatic unordered five-sets on exactly eight vertices. The same estimates hold on at most eight vertices and for the minimum of the largest count in one colour.

Put $w=m-1$ and define
$$
 \begin{split}
 f(t)&=-t\log t-(1-t)\log(1-t)+t\log w,\\
 g(t)&=f(t)+t\log z,\qquad
 A=\frac w{1+w},\qquad B=\frac{wz}{1+wz}.
 \end{split}
$$
The endpoints $A,B$ maximize $f,g$ respectively. Define
$$
     \beta_r=\min_{A=x_0\le\cdots\le x_r=B}
                       \max_{1\le i\le r}\{f(x_{i-1})+g(x_i)\}.     \tag{1}
$$
Use the equalized cut points in §2. Let $\theta_i=(\mathbf1_{i>1}+\mathbf1_{i<r})/2$, $\lambda_1=1$ and
$$
   \lambda_{i+1}=\lambda_i\frac{g'(x_i)}{-f'(x_i)}
              \quad(1\le i<r),\qquad
   \gamma_r=\frac{\sum_{i=1}^r\lambda_i\theta_i}
                  {\sum_{i=1}^r\lambda_i}.
$$
Then the sharp order is
$$
         \boxed{M_r(d)=\Theta_{T,r}
                     \big(n\,\exp(d\beta_r)\,d^{-\gamma_r}\big).}    \tag{2}
$$
The lower bound allows every edge colour to depend on the entire block. Its main step is to choose a common majority profile at many **points**, one entry per selected range of distances. This allows different distance laws for the Pasch and for its fifth edge.

## 2. Equalized cuts, including the logarithmic shifts

On $[A,B]$ the function $f$ is strictly decreasing and $g$ strictly increasing. Put
$$
          D=\max_{A\le t\le B}(f(t)+g(t))=2\log(1+w\sqrt z).
$$
The maximum occurs at an interior point. For a finite partition, a nonzero interval containing this point has cost strictly larger than $D$. Compactness therefore gives $\beta_r>D$. Also $D>2\log m$.

For a proposed cost $b\ge D$, starting at $x=A$ repeatedly take the largest $y\in[x,B]$ with $g(y)\le b-f(x)$. This map is continuous in $b,x$ and nondecreasing in $x$, so its $r$ iterates reach $B$ exactly when the bound is feasible. At $b=\beta_r$ take the resulting cuts. They strictly increase up to $B$ since $\beta_r>D$. If $B$ were reached before step $r$, the last step would have strict slack since $f(B)+g(B)\le D$, allowing the bound to be reduced by continuity of the previous iterate. The same reasoning excludes slack at the last step. Thus
$$
                f(x_{i-1})+g(x_i)=\beta_r\quad(1\le i\le r).      \tag{3}
$$
In particular $\beta_r$ decreases strictly with $r$ by the same slack argument and tends to $D$ by equal-width partitions.

There are unique shifts $c_i$, with $c_0=c_r=0$, satisfying
$$
     f'(x_{i-1})c_{i-1}+g'(x_i)c_i=\theta_i-\gamma_r
                              \qquad(1\le i\le r).                 \tag{4}
$$
Solve the first $r-1$ successively. On taking the $\lambda_i$-weighted sum each interior variable cancels and the last equation follows. This also covers $r=1$. Take integer interior cuts $k_i=\lfloor d x_i+c_i\log d\rfloor$. For large $d$ the cuts lie strictly between $Ad$ and $Bd$ and are separated by order $d$.

## 3. Shell counts and upper bound

In a coordinate of a block, its three entries are either equal or all distinct. Its mask consists of the coordinates of the second kind. For $0\le k\le d$ let
$$
       F_k=\binom dk w^k,\qquad G_k=F_k z^k.
$$
From a fixed point there are $F_k$ choices of a second point at distance $k$. For $k>0$ these correspond to $F_k/2$ incident blocks. All four slots of an intercalate description have the same mask, since in each coordinate the description is constant or has six different points. The total number of ordered descriptions of weight $k$ is $nG_k$, including constant descriptions. All six points of a nonconstant description can be used as the first point of the extension calculation.

Use the notation
$$
  L_0=m^d,\qquad R_r=(1+wz)^d,\qquad
  L_i=F_{k_i},\quad R_i=G_{k_i}\quad(1\le i<r).
$$
For each $i=1,\ldots,r$, Stirling's formula at the interior cuts, (3), (4) and Taylor expansion with remainder $O((\log d)^2/d)$ in the exponent give
$$
      L_{i-1}R_i\asymp_{T,r}\exp(d\beta_r)d^{-\gamma_r}.           \tag{5}
$$
Indeed each interior endpoint costs $d^{-1/2}$ and contributes the derivative times its shift to the power of $d$. The outer endpoints are total masses with no such factor.

Colour by consecutive weight intervals ending at $k_1,\ldots,k_{r-1},d$. For interval $i$ the sum of the $F_k$ is $O(L_{i-1})$, and the sum of the $G_k$ is $O(R_i)$. At outer endpoints use total masses. At an interior left cut the successive forward ratios $w(d-k)/(k+1)$ are bounded below one by a fixed gap to its right. At an interior right cut the backward ratios $k/(wz(d-k+1))$ have the same property to its left. Consequently the number of monochromatic Pasches with an incident fifth block of the same colour in this interval is $O(n L_{i-1}R_i)$, even counting extensions meeting two old points. By [five entropy §1](five-entropy.md) the Pasch-free contribution is $O(n^3)$ altogether. This is negligible by $\beta_r>D>2\log m$. Equation (5) gives the upper bound.

## 4. Lower bound for every colouring

Use $r+1$ disjoint bands. The first is $|k-Ad|\le 2\sqrt d$, each internal band $i$ consists just of $k_i$, and the last is $|k-Bd|\le 2\sqrt d$. All weights are positive for large $d$. At each point $x$ record a colour in each band as follows, breaking ties by a fixed rule.

1. For the first and internal bands take the most frequent colour among incident ordered cells $(x,y)$ in that band.
2. For the last band take the most frequent colour with each such cell weighted by $z^k$.

Some profile occurs on a set $X$ of at least $n/r^{r+1}$ points. Two indices $0\le i<j\le r$ have the same recorded colour on this whole set. At each $x\in X$ there are $\gg_{T,r}L_i$ incident blocks of that colour in band $i$. For the first band this uses the binomial mass at parameter $A$ in the given window, bounded below by Chebyshev. Each ordered cell count costs at most a factor two in passing to blocks.

For band $j$, the ordered cells of that colour starting in $X$ have total weight $\gg_{T,r} nR_j$ with weight $z^k$ per cell. In an internal band the multiplier is constant. In the last band use Chebyshev at parameter $B$. Fix a partition into three roles retaining at least $1/27$ of this weight on cells whose ordered row, column and symbol respect the partition. Denote the retained cells by $E$. Use a single partition for the Pasch, leaving all incident blocks available for extension.

Choose a mask $J$ in band $j$ with probability proportional to $(wz)^{|J|}$. Conditional on $J$, every compatible ordered cell is equally likely as the first slot of a uniform description of mask $J$. Their number is $nw^{|J|}$ and each has $z^{|J|}$ descriptions. Thus the mean density of $E$ in these mask classes is bounded away from zero. A fixed positive proportion of the mask mass has conditional density at least a fixed positive constant.

For **each** such mask, sample a uniform description by independent coordinates. Outside $J$ use a constant point cell in all slots, uniformly in the point. In $J$ use a uniform description with off-diagonal first cell. All slots are uniform on the off-diagonal cells by the flips and the common multiplicity $z$, with constant-description mass $1/z$ conditional on the first cell. These two fixed laws have positive diagonal ratios. Four-position hitting thus gives a constant probability that all four slots are in $E$, uniformly in the mask. One may also take the product of the two laws in each coordinate and read just the required component, reducing to one fixed source law.

Averaging, there are $\gg_{T,r} nR_j$ successes. Constant descriptions have relative mass $z^{-|J|}=o(1)$ uniformly since $|J|$ is linear in $d$. Every remaining description gives a Pasch of the chosen colour and its first point lies in $X$. Through this point take a fifth block from band $i$ of that same colour, avoiding the other five vertices. At most five incident blocks have to be discarded by linearity. This gives $\gg_{T,r}L_i$ choices and exactly eight points. The resulting unordered five-sets have bounded multiplicity by uniqueness of the Pasch and its 24 descriptions. Finally $R_j\gg R_{i+1}$ since $g$ strictly increases to $B$ and all distinct cuts are separated by a fixed positive fraction. Therefore (5) yields
$$
          \gg_{T,r} n L_i R_j
          \gg_{T,r} n\exp(d\beta_r)d^{-\gamma_r}.
$$
This proves (2). The profile is used only for the first point and one fixed pair of bands after pigeonholing. No independence of colours between edges is required.

## 5. Fano example and checks

For $m=7,z=5$, write (2) as $\Theta(n^{\alpha_r}d^{-\gamma_r})$. Illustrative rounded values from [the finite checker](check_five_palette.py) are

| $r$ | $\alpha_r=1+\beta_r/\log 7$ | $\gamma_r$ |
|---:|---:|---:|
| 1 | 3.76472033 | 0 |
| 2 | 3.75348805 | 0.5 |
| 3 | 3.74936460 | 0.70462063 |
| 4 | 3.74728059 | 0.80928443 |

For two colours there is the closed form $x_1=\log((1+wz)/(1+w))/\log z$, directly from (3), and there is no logarithmic shift. In particular colouring by one distance cutoff is optimal up to a constant. As $r$ increases after taking the fixed-$r$ asymptotic, $\alpha_r$ tends to $1+2\log_7(1+6\sqrt5)\simeq3.74253875$. This exceeds $3+(6/7)\log_7 5$ at every fixed proper positive marking density from [five entropy §4](five-entropy.md). No conclusion about a palette growing with $d$ follows from the limiting value.

The checker verifies mask identities and exact rooted counts on small powers, compares exhaustive weight colourings with consecutive intervals on a finite monotone mesh, and solves (3) and (4) numerically. A discrete mesh can have a diagonal maximum exceeding the bottleneck over strictly increasing sequences, so its independent comparison includes this diagonal. None of these tests is an analytic proof.
