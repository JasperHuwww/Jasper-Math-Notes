import OrbitBackward
import OrbitTree

/- A two-sided restriction on the lengths of maximal runs of doublings.
   The numerical supply of sweep primes is a separate finite input. -/
namespace OrbitChain.Spacing
open OrbitChain.Contact

variable {i j k a b n W w : ℕ} {L : ℕ → ℕ} {c : ℕ → ℕ → ℕ}

def bits (w : ℕ) := if w = 1 then 2 else w^2 - 2*(w%2)
def cap (w : ℕ) := if w = 1 then 0 else 2*w^2
def inner (L : ℕ → ℕ) (i j : ℕ) := ∑ t ∈ Finset.Ioo i j, L t

theorem split (L : ℕ → ℕ) (ha : i < k) (hb : k < j) :
    inner L i j = inner L i k + L k + inner L k j := by
  have he : Finset.Ioo i j =
      insert k (Finset.Ioo i k ∪ Finset.Ioo k j) := by
    ext t
    simp only [Finset.mem_Ioo, Finset.mem_insert, Finset.mem_union]
    omega
  have hd : Disjoint (Finset.Ioo i k) (Finset.Ioo k j) := by
    apply Finset.disjoint_left.mpr
    simp only [Finset.mem_Ioo]
    omega
  unfold inner
  rw [he,Finset.sum_insert (by simp),Finset.sum_union hd]
  omega

theorem pivot (L : ℕ → ℕ) (hi : i+1 < j) :
    ∃ k, i < k ∧ k < j ∧ ∀ t, i < t → t < j → L t ≤ L k := by
  obtain ⟨k,hk,hm⟩ := Finset.exists_max_image (Finset.Ioo i j) L
    ⟨i+1,Finset.mem_Ioo.mpr ⟨by omega,hi⟩⟩
  exact ⟨k,(Finset.mem_Ioo.mp hk).1,(Finset.mem_Ioo.mp hk).2,
    fun t h₁ h₂ => hm _ (Finset.mem_Ioo.mpr ⟨h₁,h₂⟩)⟩

theorem two_le (hw : 1 ≤ w) : 2*w ≤ bits w := by
  unfold bits
  split_ifs with h
  · omega
  by_cases hh : w = 2
  · subst w; decide
  have : 2*w+2 ≤ w^2 := by nlinarith [show 3 ≤ w by omega]
  omega

theorem increase (ha : 2 ≤ a) (hab : a ≤ b) : bits a + 2*b ≤ bits b + 2*a := by
  rcases hab.eq_or_lt with rfl|hlt
  · exact le_rfl
  have hh : a^2+2*b+2 ≤ b^2 + 2*a := by
    nlinarith [Nat.mul_le_mul (by omega : a+2 ≤ 2*a) (by omega : 1 ≤ b-a),
      show a+1 ≤ b by omega]
  simp only [bits,ite_eq_right (by omega : a ≠ 1),ite_eq_right (by omega : b ≠ 1)]
  omega

