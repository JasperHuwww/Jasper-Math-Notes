import OrbitCompanions

/- Dyadic shifts for a terminal odd part just above three times the length. -/
namespace OrbitChain.Window
variable {t a d n k : ℕ}

/-- The normalized shift is 8/d, with d a power of two. -/
def Choice (t a d : ℕ) : Prop :=
  d ≤ 32*t ∧ a*d ≤ t*d+32*t ∧ t*d ≤ a*d+32*t ∧
  ((Even a ∧ 3*(t*d) < 3*(a*d)+16*a ∧ 3*(a*d)+16*a < 3*(t*d)+2*d) ∨
   (Odd a ∧ 16 ≤ d ∧ 3*(t*d)+16*a < 3*(a*d) ∧ 3*(a*d) < 3*(t*d)+16*a+2*d))

def HasChoice (t : ℕ) : Prop := ∃ a j : ℕ, Choice t a (2^j)

theorem choice_three (ht : t%4 = 3) : HasChoice t := by
  refine ⟨(3*t+1)/2,4,?_⟩
  change Choice t ((3*t+1)/2) 16
  refine ⟨by omega,by omega,by omega,Or.inr ⟨?_,by omega,by omega,by omega⟩⟩
  rw [Nat.odd_iff]; omega

theorem choice_square (hn : 2 ≤ k) (ht : t = 3*2^(k+k)+1) : HasChoice t := by
  let D := 2^(k+1)
  have hd : 8 ≤ D := Nat.pow_le_pow_right (by decide : 0 < 2) (show 3 ≤ k+1 by omega)
  have he : 2 ∣ D := Nat.pow_dvd_pow 2 (show 1 ≤ k+1 by omega)
  have heq : 4*t = 3*D^2+4 := by
    unfold D
    rw [ht,pow_add,pow_succ]; ring
  have hh : t%2 = 1 := by
    have := Nat.pow_dvd_pow 2 (show 1 ≤ k+k by omega)
    rw [ht]; omega
  refine ⟨t+D+2,(k+1)+2,?_⟩
  rw [pow_add 2 (k+1) 2]
  change Choice t (t+D+2) (D*4)
  have hs : 8*D ≤ D^2 := by nlinarith only [hd]
  refine ⟨?_,?_,?_,Or.inr ⟨?_,?_,?_,?_⟩⟩
  · omega
  · nlinarith only [hs,heq,hd]
  · nlinarith
  · rw [Nat.odd_iff]; omega
  · omega
  · nlinarith only [heq,hd]
  · nlinarith only [heq,hd]

theorem choice_twice (hn : 2 ≤ k) (ht : t = 3*2^(k+k+1)+1) : HasChoice t := by
  let D := 2^(k+1)
  have hd : 8 ≤ D := Nat.pow_le_pow_right (by decide : 0 < 2) (show 3 ≤ k+1 by omega)
  have he : 2 ∣ D := Nat.pow_dvd_pow 2 (show 1 ≤ k+1 by omega)
  have heq : 2*t = 3*D^2+2 := by
    unfold D
    rw [ht,pow_succ,pow_add,pow_succ]; ring
  have hh : t%2 = 1 := by rw [ht,pow_succ]; omega
  have hs : 8*D ≤ D^2 := by nlinarith only [hd]
  let a := t+1-D
  have ha : a+D = t+1 := by unfold a; omega
  have hm := congrArg (fun z => z*D) ha
  refine ⟨a,(k+1)+3,?_⟩
  rw [pow_add 2 (k+1) 3]
  change Choice t a (D*8)
  refine ⟨?_,?_,?_,Or.inl ⟨?_,?_,?_⟩⟩
  · omega
  · nlinarith only [hs,heq,hd,hm]
  · nlinarith only [hs,heq,hd,hm]
  · rw [Nat.even_iff]; omega
  · nlinarith only [heq,ha,hm,hd]
  · nlinarith only [heq,ha,hm,hd]

theorem choice_endpoint (hk : 1 ≤ k) (ht : t = 3*2^k+1) : HasChoice t := by
  by_cases h : k < 4
  · interval_cases k
    · exact choice_three (by omega)
    · rw [ht]; exact ⟨10,4,by unfold Choice; rw [Nat.even_iff,Nat.odd_iff]; decide⟩
    · rw [ht]; exact ⟨4,0,by unfold Choice; rw [Nat.even_iff,Nat.odd_iff]; decide⟩
  rcases Nat.even_or_odd k with ⟨j,hj⟩|⟨j,hj⟩
  · exact choice_square (k := j) (by omega) (by rw [ht,hj])
  · exact choice_twice (k := j) (by omega) (by rw [ht,show k=j+j+1 by omega])

