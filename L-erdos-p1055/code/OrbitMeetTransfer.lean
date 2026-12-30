import OrbitMeetCheck
namespace OrbitChain.Spacing.ReturnCost.Meet
open OrbitChain.Contact

variable {Q A B x y j a b C i n : ℕ} {t u : Tab}
variable {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ} {D : ℕ → ℕ}

def trace (Q : ℕ) (x : ℕ) : List ℕ → Bool
  | [] => decide (x = 1)
  | j::w => decide (1 ≤ j ∧ Nat.gcd x Q = 1) && trace Q (edge Q x j) w

theorem cost_tail (hc : check Q C D = true) {w : List ℕ} (hx : x < Q)
    (h : trace Q x w = true) : C ≤ D x * w.prod := by
  induction w generalizing x with
  | nil =>
    have hh := of_decide_eq_true h
    change x=1 at hh
    simp [hh,(info hc).2.2]
  | cons j w ih =>
    obtain ⟨hj,hw⟩ := Bool.and_eq_true_iff.mp h
    obtain ⟨hj',hg⟩ := of_decide_eq_true hj
    have hu : D (edge Q x j) ≤ j*D x := by
      by_cases hjQ : j ≤ C / D x
      · exact (state hc hx).2 j hjQ hj'
      have hpos := ((state hc hx).1.2 hg)
      exact ((state hc (show edge Q x j < Q from Nat.mod_lt _ (by omega))).1.1).trans
        ((Nat.div_lt_iff_lt_mul hpos).mp (by omega)).le
    have hlt : edge Q x j < Q := Nat.mod_lt _ (by omega)
    apply (ih hlt hw).trans
    rw [List.prod_cons]
    exact (Nat.mul_le_mul_right _ hu).trans (le_of_eq (by ring))

def isReturn (Q : ℕ) : List ℕ → Bool
  | [] => false
  | j::w => decide (2 ≤ j) && trace Q (edge Q 1 j) w

theorem word_bound (hc : check Q C D = true) {w : List ℕ} (h : isReturn Q w = true) :
    C ≤ w.prod := by
  cases w with
  | nil => contradiction
  | cons j w =>
    have hq := (info hc).1
    obtain ⟨hj,hw⟩ := Bool.and_eq_true_iff.mp h
    have hd := start hc (by decide : 1 ≤ 1) (Nat.mod_eq_of_lt hq) (of_decide_eq_true hj)
    rw [edge_mod hq (by decide : 1 ≤ 1) (show 1 ≤ j by have := of_decide_eq_true hj;omega),Nat.mod_eq_of_lt hq] at hd
    exact (cost_tail hc (show edge Q 1 j < Q from Nat.mod_lt _ (by omega)) hw).trans (Nat.mul_le_mul_right _ hd)

theorem big29 {l x : ℕ} (h : Pure l x) (hl : 27 ≤ l) : 29 < x := by
  have := FiniteCost.fifteen h (by omega)
  have := fermat h
  omega

theorem sweep29 {l x : ℕ} (h : Pure l x) (hl : 27 ≤ l) : 1181895 ∣ x-1 := by
  let S : Finset ℕ := {3,5,11,13,19,29}
  have hh : ∀ p ∈ S, p.Prime ∧ p ≤ 29 ∧ Sweep p := by
    intro p hp
    simp [S] at hp
    rcases hp with rfl|rfl|rfl|rfl|rfl|rfl <;> exact ⟨by decide,by decide,by decide +kernel⟩
  rw [show 1181895 = ∏ p ∈ S, p by decide +kernel]
  apply sweep_product S _ h.2
  intro p hp
  obtain ⟨h1,h2,h3⟩ := hh _ hp
  exact ⟨h1,h2.trans_lt (big29 h hl),by omega,h3⟩

theorem clean29 : Clean 29 1181895 := by
  apply clean_of_product {3,5,11,13,19,29} _ (by decide +kernel)
  intro p hp
  simp at hp
  omega

theorem run_bound (hc : check 1181895 C D = true) (hp : Runs n L X E)
    (hij : i < j) (hj : j ≤ n) (ha : 27 ≤ min (L i) (L j)) : C ≤ E i j := by
  have hx := hp.pure i (by omega)
  exact returns clean29 hc hp hij hj (big29 hx (by omega))
    (sweep29 hx (by omega)) (sweep29 (hp.pure j hj) (by omega))

