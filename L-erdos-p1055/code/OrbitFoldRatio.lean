import OrbitFold

/- Preserving small prime powers lets the fold handle rational expressions,
   including a singular denominator at the prime detecting the fold. -/
namespace OrbitChain.Contact.Fold

open OrbitChain.Contact.Pattern OrbitChain.Contact.Dyadic

variable {N a b c d t h w L v p e : ℕ}

def Match (N a b : ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → p%4 = 3 → ∀ e : ℕ, p^(e+1) ≤ N → a ≡ b [MOD p^(e+1)]

theorem same (N a : ℕ) : Match N a a := fun _ _ _ _ _ => Nat.ModEq.refl _

theorem Match.add (hab : Match N a b) (hcd : Match N c d) : Match N (a+c) (b+d) :=
  fun p hp h3 e he => (hab p hp h3 e he).add (hcd p hp h3 e he)

theorem Match.mul (hab : Match N a b) (hcd : Match N c d) : Match N (a*c) (b*d) :=
  fun p hp h3 e he => (hab p hp h3 e he).mul (hcd p hp h3 e he)

theorem Match.pow (hab : Match N a b) (r : ℕ) : Match N (a^r) (b^r) :=
  fun p hp h3 e he => (hab p hp h3 e he).pow _

theorem Match.sub (hab : Match N a b) (hcd : Match N c d) (hac : c ≤ a) (hbd : d ≤ b) :
    Match N (a-c) (b-d) :=
  fun p hp h3 e he => Nat.ModEq.sub hac hbd (hab p hp h3 e he) (hcd p hp h3 e he)

theorem Match.cancel (hp : p.Prime) (hm : Match N (p*a) (p*b)) : Match (N/p) a b := by
  intro q hq h3 e he
  have hn := (Nat.le_div_iff_mul_le hp.pos).mp he
  by_cases h : q=p
  · subst q
    apply Nat.ModEq.mul_left_cancel' hp.ne_zero
    rw [← pow_succ']
    rw [← pow_succ] at hn
    exact hm _ hp h3 _ hn
  · have hc := (Nat.coprime_primes hq hp).mpr h
    apply Nat.ModEq.cancel_left_of_coprime (hc.pow_left (e+1)).gcd_eq_one
    exact hm _ hq h3 e (he.trans (Nat.div_le_self _ _))

theorem base_pow (hh : 1 ≤ h) (he : t ≡ h [MOD N.factorial]) (ht : h ≤ t) :
    Match N (2^(2^t)) (2^(2^h)) := by
  intro p hp h3 e hn
  let d := p^e*((p-1)/2)
  have heq : 2*d = (p^(e+1)).totient := by
    rw [Nat.totient_prime_pow_succ hp]
    unfold d
    rw [Nat.mul_left_comm,show 2*((p-1)/2) = p-1 by omega]
  have ho : Odd d :=
    ((Nat.odd_iff.mpr (by omega : p%2 = 1)).pow (n := e)).mul
      (Nat.odd_iff.mpr (by omega : (p-1)/2%2 = 1))
  have hd : 0 < d := by have := Nat.odd_iff.mp ho; omega
  have hc := Nat.coprime_two_left.mpr ho
  have hdn := (Nat.totient_le _).trans hn
  have hph : d.totient ∣ N.factorial :=
    Nat.dvd_factorial (Nat.totient_pos.mpr hd) ((Nat.totient_le d).trans (by omega))
  have hev : 2^(t-1) ≡ 2^(h-1) [MOD d] :=
    powers (Nat.ModEq.pow_totient hc) (Nat.ModEq.sub_right (by omega) hh (he.of_dvd hph))
  have h2 := hev.mul_left' 2
  rw [← pow_succ',← pow_succ',Nat.sub_add_cancel hh,Nat.sub_add_cancel (hh.trans ht),heq] at h2
  have hcp : Nat.Coprime 2 p := (Nat.coprime_primes Nat.prime_two hp).mpr (by omega)
  exact powers (Nat.ModEq.pow_totient (hcp.pow_right _)) h2

theorem witness (ha : 0 < a) (hb : Odd b) :
    ∃ p i : ℕ, p.Prime ∧ p%4=3 ∧ p ≤ a+4*b ∧ p ∣ a+2^i*b := by
  obtain ⟨z,u,hu,he⟩ := Nat.exists_eq_two_pow_mul_odd ha.ne'
  obtain ⟨j,hj,hj'⟩ : ∃ j : ℕ, (u+2^j*b)%4=3 ∧ 2^j ≤ 4 := by
    have := Nat.odd_iff.mp hu
    have := Nat.odd_iff.mp hb
    by_cases h : u%4=1
    · exact ⟨1,by omega,by decide⟩
    · exact ⟨2,by omega,by decide⟩
  obtain ⟨p,hp,h3,hd⟩ := three_factor hj
  have hle : u ≤ a := by rw [he];exact Nat.le_mul_of_pos_left _ (Nat.two_pow_pos _)
  have hpos : 0 < u+2^j*b := by have := Nat.odd_iff.mp hu;omega
  refine ⟨p,z+j,hp,h3,(Nat.le_of_dvd hpos hd).trans
    (Nat.add_le_add hle (Nat.mul_le_mul_right _ hj')),?_⟩
  rw [he,pow_add,Nat.mul_assoc,← Nat.mul_add]
  exact dvd_mul_of_dvd_right hd _

theorem guard_scaled {z : ℕ} (hl : Ladder (2^v*w) L)
    (hp : p.Prime) (h3 : p%4 = 3) (hn : p ≤ L) (i : ℕ) :
    ¬ p ∣ 2^z*w+2^i := by
  intro hd
  let j := z*(p-2)
  have he : 2^(j+z) ≡ 1 [MOD p] := by
    have hc := (Nat.coprime_primes Nat.prime_two hp).mpr (by omega)
    rw [show j+z=(p-1)*z by unfold j;rw [show p-1=p-2+1 by omega];ring,pow_mul]
    simpa only [one_pow] using (Nat.ModEq.pow_card_sub_one_eq_one hp hc).pow z
  have hh : p ∣ w+2^(j+i) := by
    have h := dvd_mul_of_dvd_right hd (2^j)
    rw [Nat.mul_add,← Nat.mul_assoc,← pow_add,← pow_add] at h
    apply Nat.modEq_zero_iff_dvd.mp
    have hx := ((he.mul_right w).add_right (2^(j+i))).symm.trans (Nat.modEq_zero_iff_dvd.mpr h)
    simpa only [one_mul] using hx
  have hb : (2^v*w+1)-1=2^v*w := by omega
  have := hl.1
  have := Nat.lt_two_pow_self (n := L+1)
  exact backward_rough hb (by rw [hb];exact hl.2) hp (by omega) (by omega) (by omega) _ hh

theorem descent (ha : 0 < a) (hb : Odd b) (hs : a+4*b ≤ N) (hm : Match N (b*w) a) :
    ∃ p i : ℕ, p.Prime ∧ p%4=3 ∧ p ≤ N ∧ p ∣ w+2^i := by
  induction N using Nat.strong_induction_on generalizing a b with
  | ind N ih =>
    obtain ⟨p,i,hp,h3,hpn,hd⟩ := witness ha hb
    have hle := hpn.trans hs
    by_cases h : p ∣ b
    · have hpa := (Nat.dvd_add_left (dvd_mul_of_dvd_right h (2^i))).mp hd
      obtain ⟨u,hu⟩ := hpa
      obtain ⟨t,ht⟩ := h
      rw [hu,ht,Nat.mul_assoc] at hm
      have hm' := Match.cancel hp hm
      have hsum : u+4*t ≤ N/p := by
        apply (Nat.le_div_iff_mul_le hp.pos).mpr
        rw [show (u+4*t)*p = p*u+4*(p*t) by ring,← hu,← ht]
        exact hs
      have hot : Odd t := by
        by_contra hn
        rw [Nat.odd_iff] at hn hb
        have := dvd_mul_of_dvd_right (by omega : 2 ∣ t) p
        omega
      obtain ⟨q,j,hq,hq3,hqle,hqd⟩ := ih (N/p) (Nat.div_lt_self (by omega) hp.one_lt)
        (show 0 < u by by_contra! h;rw [show u=0 by omega,mul_zero] at hu;omega) hot hsum hm'
      exact ⟨q,j,hq,hq3,hqle.trans (Nat.div_le_self _ _),hqd⟩
    · have he : b*w ≡ a [MOD p] := by
        simpa only [Nat.zero_add,pow_one] using hm p hp h3 0 (by simpa only [Nat.zero_add,pow_one] using hle)
      have hd' := Nat.modEq_zero_iff_dvd.mp ((he.add_right (2^i*b)).trans
        (Nat.modEq_zero_iff_dvd.mpr hd))
      rw [Nat.mul_comm (2^i),← Nat.mul_add] at hd'
      exact ⟨p,i,hp,h3,hle,(hp.dvd_mul.mp hd').resolve_left h⟩

theorem rational (hl : Ladder (2^v*w) L) (hn : N ≤ L) (ha : 0 < a) (hb : 0 < b)
    (hm : Match N (b*w) a) : N < a+4*b := by
  by_contra! hs
  obtain ⟨z,t,ht,hb'⟩ := Nat.exists_eq_two_pow_mul_odd hb.ne'
  have ht' : t ≤ b := by rw [hb'];exact Nat.le_mul_of_pos_left _ (Nat.two_pow_pos _)
  rw [hb',Nat.mul_comm _ t,Nat.mul_assoc] at hm
  obtain ⟨p,i,hp,h3,hpn,hd⟩ := descent ha ht (by omega : a+4*t ≤ N) hm
  exact guard_scaled hl hp h3 (hpn.trans hn) i hd

variable {f g : ℕ → ℕ} {x y : ℕ}

/-- A string of nonnegative digits read in a specified base. -/
def evalAt (x d : ℕ) (f : ℕ → ℕ) := ∑ i ∈ Finset.range d, x^i * f i

def Fits (x d : ℕ) (f : ℕ → ℕ) := ∀ i < d, f i < x

theorem next_digit (x d : ℕ) (f : ℕ → ℕ) :
    evalAt x (d+1) f = evalAt x d f + x^d * f d := Finset.sum_range_succ _ _

theorem value_lt (_hx : 0 < x) (hf : Fits x d f) : evalAt x d f < x^d := by
  induction d with
  | zero => simp [evalAt]
  | succ d ih =>
    have hh := ih (fun i hi => hf i (by omega))
    have ht := Nat.mul_le_mul_left (x^d) (show f d+1 ≤ x from hf d (by omega))
    rw [Nat.mul_add,mul_one] at ht
    rw [next_digit,pow_succ]
    omega

theorem order_digit (hx : 0 < x) (hf : Fits x (d+1) f) (hg : Fits x (d+1) g) :
    evalAt x (d+1) f < evalAt x (d+1) g ↔
    f d < g d ∨ (f d = g d ∧ evalAt x d f < evalAt x d g) := by
  have hh := value_lt (f := f) (d := d) hx (fun i hi => hf i (by omega))
  have hk := value_lt (f := g) (d := d) hx (fun i hi => hg i (by omega))
  rw [next_digit,next_digit]
  rcases lt_trichotomy (f d) (g d) with h|h|h
  · have := Nat.mul_le_mul_left (x^d) (show f d+1 ≤ g d from h)
    rw [Nat.mul_add,mul_one] at this
    omega
  · rw [h];omega
  · have := Nat.mul_le_mul_left (x^d) (show g d+1 ≤ f d from h)
    rw [Nat.mul_add,mul_one] at this
    omega

theorem order_eval (hy : 0 < y) (hle : y ≤ x) (hf : Fits y d f) (hg : Fits y d g) :
    evalAt x d f < evalAt x d g ↔ evalAt y d f < evalAt y d g := by
  induction d with
  | zero => simp [evalAt]
  | succ d ih =>
    have hf' : Fits x (d+1) f := fun i hi => (hf i hi).trans_le hle
    have hg' : Fits x (d+1) g := fun i hi => (hg i hi).trans_le hle
    rw [order_digit (hy.trans_le hle) hf' hg',order_digit hy hf hg,
      ih (fun i hi => hf i (by omega)) (fun i hi => hg i (by omega))]

theorem Match.eval (hm : Match N x y) (d : ℕ) (f : ℕ → ℕ) :
    Match N (evalAt x d f) (evalAt y d f) := by
  induction d with
  | zero => simpa only [evalAt,Finset.range_zero,Finset.sum_empty] using same N 0
  | succ d ih =>
    rw [next_digit,next_digit]
    exact ih.add ((hm.pow d).mul (same N _))

theorem Match.diff (hm : Match N x y) (hy : 0 < y) (hle : y ≤ x)
    (hf : Fits y d f) (hg : Fits y d g) (h : evalAt x d g < evalAt x d f) :
    0 < evalAt y d f - evalAt y d g ∧
    Match N (evalAt x d f - evalAt x d g) (evalAt y d f - evalAt y d g) := by
  have ho := (order_eval hy hle hg hf).mp h
  exact ⟨Nat.sub_pos_of_lt ho,(hm.eval d f).sub (hm.eval d g) h.le ho.le⟩

/-- The rational expression at the larger base can have arbitrary
    cancellation. No coprimality is required at either base. -/
theorem spread {j : ℕ} {u z : ℕ → ℕ}
    (hl : Ladder (2^v*w) L) (hn : N ≤ L)
    (hm : Match N x y) (hy : 0 < y) (hle : y ≤ x)
    (hf : Fits y d f) (hg : Fits y d g) (hu : Fits y j u) (hz : Fits y j z)
    (hb : evalAt x j z < evalAt x j u)
    (he : (evalAt x j u - evalAt x j z)*w + evalAt x d g = evalAt x d f) :
    N < y^d + 4*y^j := by
  have hw : 0 < w := by
    have := hl.1
    by_contra! h
    rw [show w=0 by omega,mul_zero] at this
    exact (Nat.not_lt_zero _) this
  have hs : evalAt x d g < evalAt x d f := by
    have := Nat.mul_pos (Nat.sub_pos_of_lt hb) hw
    omega
  obtain ⟨hb',hb''⟩ := hm.diff hy hle hu hz hb
  obtain ⟨ha',ha''⟩ := hm.diff hy hle hf hg hs
  rw [← he,Nat.add_sub_cancel] at ha''
  have hh : Match N ((evalAt y j u - evalAt y j z)*w) (evalAt y d f - evalAt y d g) :=
    fun p hp h3 e hpe => ((hb''.mul (same N w) p hp h3 e hpe).symm.trans (ha'' p hp h3 e hpe))
  have := rational hl hn ha' hb' hh
  have := value_lt hy hf
  have := value_lt hy hu
  omega

theorem match_width (he : t ≡ h [MOD N.factorial]) :
    Match N (2^t) (2^h) := by
  intro p hp h3 e hn
  have hc : Nat.Coprime 2 p := (Nat.coprime_primes Nat.prime_two hp).mpr (by omega)
  have he' : (p^(e+1)).totient ∣ N.factorial :=
    Nat.dvd_factorial (Nat.totient_pos.mpr (Nat.pow_pos hp.pos)) ((Nat.totient_le _).trans hn)
  exact powers (Nat.ModEq.pow_totient (hc.pow_right _)) (he.of_dvd he')

/-- For each fixed pair of digit lengths and each fixed alphabet there
    is a full arithmetic progression of prohibited radix widths. -/
theorem grids {j : ℕ} {u z : ℕ → ℕ} (hl : Ladder (2^v*w) L)
    (hn : N ≤ L) (hs : (2^h)^d + 4*(2^h)^j ≤ N)
    (he : t ≡ h [MOD N.factorial]) (ht : h ≤ t)
    (hf : Fits (2^h) d f) (hg : Fits (2^h) d g)
    (hu : Fits (2^h) j u) (hz : Fits (2^h) j z)
    (hb : evalAt (2^t) j z < evalAt (2^t) j u) :
    (evalAt (2^t) j u - evalAt (2^t) j z)*w + evalAt (2^t) d g ≠ evalAt (2^t) d f :=
  fun hw => hs.not_gt (spread hl hn (match_width he) (Nat.two_pow_pos _)
    (Nat.pow_le_pow_right (by decide) ht) hf hg hu hz hb hw)

/-- Dyadic widths have their own recurrence, even though taking a large
    power of two does not preserve general even periods. -/
theorem dyadic_grids {j : ℕ} {u z : ℕ → ℕ} (hl : Ladder (2^v*w) L)
    (hn : N ≤ L) (hs : (2^(2^h))^d + 4*(2^(2^h))^j ≤ N)
    (he : t ≡ h [MOD N.factorial]) (hh : 1 ≤ h) (ht : h ≤ t)
    (hf : Fits (2^(2^h)) d f) (hg : Fits (2^(2^h)) d g)
    (hu : Fits (2^(2^h)) j u) (hz : Fits (2^(2^h)) j z)
    (hb : evalAt (2^(2^t)) j z < evalAt (2^(2^t)) j u) :
    (evalAt (2^(2^t)) j u - evalAt (2^(2^t)) j z)*w + evalAt (2^(2^t)) d g ≠
       evalAt (2^(2^t)) d f :=
  fun hw => hs.not_gt (spread hl hn (base_pow hh he ht) (Nat.two_pow_pos _)
    (Nat.pow_le_pow_right (by decide) (Nat.pow_le_pow_right (by decide) ht)) hf hg hu hz hb hw)

theorem repeated_ratio (hl : Ladder (2^v*w) L) (hn : N ≤ L) (ha : 0 < a) (hb : 0 < b)
    (hm : Match N x y) (hx : 1 ≤ x) (hy : 1 < y)
    (he : b*w = a*(x-1)) : N < a*(y-1)+4*b := by
  apply rational hl hn (Nat.mul_pos ha (Nat.sub_pos_of_lt hy)) hb
  rw [he]
  exact (same N a).mul (hm.sub (same N 1) hx hy.le)

#print axioms same
#print axioms Match.add
#print axioms Match.mul
#print axioms Match.pow
#print axioms Match.sub
#print axioms Match.cancel
#print axioms base_pow
#print axioms witness
#print axioms guard_scaled
#print axioms descent
#print axioms rational
#print axioms next_digit
#print axioms value_lt
#print axioms order_digit
#print axioms order_eval
#print axioms Match.eval
#print axioms Match.diff
#print axioms spread
#print axioms match_width
#print axioms grids
#print axioms dyadic_grids
#print axioms repeated_ratio

end OrbitChain.Contact.Fold
