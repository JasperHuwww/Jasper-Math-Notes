import OrbitBackward
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/- Local obstruction for two runs separated by a single jump. -/
namespace OrbitChain.Contact.SingleJump

variable {p a d : ℕ}

def Clear {p : ℕ} (x : ZMod p) : Prop :=
  ∀ i : ℕ, 1 + 2^i*x ≠ 0

def jump (d a : ℕ) {p : ℕ} (x : ZMod p) : ZMod p :=
  2*d*(1+2^a*x)-2

def Pass (p d a : ℕ) : Prop :=
  ∃ x : ZMod p, Clear x ∧ Clear (jump d a x)

theorem origin (p : ℕ) [Fact p.Prime] : Clear (0 : ZMod p) := by
  intro i
  simp

theorem two (_hp : p.Prime) (ho : 2 < p) : (2 : ZMod p) ≠ 0 := by
  have hh : ¬ p ∣ 2 := by
    intro h
    exact ho.not_ge (Nat.le_of_dvd (by decide) h)
  simpa using mt (ZMod.natCast_eq_zero_iff 2 p).mp hh

theorem period (hp : p.Prime) (ho : 2 < p) : (2 : ZMod p)^(p-1) = 1 := by
  have ht := Nat.ModEq.pow_card_sub_one_eq_one hp
    ((Nat.coprime_primes Nat.prime_two hp).mpr (by omega))
  simpa using (ZMod.natCast_eq_natCast_iff _ _ _).mpr ht

theorem short (hp : p.Prime) (ho : 2 < p) (j : ℕ) :
    (2 : ZMod p)^j = 2^(j%(p-1)) := by
  conv => lhs;rw [← Nat.div_add_mod j (p-1),pow_add,pow_mul,period hp ho,one_pow,one_mul]

theorem full (hp : p.Prime) (ho : 2 < p) :
    Sweep p ↔ ∀ x : ZMod p, Clear x → x = 0 := by
  let _ : Fact p.Prime := ⟨hp⟩
  constructor
  · intro h x hx
    by_contra hn
    have hv : x.val ≠ 0 := by simpa using hn
    obtain ⟨i,hi⟩ := h ⟨x.val,x.val_lt⟩ hv
    change p ∣ 1+2^i.val*x.val at hi
    exact hx i.val (by simpa using (ZMod.natCast_eq_zero_iff _ _).mpr hi)
  · intro h r hr
    have hn : (r.val : ZMod p) ≠ 0 := by
      intro he
      have hd := (ZMod.natCast_eq_zero_iff _ _).mp he
      exact r.isLt.not_ge (Nat.le_of_dvd (Nat.pos_of_ne_zero hr) hd)
    have hc : ¬ Clear (r.val : ZMod p) := fun hc => hn (h _ hc)
    unfold Clear at hc
    push Not at hc
    obtain ⟨j,hj⟩ := hc
    rw [short hp ho j] at hj
    refine ⟨⟨j%(p-1),Nat.mod_lt _ (by omega)⟩,?_⟩
    apply (ZMod.natCast_eq_zero_iff _ _).mp
    simpa using hj

theorem extra (hp : p.Prime) (ho : 2 < p) {x r : ZMod p}
    (hr : Clear r) (hx : ¬ Clear x) : Clear (-r*x) := by
  unfold Clear at hx
  push Not at hx
  obtain ⟨i,hi⟩ := hx
  intro j hj
  let k := j+(p-1)*i-i
  have he : k+i = j+(p-1)*i := Nat.sub_add_cancel
    ((Nat.le_mul_of_pos_left i (by omega : 0 < p-1)).trans (Nat.le_add_left _ _))
  have eq : (2:ZMod p)^k * 2^i = 2^j := by
    rw [← pow_add,he,pow_add,pow_mul,period hp ho,one_pow,mul_one]
  rw [← eq] at hj
  apply hr k
  linear_combination hj + (2^k*r)*hi


