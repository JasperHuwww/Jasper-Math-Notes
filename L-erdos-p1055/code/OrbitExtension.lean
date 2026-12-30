import OrbitScan
import OrbitWitness

/- The original m=40 certificate, with two new vertices at the top.
   Dropping the lowest vertex gives a longer chain at K=1, m=44. -/
namespace OrbitChain.Witness
open OrbitChain.Centers

private theorem aux397 : Nat.Prime 397 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 3, 11] }])

private theorem aux2383 : Nat.Prime 2383 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 3, 397] }]) [aux397]

private theorem aux109 : Nat.Prime 109 := by
  primality (cert := .witnesses [
    .lucas { root := 6, primeFactors := [2, 3] }])

private theorem aux3823 : Nat.Prime 3823 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 3, 7, 13] }])

private theorem aux127 : Nat.Prime 127 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 3, 7] }])

private theorem aux443 : Nat.Prime 443 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 13, 17] }])

private theorem aux887 : Nat.Prime 887 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 443] }]) [aux443]

private theorem aux109494829 : Nat.Prime 109494829 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 127, 887] }]) [aux127, aux887]

private theorem aux281063932121914481 : Nat.Prime 281063932121914481 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 5, 7, 11, 109, 3823, 109494829] }]) [aux109, aux3823, aux109494829]

private theorem aux8037304202958266498677 : Nat.Prime 8037304202958266498677 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 2383, 281063932121914481] }]) [aux2383, aux281063932121914481]

private theorem aux641 : Nat.Prime 641 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 5] }])

private theorem aux173 : Nat.Prime 173 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 43] }])

private theorem aux2423 : Nat.Prime 2423 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 7, 173] }]) [aux173]

private theorem aux15458741 : Nat.Prime 15458741 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 5, 11, 29, 2423] }]) [aux2423]

private theorem aux4423 : Nat.Prime 4423 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 3, 11, 67] }])

private theorem aux113 : Nat.Prime 113 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 7] }])

private theorem aux30059 : Nat.Prime 30059 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 7, 19, 113] }]) [aux113]

private theorem aux87215827793 : Nat.Prime 87215827793 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 41, 4423, 30059] }]) [aux4423, aux30059]

private theorem aux160746084059165329973539 : Nat.Prime 160746084059165329973539 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 31, 641, 15458741, 87215827793] }]) [aux641, aux15458741, aux87215827793]


def v (i : ℕ) := if i=0 then 160746084059165329973539
    else if i=1 then 8037304202958266498677 else u (i-2)

def mult (i : ℕ) := [20,26,8,2,8,2,52,6,2,20,2,44][i]?.getD 0

theorem vertices (i : ℕ) (hi : i ≤ 12) : (v i).Prime := by
  by_cases h : i=0
  · rw [h]; exact aux160746084059165329973539
  by_cases h1 : i=1
  · rw [h1]; exact aux8037304202958266498677
  simpa [v,h,h1] using primes40 (i-2) (by omega)

theorem ratios (i : ℕ) (hi : i < 12) :
    2 ∣ mult i ∧ 2 ≤ mult i ∧ v i+1 = mult i*v (i+1) := by
  interval_cases i <;> decide

