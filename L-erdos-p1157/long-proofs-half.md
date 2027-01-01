# Necessary losses for short proofs at half density

[PROOF, provisional hand proof] The size-free half extension in [polynomial proofs §5](polynomial-proofs.md) has two different limitations. Both persist under **any** preliminary loss of $o(n^2)$ entries and $o(n)$ vertices per part. These examples have subcubic counts and many actual witnesses. No free sequence is constructed.

1. The maximum finite comparison length can be at least $K^{1-o(1)}$. Thus a bound subpolynomial in $K$ fails even after the preliminary losses.
2. On another sequence no positive constant times $1/\log(2+K)$ works as a resilience fraction for all sufficiently late terms, even allowing the preliminary losses. This matches the arbitrary vanishing numerator in [log resilience (1)](log-resilience.md). Both conclusions concern the original vertex generators. The first uses unpinned length.

## 1. A fixed inner entry and two rectangles

Let $G,A$ be finite abelian groups, and use the full Latin table with row $(x,a)$, column $(y,b)$ and output
$$
                       (x+y+t(a,b),\,a+b)
$$
where $t:A^2\to G$. Take the direct product with one marked half of [three stars](three-stars.md) at auxiliary order $R\to\infty$, with inner side $h=R2^{3R-1}$. Thus $n=|G||A|h$, every degree is $n/2$, and the ordered count including repetitions at each pivot is $n^3/(8R)$. Indeed the ordered count factors, and in a full table all crosses are occupied. This gives the required subcubic counts. A uniform physical entry uses a uniform inner entry independently of the outer inputs.

In the additive projection to $G$ every entry has error belonging to the list of $s$ distinct shifts. Thus the group outputs of any rectangle have alternating sum in a list of size at most $s^4$. At most $s^4 n^4/|G|$ physical output words are possible. Since there are at least $n^4/16$ rectangles, and a word occurs at most $n$ times by propagation,
$$
                    |G|/(256s^4)\le K\le n .                       \tag{1}
$$

Take $A=A'\times\mathbb Z_4$ and let shifts be zero except when both last digits are zero. Use the same inner entry throughout a comparison. Take two rows with digits $0,1$ and two columns with digits $0,1$, with arbitrary higher coordinates and arbitrary $G$ inputs. Translate **both** row digits by 2 and both column digits by $-2$, leaving the remaining coordinates unchanged. Then all four auxiliary sums agree and the second rectangle has zero shifts. Thus the three corresponding outputs away from the initial corner are identical. At that corner the outputs differ by $t(a,b)$ on the first coordinate alone. Whenever these eight entries survive, this is a proof of equality between the two outputs with cost at most eight.

## 2. A long finite comparison

Take $A'=\{0\}$, $G=\mathbb Z_m$ for even $m\to\infty$, and $t(0,0)=1$. Choose $R\to\infty$ so slowly that $\log h=o(\log m)$. Formula (1) gives $K=m^{1+o(1)}$. The additive map reading $G$ on both inputs and its negative on the output has circular word error at most one on every cell. Hence outputs separated by $m/2$ in $G$ can only have a proof of length at least $m/2$, by abelianization.

Here is why some such pair remains equal in the presentation after arbitrary preliminary losses. Count missing entries also at deleted vertices, costing $o(n^2)$ in all. Fix an inner entry such that only $o(m^2)$ of the outer positions are lost on its copy. Such an entry exists by averaging. In the block of row and column digits $0,0$, all but $o(m)$ outputs have all but $o(m)$ of their incidences left in that block. Call these outputs typical and write $C_w$ for the ordinary, uninverted output generator at group value $w$, keeping auxiliary digit zero and the fixed inner output.

For any $d\in G$, the element $C_{w+d} C_w^{-1}$ in the surviving presentation is independent of $w$ when both outputs are typical. Indeed for any two such pairs choose a common row value $x$ for their initial outputs and $x+d$ for their final outputs. For each pair the column is determined by $w=x+y+1$. The at most four forbidden sets of rows cost $o(m)$ apiece. The two differences therefore both equal the same row difference. Write the common value as $\phi(d)$. Every $d$ is represented and $\phi$ is a homomorphism by telescoping along a typical translate of three values. This uses cyclic relations with the output inverted in the convention of the word norm.

Apply §1 with independently uniform $G$ inputs at the two rows and two columns. All eight required entries survive with probability $1-o(1)$ and the initial pair of outputs at distance one are typical with probability $1-o(1)$. Thus $\phi(1)=1$ in the presentation, so $\phi$ is trivial. A typical pair at displacement $m/2$ exists and is equal, giving the lower bound. The use of a homomorphism here avoids trying to find a long interval free of deleted outputs.

## 3. Sharpness of the vanishing numerator

Take $l=2^u\to\infty$, $d=l^2$, $G=\mathbb F_2^d$ with basis $e_{ij}$ indexed by $0\le i,j<l$. Take $A'=\mathbb Z_l^2$. Write
$$
                 a=(i,v,0),\qquad b=(j,w,0).
$$
At this pair put $t(a,b)=e_{ij}$ if the representative of $v+w$ modulo $l$ lies in $[0,i]$, and put zero elsewhere. For each $i,j$ the fraction of all entries of the marked table shifted by this particular basis vector is
$$
                            \frac{i+1}{16 l d}.                   \tag{2}
$$
Under $R\to\infty$ with $\log h=o(d)$ we have $\log_2 K=(1+o(1))d$ by (1).

Fix any $0<\theta<1$. In §1 choose all the higher coordinates, all group coordinates and the common inner entry independently and uniformly. Restrict to $i+1\le\theta l$ with the shift switched on. This event has probability tending to $\theta^2/2$. Before restriction each of the eight entries is uniform conditional on its digit pair, hence any preliminary $o(n^2)$ loss destroys only $o(1)$ probability. There is a surviving comparison equating outputs which differ by some $e_{ij}$ in the indicated range.

Now delete all remaining entries with this one shift. By (2) this costs at most $\theta n^2/(16d)$. The affected degree at **any** vertex is at most $n/(2l)$. For a row this follows by fixing $j$ on the opposite side, and for a column by fixing $i$. For an output use the uniform row among incident entries in the full outer table. The two original outputs still exist and are now distinguished by the linear functional selecting bit $(i,j)$, since all retained entries have zero error on that bit. This character can be normalized at any two surviving pins by constant shifts on the three axes. Thus both the equality relation and the map of normalized groups change. If the preliminary table has minimum degree $\delta n/2$ as in log resilience, the new degree floor is at least $\delta n/4$ for large orders.

Since $\theta$ can be arbitrarily small at the same sequence of preliminary losses, a slow diagonal gives a breaking deletion of size $o(n^2/\log(2+K))$. The baseline in log resilience may depend on the chosen vanishing numerator, exactly as required by this example. The example uses a different shift law from §2.