theorem join_aux (ha : 1 ≤ a) (hab : a ≤ b) (hw : a+b ≤ w) :
    bits a + bits b + cap a ≤ bits w := by
  have h2 : w ≠ 1 := by omega
  by_cases h : a = 1
  · subst a
    by_cases h' : b = 1
    · subst b
      by_cases hw' : w=2
      · subst w; decide
      have hh : 6 ≤ w^2 := by nlinarith [show 3 ≤ w by omega]
      simp only [bits,cap,ite_true,ite_eq_right h2]
      omega
    have hh : b^2 + 4 ≤ w^2 := by nlinarith [show 2 ≤ b by omega]
    simp only [bits,cap,ite_true,ite_eq_right h2,ite_eq_right h']
    omega
  have h' : b ≠ 1 := by omega
  simp only [bits,cap,ite_eq_right h,ite_eq_right h',ite_eq_right h2]
  by_cases he : w = 2*a
  · have hb : b = a := by omega
    subst w b
    rw [Nat.mul_mod_right,mul_zero,Nat.sub_zero]
    nlinarith [Nat.sub_le (a^2) (2*(a%2))]
  have hh : 3*a^2+b^2+2 ≤ w^2 := by
    rcases eq_or_lt_of_le hab with rfl|hlt
    · nlinarith [show 2*a+1 ≤ w by omega]
    · nlinarith [Nat.mul_le_mul_left a hlt]
  omega

theorem join (ha : 1 ≤ a) (hb : 1 ≤ b) (hw : a+b ≤ w)
    (hla : k ≤ cap a) (hlb : k ≤ cap b) :
    bits a + bits b + k ≤ bits w := by
  rcases le_total a b with h|h
  · exact (Nat.add_le_add_left hla _).trans (join_aux ha h hw)
  · rw [Nat.add_comm (bits a)]
    exact (Nat.add_le_add_left hlb _).trans (join_aux hb h (by omega))

/-- c i j is the floor of log base two of the intervening product of j's
    for the edges x ↦ 2jx−1. L i counts the pure edges in run i. -/
structure Rules (n : ℕ) (L : ℕ → ℕ) (c : ℕ → ℕ → ℕ) : Prop where
  positive : ∀ i j, i < j → j ≤ n → 1 ≤ c i j
  combine : ∀ i k j, i < k → k < j → j ≤ n → c i k + c k j ≤ c i j
  restrict : ∀ i j, i < j → j ≤ n → inner L i j + 2*c i j ≤ bits (c i j) →
    min (L i) (L j) ≤ cap (c i j)

theorem bounded (h : Rules n L c) (hij : i < j) (hjn : j ≤ n)
    (hmax : ∀ k, i < k → k < j → L k ≤ min (L i) (L j)) :
    inner L i j + 2*c i j ≤ bits (c i j) ∧ min (L i) (L j) ≤ cap (c i j) := by
  induction d : j-i using Nat.strong_induction_on generalizing i j with
  | ind d ih =>
    suffices hr : inner L i j + 2*c i j ≤ bits (c i j) from
      ⟨hr,h.restrict i j hij hjn hr⟩
    by_cases hi : i+1 < j
    · obtain ⟨k,hik,hkj,hm⟩ := pivot L hi
      have he := hmax k hik hkj
      obtain ⟨h1,h2⟩ := ih (k-i) (by omega) hik (hkj.le.trans hjn)
        (fun t ht ht' => by have := hm t ht (by omega);omega) rfl
      obtain ⟨h3,h4⟩ := ih (j-k) (by omega) hkj hjn
        (fun t ht ht' => by have := hm t (by omega) ht';omega) rfl
      have hc := h.combine i k j hik hkj hjn
      have hjoin := join (h.positive _ _ hik (by omega)) (h.positive _ _ hkj hjn) le_rfl
        (by omega : L k ≤ cap (c i k)) (by omega)
      have := increase (by have := h.positive _ _ hik (by omega);have := h.positive _ _ hkj hjn;omega) hc
      rw [split L hik hkj]
      omega
    · have he : Finset.Ioo i j = ∅ := by ext t; simp; omega
      simpa [inner,he] using two_le (h.positive i j hij hjn)

theorem dominated (h : Rules n L c) (hij : i < j) (hjn : j ≤ n)
    (hmax : ∀ k, i < k → k < j → L k ≤ min (L i) (L j)) :
    inner L i j + min (L i) (L j) ≤ 3*(c i j)^2 := by
  obtain ⟨hl,hr⟩ := bounded h hij hjn hmax
  have hw := h.positive i j hij hjn
  unfold bits at hl
  unfold cap at hr
  split_ifs at hl hr <;> omega

/-- All but a single largest run have quadratic total length in the
    logarithm of the excess product. No bound on a single ratio is used. -/
theorem except_one (h : Rules n L c) (hij : i < j) (hjn : j ≤ n)
    {B : ℕ} (hm : ∀ k, i ≤ k → k ≤ j → L k ≤ B) :
    L i + inner L i j + L j ≤ B + 3*(c i j)^2 := by
  induction d : j-i using Nat.strong_induction_on generalizing i j B with
  | ind d ih =>
    have h1 := hm i le_rfl hij.le
    have h2 := hm j hij.le le_rfl
    by_cases hmax : ∀ k, i < k → k < j → L k ≤ min (L i) (L j)
    · have := dominated h hij hjn hmax
      omega
    push Not at hmax
    obtain ⟨t,ht,ht',ht''⟩ := hmax
    obtain ⟨k,hik,hkj,hk⟩ := pivot L (show i+1 < j by omega)
    have h3 := hm k hik.le hkj.le
    have h4 := hk t ht ht'
    have hc := h.combine i k j hik hkj hjn
    have hsq : 3*(c i k)^2 + 3*(c k j)^2 ≤ 3*(c i j)^2 := by
      nlinarith [Nat.pow_le_pow_left hc 2]
    have hle (r : ℕ) (hl : i ≤ r) (hr : r ≤ k) : L r ≤ max (L i) (L k) := by
      rcases hl.eq_or_lt with rfl|ha
      · omega
      have := hk r ha (hr.trans_lt hkj)
      omega
    have hre (r : ℕ) (hl : k ≤ r) (hr : r ≤ j) : L r ≤ max (L k) (L j) := by
      rcases hr.eq_or_lt with rfl|ha
      · omega
      have := hk r (hik.trans_le hl) ha
      omega
    have hleft := ih (k-i) (by omega) hik (hkj.le.trans hjn) hle rfl
    have hright := ih (j-k) (by omega) hkj hjn hre rfl
    rw [split L hik hkj]
    omega

/-- Start with a non-doubling edge and follow any further upward edges.
    The parameters are length, product of excess factors and endpoint. -/
inductive Across (x : ℕ) : ℕ → ℕ → ℕ → Prop where
  | start {d : ℕ} (h : 2 ≤ d) : Across x 1 d (2*d*x-1)
  | step {d m E y : ℕ} (h : 1 ≤ d) (prev : Across x m E y) :
      Across x (m+1) (E*d) (2*d*y-1)

theorem affine {x y m E : ℕ} (hx : 1 ≤ x) (h : Across x m E y) :
    1 ≤ m ∧ 2 ≤ E ∧ ∃ z, 0 < z ∧ z < 2^m*E ∧
      (m = 1 → z = 2*(E-1)) ∧ y-1 = 2^m*E*(x-1) + z := by
  induction h with
  | @start d hd =>
    refine ⟨le_rfl,hd,2*(d-1),by omega,by rw [pow_one];omega,fun _ => rfl,?_⟩
    rw [pow_one,Nat.mul_sub,Nat.mul_one]
    have := Nat.le_mul_of_pos_right (2*d) hx
    omega
  | @step d m E y hd _ ih =>
    obtain ⟨hm,hE,z,hz,hz',_,he⟩ := ih
    have hy : 1 ≤ y := by omega
    refine ⟨by omega,hE.trans (Nat.le_mul_of_pos_right _ hd),2*d*z+2*(d-1),?_,?_,by omega,?_⟩
    · have := Nat.mul_pos (by omega : 0 < 2*d) hz
      omega
    · rw [pow_succ]
      have ht := Nat.mul_le_mul_left (2*d) (Nat.succ_le_of_lt hz')
      rw [Nat.mul_succ] at ht
      rw [show 2^m*2*(E*d) = 2*d*(2^m*E) by ring]
      omega
    · have ht := congrArg (fun r => 2*d*r) he
      simp only [Nat.mul_sub,Nat.mul_one,Nat.mul_add] at ht
      rw [pow_succ, show 2^m*2*(E*d)*(x-1) = 2*d*(2^m*E*(x-1)) by ring]
      rw [Nat.mul_sub,Nat.mul_one,Nat.mul_sub]
      have := Nat.le_mul_of_pos_right (2*d) hy
      omega

/-- Include 2 in the finite set. The odd part accounts for bits w. -/
def Supply (W : ℕ) : Prop :=
  ∀ w, 2 ≤ w → w ≤ W → ∃ S : Finset ℕ,
    (∀ p ∈ S, p.Prime ∧ p ≤ 2*w^2+3 ∧ Sweep p) ∧
    2^(bits w+1) ≤ ∏ p ∈ S, p

def Pure (l x : ℕ) : Prop :=
  3 < x ∧ ∀ j ≤ l, (1+2^j*(x-1)).Prime

theorem jump {x y m E z : ℕ} (hx : 1 ≤ x) (h : Across x m E y)
    (hz : z ∣ x-1) (hz' : z ∣ y-1) :
    ∃ r, 0 < r ∧ r < 2^m*E ∧ (m = 1 → r = 2*(E-1)) ∧ z ∣ r := by
  obtain ⟨_,_,r,hr,hr',he,hh⟩ := affine hx h
  rw [hh] at hz'
  exact ⟨r,hr,hr',he,(Nat.dvd_add_right (dvd_mul_of_dvd_right hz _)).mp hz'⟩

theorem fermat {x l : ℕ} (h : Pure l x) : l+1 < x := by
  have hx := h.1
  have hp : x.Prime := by
    simpa [show 1+(x-1)=x by omega] using h.2 0 (Nat.zero_le _)
  have hc : Nat.Coprime 2 x := Nat.prime_two.coprime_iff_not_dvd.mpr
    (by have := hp.eq_two_or_odd; omega)
  have he := Nat.ModEq.pow_card_sub_one_eq_one hp hc
  by_contra! hle
  have hd : x ∣ 1+2^(x-1)*(x-1) := by
    apply Nat.modEq_zero_iff_dvd.mp
    apply ((he.mul_right _).add_left 1).trans
    rw [one_mul,show 1+(x-1)=x by omega]
    exact Nat.modEq_zero_iff_dvd.mpr (dvd_refl _)
  have hi := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : 1 ≤ x-1)
  have hh := Nat.mul_le_mul_right (x-1) hi
  rcases (h.2 _ (by omega : x-1 ≤ l)).eq_one_or_self_of_dvd _ hd with h'|h' <;> omega

theorem pure_three {x l : ℕ} (h : Pure l x) (hl : 1 ≤ l) : 3 ∣ x-1 :=
  sweep_dvd (by decide) h.1 (by decide +kernel) (by omega) h.2

theorem large {x l : ℕ} (h : Pure l x) (hl : 2*w^2 < l) : 2*w^2+3 < x := by
  have hf := fermat h
  have hd := pure_three h (by omega)
  by_contra! hle
  have he : x-1 = 2*w^2+2 := by omega
  rw [he,Nat.dvd_iff_mod_eq_zero,Nat.add_mod,Nat.mul_mod,Nat.pow_mod] at hd
  have hr : w%3 = 0 ∨ w%3 = 1 ∨ w%3 = 2 := by omega
  rcases hr with h'|h'|h' <;> rw [h'] at hd <;> contradiction

theorem pair {x y a b r E : ℕ} (hs : Supply W)
    (hx : Pure a x) (hy : Pure b y) (hr : 1 ≤ r) (hr' : r ≤ w) (hw : w ≤ W)
    (hE : E < 2^(w+1)) (h : Across (1+2^a*(x-1)) (r+k) E y)
    (ht : k+2*w ≤ bits w) : min a b ≤ cap w := by
  by_contra! hn
  by_cases hh : w = 1
  · subst w
    have hc : cap 1 = 0 := by decide
    have hb : bits 1 = 2 := by decide
    have hd := pure_three hx (by omega)
    have hd' := pure_three hy (by omega)
    have h3 : 3 ∣ 1+2^a*(x-1)-1 := by rw [Nat.add_sub_cancel_left];exact dvd_mul_of_dvd_right hd _
    obtain ⟨z,hz,_,he,hz'⟩ := jump (by omega) h h3 hd'
    have h1 := he (by omega)
    omega
  have hc : cap w = 2*w^2 := ite_eq_right hh
  obtain ⟨S,hS,hQ⟩ := hs w (by omega) hw
  have hv {x a : ℕ} (hx : Pure a x) (ha : 2*w^2 < a) : (∏ p ∈ S, p) ∣ x-1 := by
    apply sweep_product S _ hx.2
    intro p hp
    obtain ⟨h1,h2,h3⟩ := hS p hp
    exact ⟨h1,h2.trans_lt (large hx ha),by omega,h3⟩
  have hd : (∏ p ∈ S, p) ∣ 1+2^a*(x-1)-1 := by
    rw [Nat.add_sub_cancel_left]
    exact dvd_mul_of_dvd_right (hv hx (by omega)) _
  obtain ⟨z,hz,hz',_,hz''⟩ := jump (by omega) h hd (hv hy (by omega))
  have h1 := hQ.trans (Nat.le_of_dvd hz hz'')
  have h2 := Nat.mul_lt_mul_of_pos_left hE (Nat.two_pow_pos (r+k))
  rw [← pow_add] at h2
  exact (h1.trans_lt (hz'.trans h2)).not_ge
    (Nat.pow_le_pow_right (by decide) (by omega))

theorem pure_extend {x y m E : ℕ} (h : Across x m E y) (hy : 1 ≤ y) (l : ℕ) :
    Across x (m+l) E (1+2^l*(y-1)) := by
  induction l with
  | zero => simpa [show 1+(y-1)=y by omega] using h
  | succ l ih =>
    have ht := Across.step (by decide : 1 ≤ 1) ih
    rw [mul_one,mul_one,Nat.mul_add,Nat.mul_one,show 2*(2^l*(y-1)) = 2^(l+1)*(y-1) by rw [pow_succ',Nat.mul_assoc]] at ht
    simpa [Nat.add_assoc,show 2+2^(l+1)*(y-1)-1=1+2^(l+1)*(y-1) by omega] using ht

theorem concatenation {x y z m l E F : ℕ} (h : Across x m E y) (h' : Across y l F z) :
    Across x (m+l) (E*F) z := by
  induction h' with
  | start hd => exact Across.step (by omega) h
  | step hd _ ih =>
    rw [← Nat.add_assoc,← Nat.mul_assoc]
    exact Across.step hd ih

/-- A list of pure runs, including a zero length between successive
    non-doubling edges. E is the product over the separating edges. -/
structure Runs (n : ℕ) (L x : ℕ → ℕ) (E : ℕ → ℕ → ℕ) : Prop where
  pure : ∀ i, i ≤ n → Pure (L i) (x i)
  link : ∀ i, i < n → 2 ≤ E i (i+1) ∧ x (i+1) = 2 * E i (i+1) * (1+2^(L i)*(x i-1)) - 1
  mult : ∀ i k j, i < k → k < j → j ≤ n → E i j = E i k * E k j

variable {x : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

theorem connect (h : Runs n L x E) (hij : i < j) (hj : j ≤ n) :
    Across (1+2^(L i)*(x i-1)) (j-i + inner L i j) (E i j) (x j) := by
  induction j with
  | zero => omega
  | succ j ih =>
    obtain ⟨hl,he⟩ := h.link j hj
    have hh : Across (1+2^(L j)*(x j-1)) 1 (E j (j+1)) (x (j+1)) := by
      rw [he];exact Across.start hl
    rcases (show i ≤ j by omega).eq_or_lt with rfl|hlt
    · have h0 : Finset.Ioo i (i+1) = ∅ := by ext t; simp
      simpa [inner,h0] using hh
    · have ht := pure_extend (ih hlt (by omega)) (by have := (h.pure j (by omega)).1;omega) (L j)
      have h0 : Finset.Ioo j (j+1) = ∅ := by ext t; simp
      have h1 : inner L j (j+1) = 0 := by simp [inner,h0]
      rw [h.mult i j _ hlt (by omega) hj,split L hlt (show j < j+1 by omega),h1,
        show j+1-i+(inner L i j + L j + 0) = j-i+inner L i j + L j + 1 by omega]
      exact concatenation ht hh

theorem budget (h : Runs n L x E) (hij : i < j) (hj : j ≤ n) :
    j-i ≤ Nat.log 2 (E i j) := by
  induction j with
  | zero => omega
  | succ j ih =>
    have h1 := (h.link j hj).1
    have h2 : 1 ≤ Nat.log 2 (E j (j+1)) := Nat.le_log_of_pow_le (by decide) h1
    rcases (show i ≤ j by omega).eq_or_lt with rfl|hlt
    · omega
    · have hp := (affine (by omega) (connect h hlt (by omega))).2.1
      have ht := Tree.log_prod (by omega : 0 < E i j) (by omega : 0 < E j (j+1))
      have := ih hlt (by omega)
      rw [h.mult i j _ hlt (by omega) hj]
      omega

theorem subcost (h : Runs n L x E) (hij : i < j) (hj : j ≤ n) :
    Nat.log 2 (E i j) ≤ Nat.log 2 (E 0 n) := by
  apply Nat.log_mono_right
  have ht : E i j ≤ E i n := by
    rcases hj.eq_or_lt with rfl|hlt
    · exact le_rfl
    have hp := (affine (by omega) (connect h hlt le_rfl)).2.1
    rw [h.mult _ _ _ hij hlt le_rfl]
    exact Nat.le_mul_of_pos_right _ (by omega)
  apply ht.trans
  by_cases hi : i = 0
  · subst i;exact le_rfl
  have hi' : 0 < i := by omega
  have hp := (affine (by omega) (connect h hi' (by omega))).2.1
  rw [h.mult 0 i n hi' (by omega) le_rfl]
  exact Nat.le_mul_of_pos_left _ (by omega)

theorem rules_of_supply (hs : Supply W) (h : Runs n L x E) (hw : Nat.log 2 (E 0 n) ≤ W) :
    Rules n L (fun i j => Nat.log 2 (E i j)) := by
  constructor
  · intro i j hij hj;exact le_trans (by omega) (budget h hij hj)
  · intro i k j hik hkj hj
    have h1 := (affine (by omega) (connect h hik (by omega))).2.1
    have h2 := (affine (by omega) (connect h hkj hj)).2.1
    rw [h.mult i k j hik hkj hj]
    exact Tree.log_prod (by omega) (by omega)
  · intro i j hij hj ht
    exact pair hs (h.pure i (by omega)) (h.pure j hj) (by omega) (budget h hij hj)
      ((subcost h hij hj).trans hw) (Nat.lt_pow_succ_log_self (by decide) _) (connect h hij hj) ht

theorem all_but_one (hs : Supply W) (h : Runs n L x E)
    (hw : Nat.log 2 (E 0 n) ≤ W) (hn : 0 < n) :
    ∃ k ≤ n, L 0 + inner L 0 n + L n ≤ L k + 3*(Nat.log 2 (E 0 n))^2 := by
  obtain ⟨k,hk,hmax⟩ := Finset.exists_max_image (Finset.Iic n) L
    ⟨n,Finset.mem_Iic.mpr le_rfl⟩
  exact ⟨k,Finset.mem_Iic.mp hk,except_one (rules_of_supply hs h hw) hn le_rfl
    (fun t _ ht => hmax t (Finset.mem_Iic.mpr ht))⟩

/-- Small independent kernel instance. The large tables used in the paper
    bound are external. -/
theorem supply_four : Supply 4 := by
  intro w hw hw'
  have h2 : w = 2 ∨ w = 3 ∨ w = 4 := by omega
  rcases h2 with rfl|rfl|rfl
  · refine ⟨{2,3,5,11},?_,by decide +kernel⟩
    intro p hp
    simp only [Finset.mem_insert,Finset.mem_singleton] at hp
    rcases hp with rfl|rfl|rfl|rfl <;> decide +kernel
  · refine ⟨{2,3,5,11},?_,by decide +kernel⟩
    intro p hp
    simp only [Finset.mem_insert,Finset.mem_singleton] at hp
    rcases hp with rfl|rfl|rfl|rfl <;> decide +kernel
  · refine ⟨{2,3,5,11,13,19,29},?_,by decide +kernel⟩
    intro p hp
    simp only [Finset.mem_insert,Finset.mem_singleton] at hp
    rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide +kernel

#print axioms split
#print axioms pivot
#print axioms two_le
#print axioms increase
#print axioms join_aux
#print axioms join
#print axioms bounded
#print axioms dominated
#print axioms except_one
#print axioms affine
#print axioms jump
#print axioms fermat
#print axioms pure_three
#print axioms large
#print axioms pair
#print axioms pure_extend
#print axioms concatenation
#print axioms connect
#print axioms budget
#print axioms subcost
#print axioms rules_of_supply
#print axioms all_but_one
#print axioms supply_four

end OrbitChain.Spacing
