import OrbitWideGain

/- A sparse two-sided certificate for multiplicative return distances.
   Tables are untrusted. The index need not even be injective. -/
namespace OrbitChain.Spacing.ReturnCost.Meet

structure Tab where
  n : ℕ
  index : ℕ → ℕ
  row : ℕ → ℕ × ℕ × ℕ

def get (t : Tab) (A x : ℕ) : ℕ :=
  let z := t.row (t.index x % t.n)
  if z.1 = x ∧ 0 < z.2.1 then min A z.2.1 else A

variable {Q A B x y j a b : ℕ} {t u : Tab}

theorem pos (t : Tab) (h : 0 < A) (x : ℕ) : 0 < get t A x := by
  unfold get; dsimp only;split <;> omega

theorem cap (t : Tab) (A x : ℕ) : get t A x ≤ A := by
  unfold get; dsimp only;split <;> omega

theorem cheap (hn : 0 < t.n) (h : get t A x < A) :
    ∃ i < t.n, ∃ v, t.row i = (x, get t A x, v) := by
  let i := t.index x % t.n
  refine ⟨i,Nat.mod_lt _ hn,(t.row i).2.2,?_⟩
  have he : get t A x = if (t.row i).1 = x ∧ 0 < (t.row i).2.1 then min A (t.row i).2.1 else A := rfl
  split at he
  · rename_i h1
    have hh : (t.row i).2.1 ≤ A := by
      by_contra! h2
      rw [min_eq_left h2.le] at he
      omega
    rw [min_eq_right hh] at he
    exact Prod.ext h1.1 (Prod.ext he.symm rfl)
  · omega

def forward (Q A : ℕ) (t : Tab) : Bool :=
  (List.range t.n).all fun i =>
    let (x,d,v) := t.row i
    decide ((2*x*v)%Q = 1) &&
      (List.range ((A-1)/d)).all fun k =>
        let y := edge Q x (k+1)
        decide (Nat.gcd y Q = 1 → get t A y ≤ (k+1)*d)

def backward (Q B : ℕ) (u : Tab) : Bool :=
  (List.range u.n).all fun i =>
    let (y,d,_) := u.row i
    (List.range ((B-1)/d)).all fun k =>
      (List.range (2*(k+1))).all fun l =>
        let w := y+1+l*Q
        let x := w / (2*(k+1))
        decide (w % (2*(k+1)) = 0 → Nat.gcd x Q = 1 → get u B x ≤ (k+1)*d)

def middle (Q C : ℕ) (t u : Tab) : Bool :=
  (List.range t.n).all fun i =>
    let (x,d,v) := t.row i
    (List.range u.n).all fun l =>
      let (y,e,_) := u.row l
      let k := ((y+1)*v)%Q
      decide (k = 0 ∨ C ≤ k*d*e ∨ (x=1 ∧ y=1 ∧ k=1))

def Valid (Q A B : ℕ) (t u : Tab) : Prop :=
  1 < A ∧ 1 < B ∧ A*B ≤ Q ∧ 0 < t.n ∧ 0 < u.n ∧
  get t A 1 = 1 ∧ get u B 1 = 1 ∧
  forward Q A t = true ∧ backward Q B u = true ∧ middle Q (A*B) t u = true

theorem price_lt (ha : 0 < a) (hj : 1 ≤ j) (h : j*a < A) : j-1 < (A-1)/a := by
  have := (Nat.le_div_iff_mul_le ha).mpr (show j*a ≤ A-1 by omega)
  omega

theorem fw (ht : 0 < t.n) (ha : 1 < A) (h : forward Q A t = true)
    (hj : 1 ≤ j) (he : y = edge Q x j) (hy : Nat.gcd y Q = 1) :
    get t A y ≤ j * get t A x := by
  by_cases hlt : j * get t A x < A
  · have hh := Nat.le_mul_of_pos_left (get t A x) hj
    obtain ⟨i,hi,v,hv⟩ := cheap ht (hh.trans_lt hlt)
    have hc := List.all_eq_true.mp h i (List.mem_range.mpr hi)
    rw [hv] at hc
    have hk := price_lt (pos t (by omega : 0 < A) x) hj hlt
    have hz := of_decide_eq_true (List.all_eq_true.mp (Bool.and_eq_true_iff.mp hc).2 _ (List.mem_range.mpr hk))
    rw [Nat.sub_add_cancel hj,← he] at hz
    exact hz hy
  exact (cap t A y).trans (by omega)

