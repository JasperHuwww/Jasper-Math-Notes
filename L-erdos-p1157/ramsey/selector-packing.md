# Diffuse difference supports of density 5/16

[Counterexample and transfer, provisional, priority independent review]

## 1. Scope

The proposed extension of the $1/4$ packing bound in [raw slot count §7](raw-slot-count.md) and [shared frequencies](shared-frequencies.md) to arbitrary growing alphabets is **false**, already over elementary abelian two-groups. All four signed triangle tests can have zero intersections, with every difference set of measure $5/16$. In fact the sets for different directions are images of one set by linear automorphisms. Thus permitting an arbitrary different linear change of coordinates at each direction in the common-template argument is unsound.

The failure occurs on actual selected Latin tables and survives the sail tests. In the no-private model a marked class can have density $5/256>1/64$ within every transversal table and subcubic witness count. With one private bit the corresponding density is $5/128>1/32$, and with the private functionals of [Steiner stars §7](steiner-stars.md) it is $5/64>1/16$. These compare with **single-class** estimates in restricted settings. They do not give partitions into fewer colours. In particular the unrestricted single-class construction of [three stars §7](../three-stars.md) already approaches the substantially higher marked fraction $1/3$ by using only one tripartite part of a full system.

## 2. A selector on every quotient line

Let $E=\mathbb F_2^d$, $d\ge2$. Identify $C=\mathbb F_2^3$ with the integers from zero to seven under XOR. Use the two sets
$$
          D_0=\{0,4\},\qquad D_1=\{1,2,3\}.
$$
For each line $L=\{i,j,k\}$ and covector $l\in E^*$ the triple $(l(i),l(j),l(k))$ is either all zero or has two ones. The following offsets $c_{L,s}(l)\in C$, one for each $s\in L$, make all three translates
$$
                          D_{l(s)}+c_{L,s}(l)
$$
pairwise disjoint.

* For three zeros use the three offsets $0,1,2$ in a fixed order on $L$.
* For two ones give the zero direction offset zero and the two other directions offsets $0,4$ in that order. The three translates then partition $C$.

Each offset depends only on the two bits $l(i),l(j)$. Thus it is a vector of Boolean polynomials of degree at most two in the coordinates of $l$, with the convention that powers are multilinearized. Let $\mathcal P$ be the space of $C$-valued polynomials of degree at most two on $E^*$, and set
$$
      A=E^*\times\mathcal P,\qquad
      T_s=\{(l,F)\in A:F(l)\in D_{l(s)}\}\quad(0\ne s\in E).
$$
A uniform polynomial has uniform value at every given input since constants are free. Thus
$$
     \log_2 |A|=d+3(1+d+\tbinom d2),\qquad
                     |T_s|_A=\frac{2+3}{16}=\frac5{16}.           \tag{1}
$$
Translation by $\beta_s=(0,c_{L,s})$ keeps the selector $l$ unchanged, so the sets $T_s+\beta_s$ are pairwise disjoint. Take $\beta_0=\beta_i+\beta_j+\beta_k$ on this line. All four triangles in [four lift spectrum (1)–(2)](four-lift-spectrum.md) now have zero intersections. Indeed in characteristic two the signed sets in the triangle omitting lift $i$ are obtained from the first three by the common translation $\beta_j+\beta_k$ and reordering.

For any $R\in{\rm GL}(E)$ the linear automorphism
$$
                (l,F)\longmapsto(l\circ R^{-1},\,F\circ R^*)
                  \quad\text{where }R^*l=l\circ R
$$
takes $T_s$ to $T_{Rs}$. Polynomial degree does not increase. In particular all these sets are linearly isomorphic.

## 3. Why the approximations fail

Distinct $s,t$ have independent evaluation bits under uniform $l$. A translate of $T_t$ by $(a,Q)$ compares $F(l)$ with $F(l+a)+Q(l+a)$. If $a\ne0$, the two polynomial values are independent uniform since affine polynomials already realize any two values at distinct arguments. If $a=0$, the two evaluation bits of $l$ differ on half the selectors and the sizes of their permitted subsets of $C$ then differ by one. Therefore any two of the different $T_s$ have symmetric difference at least $1/16$ in measure even after arbitrary translations. A bounded list of approximate translates at sufficiently small fixed error cannot cover them in growing dimension.

For Fourier analysis on $A$ split the indicator into its conditional mean $(2+l(s))/8$ given $l$, and a remainder. The latter has squared norm
$$
                \tfrac12\left(\tfrac28\tfrac68+\tfrac38\tfrac58\right)
                    =27/128 .
$$
Each Fourier coefficient of the remainder has modulus at most $2^{-d}$. Indeed a nontrivial character on $\mathcal P$ contributes at a given $l$ only if it factors through evaluation there, since the indicator is constant on its kernel cosets. It cannot do this at two different inputs by the two-value property. Characters trivial on $\mathcal P$ have zero coefficient in the remainder. Thus any fixed number of characters misses this entire positive mass up to $o(1)$. This demonstrates a real obstruction to the additional hypothesis of shared frequencies, even though the nonconstant dependence of the conditional mean uses one character.

## 4. Selected Latin realization

