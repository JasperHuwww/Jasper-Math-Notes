# Six colours through twenty blocks in partial S(4,5,n)

[COMPUTER-ASSISTED, provisional, high priority independent review] Uses the **joint** forest rate, the small computations in [request forest §6](request-forest.md), the transfer of [half requests §§1–2](half-requests.md) with [independent forest §4](independent-forest.md), and the tests in [moving cutoff](moving-five.md). This extension does not require the individual donor prices in the earlier proof through nineteen.

## 1. Consequence

Let $M$ be the number of blocks of a partial $S(4,5,n)$ and $d=5M/\binom n4$. Write $N_k$ for the number of unordered sets of $k$ distinct blocks whose union has at most $k+5$ points. For $3\le k\le20$, put
$$
   a=\binom{k-1}2,\qquad
   X=a\binom{k}2N_k+(k-2)M/2,\qquad Y=a(2k-5)(k-2)M.
$$
With $\rho=204/245$ and $\theta=3/4$ we get
$$
  M\left(5(n-3)d-10-\rho(n-5)\right)\le(2+\rho\theta)X+2Y.             \tag{1}
$$
Indeed, a retained clean component has size $m<k$. The inequality
$$
       82A\le204m+153(Z_*-1)                                         \tag{2}
$$
is exactly [request forest (8)](request-forest.md) at these parameters. Use the small tests with the rooted repairs through ten, moving cutoff §2 at 11–18 and §§2–3 below at 19. Apply request forest (9) with the enlarged eligible set of half requests. At $k=3$ the same conclusion also follows directly by bounding all angles in nonsingleton angle components by $3N_3$, since each such angle lies in a link, and observing that an isolated angle uses two points at each endpoint, so its ordered-angle coefficient is $1/2<\rho$.

Thus $N_k=o(n^5)$ implies $d\le204/1225+o(1)$. For every fixed $0\le\eta<1/1225$, every six-colouring of a partial host with coverage at least $1-\eta$ has one colour class giving $\Omega_\eta(n^5)$ such witnesses simultaneously at every $3\le k\le20$. Take a largest colour class. Its coverage exceeds $204/1225$ by at least $(1-1225\eta)/7350$. This also applies to complete designs whenever they exist. The size is exact in blocks, the span is an upper bound and the witnesses need not be nested.

## 2. A stronger necessary score

Here write $M_0=19$ for the component size and $R$ for the final **external** count using length 10. A violation of (2) forces
$$
 41(6A-15M_0+14)>459 Z_*+115-3M_0\ge451R.
$$
Use $6A-15M_0+14>11R$ as the scalar test. At length $q$ take $s=M_0-q$, $g=\sum_i\min(s,U-d_i)$ and $U$ an upper bound on the final maximum degree. Define
$$
  I=6A_0-15M_0+14,\quad a=I+3s(s-1),\quad b=I+3sU,\quad
  S=\min(a+6g,b+3g,6f(M_0)-15M_0+14),
$$
where $A_0$ is the prefix angle count and $f(m)=1+\lfloor28(m-2)/5\rfloor$. For $x$ additional member angles across the prefix cut, the final score is at most $\min(S,b+3x,a+6x)$. Use the six comparisons of [eighteen blocks §§4–5](eighteen-five.md) with $P=11$ and multipliers $0,3,6$ in place of $0,1,2$ on the angular term. Use no separate demand assumption. The moving prefix prune is
$$
      41(S+15M_0-14)/3\le204 M_0+153(R_*(K_q)-1)
$$
by [moving cutoff (1)](moving-five.md). The numerator in the division by three is divisible by three.

## 3. Grouping the large degrees

A maximum degree below five cannot violate (2). For maximum degree $D=5,\ldots,10$ use the exact degree and $U=D$ in §2. For all larger degrees impose only an initial run of eleven neighbours of the distinguished root, with $U=18$. This run is available by taking the first eleven edges of a connected exploration of its projection tree. Afterwards any valid next insertion is allowed, including an additional neighbour of that root.

Here are the changes to the first-move test. If $p>0$ neighbours remain mandatory in the initial run, give the first $p$ slots all pure root hits, and give the other $s-p$ slots **all** pure marks, including those same pure root hits. Pad both lists with the mixed upper bound independently as before. Duplicating the availability in two upper bounds is safe. Every actual completion satisfying the run obeys both lists. A currently pure move in the required run must pass all six forced-value tests in the first list. For the one maximizing test, move the best currently pure mark used within that run to the front of the run. The old pure marks stay in the same class and the others have the same mixed upper bounds relative to this prefix. This reordering keeps the run and its length. At $p=0$ there is just one unrestricted list with the usual pure maximizing move. No completed branch requires a prescribed final degree above ten. The current degree of the root identifies whether the run is over, including after any rooted isomorphism merge.

## 4. Code and controls

[Runner](run_twenty_five.py) generates C++ from the moving search with a 19-block and 24-point allocation. Descriptor slots are 1–19 for point incidence and 20–25 for block intersection. Every positive histogram value is at most $19(6+11)$, below the allocation of $19\cdot18+1$. The extra unrestricted list is a separate histogram. It does not duplicate children. The source digest used by the [coverage check](check_twenty_logs.py) is `c7906ee9403ab84ee69eb8d90a56c4f6437cec24699f4162650ebab8390a7899`.

[Final records](twenty-five-checks.txt) cover seven branches and 119 layers with 82,754,994 filtered child attempts, 37,341,087 retained keys across the layers, 1,915,392 expanded parents and 22,869 permutation groups capped. No child required a terminal comparison. The largest layer had 15,782,328 keys in the high branch at ten blocks. An earlier diagnostic omitted root hits from the unrestricted list while $p>0$. This was unsound for degrees above eleven. All seven branches were run again under the corrected digest. None of the earlier logs enters the result.

[Positive controls](check_twenty_controls.py), seed 1510, build one actual completion at each degree 5 through 18. They compute the final external count by inspecting all 7,340,018 nonempty subsets across the samples. They disable the moving prune and shift the additive scalar constant to put each actual completion one unit on the violating side. All 238 continuation tests, including 56 with the initial run completed in the high branch, and 28 terminal tests on the two sides passed. The first diagnostic used a population count unavailable on the installed Python and was changed to counting binary digits. These tests also passed on the superseded version and did not detect the grouping error. The list argument above is essential. The other counters have the separate controls in moving cutoff §3.

This is local evidence and a hand argument for why the search covers the intended objects. There is no independent full replay or formal verification. The local rate beyond the tested ranges and six colours at arbitrary target lengths remain open.
