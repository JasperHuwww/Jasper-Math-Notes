# Repeated words on the labels of a closed walk

[PROOF, provisional hand proof] This treats the label-entry orientation. It uses the two signed substitutions in [power mask removal §§4–5](power-mask-removal.md) and a modification of their choice at holes. Neither a fixed finite quotient nor saturation in the pair density is assumed.

## 1. Statement

Use the half regime, $N=O(n^2)$ and $\mathbb E DK_3=o(1)$ as in [neighbour paths §1](neighbour-paths.md). For fixed even $m\ge4$ consider the $n^m$ possible ordered walks on the formal row and symbol vertices of a cycle of length $m$, beginning at a row $x$. Require all its edges to be actual. Write $\mathbf b=(b_1,\ldots,b_m)$ for their labels in traversal order. Let
$$
      q(\mathbf b)=\#\{\text{such walks with this ordered word}\},
             \qquad S(\mathbf b)=\bigcap_{j=1}^m D_{b_j}.
$$
Repetitions of vertices and labels are allowed. For every fixed $m$,
$$
 \boxed{\quad
 \lim_{\epsilon\downarrow0}\limsup_n
      \frac1{n^m}\sum_{\mathbf b:\ q(\mathbf b)\le\epsilon n}
            q(\mathbf b)\frac{|S(\mathbf b)|}{n}=0 .\quad}        \tag{1}
$$
In particular this is the iterated lower tail on actual cycles inside a single neighbourhood $D_h$, averaged over $h$. Multiplicity counts all starting rows, and for a fixed word with $h\in S(\mathbf b)$ every copy remains in $D_h$. The maximum possible multiplicity is $n$ since $x$ and the word determine the walk.

At $m=4$ the entries of the rectangle on rows versus symbols are labels. In [even returns (14)](even-returns.md) the two other orientations require tests on the switching signs. Here the common-neighbour weight in (1) is the only restriction on the words.

We can assume minimum nonzero degree $\delta n$ as usual. On walks with a marked $h\in S(\mathbf b)$, each pair $(h,b_j)$ has mass at most $1/n^2$ since the cycle is sampled on its formal vertices. Peeling costs at most $2m\delta$ in (1), and does not change $q$. Write $B$ for the nonisolated labels of this peeled graph. Every occurrence below has all its letters in $B$.

## 2. Bounded label loads after completion

In addition to (9)–(11) of [power mask removal](power-mask-removal.md), the maps
$$
             \Phi_b:X\to Z,\qquad\Psi_b:Z\to X\qquad (b\in B)
$$
can be chosen with the following property. For every $\eta>0$ discard at most $\eta n^2$ evaluations of each family. For all remaining evaluations **any two coordinates** of $(x,b,\Phi_b x)$, or of $(\Psi_b z,b,z)$, have at most $C_\eta$ choices of the third. The exceptional sets are for counting only. All maps stay defined, and their choice does not depend on $\eta$.

Indeed for each row hole $(x,b)$ take the symbol $z$ maximizing the number $m_D(x,b,z)$ of representations
$$
        (x,s,t),\quad(r,b,t),\quad(r,s,z),\qquad D(b,s)=1
$$
with all three outer pairs missing. Break ties arbitrarily. Use the analogous maximizing choice of $x$ at a symbol hole $(b,z)$, independently of the first choice. Retain the real images on all actual cells, and use arbitrary values on empty holes. The normalized maxima stay away from zero in probability on both types of holes. To see this, by [local completion §2](ramsey/local-completion.md) the normalized total number of choices of $s$ at a hole stays away from zero in probability. On the other hand
$$
    \lim_{\tau\downarrow0}\limsup_n n^{-3}
      \sum_{m_D(x,b,z)\le\tau n}m_D(x,b,z)=0.                     \tag{2}
$$
Otherwise a sublist on a diagonal $\tau_n\to0$ of positive mass would have own squared multiplicity sum $o(n^4)$, contrary to [pair Gram (3)](ramsey/pair-gram.md) and $\mathbb E DK_3=o(1)$. First truncate low total counts at the holes and then apply (2). For any two of $x,b,z$ and prescribed $s$ there is at most one representation, by solving the two specified incident edges and then the third. Thus a pair occurs in at most $1/\tau$ tips with $m_D\ge\tau n$. This gives the claimed load bound including the additional one real image, and empty holes are negligible.