Use the nonzero vectors of $V=\mathbb F_2^{d+1}$ as base of order $M=2^{d+1}-1$. At every nonzero $h$ identify $V/\langle h\rangle$ linearly with $E$ and choose a linear section. A spoke through $h$ has two leaves $x,y=x+h$, with the same quotient direction $s=s(x,h)$. Each point over $x$ has an independent slot $A_x(h)\in A$ at each $h\ne0,x$. This notation uses the actual slot address, without the reindexing of the old $A$ array.

Fix one template $T=T_{s_*}$ for some $s_*\ne0$, and choose linear automorphisms $\pi_s$ of $A$ sending $T$ onto $T_s$. On a base line $B$ require the three equations
$$
          A_x(h)+A_y(h)=\pi_{s(x,h)}(t),\qquad
                  \{x,y,h\}=B,\quad h\in B,                    \tag{2}
$$
with a common $t\in A$. Given actual points over $x,y$, their slots at $h$ determine $t$ uniquely. The other two equations then determine both selected slots at $h$. This works from each pair. The mark on this array is $t\in T$, of exact frequency $5/16$ under the uniform block law.

At each external address $h\notin B$ the line $B$ is one of the four lifts of its projection modulo $h$. Label these $B_0,B_i,B_j,B_k$ by the linear section as in four lift spectrum §1. Impose
$$
                          \sum_{x\in B} A_x(h)=\beta_B(h)          \tag{3}
$$
using the four offsets in §2. This determines each external slot once.

Suppose two actual blocks with different base lines share a pivot and the four other points are paired across them. Write the two leaf pairs as $x,u=x+h$ and $y,v=y+h$ in the base. Both pairs have the same nonzero sum because the two base lines have the same pivot. The address $h$ is external to both. They project to one quotient line, and the two actual blocks are on different lifts $B,D$. If both cross completions were marked, adding (3) and cancelling the pivot would give
$$
                     t_i+t_j=\beta_B(h)+\beta_D(h),
                      \qquad t_i\in T_i,\quad t_j\in T_j ,
$$
for the two crossed directions $i,j$. When $B,D$ are the lifts indexed by $i,j$ this is impossible by §2. The other possibility is lifts zero and $k=i+j$, whose offset sum is again $\beta_i+\beta_j$. This handles **both** cross pairings, since the address $h$ is chosen from the pairing. No assumption on the marks of the first two blocks was needed.

## 5. Combining with a sail obstruction

Adjoin a separate binary slot $L_x(h)$ at each address. On each line apply one of the following independent constructions and require the indicated colour in addition to $t\in T$.

1. With no private data use the selected two-bit rows summing to zero in [raw slot count §9](raw-slot-count.md), the external last-bit equation there and the mark $\ell=0$. This has probability $1/16$.
2. With one private bit use [one bit (2)–(3)](one-bit-slots.md) and require all three target bits zero, of probability $1/8$.
3. With a private linear functional at each point use [Steiner stars §7](steiner-stars.md) and require $s_+=s_-=0$, of probability $1/4$.

All three forbid every marked sail among transversal blocks by the respective external $L$ equations. Within one transversal table the marked fractions are respectively $5/256,5/128,5/64$. For the third model membership is readable from the two directed letters and the difference in slot palettes (2). For the first two models the heavy difference support on a spoke in $A\times\mathbb F_2$ is $T_s\times\{0\}$ at all sufficiently small fixed cutoffs, using the all-zero private assignment in case 2. Indeed the zero directed requirements force the two incoming $L$ bits to be zero, and this and the two other zero inputs are sufficient. In the second case require the output private bit zero as well. Conditional on the required difference in the $L$ coordinate, the remaining three zero choices have probability $1/8$. Thus the index-two restriction in raw slot count §5 gives exactly the support in (1).

The angle exhaustion of [Steiner stars §§1,5](steiner-stars.md) leaves $O(M^2b^3)$ marked witnesses, where $b$ is the fibre size. Adding at most one independent additive padding bit where needed to make $\log_2 b$ odd permits a full Steiner triple system on $N=Mb+1$ by filling each enlarged fibre with a common point. In case 2 no padding is needed. In case 1 padding falls under synchronized private data, and the strictly private-free statement is on the transversals. Mark none of the internal blocks. Their fraction among all blocks is $o(1)$. We have $\log N=\Theta(M(\log M)^2)$, so the witness count is
$$
                 O\!\left(N^3(\log\log N)^2/\log N\right).
$$

For comparison, in case 1 the marked fraction exceeds $1/52$ and in case 2 it exceeds $1/26$. A proof of the corresponding palette results for growing alphabets through 52 or 26 colours cannot use only a bound below those reciprocals on **every individual colour** in these classes. The analogous obstruction in case 3 already occurs at 13 colours, where [four lift spectrum](four-lift-spectrum.md) nonetheless gives the positive result using a simultaneous covering argument.

## 6. Finite tests

The [checker](check_selector_packing.py) evaluates all quotient lines, selectors, pairs of lifts and triangles in dimensions two through six. It verifies polynomial degree by the Boolean Möbius transform. It passed 283,464 direct lift-side checks and 188,976 triangle checks. All 49,152 tests of the linear changes of variables on the dimension-two alphabet passed. Its full 16,384-term Walsh transform verifies the remainder energy and coefficient bound in §3. Actual slot-array completions in quotient dimensions two through four gave 3,960 ordered recoveries and 660 pairs of crossed blocks with no simultaneous hit. The latter use a fixed seed and check (2)–(3) separately from the sail array.
