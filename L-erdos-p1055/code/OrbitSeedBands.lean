import OrbitSeedWord
import OrbitCenters
import Mathlib.NumberTheory.Primorial

/- A test on terminal residues alone. The terminal need not be assumed prime.
   The parameter r controls both the product cap and the prime range. -/
namespace OrbitChain.SeedWord

open Centers

def Band (T : ℕ → ℕ → ℕ → Prop) (K r n : ℕ) : Prop :=
  let d := radius (K*r) n
  ∃ (w : ℕ → ℕ) (b : ℕ), Legal w d ∧ (total w d)^r < 2^n ∧
    2^n < b ∧ b < 2^(n+1) ∧ ∀ p : ℕ, p.Prime → T r n p → Good w d b p

def SparseBands (T : ℕ → ℕ → ℕ → Prop) : Prop :=
  ∀ L : ℕ, 1 ≤ L → ∃ K r N : ℕ, L ≤ K ∧ 2 ≤ r ∧
    ∀ m ≥ N, ∀ I : Finset ℕ, (∀ n ∈ I, m ≤ n ∧ n < 2*m ∧ Band T K r n) →
      2*L*I.card ≤ m

def Root (r n p : ℕ) := p^(2*r) < 2^(n+(n+1)*r)

variable {T : ℕ → ℕ → ℕ → Prop} {K n b d r p : ℕ}

theorem root_le (hr : 2 ≤ r) (hn : 2 ≤ n) (hp : Root r n p) : p < 2^n := by
  have hh : n+(n+1)*r ≤ n*(2*r) := by
    have := Nat.mul_le_mul_left (n-1) hr
    rw [Nat.sub_mul,Nat.sub_mul] at this
    nlinarith
  by_contra! h
  have := Nat.pow_le_pow_left h (2*r)
  rw [← pow_mul] at this
  exact (show p^(2*r) < 2^(n+(n+1)*r) from hp).not_ge
    ((Nat.pow_le_pow_right (by decide) hh).trans this)

