import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Finset.Powerset

/-!
Independent kernel check of the weighted chain identity in eq. (4)
of lsplus-fibres.md. Supports stand for sets of prime divisors. A
downward-closed finite family permits any cutoff closed under divisors.
This verifies the exact finite recursion, not a graph or asymptotic theorem.
-/

namespace P1109.Referee
open Finset
variable {α R : Type*} [DecidableEq α] [CommSemiring R]

def Down (Q : Finset (Finset α)) : Prop :=
  ∀ ⦃k u⦄, k ∈ Q → u ⊆ k → u ∈ Q

def step (Q : Finset (Finset α)) (b : Finset α → R) (q : Finset α) : R :=
  ∑ k ∈ Q with q ⊆ k, b k

def chains (Q : Finset (Finset α)) (b : Finset α → R) (r : ℕ) (q : Finset α) : R :=
  ∑ k ∈ Q with q ⊆ k, (r : R) ^ (k \ q).card * b k

def cost (Q : Finset (Finset α)) (b t : Finset α → R) : ℕ → Finset α → R
  | 0 => b
  | r+1 => fun q => t q + step Q (cost Q b t r) q

private lemma twice {u k : Finset α} (hu : u ⊆ k) : k \ (k \ u) = u := by
  ext x
  simp only [mem_sdiff]
  exact ⟨fun h => by_contra (fun hn => h.2 ⟨h.1, hn⟩),
    fun hx => ⟨hu hx, fun h => h.2 hx⟩⟩

lemma between (x : R) {q k : Finset α} (h : q ⊆ k) :
    (∑ u ∈ k.powerset with q ⊆ u, x ^ (k \ u).card) = (x + 1) ^ (k \ q).card := by
  calc
    _ = ∑ v ∈ (k \ q).powerset, x ^ v.card := by
      refine sum_bij' (fun u _ => k \ u) (fun v _ => k \ v) ?_ ?_ ?_ ?_ (fun _ _ => rfl)
      · intro u hu
        apply mem_powerset.mpr
        intro a ha
        obtain ⟨hak, hau⟩ := mem_sdiff.mp ha
        exact mem_sdiff.mpr ⟨hak, fun haq => hau ((mem_filter.mp hu).2 haq)⟩
      · intro v hv
        refine mem_filter.mpr ⟨mem_powerset.mpr sdiff_subset, ?_⟩
        intro a haq
        exact mem_sdiff.mpr ⟨h haq, fun hav =>
          (mem_sdiff.mp (mem_powerset.mp hv hav)).2 haq⟩
      · exact fun _ hu => twice (mem_powerset.mp (mem_filter.mp hu).1)
      · exact fun _ hv => twice (Subset.trans (mem_powerset.mp hv) sdiff_subset)
    _ = _ := by
      simpa only [prod_const] using
        (prod_add_one (f := fun _ : α => x) (k \ q)).symm

lemma chains_zero {Q : Finset (Finset α)} {q : Finset α} (hq : q ∈ Q)
    (b : Finset α → R) : chains Q b 0 q = b q := by
  unfold chains
  rw [sum_eq_single q]
  · simp
  · intro k hk hne
    have hc : (k \ q).card ≠ 0 := by
      intro hz
      have hsub := sdiff_eq_empty_iff_subset.mp (card_eq_zero.mp hz)
      exact hne (Subset.antisymm hsub (mem_filter.mp hk).2)
    simp [zero_pow hc]
  · simp [hq]

lemma step_chains {Q : Finset (Finset α)} (hQ : Down Q)
    (b : Finset α → R) (r : ℕ) (q : Finset α) :
    step Q (chains Q b r) q = chains Q b (r+1) q := by
  unfold step chains
  calc
    _ = ∑ k ∈ Q with q ⊆ k, ∑ u ∈ k.powerset with q ⊆ u, (r : R) ^ (k \ u).card * b k := by
      apply sum_comm'
      intro u k
      simp only [mem_filter, mem_powerset]
      exact ⟨fun h => ⟨⟨h.2.2, h.1.2⟩, h.2.1, Subset.trans h.1.2 h.2.2⟩,
        fun h => ⟨⟨hQ h.2.1 h.1.1, h.1.2⟩, h.2.1, h.1.1⟩⟩
    _ = _ := by
      refine sum_congr rfl fun k hk => ?_
      rw [← sum_mul, between _ (mem_filter.mp hk).2, Nat.cast_add, Nat.cast_one]

/-- Exact denominator for the selected-column recursion. Use t(q) = 1 + T(q). -/
theorem cost_eq {Q : Finset (Finset α)} (hQ : Down Q)
    (b t : Finset α → R) (r : ℕ) {q : Finset α} (hq : q ∈ Q) :
    cost Q b t r q = chains Q b r q + ∑ j ∈ range r, chains Q t j q := by
  induction r generalizing q with
  | zero => simp [cost, chains_zero hq]
  | succ r ih =>
    have e : step Q (cost Q b t r) q = step Q (chains Q b r) q +
        ∑ j ∈ range r, step Q (chains Q t j) q := by
      unfold step
      rw [sum_comm (s := range r), ← sum_add_distrib]
      exact sum_congr rfl fun k hk => ih (mem_filter.mp hk).1
    change t q + step Q (cost Q b t r) q = _
    rw [e, step_chains hQ, sum_range_succ', chains_zero hq]
    simp only [step_chains hQ]
    ac_rfl

#print axioms cost_eq
end P1109.Referee