For completeness these choices preserve the sign identities. Write $X_x=g(x,\cdot)$, $Z_z=g(\cdot,z)$ and use normalized $L^1$ distances. With a uniform hole and then a uniform representation of its maximizing tip the law is uniformly integrable with respect to the full $n^3$ occurrence measure. Truncate at $m_D\ge\tau n$ to see this directly. In the two independent uniform draws at a hole in [local completion (6)](ramsey/local-completion.md), changing one draw to this maximizing-tip rule therefore preserves the negligible mean sign distance. More explicitly the likelihood ratio of the changed conditional draw is at most $1/\tau$ on retained holes. Weighting the unchanged hole law by its total count divided by $n$ gives
$$
      Z_{\Phi_b x}\simeq Z_z,\qquad X_{\Psi_b z}\simeq X_x
                  \quad\text{on the representation list}.       \tag{3}
$$
Taking a uniform representation of the maximizing tip in the opposite estimate proves the two inverse identities, using the uniform integrability just noted. The pair load bounds imply uniform integrability of $(b,\Phi_b x)$ and $(b,\Psi_b z)$ from the product inputs. Consequently the common-label comparison and both mask removals of power mask removal §5 apply to these representatives. In particular with
$$
       (V_b u)(x)=-f(x,b)u(\Phi_b x),\qquad
       (W_b v)(z)=-h(b,z)v(\Psi_b z)
$$
we have
$$
 \begin{split}
       V_b X_x&\simeq f(x,b)Z_{\Phi_b x},&
       W_b Z_z&\simeq h(b,z)X_{\Psi_b z},\\
       W_b V_d X_x&\simeq - W_d V_b X_x,&
       V_b W_d Z_z&\simeq - V_d W_b Z_z \qquad (bd\in D).
 \end{split}                                                       \tag{4}
$$
All uses of $\simeq$ are in full mean on the displayed free variables, with the indicated domain restrictions. The additional bounded loads in the $(x,z)$ projection will be used twice below. A mere bound on loads at fixed $b$ would not suffice.

## 3. Moving the common neighbour through the open word

For odd $r=m-1$ put
$$
     A=V_{b_r} W_{b_{r-1}}\cdots W_{b_2} V_{b_1},\qquad
     A'=W_{b_r} V_{b_{r-1}}\cdots V_{b_2} W_{b_1}.
$$
Follow the first $r$ edges from $x$ to $w=P_{b_m}x$. In the walk law with a marked $h\in S(\mathbf b)$, with full denominator $n^{m+1}$, the real paths give
$$
              A X_x\simeq Z_w\simeq V_{b_m}X_x .
$$
Move $W_h$ through the left word and the right letter by (4). Both lengths are odd, so both resulting signs are negative. Thus
$$
             A' V_h X_x\simeq W_{b_m} V_h X_x,
           \qquad
             A' Z_t\simeq W_{b_m} Z_t,\quad t=\Phi_h x.           \tag{5}
$$
The sign $f(x,h)$ cancels even when the new position is a hole.

Here are the error charges in (5). The free $x$, first $r$ letters and $h$ determine the walk and the last letter by actual closure, hence have a subuniform law. **Any** vertex on the open path can replace $x$ with this same bound by actual inverses. At each swap the suffix of the word on the right of that swap, applied first in traversal order, is still an original real subpath. It supplies the free sign vector at the corresponding actual vertex. Any fixed prefix on an error preserves vanishing mean by the image integrability in §2, since its letters can be retained as independent variables after dropping restrictions. The short word uses only $x,b_m,h$, a subuniform marginal as well. In the last replacement use the first marginal for $A'$ and the short marginal for $W_{b_m}$. In particular no swap has been tested on the full dependent word as if all its letters and $x$ were independent.

## 4. Counting

