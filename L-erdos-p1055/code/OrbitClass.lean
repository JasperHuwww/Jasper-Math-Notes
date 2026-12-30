import OrbitSweepTable
import Mathlib.Data.PNat.Basic

/- A direct local class-number bound. The class recursion and binary
   tower convention match p1055_c2_unconditional_logstar_65536. -/
namespace OrbitChain.Spacing

def IsOfClass (r : ℕ+) : ℕ → Prop :=
  PNat.caseStrongInductionOn (p := fun _ => ℕ → Prop) r
    (fun p => (p+1).primeFactors ⊆ {2,3})
    (fun n H p =>
      (∀ m : ℕ+, ∀ hm : m ≤ n, ¬ H m hm p) ∧
      (∀ q ∈ (p+1).primeFactors, ∃ m : ℕ+, ∃ hm : m ≤ n, H m hm q) ∧
      (∃ q ∈ (p+1).primeFactors, ∀ m : ℕ+, ∀ hm : m ≤ n, H m hm q → m = n))

theorem class_first (p : ℕ) : IsOfClass 1 p ↔ (p+1).primeFactors ⊆ {2,3} := by
  unfold IsOfClass PNat.caseStrongInductionOn
  rw [PNat.strongInductionOn]
  rfl

theorem class_step (n : ℕ+) (p : ℕ) : IsOfClass (n+1) p ↔
    (∀ m : ℕ+, m ≤ n → ¬ IsOfClass m p) ∧
    (∀ q ∈ (p+1).primeFactors, ∃ m : ℕ+, ∃ _hm : m ≤ n, IsOfClass m q) ∧
    (∃ q ∈ (p+1).primeFactors, ∀ m : ℕ+, m ≤ n → IsOfClass m q → m = n) := by
  obtain ⟨_|t,ht⟩ := n
  · omega
  unfold IsOfClass PNat.caseStrongInductionOn
  rw [PNat.strongInductionOn]
  rfl


variable {p q : ℕ} {r : ℕ+}

theorem first_small (hp : p.Prime) (hl : p < 5) : IsOfClass 1 p := by
  rw [class_first]
  have := hp.eq_two_or_odd
  have := hp.two_le
  rcases (by omega : p = 2 ∨ p = 3) with rfl|rfl <;> decide +kernel

theorem next_prime (hp : p.Prime) (h : IsOfClass (r+1) p) :
    5 ≤ p ∧ ∃ q, q.Prime ∧ 5 ≤ q ∧ q ∣ p+1 ∧ IsOfClass r q := by
  obtain ⟨hl,ha,q,hq,hmax⟩ := (class_step _ _).mp h
  have hm : (1 : ℕ+) ≤ r := bot_le
  have hn := hl 1 hm
  refine ⟨by by_contra! hlt;exact hn (first_small hp hlt),?_⟩
  by_cases he : r = 1
  · rw [class_first] at hn
    obtain ⟨t,ht,ht'⟩ := Finset.not_subset.mp hn
    have hh := Nat.mem_primeFactors.mp ht
    obtain ⟨m,hm',hm''⟩ := ha t ht
    have ht5 : 5 ≤ t := by
      simp only [Finset.mem_insert,Finset.mem_singleton] at ht'
      have := hh.1.two_le
      have := hh.1.eq_two_or_odd
      omega
    have hmr := le_antisymm hm' (by rw [he];exact bot_le)
    exact ⟨t,hh.1,ht5,hh.2.1,hmr ▸ hm''⟩
  · have hh := Nat.mem_primeFactors.mp hq
    obtain ⟨m,hm',hm''⟩ := ha q hq
    have hmr := hmax m hm' hm''
    have hq5 : 5 ≤ q := by
      by_contra! hlt
      exact he (hmax 1 hm (first_small hh.1 hlt)).symm
    exact ⟨q,hh.1,hq5,hh.2.1,hmr ▸ hm''⟩

