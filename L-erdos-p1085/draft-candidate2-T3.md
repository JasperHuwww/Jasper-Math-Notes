# DRAFT (local, NOT posted): candidate 2 reworded — T3 and where per-sphere methods stop
Node: p1085_pm63_shared_sphere_witness_flags (SSW). Reworked 2026-12-23 after the Jing–Wu find.
Changes from the old framing: dropped "T3 matches the state of the art (Mudgal)", because the
homogeneous energy is now N^(2+eps). Added (b), (c) and (d) below (new attempts this session).

## Re-verification of T3 (done line by line this session)
- Sum F <= (4/k) Σ_y Q_y, with Q_y = Σ_{light v} m(y,v)^2 and m = |L(y) ∩ N(v)|. Ordered pairs
  (x,b) with x = b are included, which only increases the count.
- Light means m <= mu := 128t/k + 2.
- Small m (3 <= m <= r0): Σ m^2 <= r0 Σ_v m = r0 Σ_{x in L(y)} deg_U(x) <= 16 Lambda t^2 r0. This is
  the only place the degree cap is used.
- Large m: v -> tau_v = S(y) ∩ S(v) is injective (the centre (y+v)/2 determines v). Stereographic
  projection from a generic point of S(y) keeps circles circles.
  [LIT, Marcus–Tardos] I <~ N^(2/3) J^(2/3) + N^(6/11) J^(9/11) + N + J, so
  J_r <~ N^3/r^(11/2) + N^2/r^3 + N/r with N = 16t.
  Dyadic sum: Σ_{m >= r0} m^2 <~ t^3/r0^(7/2) + t^2 + t mu.
- r0 = (t/Lambda)^(2/9) balances Lambda t^2 r0 = Lambda^(7/9) t^(20/9) = t^3/r0^(7/2).
- So Sum F <= (C/k) |W| (Lambda^(7/9) t^(20/9) + t^2 + t mu). We need k >= C' Lambda^(7/9) t^(2/9),
  i.e. t^(25/9) >~ n, i.e. t >~ n^(9/25). At t = c n^(1/3) loglog n the miss is about n^(2/27).
- The cap cannot be removed this way. Without it, Σ_{m >= 3} m <~ t^3 per y (incidences of 16t
  points with up to t^3 circles), and SSW's hypotheses give no degree control.

## New attempts this session (all fail to beat T3)
(b) [PROOF-sketch] One level of polynomial partitioning per y (degree D).
    - tau_v crosses <= CD cells, so m^2 <= CD Σ_i m_i^2.
    - S(y) meets <= CD^2 cells, so N_i is about t/D^2 when spread evenly.
    - With the absorption trick for small m_i (threshold s0 = r0/(2CD)), the rich part becomes
      2CD · t^3/(D^4 s0^(7/2)), about D^(1/2) t^3/r0^(7/2). Net LOSS D^(1/2).
    - Without partitioning the small-m part already costs Lambda t^2 r0, and partitioning multiplies
      it by D. So partitioning makes T3 worse in the general model.
    Reason: Jing–Wu's gain needs the inner problem to be the SAME energy recursively (superquadratic).
    Here the per-cell problem is cubic in points, but the thresholds drop by D.
(c) [PROOF] Global 3-D point–circle bound [LIT, Sharir–Sheffer–Zahl arXiv 1208.0053:
    I <~* m^(3/7) n^(6/7) + m^(2/3) n^(1/2) q^(1/6) + m^(6/11) n^(5/11) q^(4/11) + m + n].
    - Apply it to all r-rich "pole-pair" circles S(y) ∩ S(v) with points W (about n points).
    - The first term gives J_r <~ n^3/r^7, so r^2 J_r <~ n^3/r^5, which is <= n t^2 k only for
      r >~ n^(4/15). That is worse than the per-sphere range r >~ n^(2/27).
    - (The q-terms are fine if q <~ Lambda t^2/r, but the m^(3/7) term kills it.)
(d) Contrast with the Cayley model (note 7316). There Q is additive energy, and Jing–Wu's
    partitioning reaches N^(2+eps). Their gain uses the swap identity
    Σ_{i,j} Σ_t d_ij(t)^2 = Σ_u (Σ_i d_i(u))^2 (translation invariance). Light 4-cycles y-x-v-b
    across different spheres have no such identity.
(a) (old, kept) A planar grid placed on S(y) makes Θ(1) of the pairs good for K up to (log t)^0.35.
    Even CST with the grid's (log)^(1/3) loss needs k >~ (log t)^(1/6). So per-sphere arguments cap
    out well above SSW's k, which is about (loglog)^3.

## Note text (<= 2048 chars), for posting only with the user's OK
[SSW: per-sphere bound T3 and why per-sphere methods stop] Extra hyp: deg_U(x) ≤ Λt for x∈W; μ=128t/k+2.
T3 [PROOF mod LIT Marcus–Tardos]: ΣF ≤ (C/k)|W|(Λ^{7/9}t^{20/9}+t²+tμ). Proof: ΣF ≤ (4/k)Σ_y Q_y, Q_y=Σ_{light v} m(y,v)², m=|L(y)∩N(v)|. m≤r0: ≤ r0·Σ_{x∈L(y)}deg_U(x) ≤ 16Λt²r0 (the only use of the cap). m≥r: v↦τ_v=S(y)∩S(v) is injective; stereographic projection + Marcus–Tardos ⇒ #r-rich circles among 16t points ≲ t³/r^{11/2}+t²/r³+t/r; dyadic sum ⇒ t³/r0^{7/2}+t²+tμ. Take r0=(t/Λ)^{2/9}.
⇒ SSW holds once t ≳ n^{9/25}; at t=c·n^{1/3}loglog n it is short by ≈n^{2/27}. Without the cap the small-m part is only ≲t³ per y.
Why it stops [PROOF-sketches]:
(a) The t³/r^{7/2} term is the m^{6/11}n^{9/11} term of planar point–circle incidences (not improved since Marcus–Tardos). Even full CST would not suffice: a planar grid on S(y) makes Θ(1) of pairs good for K up to (log t)^{0.35}, so one-sphere arguments need K ≳ (log t)^{1/6}.
(b) One level of polynomial partitioning per y (degree D): τ_v crosses ≤CD cells and S(y) meets ≤CD² cells, but richness thresholds drop by D; net LOSS D^{1/2}.
(c) A global 3-D point–circle bound (Sharir–Sheffer–Zahl) over W is worse: it needs r ≳ n^{4/15}.
(d) Contrast: in the Cayley model Q is additive energy and Jing–Wu's partitioning reaches N^{2+ε} (note 7316). Their gain uses the swap identity Σ_{i,j}Σ_t d_ij(t)²=Σ_u(Σ_i d_i(u))² (translation invariance), which light 4-cycles across different spheres lack.
So T3 is the limit of per-sphere tools; beating it needs cross-sphere (3-D) structure.