Fix a small $\eta>0$. Discard the exceptional $(h,x)$ of §2 at cost at most $\eta$ in walk measure. We can now assume $(b_m,t)$ has density at most $C_\eta$ relative to the uniform pair law, since $(b_m,h,x)$ was subuniform and $(x,h)\mapsto t$ has at most $C_\eta n$ retained preimages per $t$. By (4) and (5),
$$
               \|A' Z_t-h(b_m,t)X_{\Psi_{b_m}t}\|_1
                          =o_{L^1}(1)                              \tag{6}
$$
on the remaining walks. Discard the exceptional $(b_m,t)$ in the second map family with tolerance $\eta/C_\eta$, and then discard walks with $\Psi_{b_m}t$ in a row set of sufficiently small fixed relative size. Indeed each row has at most $C_{\eta/C_\eta}n$ retained preimages. We take the last discarded set to include atypical row degrees and rows of double-positive cost above $C n$, with $C$ sufficiently large. It can cost at most $\eta+o(1)$ in walk measure by the quadratic hypothesis. The bounded-list argument of [neighbour paths §2](neighbour-paths.md), in the row orientation and applied separately to both signs, now gives $O_\eta(1)$ surviving rows with signed vectors within $1/100$ of any prescribed vector. Discard the vanishing mass failing this tolerance in (6).

Fix $b_1,\ldots,b_r,t$, at most $n^m$ choices. They give the vector $A' Z_t$, hence at most $O_\eta(1)$ candidates $y=\Psi_{b_m}t$ and at most $C_{\eta/C_\eta}$ choices of $b_m$ per $y$ at fixed $t$. For each completed word in (1) there are at most $\epsilon n$ starts $x$. Finally for fixed $x,t$ at most $C_\eta$ choices of $h$ survive. This gives
$$
                    3\eta+O_\eta(\epsilon)+o_\eta(1)
$$
as an upper bound on the mass under consideration. Let $\epsilon$, then $\eta$, then the peeling threshold tend to zero. This proves (1).

## 5. The connected equality case

In the connected case of [neighbour paths §7](neighbour-paths.md) at limiting density $1/4$, for every fixed even $m\ge4$, almost all actual closed walks with letters in $I$ satisfy
$$
               |S(\mathbf b)\cap J|/|J|=2^{1-m}+o(1).             \tag{7}
$$
Indeed expand $\prod_j(1+q_{b_j}(h))$ in the uniform mean on $J$, where $q_i(h)=2D(i,h)-1$. The empty contribution is one. The full product gives $1+o(1)$ in mean by (17) of that note applied to the $I$ subtable. Every nonempty proper subword has subuniform label law with full denominators since the corresponding edges form a forest. Its product has negligible mean over $h$ in absolute mean on the subword by the cut on $I\times J$, fixing all but one label. This proves (7) and the reverse assertion on exchanging the halves.

Consequently (1) holds without the common-neighbour factor on **all** $I$-only or $J$-only words. At $m=4$, a rectangle in the label-entry orientation has linear multiplicity in this iterated lower-tail sense precisely on the union of those two regions. The converse follows by the ordinary cube test of [even returns §6](even-returns.md). A mixed rectangle has some row or symbol angle with cross-half labels, and its two cells have opposite switching signs at that pivot up to $o(n^4)$ errors. On a linear-multiplicity array the cube requires equal signs. This converse is stated only for rectangles.

The argument gives a local multiplicity criterion. The choices of an initial word or of a starting row need not be typical after conditioning on an arbitrary fixed tuple of labels. It does not bound individual signed centre probabilities.

## 6. Checks

[DATA] [Finite accounting](code/check_codex_even_returns.py) on 30 small partial Latin tables enumerated 45,794 closed walks of lengths four and six. It checked the keys after omitting each letter, 19,761 pair-load counts at various cutoffs, and 35,747 chains moving the common letter. These included 8,129 hole starts and 8,088 hole ends. The swap check retains the actual errors, with nonzero final residual on 35,565 chains. This tests the signs and the telescoping inequalities on arbitrary completions. No small-error or large-order conclusion follows from those numbers.
