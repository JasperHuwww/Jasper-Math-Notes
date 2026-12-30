import OrbitSpacing

/- Integer tower argument for blocks of small excess product.
   The final index r is unchanged as the starting vertex is advanced. -/
namespace OrbitChain.Spacing

def tower : ℕ → ℕ
  | 0 => 1
  | k+1 => 2^(tower k)

variable {A C E k x y r b v t n : ℕ}

/-- A full block stops just when its product reaches A, so the last
    factor can be arbitrarily large. A final remainder may be empty. -/
inductive Blocks (A C : ℕ) : ℕ → ℕ → ℕ → ℕ → Prop where
  | last {x e r : ℕ} (he : 1 ≤ e) (hr : r ≤ 4*C*x) : Blocks A C x e 0 r
  | step {x y d f k r : ℕ} (hd : A ≤ d) (hpos : 1 ≤ y) (hy : y ≤ x*d*2^(C*x+1))
      (rest : Blocks A C y f k r) : Blocks A C x (d*f) (k+1) r

theorem product_min (h : Blocks A C x E k r) : A^k ≤ E := by
  induction h with
  | last he _ => simpa
  | step hd _ _ _ ih =>
    rw [pow_succ']
    exact Nat.mul_le_mul hd ih

theorem square_exp (hn : 4 ≤ n) : n^2 ≤ 2^n := by
  induction n,hn using Nat.le_induction with
  | base => decide
  | succ n hn ih =>
    rw [pow_succ 2]
    nlinarith

theorem small_step (hc : 2 ≤ C) (ha : A ≤ 2^(C-1)) (hv : 1 ≤ v) :
    4*C*(v*A*2^(C*v+1)) ≤ 2^(4*C*v) := by
  have hcv := Nat.le_mul_of_pos_right C hv
  have h1 : 4*C*v ≤ 2^(2*(C*v)) := by
    have hh := Nat.lt_two_pow_self (n := 2*(C*v)-1)
    have h2 := Nat.mul_le_mul_right 2 (show 2*(C*v) ≤ 2^(2*(C*v)-1) by omega)
    rw [← pow_succ, Nat.sub_add_cancel (by omega)] at h2
    nlinarith
  rw [← Nat.mul_assoc,← Nat.mul_assoc]
  apply le_trans (Nat.mul_le_mul_right _ (Nat.mul_le_mul h1 ha))
  rw [← pow_add,← pow_add]
  exact Nat.pow_le_pow_right (by decide) (by nlinarith [show C-1+1=C by omega])

theorem scaled (h : Blocks A C x E k r) (hc : 2 ≤ C) (ha : 1 ≤ A)
    (hu : A ≤ 2^(C-1)) (hx : 1 ≤ x) (hb : x*E ≤ v*A^k)
    (ht : 4*C*v ≤ tower b) : r ≤ tower (b+k) := by
  have hxv : x ≤ v := Nat.le_of_mul_le_mul_right
    ((Nat.mul_le_mul_left x (product_min h)).trans hb) (pow_pos ha _)
  induction h generalizing v b with
  | last he hr =>
    exact hr.trans ((Nat.mul_le_mul_left _ hxv).trans ht)
  | @step x y d f k r hd hpos hy rest ih =>
    have hv : 1 ≤ v := hx.trans hxv
    have huv := Nat.pow_le_pow_right (by decide : 0 < 2)
      (Nat.succ_le_succ (Nat.mul_le_mul_left C hxv))
    have h1 : y*f ≤ v*A*2^(C*v+1)*A^k := by
      calc
        y*f ≤ x*d*2^(C*v+1)*f := Nat.mul_le_mul_right _ (hy.trans (Nat.mul_le_mul_left _ huv))
        _ = x*(d*f)*2^(C*v+1) := by ring
        _ ≤ v*A^(k+1)*2^(C*v+1) := Nat.mul_le_mul_right _ hb
        _ = _ := by rw [pow_succ];ring
    have h2 := (small_step hc hu hv).trans (Nat.pow_le_pow_right (by decide) ht)
    rw [show b+(k+1)=b+1+k by omega]
    exact ih hpos h1 (show 4*C*(v*A*2^(C*v+1)) ≤ tower (b+1) from h2)
        (Nat.le_of_mul_le_mul_right ((Nat.mul_le_mul_left y (product_min rest)).trans h1)
          (pow_pos ha _))

theorem seed (hc : 2 ≤ C) (ha : 2 ≤ A) (hs : 20*C*A ≤ tower b) (t : ℕ) :
    4*C*(5*A^(t+1)) ≤ tower (b+t) := by
  induction t with
  | zero =>
    rw [pow_one,Nat.add_zero]
    nlinarith
  | succ t ih =>
    let z := 4*C*(5*A^(t+1))
    have h1 : A ≤ A^(t+1) := Nat.le_self_pow (by omega) _
    have h2 := Nat.le_mul_of_pos_left (5*A^(t+1)) (by omega : 0 < 4*C)
    have h3 : 4 ≤ z := by unfold z;omega
    have h4 : A ≤ z := by unfold z;omega
    rw [Nat.add_succ b t,tower,pow_succ _ (t+1),
      show 4*C*(5*(A^(t+1)*A))=z*A by unfold z;ring]
    exact (Nat.mul_le_mul_left z h4).trans
      (by rw [← sq];exact (square_exp h3).trans (Nat.pow_le_pow_right (by decide) ih))

/-- The extra factor 5 allows up to two initial edges to be omitted
    before starting with an odd prime at least 5. -/
theorem tower_product (h : Blocks A C x E k r) (hc : 2 ≤ C) (ha : 2 ≤ A)
    (hu : A ≤ 2^(C-1)) (hx : 5 ≤ x) (hs : 20*C*A ≤ tower b) :
    ∃ d : ℕ, r ≤ tower (b+d) ∧ 5*A^d ≤ x*E := by
  let m := 5*A^k
  have hm : 0 < m := Nat.mul_pos (by decide) (pow_pos (by omega) _)
  have he : m ≤ x*E := Nat.mul_le_mul hx (product_min h)
  let t := Nat.log A (x*E/m)
  have hp : 1 ≤ x*E/m := (Nat.le_div_iff_mul_le hm).mpr (by simpa)
  have ht : A^t ≤ x*E/m := Nat.pow_log_le_self _ (by omega)
  have hl := (Nat.le_div_iff_mul_le hm).mp ht
  have hr : x*E/m < A^(t+1) := Nat.lt_pow_succ_log_self ha _
  have hb : x*E ≤ (5*A^(t+1))*A^k := by
    have hh := (Nat.div_lt_iff_lt_mul hm).mp hr
    unfold m at hh
    nlinarith
  refine ⟨t+k,?_,?_⟩
  · rw [← Nat.add_assoc]
    exact scaled h hc (by omega) hu (by omega) hb (seed hc ha hs t)
  · rw [pow_add]
    unfold m at hl
    nlinarith

theorem tower_top {p s : ℕ} (h : Blocks A C x E k (s+1)) (hc : 2 ≤ C)
    (ha : 2 ≤ A) (hu : A ≤ 2^(C-1)) (hx : 5 ≤ x) (hs : 20*C*A ≤ tower b)
    (hg : 2^s*(x-1)*E < 4*p) :
    ∃ d : ℕ, s+1 ≤ tower (b+d) ∧ 2^s*A^d < p := by
  obtain ⟨d,h1,h2⟩ := tower_product h hc ha hu hx hs
  have ht := Nat.mul_le_mul_right E (show 4*x ≤ 5*(x-1) by omega)
  have he : 4*A^d ≤ (x-1)*E := by nlinarith
  have := Nat.mul_le_mul_left (2^s) he
  exact ⟨d,h1,by nlinarith⟩

variable {W : ℕ}

def scale (W : ℕ) := 2^(3*W^2+2*W+3)

theorem short_segment {s z m l : ℕ} (h : Pure l z) (hx : 1 ≤ x)
    (hlen : s ≤ l+m) (hm : m ≤ 3*W^2+W)
    (hz : z ≤ x*2^m*2^W) : s ≤ scale W*x := by
  let v := 3*W^2+2*W
  have h1 := fermat h
  have h2 := Nat.pow_le_pow_right (by decide : 0 < 2) (by unfold v;omega : m+W ≤ v)
  have h3 := Nat.mul_le_mul_left x h2
  rw [pow_add,← Nat.mul_assoc] at h3
  have h4 := Nat.lt_two_pow_self (n := v)
  have h5 := Nat.le_mul_of_pos_left (2^v) hx
  have h6 : m ≤ v := by unfold v;omega
  change s ≤ 2^(v+3)*x
  rw [pow_add,Nat.mul_comm _ x,← Nat.mul_assoc]
  omega

theorem scale_conditions (hw : 1 ≤ W) :
    2 ≤ scale W ∧ 2 ≤ 2^W ∧ 2^W ≤ 2^(scale W-1) := by
  have h1 := Nat.lt_two_pow_self (n := 3*W^2+2*W+3)
  unfold scale
  refine ⟨by omega,?_,Nat.pow_le_pow_right (by decide) (by omega)⟩
  simpa using Nat.pow_le_pow_right (by decide : 0 < 2) hw

theorem seed_of_limit (h : 3*W^2+3*W+8 ≤ tower b) :
    20*scale W*2^W ≤ tower (b+1) := by
  rw [tower,scale]
  apply le_trans (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by decide : 20 ≤ 2^5)))
  rw [← pow_add,← pow_add]
  exact Nat.pow_le_pow_right (by decide) (by omega)

theorem base_five : 20*scale 144*2^144 ≤ tower 5 := by
  apply seed_of_limit (b := 4)
  decide +kernel

set_option exponentiation.threshold 65536 in
theorem base_six : 20*scale 2048*2^2048 ≤ tower 6 := by
  refine seed_of_limit (b := 5) ?_
  have ht : 24 ≤ tower 4 := by decide +kernel
  change _ ≤ 2^(tower 4)
  exact (show 3*2048^2+3*2048+8 ≤ 2^24 by decide).trans
    (Nat.pow_le_pow_right (by decide) (by omega))

#print axioms product_min
#print axioms square_exp
#print axioms small_step
#print axioms scaled
#print axioms seed
#print axioms tower_product
#print axioms tower_top
#print axioms short_segment
#print axioms scale_conditions
#print axioms seed_of_limit
#print axioms base_five
#print axioms base_six

end OrbitChain.Spacing