theorem from_center (hk : 1 ≤ K) (hr : 2 ≤ r) (hn : 16*(K*r) ≤ n)
    (hc : Center K n b) : Band Root K r n := by
  let d := radius (K*r) n
  have hk' : 1 ≤ K*r := by nlinarith
  obtain ⟨hd,hfit,_⟩ := radius_fits hk' hn
  change 1 ≤ d at hd
  have hf : 16*K*r*d ≤ n := by simpa [d,mul_assoc] using hfit
  obtain ⟨u,h,he,ht⟩ := incoming hk (by omega : 1 ≤ r) hc hd hf
  have hn' : 2 ≤ n := by omega
  have h2 : (8*K*d+1)*r ≤ n := by
    have := Nat.le_mul_of_pos_left r (Nat.mul_pos hk hd)
    nlinarith
  rw [Nat.add_assoc n] at ht
  obtain ⟨w,hw,htot⟩ := product_control (by omega) h ht
  have hcost : (total w d)^r < 2^n := by
    apply lt_of_lt_of_le (Nat.pow_lt_pow_left htot (by omega : r ≠ 0))
    rw [← pow_mul]
    exact Nat.pow_le_pow_right (by decide) h2
  refine ⟨w,b,fun i hi => ⟨(hw i hi).1,(hw i hi).2.1⟩,hcost,hc.2.1,hc.2.2.1,
    fun p hp hroot => ?_⟩
  apply (iff_rough (w := w) (fun i hi => (hw i hi).2.2) he).mpr
  exact fun i hi => rough_of_prime (h.1 i hi).1 (h.1 i hi).2.2 p hp (root_le hr hn' hroot).le

theorem sized {s i : ℕ} {w u : ℕ → ℕ} (hw : Legal w s) (hr : 2 ≤ r) (hn : 2 ≤ n)
    (hc : (total w s)^r < 2^n) (hb : 2^n < b) (hb' : b < 2^(n+1))
    (hu : ∀ l < s, u l+1 = w l * u (l+1)) (he : u s = b)
    (hi : i ≤ s) :
    2^n < u i ∧ u i < (2^n)^2 ∧
    (¬ (u i).Prime → Root r n (u i).minFac) := by
  have hlo : 2^n < u i := by
    induction hi using Nat.decreasingInduction with
    | self => rwa [he]
    | of_succ j hj ih =>
      have := hu j hj
      have := Nat.mul_le_mul_right (u (j+1)) (hw j hj).2
      omega
  have hpow : (u i)^r < 2^(n+(n+1)*r) := by
    have hd := Nat.le_of_dvd (Nat.pos_of_ne_zero (nonzero hw)) (suffix_dvd w hi)
    have hle : u i ≤ total w s * b :=
      (Nat.le.intro (eq_at hu he hi)).trans (Nat.mul_le_mul_right _ hd)
    apply lt_of_le_of_lt (Nat.pow_le_pow_left hle r)
    rw [mul_pow,pow_add,pow_mul]
    exact Nat.mul_lt_mul_of_lt_of_le hc (Nat.pow_le_pow_left hb'.le r)
      (Nat.pow_pos (Nat.two_pow_pos _))
  refine ⟨hlo,?_,?_⟩
  · by_contra! hhi
    have := Nat.pow_le_pow_left hhi r
    rw [← pow_mul] at this
    exact lt_irrefl _ (root_le hr hn (this.trans_lt hpow))
  · intro hn'
    unfold Root
    rw [pow_mul]
    exact (Nat.pow_le_pow_left (Nat.minFac_sq_le_self (by omega : 0 < u i) hn') r).trans_lt
      hpow

theorem from_band (hr : 2 ≤ r) (hn : 2 ≤ n) (h : Band Root K r n) :
    ∃ u, Path (2^n) (radius (K*r) n) u := by
  let d := radius (K*r) n
  obtain ⟨w,b,hw,hD,hb,hb',hs⟩ := h
  obtain ⟨u,he,hu⟩ := path hw (by omega : 1 ≤ b)
  refine ⟨u,fun i hi => ?_,fun i hi =>
    ⟨w i,(hu i hi).trans (Nat.mul_comm _ _)⟩⟩
  obtain ⟨hl,hh,hroot⟩ := sized hw hr hn hD hb hb' hu he hi
  refine ⟨hl,hh,?_⟩
  by_contra hnp
  have hx : 1 < u i := (show 1 ≤ 2^n from Nat.two_pow_pos _).trans_lt hl
  have hmp := Nat.minFac_prime hx.ne'
  exact (iff_rough hu he).mp (hs _ hmp (hroot hnp)) i hi (Nat.minFac_dvd _)

theorem orbit_cover_iff_bands : OrbitCover ↔ SparseBands Root := by
  constructor
  · intro ho L hL
    obtain ⟨N,h⟩ := orbit_cover_iff_sublinear.mp ho (32*(L*2)) (by omega)
    refine ⟨L,2,max N (16*(L*2)),le_rfl,le_rfl,?_⟩
    intro m hm I hI
    have hz : I = ∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro n hn
      obtain ⟨hl,_,hh⟩ := hI n hn
      obtain ⟨u,hp⟩ := from_band le_rfl (by omega) hh
      have hfit := (radius_fits (K := L*2) (n := n) (by omega) (by omega)).2.2
      exact hfit.not_gt (h n (by omega) _ u hp)
    simp [hz]
  · intro h
    apply orbit_cover_iff_sparse.mpr
    intro L hL
    obtain ⟨K,r,N,hk,hr,ht⟩ := h L hL
    refine ⟨K,r,max N (16*(K*r)),hk,by omega,?_⟩
    intro m hm I hI
    apply ht m (by omega)
    intro n hn
    obtain ⟨hl,hu,b,hc,_⟩ := hI n hn
    exact ⟨hl,hu,from_center (hL.trans hk) hr (by omega) hc⟩

def FixedCut (Y : ℕ → ℕ) (_r n p : ℕ) := p ≤ Y n

/-- Only one fixed positive length fraction is needed in this obstruction.
    The terminal can be required to be prime by a stronger supply result. -/
def PureBlocks (Y : ℕ → ℕ) : Prop :=
  ∃ H : ℕ, 1 ≤ H ∧ ∀ N : ℕ, ∃ m ≥ N, ∀ n : ℕ, m ≤ n → n < 2*m →
    ∃ b : ℕ, 2^n < b ∧ b < 2^(n+1) ∧ ∀ j ≤ n/H, Rough (Y n) (1+2^j*(b-1))

theorem pure_band {Y : ℕ → ℕ} {H : ℕ} (hH : 1 ≤ H) (hk : H ≤ K)
    (hr : 2 ≤ r) (hn : 1 ≤ n) (hb : 2^n < b) (hu : b < 2^(n+1))
    (hf : ∀ j ≤ n/H, Rough (Y n) (1+2^j*(b-1))) : Band (FixedCut Y) K r n := by
  let d := radius (K*r) n
  have hd : d * (16*(K*r)) ≤ n := Nat.div_mul_le_self _ _
  have hh : H ≤ 16*(K*r) := by
    have := Nat.le_mul_of_pos_right K (by omega : 0 < r)
    omega
  have hd' : d ≤ n/H := (Nat.le_div_iff_mul_le hH).mpr
    ((Nat.mul_le_mul_left d hh).trans hd)
  have hc : d*r < n := by
    have := Nat.le_mul_of_pos_right (d*r) (by omega : 0 < K)
    nlinarith
  let u := fun i => 1 + 2^(d-i)*(b-1)
  have he : u d = b := by simp [u]; omega
  have ha (i : ℕ) (hi : i < d) : u i + 1 = 2 * u (i+1) := by
    unfold u
    rw [show d-i = d-(i+1)+1 by omega,pow_succ]
    ring
  have hsize : (total (fun _ => 2) d)^r < 2^n := by
    rw [show total (fun _ => 2) d = 2^d by simp [total],← pow_mul]
    exact Nat.pow_lt_pow_right (by decide) hc
  refine ⟨fun _ => 2,b,fun _ _ => ⟨dvd_refl _,le_rfl⟩,hsize,hb,hu,fun p hp hl => ?_⟩
  exact (iff_rough ha he).mpr fun i _ => hf _ ((Nat.sub_le d i).trans hd') p hp hl

theorem not_sparse_of_pure {Y : ℕ → ℕ} (h : PureBlocks Y) :
    ¬ SparseBands (FixedCut Y) := by
  obtain ⟨H,hH,hh⟩ := h
  intro hs
  obtain ⟨K,r,N,hk,hr,ht⟩ := hs H hH
  obtain ⟨m,hm,hb⟩ := hh (N+1)
  have hle : 2*H*(Finset.Ico m (2*m)).card ≤ m := by
    apply ht m (by omega)
    intro n hn
    obtain ⟨hl,hu⟩ := Finset.mem_Ico.mp hn
    obtain ⟨b,hb',hu',hf⟩ := hb n hl hu
    exact ⟨hl,hu,pure_band hH hk hr (by omega) hb' hu' hf⟩
  rw [Nat.card_Ico,show 2*m-m=m by omega] at hle
  nlinarith

theorem wheel_seed (h : primorial p < 2^n) :
    ∃ b : ℕ, 2^n < b ∧ b < 2^(n+1) ∧ ∀ j : ℕ, Rough p (1+2^j*(b-1)) := by
  let Q := primorial p
  let a := (2^n-1)/Q
  let t := (a+1)*Q
  have ht : 2^n-1 < t := by
    rw [show t = (2^n-1)/Q*Q+Q by simp [t,a,add_mul]]
    exact Nat.lt_div_mul_add (primorial_pos _)
  have htu : t ≤ 2^n-1+Q := by
    rw [show t = (2^n-1)/Q*Q+Q by simp [t,a,add_mul]]
    exact Nat.add_le_add_right (Nat.div_mul_le_self _ _) _
  change Q < 2^n at h
  have hm := Nat.two_pow_pos n
  refine ⟨t+1,by omega,by rw [pow_succ]; omega,fun j q hq hle => ?_⟩
  have hqQ : q ∣ Q := hq.dvd_primorial_iff.mpr hle
  have hqt : q ∣ t := dvd_mul_of_dvd_right hqQ _
  rw [Nat.add_sub_cancel,Nat.dvd_add_left (dvd_mul_of_dvd_right hqt (2^j))]
  exact hq.not_dvd_one

theorem half_bits (hn : 6 ≤ n) : primorial (n/2) < 2^n := by
  have hh : primorial (n/2) ≤ 2^n := by
    apply (primorial_le_four_pow _).trans
    rw [show 4 = 2^2 from rfl, ← pow_mul]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  refine hh.lt_of_ne (fun he => ?_)
  have hd := Nat.prime_three.dvd_primorial_iff.mpr (by omega : 3 ≤ n/2)
  rw [he] at hd
  exact (by decide : ¬ 3 ∣ 2) (Nat.prime_three.dvd_of_dvd_pow hd)

theorem sparse_half_false : ¬ SparseBands (FixedCut (fun n => n/2)) := by
  apply not_sparse_of_pure
  refine ⟨1,le_rfl,fun N => ⟨N+6,by omega,?_⟩⟩
  intro n hn _
  obtain ⟨b,hb,hu,h⟩ := wheel_seed (half_bits (by omega : 6 ≤ n))
  exact ⟨b,hb,hu,fun j _ => h j⟩

#print axioms root_le
#print axioms from_center
#print axioms sized
#print axioms from_band
#print axioms orbit_cover_iff_bands
#print axioms pure_band
#print axioms not_sparse_of_pure
#print axioms wheel_seed
#print axioms half_bits
#print axioms sparse_half_false

end OrbitChain.SeedWord