theorem lift_eq (hq : 1 < Q) (hx : 0 < x) (hx' : x < Q)
    (hj : 1 ≤ j) (he : y = edge Q x j) :
    ∃ l < 2*j, y+1+l*Q = 2*j*x := by
  have hp := Nat.mul_pos (by omega : 0 < 2*j) hx
  have hlt := Nat.mul_lt_mul_of_pos_left hx' (show 0 < 2*j by omega)
  have he' := edge_mod hq hx hj
  rw [Nat.mod_eq_of_lt hx', ← he] at he'
  have hl := Nat.div_add_mod (2*j*x-1) Q
  rw [he',Nat.mul_comm Q] at hl
  exact ⟨(2*j*x-1)/Q,(Nat.div_lt_iff_lt_mul (by omega)).mpr (by omega),by omega⟩

theorem bw (hu : 0 < u.n) (hb : 1 < B) (h : backward Q B u = true)
    (hq : 1 < Q) (hx : 0 < x) (hx' : x < Q) (hxg : Nat.gcd x Q = 1)
    (hj : 1 ≤ j) (he : y = edge Q x j) :
    get u B x ≤ j * get u B y := by
  by_cases hlt : j * get u B y < B
  · have hh := Nat.le_mul_of_pos_left (get u B y) hj
    obtain ⟨i,hi,v,hv⟩ := cheap hu (hh.trans_lt hlt)
    have hc := List.all_eq_true.mp h i (List.mem_range.mpr hi)
    rw [hv] at hc
    have hk := price_lt (pos u (by omega : 0 < B) y) hj hlt
    have hz := List.all_eq_true.mp hc _ (List.mem_range.mpr hk)
    rw [Nat.sub_add_cancel hj] at hz
    obtain ⟨l,hl,heq⟩ := lift_eq hq hx hx' hj he
    have h1 := of_decide_eq_true (List.all_eq_true.mp hz _ (List.mem_range.mpr hl))
    rw [heq,Nat.mul_div_cancel_left _ (by omega : 0 < 2*j),Nat.mul_mod_right] at h1
    exact h1 rfl hxg
  exact (cap u B x).trans (by omega)

theorem mid (h : Valid Q A B t u) (hx : 0 < x) (hx' : x < Q)
    (hj : 1 ≤ j) (he : y = edge Q x j) (hne : ¬ (x=1 ∧ y=1 ∧ j=1))
    (hf : get t A x < A) (hr : get u B y < B) :
    A*B ≤ j * get t A x * get u B y := by
  obtain ⟨ha,hb,hq,ht,hu,_,_,hf',_,hm⟩ := h
  have hp := pos t (by omega : 0<A) x
  have hp' := pos u (by omega : 0<B) y
  by_cases hjq : j < Q
  · obtain ⟨i,hi,v,hv⟩ := cheap ht hf
    obtain ⟨l,hl,w,hw⟩ := cheap hu hr
    have hc := List.all_eq_true.mp hf' i (List.mem_range.mpr hi)
    rw [hv] at hc
    have hv' := of_decide_eq_true (Bool.and_eq_true_iff.mp hc).1
    have hm' := List.all_eq_true.mp hm i (List.mem_range.mpr hi)
    rw [hv] at hm'
    have hm'' := List.all_eq_true.mp hm' l (List.mem_range.mpr hl)
    rw [hw] at hm''
    have hp'' := of_decide_eq_true hm''
    obtain ⟨m,_,heq⟩ := lift_eq (by omega) hx hx' hj he
    have hv1 : (y+1)*v%Q = j := by
      calc
        _ = ((y+1+m*Q)*v)%Q := by
          rw [add_mul (y+1) (m*Q),show m*Q*v=m*v*Q by ring,Nat.add_mul_mod_self_right]
        _ = (j*(2*x*v))%Q := by rw [heq,show 2*j*x*v=j*(2*x*v) by ring]
        _ = j := by rw [← Nat.mul_mod_mod,hv',mul_one,Nat.mod_eq_of_lt hjq]
    rw [hv1] at hp''
    exact hp''.resolve_left (by omega) |>.resolve_right hne
  exact hq.trans ((le_of_not_gt hjq).trans
    ((Nat.le_mul_of_pos_right _ hp).trans (Nat.le_mul_of_pos_right _ hp')))

#print axioms pos
#print axioms cap
#print axioms cheap
#print axioms price_lt
#print axioms fw
#print axioms lift_eq
#print axioms bw
#print axioms mid

end OrbitChain.Spacing.ReturnCost.Meet
