import OrbitPattern
import OrbitGrid

/- The signed Hamming weight of a cyclic reduction. Each stage uses
   the whole Fermat factor and does not assume that it is prime. -/
namespace OrbitChain.Contact.Dyadic
open OrbitChain.Contact.Pattern

variable {a b c d k n L t Q : ℕ}

def M (d : ℕ) := 2^d-1

theorem period (d : ℕ) : 2^d ≡ 1 [MOD M d] :=
  ((Nat.modEq_iff_dvd' (Nat.two_pow_pos d)).mpr (dvd_refl _)).symm

theorem powers (hp : 2^d ≡ 1 [MOD Q]) (h : a ≡ b [MOD d]) :
    2^a ≡ 2^b [MOD Q] := by
  have hh (t : ℕ) : 2^t ≡ 2^(t%d) [MOD Q] := by
    simpa only [one_mul] using reduce_exponent (m := 1) (r := d) (by simpa) t
  exact (hh a).trans (by rw [show a%d=b%d from h];exact (hh b).symm)

theorem half (k : ℕ) : 2^k+1 ∣ M (2*k) :=
  (Nat.modEq_iff_dvd' (Nat.two_pow_pos _)).mp (square_period k).symm

theorem forbid (hp : Ladder n L) (hk : 0 < k) (hl : 2*k ≤ L+1) (a : ℕ) :
    ¬ n+2^a ≡ 0 [MOD 2^k+1] := by
  intro h
  have hc := (minus_coprime hp (by omega : 0 < 2*k) hl (rfl : n+2^a=n+2^a)).of_dvd_right
    (half k)
  have := (Nat.coprime_self _).mp (hc.of_dvd_left (Nat.modEq_zero_iff_dvd.mp h))
  have := Nat.two_pow_pos k
  omega

theorem opposite (k a : ℕ) : 2^(a+k)+2^a ≡ 0 [MOD 2^k+1] := by
  apply Nat.modEq_zero_iff_dvd.mpr
  rw [pow_add,← Nat.mul_succ]
  exact dvd_mul_left _ _

theorem forbidden (hp : Ladder n L) (hk : 0 < k) (hl : 2*k ≤ L+1) (a : ℕ) :
    ¬ n ≡ 2^a [MOD 2^k+1] := by
  intro h
  apply forbid hp hk hl (a+k)
  exact (h.add_right _).trans (by rw [Nat.add_comm (2^a)];exact opposite _ _)

theorem doubling_right (ha : a ≡ b [MOD k]) (h : b ≤ a) :
    a ≡ b [MOD 2*k] ∨ 2^a+2^b ≡ 0 [MOD 2^k+1] := by
  obtain ⟨j,hj⟩ := (Nat.modEq_iff_dvd' h).mp ha.symm
  have he : a = b+k*j := by omega
  rcases Nat.even_or_odd j with ⟨i,hi⟩|⟨i,hi⟩
  · left
    rw [he,hi,show k*(i+i)=2*k*i by ring]
    exact ((Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right (2*k) i)).add_left b).trans (by rw [add_zero])
  have ht : a ≡ b+k [MOD 2*k] := by
    rw [he,hi,show b+k*(2*i+1)=b+k+2*k*i by ring]
    exact ((Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right (2*k) i)).add_left (b+k)).trans (by rw [add_zero])
  exact Or.inr (((powers (square_period k) ht).add_right _).trans (opposite k b))

theorem doubling (ha : a ≡ b [MOD k]) :
    a ≡ b [MOD 2*k] ∨ 2^a+2^b ≡ 0 [MOD 2^k+1] := by
  rcases le_total b a with h|h
  · exact doubling_right ha h
  rcases doubling_right ha.symm h with h'|h'
  · exact Or.inl h'.symm
  · exact Or.inr (by rwa [Nat.add_comm (2^a)])

def Diff (n x y Q : ℕ) := n+x ≡ y [MOD Q] ∨ n+y ≡ x [MOD Q]

theorem diff_restrict {x y : ℕ} (h : Diff n x y Q) (hd : d ∣ Q) : Diff n x y d :=
  h.imp (Nat.ModEq.of_dvd hd) (Nat.ModEq.of_dvd hd)

theorem diff_eq {x y : ℕ} (h : Diff n x y Q) (he : x ≡ y [MOD Q]) : Q ∣ n := by
  apply Nat.modEq_zero_iff_dvd.mp
  rcases h with h|h
  · exact Nat.ModEq.add_right_cancel he (by rw [zero_add];exact h)
  · exact Nat.ModEq.add_right_cancel he.symm (by rw [zero_add];exact h)

theorem diff_lift (hp : Ladder n L) (hk : 0 < k) (hl : 2*k ≤ L+1)
    (h : Diff n (2^a) (2^b) (2^k+1)) (he : a ≡ b [MOD k]) : a ≡ b [MOD 2*k] := by
  rcases doubling he with h'|h'
  · exact h'
  exfalso
  rcases h with h|h
  · apply forbid hp hk hl (a+1)
    rw [pow_succ,mul_two,← Nat.add_assoc]
    exact (h.add_right _).trans (by rwa [Nat.add_comm (2^b)])
  · apply forbid hp hk hl (b+1)
    rw [pow_succ,mul_two,← Nat.add_assoc]
    exact (h.add_right _).trans h'

theorem tri_lift (hp : Ladder n L) (hk : 0 < k) (hl : 2*k ≤ L+1)
    (h : Diff n (2^a+2^b) (2^c) (2^k+1)) (he : a ≡ b [MOD k])
    (hf : a+1 ≡ c [MOD k]) : a ≡ b [MOD 2*k] ∧ a+1 ≡ c [MOD 2*k] := by
  rcases doubling he with h'|h'
  · have hh : 2^a+2^b ≡ 2^(a+1) [MOD 2^k+1] := by
      rw [pow_succ,mul_two]
      exact (powers (square_period k) h'.symm).add_left _
    refine ⟨h',diff_lift hp hk hl ?_ hf⟩
    exact h.imp (fun ht => (hh.symm.add_left _).trans ht) (fun ht => ht.trans hh)
  exfalso
  rcases h with h|h
  · apply forbidden hp hk hl c
    have := (h'.symm.add_left n).trans h
    rwa [add_zero] at this
  · exact forbid hp hk hl c (h.trans h')

theorem rigid (hp : Ladder n L) (hl : 2^t ≤ L+1)
    (h : Diff n (2^a+2^b) (2^c) (M (2^t))) :
    a ≡ b [MOD 2^t] ∧ a+1 ≡ c [MOD 2^t] := by
  induction t with
  | zero => simp [Nat.ModEq,Nat.mod_one]
  | succ t ih =>
    rw [pow_succ'] at hl h ⊢
    have hd : M (2^t) ∣ M (2*2^t) :=
      Nat.pow_sub_one_dvd_pow_sub_one 2 (dvd_mul_left _ _)
    obtain ⟨he,hf⟩ := ih (by omega) (diff_restrict h hd)
    exact tri_lift hp (Nat.two_pow_pos _) hl (diff_restrict h (half _)) he hf

theorem collapse (hp : Ladder n L) (hl : 2^t ≤ L+1)
    (h : Diff n (2^a+2^b) (2^c) (M (2^t))) : M (2^t) ∣ n := by
  obtain ⟨he,hf⟩ := rigid hp hl h
  apply diff_eq h
  apply ((powers (period _) he.symm).add_left (2^a)).trans
  rw [← mul_two,← pow_succ]
  exact powers (period _) hf

variable {x u z v r : ℕ}

theorem fifteen_div (hp : Ladder n L) (hl : 3 ≤ L) : 15 ∣ n := by
  have hh := hp.1
  have hh' := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : 4 ≤ L+1)
  have he : 15 ∣ n+1-1 := by
    let S : Finset ℕ := {3,5}
    have hs : ∀ p ∈ S, p.Prime ∧ p < n+1 ∧ p ≤ L+2 ∧ Sweep p := by
      intro p h
      simp only [S,Finset.mem_insert,Finset.mem_singleton] at h
      rcases h with rfl|rfl <;> exact ⟨by decide,by omega,by omega,by decide +kernel⟩
    rw [show 15 = ∏ p ∈ S, p by decide +kernel]
    exact sweep_product S hs (by simpa using hp.2)
  simpa using he

theorem signed_diff (h : Signed x d u z) :
    Diff x (2^u+2^(u+d)) (2^z) Q := by
  have he : 2^u+2^(u+d) = 2^u*(2^d+1) := by ring
  unfold Diff
  rw [he]
  rcases h with h|h
  · right;rw [h]
  · left;rw [h]

theorem signed_full (hp : Ladder n L) (hl : 2^t ≤ L+1) (h : Signed n d u z) :
    2^t ∣ d ∧ u+1 ≡ z [MOD 2^t] ∧ M (2^t) ∣ n := by
  have ht := signed_diff (Q := M (2^t)) h
  obtain ⟨ha,hb⟩ := rigid hp hl ht
  exact ⟨(by simpa using (Nat.modEq_iff_dvd' (Nat.le_add_right u d)).mp ha),hb,collapse hp hl ht⟩

theorem mod_transfer (hg : 15 ∣ n) (hm : 15 ∣ Q)
    (he : n ≡ x [MOD Q] ∨ n+x ≡ 0 [MOD Q]) : 15 ∣ x := by
  have hz := Nat.modEq_zero_iff_dvd.mpr hg
  rcases he with he|he
  · exact Nat.modEq_zero_iff_dvd.mp ((he.of_dvd hm).symm.trans hz)
  · exact (Nat.dvd_add_right hg).mp (Nat.modEq_zero_iff_dvd.mp (he.of_dvd hm))

theorem transfer {y : ℕ} (h : Diff x y r Q)
    (he : n ≡ x [MOD Q] ∨ n+x ≡ 0 [MOD Q]) : Diff n y r Q := by
  rcases he with he|he
  · exact h.imp (fun ht => (he.add_right _).trans ht) (fun ht => (he.add_right _).trans ht)
  · have hh (a b : ℕ) (ha : x+a ≡ b [MOD Q]) : n+b ≡ a [MOD Q] := by
      apply (ha.symm.add_left n).trans
      rw [← Nat.add_assoc]
      exact (he.add_right _).trans (by rw [zero_add])
    exact h.elim (fun ht => Or.inr (hh _ _ ht)) (fun ht => Or.inl (hh _ _ ht))

theorem multiple_fifteen (ht : 2 ≤ t) : 15 ∣ M (2^t) :=
  Nat.pow_sub_one_dvd_pow_sub_one 2 (show 2^2 ∣ 2^t from Nat.pow_dvd_pow _ ht)

/-- Every signed three-power residue of n at this width is zero,
    even if the representative uses arbitrary exponents and an overall sign. -/
theorem signed_residue (hp : Ladder n L) (ht : 2 ≤ t) (hl : 2^t ≤ L+1)
    (he : n ≡ x [MOD M (2^t)] ∨ n+x ≡ 0 [MOD M (2^t)]) (hx : ThreePowers x) :
    M (2^t) ∣ n := by
  by_cases hx0 : x = 0
  · subst x
    rw [add_zero] at he
    exact Nat.modEq_zero_iff_dvd.mp (he.elim id id)
  have hf := Nat.pow_le_pow_right (by decide : 0 < 2) ht
  have h15 := mod_transfer (fifteen_div hp (by omega)) (multiple_fifteen ht) he
  obtain ⟨d,u,z,_,hs⟩ := sparse_signed (three_sparse (by omega) h15 hx) h15
  exact collapse hp hl (transfer (signed_diff hs) he)

theorem weight_test (hp : Ladder n L) (ht : 2 ≤ t) (hl : 2^t ≤ L+1)
    (hn : ¬ M (2^t) ∣ n) :
    ¬ ThreePowers (n % M (2^t)) ∧ ¬ ThreePowers (M (2^t) - n % M (2^t)) := by
  have hq : 0 < M (2^t) := by
    have := Nat.pow_le_pow_right (by decide : 0 < 2) (show 1 ≤ 2^t from Nat.two_pow_pos t)
    unfold M;omega
  have hr := Nat.mod_lt n hq
  have he : n ≡ n % M (2^t) [MOD M (2^t)] := (Nat.mod_modEq _ _).symm
  refine ⟨fun h => hn (signed_residue hp ht hl (Or.inl he) h),fun h => hn (signed_residue hp ht hl (Or.inr ?_) h)⟩
  apply (he.add_right _).trans
  rw [Nat.add_sub_of_le hr.le]
  exact Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)

/-- Odd part of the finite exponent modulus from force_signed. -/
def B : ℕ := 13611498349616877384675
def step (L : ℕ) := 2^(Nat.log 2 (L+1)) * B

theorem stride (hp : Ladder n L) (hl : 2129 ≤ L) (h : Signed n d u z) :
    step L ∣ d ∧ u+1 ≡ z [MOD step L] ∧ M (step L) ∣ n := by
  obtain ⟨hd,hz,_⟩ := signed_full hp (Nat.pow_log_le_self _ (by omega : L+1 ≠ 0)) h
  have hn := hp.1
  have h1 := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : 12 ≤ L+1)
  obtain ⟨hg,hc⟩ := force_signed (b := n+1) (v := 0) (by simp) (by simpa using hp.2)
    h (by omega) hl
  have hb : B ∣ 54445993398467509538700 := by decide
  have hm : (2^(Nat.log 2 (L+1))).Coprime B := (by decide : Nat.Coprime 2 B).pow_left _
  have hx : step L ∣ d := hm.mul_dvd_of_dvd_of_dvd hd (hb.trans hg)
  have hy : u+1 ≡ z [MOD step L] :=
    (Nat.modEq_and_modEq_iff_modEq_mul hm).mp ⟨hz,hc.of_dvd hb⟩
  refine ⟨hx,hy,diff_eq (y:=2^z) (signed_diff h) ?_⟩
  have he : u+d ≡ u [MOD step L] := by
    simpa only [add_zero] using (Nat.modEq_zero_iff_dvd.mpr hx).add_left u
  apply ((powers (period _) he).add_left (2^u)).trans
  rw [← mul_two,← pow_succ]
  exact powers (period _) hy

theorem three_divides (hp : Ladder n L) (hl : 2129 ≤ L) (hn : ThreePowers n) :
    M (step L) ∣ n := by
  have h15 := fifteen_div hp (by omega)
  have h0 := hp.1
  obtain ⟨d,u,z,_,hs⟩ := sparse_signed (three_sparse (lt_trans (Nat.two_pow_pos _) h0) h15 hn) h15
  exact (stride hp hl hs).2.2

theorem scale_signed {w : ℕ} (h : Signed w d u z) (v : ℕ) :
    Signed (2^v*w) d (v+u) (v+z) := by
  unfold Signed
  rw [pow_add,pow_add, Nat.mul_assoc,← Nat.mul_add,← Nat.mul_add]
  exact h.imp (congrArg (2^v * ·)) (congrArg (2^v * ·))

theorem odd_stride {w : ℕ} (hp : Ladder (2^v*w) L) (hl : 2129 ≤ L)
    (h : Signed w d u z) :
    step L ∣ d ∧ u+1 ≡ z [MOD step L] ∧ M (step L) ∣ w := by
  obtain ⟨hx,hy,hz⟩ := stride hp hl (scale_signed h v)
  rw [Nat.add_assoc] at hy
  have h1 : 0 < step L := Nat.mul_pos (Nat.two_pow_pos _) (by decide)
  have hc : (M (step L)).Coprime 2 := by
    rw [Nat.coprime_two_right,Nat.odd_iff]
    have := dvd_pow_self 2 h1.ne'
    have := Nat.two_pow_pos (step L)
    unfold M;omega
  exact ⟨hx,Nat.ModEq.add_left_cancel' v hy,(hc.pow_right v).dvd_of_dvd_mul_left hz⟩

/-- Three possible odd parts for each pair of indices. The definition
    can overcount, and subtraction may include a spurious zero. -/
def forms (J r q : ℕ) : Finset ℕ :=
  {2^(J*r)+1-2^(J*q+1), 2^(J*q+1)-(2^(J*r)+1), 2^(J*q-1)*(2^(J*r)+1)-1}

def candidates (J R : ℕ) : Finset ℕ :=
  ((Finset.Icc 1 R) ×ˢ (Finset.Iic R)).biUnion fun p => forms J p.1 p.2

theorem card (J R : ℕ) : (candidates J R).card ≤ 3*R*(R+1) := by
  have hc (p : ℕ × ℕ) : (forms J p.1 p.2).card ≤ 3 := by
    unfold forms
    exact (Finset.card_insert_le _ _).trans (Nat.succ_le_succ
      ((Finset.card_insert_le _ _).trans (by simp)))
  unfold candidates
  apply Finset.card_biUnion_le.trans
  apply (Finset.sum_le_sum (fun p _ => hc p)).trans
  simp only [Finset.sum_const,Finset.card_product,Nat.card_Icc,Nat.card_Iic,smul_eq_mul]
  rw [Nat.add_sub_cancel]
  exact le_of_eq (by ring)

variable {w K m : ℕ}

theorem bounded_indices (hl : 1 ≤ L) (hm : m ≤ 4*K*L)
    (ht : step L*r ≤ 2*m+2) :
    r ≤ (16*K+4)/B := by
  apply (Nat.le_div_iff_mul_le (by decide : 0 < B)).mpr
  have hh := Nat.lt_pow_succ_log_self (by decide : 1 < 2) (L+1)
  rw [pow_succ] at hh
  have he := Nat.mul_le_mul_right (r*B) hh.le
  unfold step at ht
  apply Nat.le_of_mul_le_mul_left _ (by omega : 0 < L)
  nlinarith only [he,ht,hm,hl,Nat.zero_le (r*B)]

theorem small_parameters (hw : Odd w) (h15 : 15 ∣ w) (h : Signed w d u z)
    (hd : 0 < d) (hsize : w < 2^(2*m)) :
    (u=0 ∨ z=0) ∧ d ≤ 2*m ∧ z ≤ 2*m+2 ∧ u+1 ≤ 2*m+2 := by
  have hzero : u=0 ∨ z=0 := by
    by_contra! hne
    have hu := dvd_pow_self 2 hne.1
    have hz := dvd_pow_self 2 hne.2
    have hh := dvd_mul_of_dvd_left hu (2^d+1)
    rw [Nat.odd_iff] at hw
    rcases h with h|h <;> omega
  have hn : w ≠ 2^u := by
    have := OrbitChain.Phases.power u
    unfold OrbitChain.Phases.Letter at this
    rw [Nat.dvd_iff_mod_eq_zero] at h15
    omega
  have hv := signed_size h hd hn
  have hh : d < 2*m+1 := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [pow_succ]
    omega
  refine ⟨hzero,by omega,?_⟩
  rcases hzero with hu|hz
  · subst u
    simp only [Signed,pow_zero,one_mul] at h
    have h1 := Nat.pow_le_pow_right (by decide : 0 < 2) (show d ≤ 2*m by omega)
    have h2 : z < 2*m+2 := by
      apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
      rw [pow_add]
      omega
    omega
  · subst z
    simp only [Signed,pow_zero] at h
    have h1 : 2^u ≤ 2^u*(2^d+1) := Nat.le_mul_of_pos_right _ (Nat.succ_pos _)
    have h2 : u < 2*m+1 := by
      apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
      rw [pow_succ]
      have := Nat.two_pow_pos (2*m)
      have := Nat.two_pow_pos u
      rw [Nat.odd_iff] at hw
      omega
    omega

theorem list_odd (hp : Ladder (2^v*w) L) (hl : 2129 ≤ L)
    (hm : m ≤ 4*K*L) (hsize : 2^v*w < 2^(2*m)) (ho : Odd w) (hs : Sparse w) :
    w ∈ candidates (step L) ((16*K+4)/B) := by
  have h15 := fifteen_div hp (by omega)
  have h15' : 15 ∣ w :=
    ((by decide : Nat.Coprime 15 2).pow_right v).dvd_of_dvd_mul_left h15
  obtain ⟨d,u,z,hd,h⟩ := sparse_signed hs h15'
  have hw := (Nat.le_mul_of_pos_left w (Nat.two_pow_pos v)).trans_lt hsize
  obtain ⟨h0,hd',hz,hu⟩ := small_parameters ho h15' h hd hw
  obtain ⟨hdv,hz',_⟩ := odd_stride hp hl h
  obtain ⟨r,hr⟩ := hdv
  have hr1 : 1 ≤ r := by
    by_contra! h
    rw [show r=0 by omega,mul_zero] at hr;omega
  have hR := bounded_indices (r := r) (by omega) hm (by omega)
  have hj : 1 < step L := by
    have := Nat.le_mul_of_pos_left B (Nat.two_pow_pos (Nat.log 2 (L+1)))
    exact lt_of_lt_of_le (by decide : 1 < B) this
  unfold candidates
  apply Finset.mem_biUnion.mpr
  rcases h0 with h0|h0
  · subst u
    rw [zero_add] at hz'
    have hpos : 1 ≤ z := by
      by_contra! h
      rw [show z=0 by omega] at hz'
      have := (Nat.modEq_zero_iff_dvd.mp hz')
      exact hj.not_ge (Nat.le_of_dvd (by decide) this)
    obtain ⟨q,hq⟩ := (Nat.modEq_iff_dvd' hpos).mp hz'
    have hq' := bounded_indices (r := q) (by omega) hm (by omega)
    refine ⟨(r,q),Finset.mem_product.mpr ⟨Finset.mem_Icc.mpr ⟨hr1,hR⟩,Finset.mem_Iic.mpr hq'⟩,?_⟩
    simp only [forms,Finset.mem_insert,Finset.mem_singleton]
    rw [← hr,show step L*q+1 = z by omega]
    simp only [Signed,pow_zero,one_mul] at h
    omega
  · subst z
    obtain ⟨q,hq⟩ := Nat.modEq_zero_iff_dvd.mp hz'
    have hq' := bounded_indices (r := q) (by omega) hm (by omega)
    refine ⟨(r,q),Finset.mem_product.mpr ⟨Finset.mem_Icc.mpr ⟨hr1,hR⟩,Finset.mem_Iic.mpr hq'⟩,?_⟩
    simp only [forms,Finset.mem_insert,Finset.mem_singleton]
    rw [← hr,show step L*q-1 = u by omega]
    simp only [Signed,pow_zero] at h
    have h1 : 2^u ≤ 2^u*(2^d+1) := Nat.le_mul_of_pos_right _ (Nat.succ_pos _)
    have := Nat.two_pow_pos u
    rw [Nat.odd_iff] at ho
    omega


/-- Tests at any vertex after a run of doublings. Only the short
    list uses a hypothesis comparing m with the local run length. -/
structure Test (n L m : ℕ) : Prop where
  residues : ∀ t, 2 ≤ t → 2^t ≤ L+1 → ¬ M (2^t) ∣ n →
    ¬ ThreePowers (n % M (2^t)) ∧ ¬ ThreePowers (M (2^t) - n % M (2^t))
  divides : 2129 ≤ L → ThreePowers n → M (step L) ∣ n
  table : ∀ K v w : ℕ, 2129 ≤ L → m ≤ 4*K*L → n = 2^v*w →
    Odd w → ThreePowers w → w ∈ candidates (step L) ((16*K+4)/B)

theorem test (hp : Ladder n L) (hs : n < 2^(2*m)) : Test n L m := by
  refine ⟨fun _ => weight_test hp,three_divides hp,?_⟩
  intro K v w hl hm he hw h3
  subst n
  have h15 := fifteen_div hp (by omega)
  have h15' : 15 ∣ w :=
    ((by decide : Nat.Coprime 15 2).pow_right v).dvd_of_dvd_mul_left h15
  have hw' : 0 < w := by obtain ⟨a,ha⟩ := hw;omega
  exact list_odd hp hl hm hs hw (three_sparse hw' h15' h3)

open OrbitChain.Period

theorem cover {s i D m A : ℕ} (hi : i ≤ s)
    (hpow : 2^s ≤ D) (hsize : 2^s*D < 2^m) (hA : A < D)
    (hb : b.Prime) (hbM : 2^m < b)
    (hbound : D*b < (2^m)^2+2^m) (htop : D*b-A < (2^m)^2) :
    let X := fun j : ℕ => (fun x => x - Nat.gcd D x)^[j] A
    let R := (Finset.Iic s).image X
    let w := fun j : ℕ => Nat.gcd D (X (j+1)) / Nat.gcd D (X j)
    let L := run w i
    X s = 0 → R.card = s+1 →
    (∀ x ∈ R, ∀ y ∈ R, x < y → 2*Nat.gcd D y ∣ Nat.gcd D x) →
    2 ≤ s →
    ¬Test (productAt w i (s-i) * b - offsetAt w i (s-i) - 1) L m →
    Covered D (2^m) b R := by
  intro X R w L hend hcard hnest hs2 hno
  by_contra miss
  obtain ⟨u,a,he,_,hb',hu,ha,_⟩ :=
    chain_of_miss_ratios (by omega) hsize hA hb hbM hbound htop hend hcard hnest miss
  change a = w at he
  rw [he] at ha
  have hs : 2*s < m := by
    apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
    rw [two_mul,pow_add]
    exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hpow) hsize
  have hli : L ≤ i := run_le w i
  have hM : 7 ≤ 2^m :=
    le_trans (by decide : 7 ≤ 2^3) (Nat.pow_le_pow_right (by decide) (by omega))
  have hp (j : ℕ) (hj : j ≤ i) : 7 < u j ∧ (u j).Prime :=
    ⟨hM.trans_lt (hu j (hj.trans hi)).1,(hu j (hj.trans hi)).2.2⟩
  have hprime (j : ℕ) (hj : j ≤ L) : (1 + 2^j*(u i - 1)).Prime := by
    rw [← run_value hp (fun t ht => ha t (ht.trans_le hi)) j hj]
    exact (hp _ (Nat.sub_le _ _)).2
  have hl : 2^(L+1)+1 < u i := by
    have := Nat.pow_lt_pow_right (by decide : 1 < 2) (by omega : L+1 < m)
    have := (hu i hi).1
    omega
  have hsec := section_eq (fun j hj => (ha j hj).2.2)
    (i := i) (t := s-i) (by omega)
  rw [Nat.add_sub_of_le hi, hb'] at hsec
  rw [← hsec,Nat.add_sub_cancel] at hno
  apply hno
  apply test ⟨by omega,hprime⟩
  rw [Nat.mul_comm 2 m,pow_mul]
  exact (Nat.sub_le _ _).trans_lt (hu i hi).2.1

#print axioms period
#print axioms powers
#print axioms half
#print axioms forbid
#print axioms opposite
#print axioms forbidden
#print axioms doubling_right
#print axioms doubling
#print axioms diff_restrict
#print axioms diff_eq
#print axioms diff_lift
#print axioms tri_lift
#print axioms rigid
#print axioms collapse
#print axioms fifteen_div
#print axioms signed_diff
#print axioms signed_full
#print axioms mod_transfer
#print axioms transfer
#print axioms multiple_fifteen
#print axioms signed_residue
#print axioms weight_test
#print axioms stride
#print axioms three_divides
#print axioms scale_signed
#print axioms odd_stride
#print axioms card
#print axioms bounded_indices
#print axioms small_parameters
#print axioms list_odd
#print axioms test
#print axioms cover

end OrbitChain.Contact.Dyadic
