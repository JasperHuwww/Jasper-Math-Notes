# A correction and a stronger two-colour sail estimate

The substitution in [literature track 05](../../literature/round5/05-tools-and-prior-art.md) loses a factor of three. Its \(6e\) term is multiplied by \((n-1)/2\), giving \(3(n-1)e\). The displayed finite estimate with \((n-1)e\) does not follow from that calculation. The \(109/110\) asymptotic conclusion survives. Here is a stronger estimate using the same parity argument, with the charge weighted by degrees. I derived this from the argument as recorded in track 05, which attributes the parity method to [Cinna Davis](https://github.com/1337isnot1337/solved-conjectures/blob/763833984bd9065208abdaebb243d1f5ea40f0d9/results/steiner-triple-system-sail/PROOF.md). I did not independently verify the cited Lean development.

## Result

In a linear system of red and blue triples on \(n\ge39\) vertices let \(m=n-1\), let \(r,b\) count the red and blue triples, \(e=r+b\), and let \(h=nm/2-3e\) count the uncovered pairs. A monochromatic sail consists of one transversal triple and three triples through an outside centre meeting its three points, all in one colour. Write \(L\) for the number of these sails. Then
\[
 \boxed{\quad \frac{13}{12}m L\ \ge\
      \frac{e^2}{4}-\frac{nm^2}{16}-\frac{13}{8}me-\frac{19}{24}m^2 h .\quad}
 \tag{1}
\]
Consequently, for hole fraction \(\epsilon=2h/(nm)\),
\[
 L\ \ge\ \frac{(1-\epsilon)^2-57\epsilon}{156}\,n^3-O(n^2).
\]
For a complete two-coloured Steiner triple system this gives \(L\ge n^3/156-O(n^2)\). For any larger palette retain just two colours covering at least \(58/59\) of all pairs. The coefficient is still positive since \(58^2-57\cdot59=1\). These are local deductions. They apply to one vertex set and give no sail in a three-partite system.

## Counting the witnesses

Write \(d_c(x)\) for the number of neighbours joined to \(x\) in colour \(c\), \(t_x=d_R(x)-d_B(x)\), \(D=\sum t_x^2\). For \(x\notin B\) with all three pairs from \(x\) to the triple \(B\) covered, count how many of the three pair colours agree with \(B\). Let \(a_x\) count such pairs \((x,B)\) with an odd number of agreements, and \(A=\sum a_x\). Let \(M\) count mixed spoke colours and \(J\) the total number of agreements on these complete pairs. Checking zero, one, two or three agreements gives \(A=2M+4L-J\). Three agreements really give a sail on seven vertices. Linear pair uniqueness forces all outside vertices of the three spokes distinct and outside the transversal. The transversal and centre are recovered from the edge set.

Each mixed pair uses two distinct opposite-coloured neighbour pairs at \(x\). Each such pair determines at most one transversal. Thus \(2M\le\sum_x d_R(x)d_B(x)\). Before excluding incomplete incidences the agreement count is
\(\sum_{x,c}d_c(x)(d_c(x)/2-1)=\tfrac12\sum_{x,c}d_c(x)^2-6e\).
A hole removes at most \(m\) incidences allowing both directions, each missing at least one spoke and therefore losing at most two agreements. It follows that
\[
                A\le4L+6e+2mh-D/2.                              \tag{2}
\]

There are at most \(nm^2/16\) intersecting opposite-colour block pairs by summing \(d_R(x)d_B(x)/4\). For a specified hole \(\{x,y\}\), all choices of a block through \(x\) and a block through \(y\) total at most \(m^2/4\). This already accounts for both orders of the two colours. Every remaining disjoint opposite pair has a fully coloured \(3\times3\) cross array. If no row or column has an odd number of agreements with its opposite block, counting red entries by rows and by columns gives different parities. The pair therefore has a witness \((x,B)\) counted by \(a_x\). The other block through \(x\) must have colour opposite to \(B\), giving at most \((m+|t_x|)/4\) choices. Also \(\sum_x t_x=6(r-b)\). Consequently
\[
 \frac{e^2}4-\frac{nD}{144}
 \le rb\le\frac{nm^2}{16}+\frac{hm^2}{4}
                 +\frac{mA+\sum_x |t_x|a_x}{4}.                  \tag{3}
\]
For comparison, the crude choice \(m/2\) per witness instead gives
\(2mL\ge e^2/4-nm^2/16-3me-5m^2h/4\) for \(n\ge3\), sufficient at coverage \(91/92\).

## Weighted charge

Since \(0\le a_x\le e\), Cauchy and the elementary two-term product inequality give
\[
    \sum_x |t_x|a_x\le\sqrt{DeA}
           \le\frac{mA}{12}+\frac{3eD}{m}.
\]
In (3) the \(A\) coefficient is now \(13m/48\). Substitute (2). The residual coefficient of \(D\) on the upper side is at most
\[
      \frac n{144}+\frac{3e}{4m}-\frac{13m}{96}
       \ \le\ \frac n{144}+\frac n8-\frac{13(n-1)}{96}
       =\frac{39-n}{288}\le0 .
\]
Dropping this term proves (1). The integer checks in [the independent script](round5-literature.py) include all 2,187 partial colourings of the Fano plane for (2), (3) and the crude bound, and sampled partial systems of orders 15, 63 and 127, with (1) tested at the two larger orders. The asymptotic inference uses the proof above.
