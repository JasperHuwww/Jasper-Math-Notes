# Round 8 — Independent audit register

2027-01-01. Planning snapshot Ramsey 1488 and BES §12.1136. Closing logs read through Ramsey 1493 and BES §12.1138. This is a bounded local hand audit with independent finite checks. The closing log numbers do not imply that every entry through those numbers was audited. All proposed new arguments remain subject to review. External source checks are separate.

## 1. First action for BES

[Three Gram matrices and the exceptional-letter repair](round8-gram.md), §§12.1129–1136. The last estimate of three-gram §8 charges all incidences on entries with an exceptional letter to large incidences. Small incidences at a different pivot require an additional argument. I find two ways forward.

* For limiting applications, Cauchy alone gives both separate product estimates with error $O(Q+n^{-1/12})$. Thus this issue does not invalidate the limiting quartet route.
* To retain $O(Q+n^{-1/6})$ in the headline estimates (11) and (9), keep slack from the projected Gram bound, as in (A)–(D) of the audit. This also preserves the equality consequences needed downstream. The same rate for the **standalone** mixed-product bound in (10) is still unverified.

The majority and remaining-board arguments passed the dependency checks recorded there. The complete-case alternative in §12.1134 and the newer cycle projections in §§12.1137–1138 were not audited in full. [Finite checks](round8-gram.py) passed on 614 tables.

## 2. First actions for Ramsey

* [Sharp depth coefficient, item 1493](round8-depth.md). No blocking error found. Equation (A) retains the loss from missing swaps, unequal base multiplicities and the preceding depth. It gives a proposed exact equality criterion. A nonempty subset attaining the hereditary depth bound forces successive full layers through that depth, with the whole target layer selected. [Small exhaustive checks](round8-depth.py) passed on 78,495 subset tests. This criterion does not assert stability for all sequences approaching the limiting whole-component ratio.
* [Tree version of item 1492](round8-trees.md). The path counts extend to properly edge-coloured trees. The first-stage lower bounds are exact for this construction, and the last-stage identity can be checked directly without the general load redistribution. [Finite checks](round8-trees.py) passed for 143 trees with and without the optional stage. This is a check on single-time geometry. The stronger whole-component optimization belongs to 1493.
* [Uniform random designs, items 1445–1448, 1450 and 1459–1461](round8-designs.md). No blocking error found conditional on the sharp enumeration formula. Conditioning on any subfamily with log loss $o(M)$ gives a route to exponential relative Turán transfer avoiding the sparse external input in 1450. It also gives fixed-tolerance exponential concentration of the empirical Pasch-degree distribution, including simultaneous vanishing deletions. This says nothing about an untrimmed first moment.
* [Six colours through seventeen blocks, item 1488](round8-flags.md). The structural tests and checked prices agree. [Independent code](round8-flags.py) checked all 137 branch records across the five logs and independently regenerated the three $D=5$ branches at $m=12,13,14$ for $k=17$. The remaining 42 branches and shared earlier inputs still matter. The largest class conclusion for missing fraction below $1/1225$ remains computer-assisted.

## 3. Scope

No research-session source or log was edited. No original search program was executed. No remote submission or communication was made. These findings do not establish unrestricted BES, a six-colour growing range for arbitrary $S(4,5,n)$, or a novelty claim.