theorem class_path (hp : p.Prime) (hl : 5 ≤ p) (h : IsOfClass r p) :
    ∃ x e, 5 ≤ x ∧ Up x p ((r : ℕ)-1) e := by
  induction r generalizing p with
  | one => exact ⟨p,1,hl,Up.nil (by omega) hp⟩
  | succ n ih =>
    obtain ⟨_,q,hq,hq5,hdiv,hclass⟩ := next_prime hp h
    obtain ⟨x,e,hx,he⟩ := ih hq hq5 hclass
    obtain ⟨a,ha⟩ := hdiv
    have hd : 2 ∣ p+1 := by have := hp.eq_two_or_odd;omega
    rw [ha] at hd
    have h2 := (Nat.prime_two.dvd_mul.mp hd).resolve_left (by have := hq.eq_two_or_odd;omega)
    obtain ⟨d,rfl⟩ := h2
    have hd' : 1 ≤ d := by by_contra! hh;rw [show d=0 by omega,mul_zero,mul_zero] at ha;omega
    have hi : 1 ≤ (n : ℕ) := n.property
    change ∃ x e, 5 ≤ x ∧ Up x p ((n : ℕ)+1-1) e
    rw [Nat.add_sub_cancel,← Nat.sub_add_cancel hi]
    exact ⟨x,e*d,hx,snoc he hd' (by rw [Nat.mul_comm (2*d),← ha];omega) hp⟩

noncomputable def Lstar (n : ℕ) := sInf {j : ℕ | n ≤ Nat.rec 1 (fun _ t => 2^t) j}

theorem tower_rec (d : ℕ) : tower d = Nat.rec 1 (fun _ t => 2^t) d := by
  induction d with
  | zero => rfl
  | succ d ih =>
    rw [tower,ih]

theorem class_bound {W b : ℕ} (hs : Supply W) (hw : 1 ≤ W)
    (hbase : 20*scale W*2^W ≤ tower b) (hr : 2 ≤ (r : ℕ)) (hp : p.Prime)
    (h : IsOfClass r p) : 2^((r : ℕ)+1+W*(Lstar r-b)) < p := by
  have hl : 5 ≤ p := by
    induction r generalizing p with
    | one => exact False.elim ((by decide : ¬2 ≤ ((1 : ℕ+) : ℕ)) hr)
    | succ r _ => exact (next_prime hp h).1
  obtain ⟨x,e,hx,he⟩ := class_path hp hl h
  obtain ⟨d,hd,ht⟩ := up_bound hs hw hbase he hx
  have hL : Lstar r ≤ b+d := by
    apply Nat.sInf_le
    change (r : ℕ) ≤ Nat.rec 1 (fun _ t => 2^t) (b+d)
    rw [← tower_rec]
    omega
  have h1 := Nat.mul_le_mul_left W (by omega : Lstar r - b ≤ d)
  have heq : 4*2^((r : ℕ)-1+W*d) = 2^(2+((r : ℕ)-1+W*d)) := by rw [pow_add 2 2];rfl
  rw [heq] at ht
  exact lt_of_le_of_lt (Nat.pow_le_pow_right (by decide) (by omega)) ht

theorem class_144 (r : ℕ+) (hr : 2 ≤ (r : ℕ)) (p : ℕ) (hp : p.Prime)
    (h : IsOfClass r p) : 2^((r : ℕ)+1+144*(Lstar r-5)) < p :=
  class_bound supply_144 (by decide) base_five hr hp h

theorem class_2048 (hs : Supply 2048) (r : ℕ+) (hr : 2 ≤ (r : ℕ)) (p : ℕ)
    (hp : p.Prime) (h : IsOfClass r p) : 2^((r : ℕ)+1+2048*(Lstar r-6)) < p :=
  class_bound hs (by decide) base_six hr hp h

/-- Expanded statement with the class recursion and both tower functions
    local to the proposition. No imported project lemma is required. -/
theorem expanded_144 :
    let Class : ℕ+ → ℕ → Prop := fun r =>
      PNat.caseStrongInductionOn (p := fun _ => ℕ → Prop) r
        (fun p => (p+1).primeFactors ⊆ {2,3})
        (fun n H p =>
          (∀ m : ℕ+, ∀ hm : m ≤ n, ¬ H m hm p) ∧
          (∀ q ∈ (p+1).primeFactors, ∃ m : ℕ+, ∃ hm : m ≤ n, H m hm q) ∧
          (∃ q ∈ (p+1).primeFactors, ∀ m : ℕ+, ∀ hm : m ≤ n, H m hm q → m = n))
    let U : ℕ → ℕ := fun h => Nat.rec 1 (fun _ z => 2^z) h
    let L : ℕ → ℕ := fun a => sInf {j : ℕ | a ≤ U j}
    ∀ r : ℕ+, 2 ≤ (r : ℕ) → ∀ p : ℕ, p.Prime → Class r p →
      2^((r : ℕ)+1+144*(L r-5)) < p := by
  exact class_144

#print axioms class_first
#print axioms class_step
#print axioms first_small
#print axioms next_prime
#print axioms class_path
#print axioms tower_rec
#print axioms class_bound
#print axioms class_144
#print axioms class_2048
#print axioms expanded_144

end OrbitChain.Spacing