theorem choices (ht : 3 ≤ t) (ho : Odd t) : HasChoice t := by
  have hh := Nat.odd_iff.mp ho
  have hex : ∃ k : ℕ, t-1 < 3*2^k := by
    refine ⟨t,?_⟩
    have := Nat.lt_two_pow_self (n := t)
    omega
  let k := Nat.find hex
  have hu : t-1 < 3*2^k := Nat.find_spec hex
  by_cases hk : k ≤ 1
  · have := Nat.pow_le_pow_right (by decide : 0 < 2) hk
    have ht' : t = 3 ∨ t = 5 := by omega
    rcases ht' with rfl|rfl
    · exact choice_three rfl
    · exact ⟨4,4,by unfold Choice; rw [Nat.even_iff,Nat.odd_iff]; decide⟩
  let n := 2^k
  have hn : 4 ∣ n := Nat.pow_dvd_pow 2 (show 2 ≤ k by omega)
  have hl := Nat.find_min hex (show k-1 < k by omega)
  have heq : n = 2^(k-1)*2 := by unfold n; rw [← pow_succ,Nat.sub_add_cancel (by omega)]
  change t-1 < 3*n at hu
  by_cases h : 2*(t-1) = 3*n
  · exact choice_endpoint (k := k-1) (by omega) (by omega)
  by_cases h' : 2*(t-1) < 5*n
  · refine ⟨t-1,k+3,?_⟩
    rw [pow_add]
    change Choice t (t-1) (n*8)
    have hmul : (t-1)*(n*8)+n*8 = t*(n*8) := by
      rw [← Nat.succ_mul,show (t-1).succ=t by omega]
    refine ⟨by omega,by omega,by omega,Or.inl ⟨?_,by omega,by omega⟩⟩
    rw [Nat.even_iff]; omega
  by_cases h'' : t+2 < 3*n
  · refine ⟨t+2,k+3,?_⟩
    rw [pow_add]
    change Choice t (t+2) (n*8)
    have hmul : (t+2)*(n*8) = t*(n*8)+16*n := by ring
    refine ⟨by omega,by omega,by omega,Or.inr ⟨?_,by omega,by omega,by omega⟩⟩
    rw [Nat.odd_iff]; omega
  exact choice_three (by omega)

#print axioms choices

variable {x u E r L v y : ℕ}

theorem scaled_error {A B : ℕ} (h1 : A ≤ B+32*t) (h2 : B ≤ A+32*t)
    (hu : 2*u ≤ 3*x+3*E) (hu' : 3*x ≤ 2*u+3*E) :
    2*A*u+3*B*x ≤ 2*B*u+3*A*x+96*t*E := by
  rcases le_total A B with h|h
  · obtain ⟨c,hc⟩ := Nat.exists_eq_add_of_le h
    subst B
    have := Nat.mul_le_mul_right E (show c ≤ 32*t by omega)
    nlinarith only [this,Nat.mul_le_mul_left c hu']
  · obtain ⟨c,hc⟩ := Nat.exists_eq_add_of_le h
    subst A
    have := Nat.mul_le_mul_right E (show c ≤ 32*t by omega)
    nlinarith only [this,Nat.mul_le_mul_left c hu]

theorem scaled_slot {l h : ℕ} (hc : Choice t a d) (hd : 0 < d)
    (hu : 2*u ≤ 3*x+3*E) (hu' : 3*x ≤ 2*u+3*E)
    (hx : 1024*t*E ≤ x) (hx' : x ≤ L+E)
    (hv : v = t*u+r) (hr : r ≤ E)
    (hlo : 3*(t*d)*x+2*d*h+x ≤ 3*(a*d)*x+2*d*l)
    (hhi : 3*(a*d)*x+2*d*l+x ≤ 3*(t*d)*x+2*d*h+2*d*x) :
    v+E+h ≤ a*u+l ∧ a*u+l ≤ v+L+h := by
  have he := scaled_error hc.2.1 hc.2.2.1 hu hu'
  have he' := scaled_error hc.2.2.1 hc.2.1 hu hu'
  have hdE := Nat.mul_le_mul_right E hc.1
  have hdr := Nat.mul_le_mul_left d hr
  have hdx := Nat.mul_le_mul_left d hx'
  rw [hv]
  constructor
  · apply Nat.le_of_mul_le_mul_left _ (show 0 < 2*d by omega)
    nlinarith only [hlo,he',hdE,hdr,hx]
  · apply Nat.le_of_mul_le_mul_left _ (show 0 < 2*d by omega)
    nlinarith only [hhi,he,hdE,hdx,hx,Nat.zero_le (d*r)]

theorem effective_slot (hc : Choice t a d) (hd : 0 < d) (hy : d*y = 8*x)
    (hu : 2*u ≤ 3*x+3*E) (hu' : 3*x ≤ 2*u+3*E)
    (hx : 1024*t*E ≤ x) (hx' : x ≤ L+E)
    (hv : v = t*u+r) (hr : r ≤ E) :
    (Even a ∧ v+E ≤ a*(u+y) ∧ a*(u+y) ≤ v+L) ∨
    (Odd a ∧ 2*y ≤ x ∧ v+E+a*y ≤ a*u ∧ a*u ≤ v+L+a*y) := by
  have he := congrArg (fun z => 2*a*z) hy
  rcases hc.2.2.2 with ⟨ha,hlo,hhi⟩|⟨ha,hd',hlo,hhi⟩
  · left
    refine ⟨ha,?_⟩
    rw [Nat.mul_add]
    apply scaled_slot (l := a*y) (h := 0) hc hd hu hu' hx hx' hv hr
    · nlinarith only [he,Nat.mul_le_mul_right x hlo]
    · nlinarith only [he,Nat.mul_le_mul_right x hhi]
  · right
    have := Nat.mul_le_mul_right y hd'
    refine ⟨ha,by omega,?_⟩
    apply scaled_slot (l := 0) (h := a*y) hc hd hu hu' hx hx' hv hr
    · nlinarith only [he,Nat.mul_le_mul_right x hlo]
    · nlinarith only [he,Nat.mul_le_mul_right x hhi]

#print axioms effective_slot
end OrbitChain.Window
