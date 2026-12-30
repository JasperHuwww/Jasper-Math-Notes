# Three involutions on mixed classes

[PROOF modulo the cited reductions and density Hales–Jewett, local research handoff, unrefereed]

This gives a direct alternative after [signed quotient §§1–3](../signed-quotient.md). In the half-density regime with $o(n^3)$ boxes, a normalized operator norm $\|g\|_{\rm op}=O(n^{-1/2})$ on the $XZ$ sign kernel suffices for
$$
          \liminf K_j(X,Z;Y)>0\qquad (j\ge5\text{ fixed odd}).
$$
We assume a contrary subsequence and use the bounded quotient, the parity and the two transport rules in that note. We prove that mixed classes have zero limiting proportion on **each** side. This puts us in the case of [twin quotient §§5–8](../twin-quotient.md). No assertion of a positive density of actual boxes follows from the reversal count alone.

## 1. Inputs and notation

Let the row classes be $A,P,Q$ and the symbol classes $T,U,V$. Their numbers are $N+o(N)$ and each has size $k=O(1)$ after discards. Write $b,d$ for actual middle columns. Off $o(N^2)$ blocks the sign on $A\times T$ is
$$
         g(x,t)=\epsilon_x\eta_t g_0(A,T).
$$
A mixed class has both signs. The positive pairs are the red edges, labelled by their unique middle columns $b=b(x,t)$. A retained arrow $\phi_b(A)=T$ is realized by a bijection $\Phi_b:A\to T$. Its actual positive entries are exactly the red edges on it. Say that $b$ is active on $A,T$ if at least one such edge is present. Every positive pair on a retained block has its edge on one of the arrows, and the number of possible columns there is bounded. The $\phi_b$ are partial bijections. We may pad and extend each separately where useful.

The following rules cost $o(N^3)$ failures apiece. We include missing required crosses in the failures.

* For $x,t$ and $p,t$ positive, $b=b(x,t)$, $d=b(p,t)$,
$$
               \phi_b(P)=\phi_d(A).
 \tag{1}
$$
Exactly one of $(p,b)$ and $(x,d)$ is red, by the original flip.
* For $x,t$ and $x,u$ positive, $b=b(x,t)$, $d=b(x,u)$,
$$
               \phi_b^{-1}(U)=\phi_d^{-1}(T).
 \tag{2}
$$
* For any two retained arrows $\phi_b(A)=T,\phi_b(P)=U$ the signs satisfy
$$
         g_0(A,T)g_0(P,T)g_0(A,U)g_0(P,U)=-1.
 \tag{3}
$$

In (1) and (2) we use **actual** common vertices, not just common classes. These facts are exactly [signed quotient (4)–(6)](../signed-quotient.md) and the original angle conditions.

## 2. A symmetric family indexed by mixed rows

Suppose there is a set $\mathcal M$ of $\Omega(N)$ mixed row classes. The symbol classes are unrestricted. For distinct $A,P\in\mathcal M$ and any $T$ we claim that the value
$$
        S_{AP} T=\phi_b(P)=\phi_d(A)
 \tag{4}
$$
is independent of **all** active $b$ at $A,T$ and all active $d$ at $P,T$, except for $o(N^3)$ triples of classes. No assertion is needed for columns carrying only blue entries.

First fix an actual $t\in T$. Both $A,P$ contain active vertices at $t$. Choose any such $x,p$. Equation (1) gives a common value $U_t$ for all choices at this $t$, since one can vary either endpoint while holding the other fixed.