theorem bigM (hp : Marked n L X E) (hb : 29 < X 1) (hj : j ≤ n) (hj' : 0 < j) : 29 < X j := by
  induction j with
  | zero => omega
  | succ j ih =>
    by_cases h : j=0
    · rwa [h]
    have := ih (by omega) (by omega)
    obtain ⟨hl,he⟩ := hp.link j hj
    have := Nat.le_mul_of_pos_left (X j-1) (Nat.two_pow_pos (L j))
    have := Nat.le_mul_of_pos_left (1+2^(L j)*(X j-1)) (by omega : 0 < 2 * E j (j+1))
    have := Nat.mul_le_mul_right (1+2^(L j)*(X j-1)) (show 2 ≤ 2*E j (j+1) by omega)
    omega

theorem reachM {P R : ℕ} (hc : Clean P Q) (hP : P ≤ 29) (h : check Q R D = true)
    (hp : Marked n L X E) (hb : 29 < X 1) (hij : i < j) (hj : j ≤ n)
    (hdiv : Q ∣ X i-1) : D (X j % Q) ≤ E i j := by
  induction j with
  | zero => omega
  | succ j ih =>
    obtain ⟨hd,he⟩ := hp.link j hj
    let z := 1+2^(L j)*(X j-1)
    change X (j+1) = 2*E j (j+1)*z-1 at he
    have hz : X j ≤ z := by
      unfold z
      have := Nat.le_mul_of_pos_left (X j-1) (Nat.two_pow_pos (L j)); omega
    rw [he]
    rcases (show i ≤ j by omega).eq_or_lt with rfl|hlt
    · have hq := (info h).1
      have hd' : Q ∣ z-1 := by unfold z;rw [Nat.add_sub_cancel_left];exact dvd_mul_of_dvd_right hdiv _
      have hmod : z%Q = 1 := by
        have h1 := Nat.dvd_iff_mod_eq_zero.mp hd'
        have hh := Nat.add_mod (z-1) 1 Q
        rw [Nat.sub_add_cancel (by unfold z;omega),h1,zero_add,Nat.mod_mod,Nat.mod_eq_of_lt hq] at hh
        exact hh
      exact start h (by unfold z;omega) hmod hd
    · have hgt : P < X j := hP.trans_lt (bigM hp hb (by omega) (by omega))
      have hj' := hp.pure j (by omega) (by omega)
      have hm := pure_cost hc h hgt hj'
      have ht := step h (by omega) (hc z (hj'.2 _ le_rfl) (hgt.trans_le hz)) (by omega : 1 ≤ E j (j+1))
      rw [hp.mult i j _ hlt (by omega) hj,Nat.mul_comm (E i j)]
      exact ht.trans (Nat.mul_le_mul_left _ (hm.trans (ih hlt (by omega))))

theorem mark_bound (hc : check 1181895 C D = true) (hp : Marked n L X E)
    (hb : 29 < X 1) (hij : i < j) (hj : j ≤ n) (ha : 27 ≤ min (L i) (L j)) :
    C ≤ E i j := by
  have hx : 1181895 ∣ X i-1 := by
    by_cases h : i=0
    · simp [h,hp.first]
    exact sweep29 (hp.pure _ (by omega) (by omega)) (by omega)
  have hy := sweep29 (hp.pure j (by omega) hj) (by omega)
  have hh := reachM clean29 le_rfl hc hp hb hij hj hx
  have hv := Nat.add_mod (X j-1) 1 1181895
  have := bigM hp hb hj (by omega)
  rw [Nat.sub_add_cancel (by omega),Nat.dvd_iff_mod_eq_zero.mp hy,zero_add,
    Nat.mod_mod,Nat.mod_eq_of_lt (by decide : 1 < 1181895)] at hv
  rwa [hv,(info hc).2.2] at hh

#print axioms cost_tail
#print axioms word_bound
#print axioms big29
#print axioms sweep29
#print axioms clean29
#print axioms run_bound
#print axioms bigM
#print axioms reachM
#print axioms mark_bound

end OrbitChain.Spacing.ReturnCost.Meet