theorem exact_interval {start d n : ℕ} (h : start+d ≤ 12)
    (lo : 2^n < v (start+d)) (hi : v start < (2^n)^2)
    (ht : 2^d * (∏ j ∈ Finset.range d, mult (start+j)) < 2^n) :
    let D := ∏ j ∈ Finset.range d, mult (start+j)
    let A := D*v (start+d)-v start
    Nat.gcd D A = 1 ∧ Uncovered (2^n) (2^n) d (v (start+d)) D A := by
  let w (i : ℕ) := v (start+i)
  let a (i : ℕ) := mult (start+i)
  let D := ∏ i ∈ Finset.range d, a i
  have ha (i : ℕ) (hi : i < d) : 2 ∣ a i ∧ 2 ≤ a i ∧ w i+1 = a i*w (i+1) :=
    ratios (start+i) (by omega)
  have hw (i : ℕ) (hi : i ≤ d) : (w i).Prime := vertices _ (by omega)
  have hh (i : ℕ) (hi : i ≤ d) : 2^n < w i := by
    suffices he : w d ≤ w i from lo.trans_le he
    have hu (j : ℕ) (hij : i ≤ j) (hj : j ≤ d) : w j ≤ w i := by
      induction j, hij using Nat.le_induction with
      | base => exact le_rfl
      | succ j _ ih =>
        have := ih (by omega)
        have := (ha j hj).2.2
        have := Nat.mul_le_mul_right (w (j+1)) (ha j hj).2.1
        omega
    exact hu d hi le_rfl
  have hcop (i : ℕ) (hi : i ≤ d) : (w i).Coprime D := by
    apply (hw i hi).coprime_iff_not_dvd.mpr
    intro hd
    have hp : 0 < D := Finset.prod_pos fun i hi =>
      lt_of_lt_of_le (by decide : 0 < 2) (ha _ (Finset.mem_range.mp hi)).2.1
    exact (hh i hi).not_ge ((Nat.le_of_dvd hp hd).trans
      ((Nat.le_mul_of_pos_left D (Nat.two_pow_pos d)).trans ht.le))
  have hr (i : ℕ) (hi : i ≤ d) := rough_of_prime (hh i hi) (hw i hi)
  exact exact_of_rough w w a rfl (hw _ le_rfl) lo hi ha ht hcop hr (fun i hi => (ha i hi).2.2) hr

theorem instance44 : Uncovered (2^44) (2^44) 11 48378512609107 3322675200 1793072861 := by
  have h := (exact_interval (start := 0) (d := 11) (n := 44)
    (by decide) (by decide) (by decide) (by norm_num [Finset.prod_range_succ,mult])).2
  norm_num [Finset.prod_range_succ,mult,v,u] at h
  exact h

theorem miss44 : Miss (2^44) 11 48378512609107 := ⟨_,_,instance44⟩

theorem threshold_ge_45 {m₀ : ℕ}
    (h : ∀ m ≥ m₀, ∀ s b : ℕ, 2 ≤ s → m ≤ 4*1*s → ¬ Miss (2^m) s b) :
    45 ≤ m₀ := by
  by_contra! hlt
  exact h 44 (by omega) 11 48378512609107 (by decide) (by decide) miss44

theorem scan_part {start d n r : ℕ} (hlen : d = radius r n) (hend : start+d ≤ 12)
    (lo : 2^n < v (start+d)) (hu : v (start+d) < 2^(n+1)) (hi : v start < (2^n)^2)
    (ht : 2^d * (∏ j ∈ Finset.range d, mult (start+j)) < 2^n)
    (hc : (∏ j ∈ Finset.range d, mult (start+j))^r < 2^n) : Scan 1 r n := by
  obtain ⟨hg,hm⟩ := exact_interval hend lo hi ht
  unfold Scan
  rw [Nat.one_mul,← hlen]
  exact ⟨_,_,_,to_simple hg hc hu hm⟩

def sample : Finset ℕ := {40,45,46,50,51,54,60,61,64,65,68}

theorem sample_scans : sample.card = 11 ∧
    ∀ n ∈ sample, 40 ≤ n ∧ n < 80 ∧ Scan 1 2 n := by
  refine ⟨by decide,?_⟩
  intro n hn
  simp only [sample,Finset.mem_insert,Finset.mem_singleton] at hn
  rcases hn with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  all_goals refine ⟨by decide,by decide,?_⟩
  · apply scan_part (start := 11) (d := 1) <;> decide
  · apply scan_part (start := 10) (d := 1) <;> decide
  · apply scan_part (start := 9) (d := 1) <;> decide
  · apply scan_part (start := 8) (d := 1) <;> decide
  · apply scan_part (start := 7) (d := 1) <;> decide
  · apply scan_part (start := 6) (d := 1) <;> decide
  · apply scan_part (start := 5) (d := 1) <;> decide
  · apply scan_part (start := 4) (d := 1) <;> decide
  · apply scan_part (start := 2) (d := 2) <;> decide
  · apply scan_part (start := 1) (d := 2) <;> decide
  · apply scan_part (start := 0) (d := 2) <;> decide

#print axioms vertices
#print axioms ratios
#print axioms exact_interval
#print axioms instance44
#print axioms miss44
#print axioms threshold_ge_45
#print axioms scan_part
#print axioms sample_scans
end OrbitChain.Witness