Now replace $t$ by any $t'\in T$ with the same sign. The same $x,p$ are still active. If $(x,d)$ is the red cross, write $u=\Phi_d x\in U_t$. Apply (2) at $x$ with the common mediator $d$ to $b(x,t)$ and $b(x,t')$. It gives
$$
 \phi_{b(x,t')}^{-1}(U_t)=\phi_d^{-1}(T)=P.
$$
Thus $U_{t'}=U_t$. If $(p,b)$ is the red cross use the same argument at $p$ with mediator $b$. This step needs no mixing in $U_t$.

If both signs occur in $T$, divide $A,T$ into two groups apiece, named so that the positive rectangles are $A_+\times T_+$ and $A_-\times T_-$. Both are nonempty. For every bijection from $A$ to $T$ its two numbers of hits on these rectangles have constant difference $|A_+|+|T_+|-k$. Some active arrow therefore hits both. Indeed take any arrow hitting the rectangle with the smaller count, breaking a tie arbitrarily. Its column at the two different signs gives the same value $\phi_b(P)$, so $U_t$ is independent of the sign too. This proves (4).

Moreover $S_{AP}=S_{PA}$ and
$$
               S_{AP}U=T\qquad\text{when } U=S_{AP}T
 \tag{5}
$$
up to negligible errors. In fact one of the columns from (1) is active on the other diagonal block as well. If it is $d$, then $d$ is active at $A,U$ and $\phi_d(P)=T$, so (4) gives (5). The case of $b$ is identical. By (3) almost all these moves have $U\ne T$ and
$$
        g_0(A,T)g_0(P,T)g_0(A,U)g_0(P,U)=-1 .
 \tag{6}
$$

**Sampling check.** For (1), the flip, and (3), a failed use determines $A,P,T$ up to bounded multiplicity. For the new use of (2) at $x$ the tested arrows give $A,T,U_t$ and the mediator $d$, hence $P=\phi_d^{-1}(T)$. The symmetric use at $p$ is the same. In the case $U_t=T$ the original two rows would have the same image under $\phi_b$ if the crosses were present, which is impossible. All uses at a fixed triple cost $O_k(1)$ choices. The preliminary values in (4) have bounded inverse multiplicity in $T$ for fixed $A,P$ on the successful triples. Indeed the red cross gives either an active $d$ at $A,U$ with $\phi_d(P)=T$, or an active $b$ at $P,U$ with $\phi_b(A)=T$. There are at most $2k$ candidates by the block count. Thus an exceptional triple at $U$ in proving (5) costs $o(N^3)$ original triples as well.

Keep the reciprocal pairs satisfying (5), and make all leftover points fixed. We obtain exact symmetric involutions $S_{AP}$ agreeing with the preceding tests off $o(N^3)$ triples. Use the identity for $A=P$. At fixed $A,T$, the images $S_{AP}T$ as $P$ varies are distinct off the exceptional triples by using a single active $b$ at $A,T$ in (4). In particular all of $T,S_{AP}T,S_{AQ}T,S_{PQ}T$ are distinct for all but $o(N^4)$ choices of $A,P,Q,T$.

## 3. The four-vertex argument

For three mixed rows write $a=S_{PQ}$, $b=S_{AQ}$, $c=S_{AP}$, using lowercase letters here for involutions. Then
$$
          a c T=b T \qquad\text{or}\qquad b c T=a T .
 \tag{7}
$$
Indeed, for $U=cT$ some actual column is active at both $A,T$ and $P,U$, or some column is active at both $P,T$ and $A,U$. In the first case evaluate that column on $Q$ by (4) twice, getting the first identity. In the second get the other identity. We can do the same for any permutation of the three rows. These assertions fail on only $o(N^4)$ choices, since $T\mapsto cT$ is a permutation for each $A,P$, and in every new test one row index is free. We may require all these statements and distinctness also at each of $aT,bT,cT$ at the same cost.

Join each point to its images by $a,b,c$. The graph is undirected. At $T$ and its three neighbours there are three distinct neighbours, none a loop. Each neighbour of $T$ is adjacent to another one by (7) and its permutations. Thus the induced graph on its three neighbours contains at least two edges. If exactly two, call the path $v,w,z$. Both $T$ and $w$ already have three neighbours. The third neighbour of $v$ must be adjacent to $T$ or $w$ by the same property at $v$. The only possibility is $z$, contradicting the missing edge. Hence these four points form a complete graph. Each colour is a perfect matching on the four points, so **both** identities in (7) hold. In particular
$$
       S_{PQ}S_{AP}T=S_{AQ}T=S_{AP}S_{PQ}T
 \tag{8}
$$
except at $o(N^4)$ choices.

## 4. A one-colour contradiction

Choose a typical mixed anchor $O$ for (4) and (8) and write $P_A=S_{OA}$. We have
$$
        P_P P_A T=P_A P_P T=S_{AP}T
 \tag{9}
$$
outside $o(N^3)$ choices of $A,P,T$ (subscripts on $P$ index the permutations). In particular the mean Hamming commutation error tends to zero. At each $T$ choose one active column on $O,T$ when available. Keep the entries of the array $(A,T)\mapsto P_A T$ on which this column sends $A$ to $P_A T$ as in (4). This loses $o(N^2)$ entries and leaves a partial Latin square since the column is a partial bijection and each $P_A$ is a permutation. If the number of mixed rows is slightly larger than the symbol side, discard $o(N)$ rows.

Keep just one of the two signs $g_0(A,T)$ of positive density. The permutations $P_A$ still extend these rows. Pad absent rows with identities. By [commuting overlap, extension form (4)](../commuting-overlap.md), using density Hales–Jewett, there are $\Omega(N^3)$ boxes on $A,P,T,U$ of this same sign with
$$
                 P_A T=P_P U .
$$
But $U=P_P P_A T=S_{AP}T$ by (9) except on $o(N^3)$ boxes, since $A,P,T$ determine $U$. This contradicts (6).

Consequently mixed rows have vanishing proportion. All inputs in §1 are symmetric on interchanging the row and symbol sides, inverting each $\phi_b,\Phi_b$, using the flip at an actual row in place of the flip at a symbol, and interchanging (1) and (2). Thus mixed symbol classes also have vanishing proportion. This symmetry is used **after** the quotient construction and does not require the other odd reversal estimate. Discarding all mixed classes now gives the no-near-opposition case in the sense required for the proof starting in [twin quotient §5](../twin-quotient.md). More precisely the remaining bounded classes are ordinary twins, which is exactly what that argument uses. We do not infer a uniform separation at a fixed distance just from the choice of the vanishing scale.