theorem sufficient (hp : p.Prime) (ho : 2 < p) (hd : ¬ p ∣ d)
    (hs : Sweep p → p ∣ d-1) (hd1 : 1 ≤ d) (a : ℕ) : Pass p d a := by
  let _ : Fact p.Prime := ⟨hp⟩
  have ht := two hp ho
  have hdn := mt (ZMod.natCast_eq_zero_iff d p).mp hd
  by_cases hf : Sweep p
  · have he : (d:ZMod p) = 1 := by
      have hh := (ZMod.natCast_eq_zero_iff _ _).mpr (hs hf)
      rw [Nat.cast_sub hd1,Nat.cast_one] at hh
      exact sub_eq_zero.mp hh
    refine ⟨0,origin p,?_⟩
    simpa [jump,he] using origin p
  rw [full hp ho] at hf
  push Not at hf
  obtain ⟨r,hr,hr0⟩ := hf
  by_contra hn
  have hbad (x : {x : ZMod p // Clear x}) : ¬ Clear (jump d a x.val) :=
    fun hy => hn ⟨x.val,x.property,hy⟩
  let f : {x : ZMod p // Clear x} → {x : ZMod p // Clear x} :=
    fun x => ⟨-r * jump d a x.val,extra hp ho hr (hbad x)⟩
  have hinj : Function.Injective f := by
    intro x y he
    have hh := mul_left_cancel₀ (neg_ne_zero.mpr hr0) (congrArg Subtype.val he)
    unfold jump at hh
    have h1 := mul_left_cancel₀ (mul_ne_zero ht hdn) (sub_left_inj.mp hh)
    exact Subtype.ext (mul_left_cancel₀ (pow_ne_zero _ ht) (add_left_cancel h1))
  obtain ⟨x,hx⟩ := Finite.surjective_of_injective hinj ⟨0,origin p⟩
  have h0 : jump d a x.val = 0 :=
    (mul_eq_zero.mp (show -r*jump d a x.val = 0 from congrArg Subtype.val hx)).resolve_left
      (neg_ne_zero.mpr hr0)
  apply hbad x
  rw [h0]
  exact origin p

theorem criterion (hp : p.Prime) (ho : 2 < p) (hd : 1 ≤ d) :
    Pass p d a ↔ (¬ p ∣ d) ∧ (Sweep p → p ∣ d-1) := by
  let _ : Fact p.Prime := ⟨hp⟩
  have ht := two hp ho
  refine ⟨?_,fun h => sufficient hp ho h.1 h.2 hd a⟩
  rintro ⟨x,hx,hy⟩
  constructor
  · intro h
    have hz : jump d a x = -2 := by simp [jump,(ZMod.natCast_eq_zero_iff _ _).mpr h]
    apply hy (p-2)
    rw [hz,mul_neg,← pow_succ,show p-2+1=p-1 by omega,period hp ho,add_neg_cancel]
  · intro hs
    have hf := (full hp ho).mp hs
    have hy' := hf _ hy
    rw [hf x hx] at hy'
    simp only [jump,mul_zero,add_zero,mul_one,sub_eq_zero] at hy'
    apply (ZMod.natCast_eq_zero_iff _ _).mp
    rw [Nat.cast_sub hd,Nat.cast_one,sub_eq_zero]
    exact mul_left_cancel₀ ht (hy'.trans (mul_one _).symm)

/-- Odd moduli suffice since both offset variables can be taken even. -/
def Simultaneous (Y d a : ℕ) : Prop :=
  ∃ t : ℕ, ∀ p : ℕ, p.Prime → p ≤ Y →
    Clear (t : ZMod p) ∧ Clear (jump d a (t : ZMod p))

theorem synchronize (Y d a : ℕ) :
    Simultaneous Y d a ↔ ∀ p : ℕ, p.Prime → 2 < p → p ≤ Y → Pass p d a := by
  constructor
  · rintro ⟨t,h⟩ p hp _ hy
    exact ⟨_,h p hp hy⟩
  intro h
  let S := Nat.primesLE Y
  have hp (p : ℕ) (h : p ∈ S) : p.Prime := (Nat.mem_primesLE.mp h).2
  have hex (p : ℕ) (hm : p ∈ S) :
      ∃ x : ℕ, Clear (x : ZMod p) ∧ Clear (jump d a (x : ZMod p)) := by
    let _ : Fact p.Prime := ⟨hp p hm⟩
    by_cases ho : 2 < p
    · obtain ⟨x,hx,hy⟩ := h p (hp p hm) ho (Nat.mem_primesLE.mp hm).1
      exact ⟨x.val,by simpa using hx,by simpa using hy⟩
    have := (hp p hm).two_le
    have ht : (2 : ZMod p) = 0 := by
      have hh : p = 2 := by omega
      exact_mod_cast (ZMod.natCast_eq_zero_iff 2 p).mpr (by rw [hh])
    exact ⟨0,by simpa using origin p,by simpa [jump,ht] using origin p⟩
  classical
  let seed (p : ℕ) := if hm : p ∈ S then (hex p hm).choose else 0
  obtain ⟨t,ht⟩ := Nat.chineseRemainderOfFinset seed id S (fun p h => (hp p h).ne_zero)
    (fun p h q k hn => (Nat.coprime_primes (hp p h) (hp q k)).mpr hn)
  refine ⟨t,?_⟩
  intro p hpr hle
  have hm : p ∈ S := Nat.mem_primesLE.mpr ⟨hle,hpr⟩
  have hh : (t : ZMod p) = (seed p : ZMod p) :=
    (ZMod.natCast_eq_natCast_iff _ _ _).mpr (ht p hm)
  rw [hh]
  simpa only [seed,dite_eq_left hm] using (hex p hm).choose_spec

theorem dyadic (Y a z : ℕ) :
    Simultaneous Y (2^z) a ↔
      ∀ p : ℕ, p.Prime → 2 < p → p ≤ Y → Sweep p → p ∣ 2^z-1 := by
  rw [synchronize]
  constructor
  · intro h p hp ho hle
    exact ((criterion hp ho (Nat.two_pow_pos z)).mp (h p hp ho hle)).2
  intro h p hp ho hle
  apply (criterion hp ho (Nat.two_pow_pos z)).mpr
  refine ⟨?_,h p hp ho hle⟩
  intro hd
  exact ho.not_ge (Nat.le_of_dvd (by decide) (hp.dvd_of_dvd_pow hd))

def Unbounded : Prop := ∀ n : ℕ, ∃ p : ℕ, p.Prime ∧ n < p ∧ Sweep p

theorem single_jump_iff :
    (∀ z : ℕ, 1 ≤ z → ∃ Y : ℕ, ∀ a : ℕ, ¬ Simultaneous Y (2^z) a) ↔ Unbounded := by
  constructor
  · intro h n
    by_contra hn
    push Not at hn
    obtain ⟨Y,hY⟩ := h (Nat.factorial n) (Nat.factorial_pos n)
    apply hY 0
    apply (dyadic Y _ _).mpr
    intro p hp ho _ hs
    have hl : p ≤ n := le_of_not_gt fun h => hn p hp h hs
    obtain ⟨k,hk⟩ := Nat.dvd_factorial (by omega : 0 < p-1) (by omega : p-1 ≤ n)
    have ht := Nat.ModEq.pow_card_sub_one_eq_one hp
      ((Nat.coprime_primes Nat.prime_two hp).mpr (by omega))
    apply (Nat.modEq_iff_dvd' (Nat.two_pow_pos _)).mp
    rw [hk,pow_mul]
    simpa using (ht.pow k).symm
  intro h z hz
  obtain ⟨p,hp,ho,hs⟩ := h (2^z)
  have ht := Nat.pow_le_pow_right (by decide : 0 < 2) hz
  refine ⟨p,?_⟩
  intro a ha
  have hd := (dyadic p a z).mp ha p hp (by omega) le_rfl hs
  have := Nat.le_of_dvd (by omega : 0 < 2^z-1) hd
  omega

def Window (Y d a c : ℕ) : Prop :=
  ∃ t : ℕ, ∀ p : ℕ, p.Prime → p ≤ Y →
    (∀ i ≤ a, 1 + 2^i*(t : ZMod p) ≠ 0) ∧
    (∀ i ≤ c, 1 + 2^i*jump d a (t : ZMod p) ≠ 0)

theorem complete {l : ℕ} (hp : p.Prime) (hl : p ≤ l+2) {x : ZMod p}
    (h : ∀ i ≤ l, 1+2^i*x ≠ 0) : Clear x := by
  intro i
  by_cases ho : 2 < p
  · rw [short hp ho]
    exact h _ (by have := Nat.mod_lt i (by omega : 0 < p-1);omega)
  have := hp.two_le
  have he : p=2 := by omega
  subst p
  cases i with
  | zero => exact h 0 (Nat.zero_le _)
  | succ i =>
    have ht : (2 : ZMod 2) = 0 := by decide
    simp [pow_succ,ht]

theorem window_iff {Y c : ℕ} (ha : Y ≤ a+2) (hc : Y ≤ c+2) :
    Window Y d a c ↔ Simultaneous Y d a := by
  constructor
  · rintro ⟨t,h⟩
    refine ⟨t,?_⟩
    intro p hp hle
    obtain ⟨hs,ht⟩ := h p hp hle
    exact ⟨complete hp (hle.trans ha) hs,complete hp (hle.trans hc) ht⟩
  rintro ⟨t,h⟩
  exact ⟨t,fun p hp hl => ⟨fun i _ => (h p hp hl).1 i,fun i _ => (h p hp hl).2 i⟩⟩

theorem finite_iff :
    (∀ z : ℕ, 1 ≤ z → ∃ Y : ℕ, ∀ a c : ℕ, Y ≤ a+2 → Y ≤ c+2 →
      ¬ Window Y (2^z) a c) ↔ Unbounded := by
  rw [← single_jump_iff]
  constructor
  · intro h z hz
    obtain ⟨Y,hY⟩ := h z hz
    refine ⟨Y,fun a ha => hY Y Y (by omega) (by omega) ?_⟩
    exact (window_iff (by omega) (by omega)).mpr
      ((dyadic Y Y z).mpr ((dyadic Y a z).mp ha))
  intro h z hz
  obtain ⟨Y,hY⟩ := h z hz
  exact ⟨Y,fun a _ ha hc hw => hY a ((window_iff ha hc).mp hw)⟩

theorem sweep_iff_order (hp : p.Prime) (ho : 2 < p) :
    Sweep p ↔ orderOf (2 : ZMod p) = p-1 := by
  let _ : Fact p.Prime := ⟨hp⟩
  let r := orderOf (2 : ZMod p)
  have he : r ∣ p-1 := orderOf_dvd_iff_pow_eq_one.mpr (period hp ho)
  have hr : 0 < r := Nat.pos_of_dvd_of_pos he (by omega)
  constructor
  · intro hs
    have hu : (Finset.univ : Finset (ZMod p)).erase 0 ⊆
        (Finset.range r).image (fun i => (2 : ZMod p)^i) := by
      intro x hx
      have hn := (Finset.mem_erase.mp hx).1
      have hb : ¬ Clear (-x⁻¹) := fun h =>
        neg_ne_zero.mpr (inv_ne_zero hn) ((full hp ho).mp hs _ h)
      unfold Clear at hb
      push Not at hb
      obtain ⟨i,hi⟩ := hb
      have ht : (2 : ZMod p)^i = x := by
        apply mul_right_cancel₀ (inv_ne_zero hn)
        rw [mul_inv_cancel₀ hn]
        rw [mul_neg,← sub_eq_add_neg,sub_eq_zero] at hi
        exact hi.symm
      refine Finset.mem_image.mpr ⟨i%r, Finset.mem_range.mpr (Nat.mod_lt i hr),?_⟩
      have hh : (2:ZMod p)^r = 1 := pow_orderOf_eq_one _
      conv at ht => lhs;rw [← Nat.div_add_mod i r,pow_add,pow_mul,hh,one_pow,one_mul]
      exact ht
    have hle := (Finset.card_le_card hu).trans Finset.card_image_le
    rw [Finset.card_erase_of_mem (Finset.mem_univ _),Finset.card_univ,ZMod.card,
      Finset.card_range] at hle
    exact le_antisymm (Nat.le_of_dvd (by omega) he) hle
  intro h
  apply sweep_of_order hp ho
  intro i hi
  have hh : 2^i.val ≡ 1 [MOD p] := by
    change 2^i.val % p = 1%p
    rwa [Nat.mod_eq_of_lt hp.one_lt]
  have ht : (2:ZMod p)^i.val = 1 := by
    simpa using (ZMod.natCast_eq_natCast_iff _ _ _).mpr hh
  have hd := orderOf_dvd_iff_pow_eq_one.mpr ht
  rw [h] at hd
  exact Nat.eq_zero_of_dvd_of_lt hd i.isLt

theorem finite_iff_order :
    (∀ z : ℕ, 1 ≤ z → ∃ Y : ℕ, ∀ a c : ℕ, Y ≤ a+2 → Y ≤ c+2 →
      ¬ Window Y (2^z) a c) ↔
    (∀ n : ℕ, ∃ p : ℕ, p.Prime ∧ n < p ∧ orderOf (2 : ZMod p) = p-1) := by
  rw [finite_iff]
  constructor
  · intro h n
    obtain ⟨p,hp,ho,hs⟩ := h (n+2)
    exact ⟨p,hp,by omega,(sweep_iff_order hp (by omega)).mp hs⟩
  intro h n
  obtain ⟨p,hp,ho,hs⟩ := h (n+2)
  exact ⟨p,hp,by omega,(sweep_iff_order hp (by omega)).mpr hs⟩

#print axioms origin
#print axioms two
#print axioms period
#print axioms short
#print axioms full
#print axioms extra
#print axioms sufficient
#print axioms criterion
#print axioms synchronize
#print axioms dyadic
#print axioms single_jump_iff
#print axioms complete
#print axioms window_iff
#print axioms finite_iff
#print axioms sweep_iff_order
#print axioms finite_iff_order

end OrbitChain.Contact.SingleJump
