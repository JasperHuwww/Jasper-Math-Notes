# DRAFT (not posted): follow-up to note 7350

Tag: [PROOF mod LIT]. Does not settle the node. Details are in attack-log.md §12.35, §12.36, §12.40.

1. **CMLs / Hall triple systems: the recalled Bruck inclusion is no longer needed.**
   - Every exponent-3 CML of order > 3^{M(m)} has all its maximal associative subloops of order > 3^m.
   - Proof by compactness:
     - Take an ultraproduct of counterexamples. "A is maximal associative" is first-order, because finitely
       generated exponent-3 CMLs are finite (Bruck–Slaby).
     - So Q* is infinite with a finite maximal associative subloop. This contradicts Babiy–Sandu (arXiv 0804.3960,
       Thm 1): a non-associative CML with a finitely generated maximal associative subloop is finitely generated,
       hence finite here.
   - With centre induction (class 2: greedy isotropic subspaces) and the homogeneity principle of 7350, this gives
     BES(k+3,k) for all finite CMLs and Hall triple systems. It rests on the Babiy–Sandu preprint.
2. **Semifield multiplicative loops are covered whenever some nucleus is large.**
   - Middle nucleus N: the boxes xN × Ny are group pieces (symbol x((αβ)y)), and they tile.
   - Left/right nuclei: the same holds in the (row, symbol) or (column, symbol) conjugate. BES is
     conjugation-invariant.
   - Albert twisted fields have nuclei F_{p^{gcd(i,k)}}, F_{p^{gcd(j,k)}} and F_{p^{gcd(i−j,k)}}. So they are covered
     unless all three are bounded, e.g. p fixed and k prime.
   - Generic semifields have no exact group pieces of F_p-dimension ≥ 4 (dimension count d(k−d)(3−d)). The
     bounded-nuclei case is a clean open γ = 0 test class.
3. **Piecewise-affine diagonally cyclic hosts: one-band argument with sharp threshold √p.**
   - Setting: L(x,y) = x + θ(y−x) on Z_p, with θ(t) = a_i t + b_i on intervals I_i of length ≥ w.
   - If w ≥ C(κ)√p, every κ-dense P has a (7,4), whatever the number of pieces.
   - Proof:
     - P is dense in one band R_i = {y−x ∈ I_i}, where L is the isotope (1−a_i)x + a_i y + b_i.
     - Its (7,4)s are (x,t), (x,t+ch), (x+h,t−h), (x+h,t+(c−1)h), with c = (1−a_i)/a_i and t = y−x.
     - Minkowski gives (g,γ) with γ ≡ cg, |g|,|γ| ≤ √p. Lattice boxes {u + αe + βf}, with e = (0,γ) and
       f = (g,−g), of side ≍ κw/√p tile the band.
     - The squares theorem then applies inside one box.
   - Below c√p, with badly approximable slopes, single bands are (7,4)-free. So configurations must cross pieces.
