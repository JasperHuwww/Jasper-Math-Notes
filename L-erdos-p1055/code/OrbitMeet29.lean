import OrbitMeetData
import OrbitMeetTransfer

namespace OrbitChain.Spacing.ReturnCost.Meet

theorem specialize_check {Q A B C : ℕ} {t u : Tab} (h : Valid Q A B t u)
    (he : A*B=C) : check Q C (pot Q A B t u) = true := by
  rw [← he]
  exact as_check h

theorem test29 : check 1181895 92160 (pot 1181895 720 128 left29 right29) = true :=
  specialize_check valid29 (by decide : 720*128 = 92160)

theorem exact29 :
    (∀ w : List ℕ, isReturn 1181895 w = true → 92160 ≤ w.prod) ∧
    ∃ w : List ℕ, isReturn 1181895 w = true ∧ w.prod = 92160 := by
  refine ⟨fun _ h => word_bound test29 h, [4,3,5,4,1,1,4,12,8],?_⟩
  decide +kernel

variable {i j n : ℕ} {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

theorem run29 (hp : Runs n L X E) (hij : i < j) (hj : j ≤ n)
    (ha : 27 ≤ min (L i) (L j)) : 92160 ≤ E i j :=
  run_bound test29 hp hij hj ha

theorem mark29 (hp : Marked n L X E) (hb : 29 < X 1) (hij : i < j) (hj : j ≤ n)
    (ha : 27 ≤ min (L i) (L j)) : 92160 ≤ E i j :=
  mark_bound test29 hp hb hij hj ha

theorem restriction29 (hp : Runs n L X E) (hij : i < j) (hj : j ≤ n)
    (hw : Nat.log 2 (E i j) ≤ 15) : min (L i) (L j) ≤ 26 := by
  by_contra! h
  have hh := run29 hp hij hj h
  have he := (Nat.lt_pow_succ_log_self (by decide : 1 < 2) (E i j)).trans_le
    (Nat.pow_le_pow_right (by decide) (by omega : Nat.log 2 (E i j)+1 ≤ 16))
  omega

#print axioms specialize_check
#print axioms test29
#print axioms exact29
#print axioms run29
#print axioms mark29
#print axioms restriction29

end OrbitChain.Spacing.ReturnCost.Meet
