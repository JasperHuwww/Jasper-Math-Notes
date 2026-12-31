# Replacing shifted tables in coloured square counts, with an arbitrary original arm

[PROOF, provisional hand proof] We work with [crossing uniform](crossing-uniform.md) under cut discrepancy $o(1)$ from a fixed density $\delta>0$ on **all three** pair shadows. This includes the case of density tending to half with subcubic counts at all pivots by [half cap §1](half-cap.md). We use the shifts from a single designated pivot, then take statistics at any or all three pivots. The identity table in this note may be the entire original table $M$.

## 1. A conditional profile

Colour each table with the same fixed finite palette. Repeated occurrences of a table read the same colouring. At any of the three orientations prescribe four shifts $a,b,c,d\in\Gamma$, allowing repetitions and identity, and four prescribed colours. At the $Z$ orientation put $\nu_a=n1_{T_a}$ restricted to its prescribed colour and use the same convention in other slots, writing $T_1=M$. Count in units of $n^3$ by
$$
       \mathbb E_{x,y,u,v,s}\nu_a(x,y,s)\nu_b(u,v,s)
                                    p_c(x,v)p_d(u,y),
            \qquad p_c(x,v)=\mathbb E_t\nu_c(x,v,t).              \tag{1}
$$
Include also the one-slot colour masses $\mathbb E\nu_a$. In particular two crossed labels are read using their actual cells. Here is a model for all these statistics simultaneously.

* Leave the coloured $M$ exactly as it is. For every $g\ne1$, take an arbitrary probability vector $L_g$ on the palette at each point of $X\times Y\times Z$, and replace its sparse colour densities in all formulas by $\delta L_g$. Always use uniform independent values of the variables in (1).
* The actual and model sets of joint vectors have Hausdorff distance $o(1)$, **uniformly** over the fixed colouring of $M$, for all the tests with $(a,b)\ne(1,1)$. Counts with both arms in $M$ are excluded. The same holds for finitely many extra fixed partial Latin tables in place of $M$ in arbitrary slots, provided each test has at least one shifted nonidentity arm and the extra colourings are kept fixed. No discrepancy assumption is needed on these extra tables.

Thus on the nonidentity shifts alone, the whole coloured square law is the independent model of [independent profiles §1](independent-profiles.md), with common vertex spaces for the different tables, densities multiplied by $\delta$ and square counts by $\delta^4$. The measure at an original matched arm may be singular, even after passage to limits. We retain it in (1).

## 2. Transfer to bounded kernels

Choose the catalogue from [crossing integrals §§1–3](crossing-integrals.md), including all orientations, colours and occurrences. Split each nonidentity comparison density $K_g$ from [crossing uniform (2)](crossing-uniform.md) into bounded colour densities. In (1), first replace all shifted **matched** arms by their bounded models. The two crosses are binary factors joining different arms. The other matched arm, if original, is allowed in the completion test by the one-endpoint marginal bounds. This gives $o(1)$ total error, uniform and simultaneous.

For each crossed nonidentity table its sparse projection and the projection of the chosen model have cut distance $o(1)$ by the unary tests of the same comparison. We spell out why this suffices even if the remaining arm is singular. Suppose $\nu_a$ is original and $\nu_b$ is now bounded by $C$. For a difference $R(x,v)$ in place of $p_c$, fix $s,u$. The other weights reduce to
$$
              \mathbb E_y \nu_a(x,y,s)p_d(u,y),\qquad \nu_b(u,v,s).
$$
They are bounded by $C$ and depend separately on $x$ and $v$, taking $C\ge1$. The same argument applies to the opposite cross and with the roles interchanged. It also works if both arms are bounded. Hence every nonidentity factor can be replaced using the same splitting. This step would fail for two unrestricted original arms.

## 3. From bounded to constant total density

Here is the continuity estimate we need. For uniformly bounded shifted colour kernels, altering them by $o(1)$ against products of three zero-one functions of the individual vertices changes every test under consideration by $o(1)$. The estimate is uniform over the original tables. Indeed the crossed projections change by $o(1)$ in cut norm, which suffices by §2. To replace one matched kernel first approximate **both** current crossed projections, including any original ones, to a fixed tolerance $\epsilon$ in cut norm by their averages on bounded vertex partitions. This is possible by splitting on a witnessing rectangle whenever the discrepancy exceeds $\epsilon$, raising the respective squared projection energy by at least $\epsilon^2$. The cost in (1) before and after the change is $O_C(\epsilon)$ by §2.

Expand the two step projections in rectangles. Per term, the other arm integrated on the relevant endpoint classes gives a unary function of $s$ bounded by $C$, even when it is an original matching. The two remaining endpoint restrictions are separate. Thus the change costs $o(1)$ for fixed $\epsilon$ against the postulated three-variable discrepancy. Let $\epsilon$ decrease after this comparison. Fixing the two endpoints of a sparse original arm without first doing the rectangle approximation would not give the needed uniform bound in $s$.
