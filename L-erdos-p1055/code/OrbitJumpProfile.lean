import OrbitJumpPowers
import OrbitLongSeven

/- Exact cost and local restrictions for arbitrary genuine misses. -/
namespace OrbitChain.Spacing.JumpProfile
open OrbitChain.Contact OrbitChain.Contact.SingleJump
open OrbitChain.Spacing.Density

variable {a c x y d z l s m b P A n i k : ℕ} {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

/-- An upward chain contained in a genuine miss determines the entire
    product, including the common factor of the original orbit. -/
theorem exact_budget (hu : Up b y s d) (hp : A < P) (hb : P < b)
    (hy : y = (P*b-A)/Nat.gcd P A) : Nat.gcd P A * (2^s*d) = P := by
  let g := Nat.gcd P A
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ (by omega)
  have he : g*y = P*b-A := by
    rw [hy]
    exact Nat.mul_div_cancel' (Nat.dvd_sub (dvd_mul_of_dvd_left (Nat.gcd_dvd_left P A) _)
      (Nat.gcd_dvd_right P A))
  have hl := Nat.le_mul_of_pos_right P (by omega : 0 < b)
  have he' : P*b = g*y+A := by omega
  obtain ⟨_,_,_,_,_,_,h1,h2⟩ := basic hu
  have lower : (g*(2^s*d))*(b-1) < P*b := by
    rw [Nat.mul_assoc g, Nat.mul_right_comm (2^s)]
    exact (Nat.mul_le_mul_left g h2).trans_lt
      ((Nat.mul_lt_mul_of_pos_left (by omega : y-1 < y) hg).trans_le (by omega))
  have upper : P*(b-1) < (g*(2^s*d))*b := by
    rw [Nat.mul_sub,Nat.mul_one,show g*(2^s*d)*b = g*(b*d*2^s) by ac_rfl]
    exact (show P*b-P < g*y by omega).trans_le (Nat.mul_le_mul_left g h1)
  change g*(2^s*d) = P
  apply le_antisymm
  · by_contra! h
    have := Nat.mul_le_mul_right (b-1) (show P+1 ≤ g*(2^s*d) by omega)
    rw [Nat.add_mul,one_mul,Nat.mul_sub,Nat.mul_one] at this
    omega
  by_contra! h
  have := Nat.mul_le_mul_right b (show g*(2^s*d)+1 ≤ P by omega)
  rw [Nat.add_mul,one_mul] at this
  rw [Nat.mul_sub,Nat.mul_one] at upper
  omega

theorem pack (hm : 2 ≤ m) (h : Uncovered (2^m) (2^m) s b P A) :
    ∃ (n : ℕ) (L X : ℕ → ℕ) (E : ℕ → ℕ → ℕ), Runs n L X E ∧
      E 0 0 = 1 ∧ X 0 = b ∧ s = n + totals L n ∧
      Nat.gcd P A * (2^s*E 0 n) = P ∧
      ∀ i ≤ n, ∀ j ≤ L i, 2^m < 1+2^j*(X i-1) ∧ 1+2^j*(X i-1) < (2^m)^2 := by
  obtain ⟨_,hs,ha,hend,hcard,_,hnest,_,hp,hb,hb',htop,hmiss⟩ := h
  obtain ⟨u,a,hu0,hub,hu,hw,_⟩ := chain_of_miss_at (by omega) hs ha hp hb hb' htop
    hend hcard (fun x hx y hy hxy => (hnest _ hx _ hy hxy).1) hmiss
  have hd : Global.Descent u s := by
    refine ⟨fun i hi => (hu i hi).2.2,?_⟩
    intro i hi
    obtain ⟨_,h1,h2⟩ := hw i hi
    rw [h2]
    exact ⟨dvd_mul_left _ _,Nat.mul_le_mul_right _ h1⟩
  have h4 := Nat.pow_le_pow_right (by decide : 0 < 2) hm
  obtain ⟨e,he⟩ := to_up hd (fun i hi => by have := (hu i hi).1;omega)
  rw [hub] at he
  obtain ⟨n,L,X,E,hr,h0,he',hx,hs',hl⟩ := ReturnCost.Flank.Plans.pack_range he
  have hpb := ((Nat.le_mul_of_pos_left P (Nat.two_pow_pos s)).trans_lt hs).trans hb
  refine ⟨n,L,X,E,hr,h0,hx,hs',he'.symm ▸ exact_budget he ha hpb hu0,?_⟩
  intro i hi j hj
  exact ⟨hb.trans_le (hl i hi j hj).1,(hl i hi j hj).2.trans_lt (hu 0 (Nat.zero_le _)).2.1⟩

theorem local_test (hx : x=1 ∨ Pure a x) (hy : Pure c y) (hd : 2 ≤ 2^z)
    (he : y = 2*2^z*(1+2^a*(x-1))-1) (ha : l ≤ a) (hc : l ≤ c) :
    Simultaneous (l+1) (2^z) a := by
  apply (dyadic _ _ _).mpr
  intro p hp ho hl hf
  have h1 : p ∣ x-1 := by
    rcases hx with rfl|hx
    · simp
    exact sweep_dvd hp.one_lt (by have := fermat hx;omega) hf (by omega) hx.2
  have h2 := sweep_dvd hp.one_lt (show p < y by have := fermat hy;omega)
    hf (by omega : p ≤ c+2) hy.2
  have h3 : Across (1+2^a*(x-1)) 1 (2^z) y := by rw [he];exact Across.start hd
  obtain ⟨r,_,_,hr,hdv⟩ := Spacing.jump (by omega) h3
    (by simpa using dvd_mul_of_dvd_right h1 (2^a) : p ∣ 1+2^a*(x-1)-1) h2
  rw [hr rfl] at hdv
  exact (hp.dvd_mul.mp hdv).resolve_left (fun h => ho.not_ge (Nat.le_of_dvd (by decide) h))

/-- Admissible lower bounds on the exponent of an isolated dyadic jump. -/
def Price (f : ℕ → ℕ) : Prop :=
  ∀ a c z : ℕ, 1 ≤ z → Simultaneous (min a c + 1) (2^z) a → f (min a c) ≤ z

def finitePrice (l : ℕ) := if 466 ≤ l then largePeriod else 1
def powerPrice (k N l : ℕ) := if N ≤ l then l^k+1 else 1

theorem finite_valid : Price finitePrice := by
  intro a c z hz h
  unfold finitePrice
  split
  · have hh : Simultaneous 467 (2^z) a := by
      obtain ⟨t,ht⟩ := h
      exact ⟨t,fun p hp he => ht p hp (by omega)⟩
    have hd := forced_period hh largeCheck.1
    rw [largeCheck.2] at hd
    exact Nat.le_of_dvd hz hd
  exact hz

theorem powers_valid (hr : Rate (13/7)) (k : ℕ) : ∃ N, Price (powerPrice k N) := by
  obtain ⟨N,hN⟩ := projected_powers hr k
  refine ⟨N,?_⟩
  intro a c z hz h
  unfold powerPrice
  split
  · rename_i hmin
    apply hN _ hmin a c (min a c+1) z hz (min_le_left _ _) (min_le_right _ _) le_rfl
    exact (projects_iff _ _ _ _).mpr ((window_iff (by omega) (by omega)).mpr h)
  exact hz

def toll (f : ℕ → ℕ) (l d : ℕ) : ℕ :=
  if d = 2^Nat.log 2 d then f l else 0

def charges (f : ℕ → ℕ) (L : ℕ → ℕ) (E : ℕ → ℕ → ℕ) (n : ℕ) :=
  ∑ i ∈ Finset.range n, toll f (min (L i) (L (i+1))) (E i (i+1))

variable {f : ℕ → ℕ}

theorem single (hf : Price f) (hx : x=1 ∨ Pure a x) (hy : Pure c y) (hd : 2 ≤ d)
    (he : y = 2*d*(1+2^a*(x-1))-1) : 2^toll f (min a c) d ∣ d := by
  unfold toll
  split
  · rename_i heq
    have hpos : 1 ≤ Nat.log 2 d := Nat.le_log_of_pow_le (by decide) hd
    have h := local_test hx hy (hd.trans heq.le) (by rw [← heq,he])
      (min_le_left _ _) (min_le_right _ _)
    exact heq.symm ▸ pow_dvd_pow 2 (hf a c _ hpos h)
  simp

theorem path (hf : Price f) (hr : Runs n L X E) (h0 : E 0 0 = 1) :
    2^charges f L E n ∣ E 0 n := by
  suffices hh : ∀ i ≤ n, 2^charges f L E i ∣ E 0 i from hh n le_rfl
  intro i hi
  induction i with
  | zero => simp [charges]
  | succ i ih =>
    obtain ⟨hd,he⟩ := hr.link i hi
    have hh := single hf (Or.inr (hr.pure i (by omega))) (hr.pure _ hi) hd he
    have ht : E 0 (i+1) = E 0 i * E i (i+1) := by
      by_cases h : i=0
      · simp [h,h0]
      exact hr.mult _ _ _ (by omega) (by omega) hi
    rw [ht,charges,Finset.sum_range_succ,pow_add]
    exact mul_dvd_mul (ih (by omega)) hh

theorem all_dyadic (hr : Runs n L X E) (h : E 0 n ∣ 2^z) (f : ℕ → ℕ) :
    charges f L E n = ∑ i ∈ Finset.range n, f (min (L i) (L (i+1))) := by
  apply Finset.sum_congr rfl
  intro i hi
  have hin := Finset.mem_range.mp hi
  have h1 : E i (i+1) ∣ E 0 (i+1) := by
    by_cases h : i=0
    · simp [h]
    rw [hr.mult 0 i _ (by omega) (by omega) hin]
    exact dvd_mul_left _ _
  have h2 : E 0 (i+1) ∣ E 0 n := by
    rcases (show i+1 ≤ n by omega).eq_or_lt with he|hlt
    · rw [he]
    rw [hr.mult 0 (i+1) _ (by omega) hlt le_rfl]
    exact dvd_mul_right _ _
  obtain ⟨j,_,hj⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp (h1.trans (h2.trans h))
  simp [toll,hj,Nat.log_pow]

/-- The budget is simultaneous in all prices. Even for a mixed word
    the dyadic edges consume bits of P/gcd(P,A). -/
theorem miss (hm : 2 ≤ m) (h : Uncovered (2^m) (2^m) s b P A) :
    ∃ (n : ℕ) (L X : ℕ → ℕ) (E : ℕ → ℕ → ℕ), Runs n L X E ∧
      X 0 = b ∧ s = n + totals L n ∧ Nat.gcd P A * (2^s*E 0 n) = P ∧
      ∀ f, Price f →
        Nat.gcd P A * 2^(s+charges f L E n) ∣ P ∧ 2*s+charges f L E n < m := by
  obtain ⟨n,L,X,E,hr,h0,hx,hs,he,_⟩ := pack hm h
  refine ⟨n,L,X,E,hr,hx,hs,he,?_⟩
  intro f hf
  have hd : 2^(s+charges f L E n) ∣ 2^s*E 0 n := by
    rw [pow_add]
    exact mul_dvd_mul (dvd_refl _) (path hf hr h0)
  have hc : Nat.gcd P A * 2^(s+charges f L E n) ∣ P :=
    (mul_dvd_mul (dvd_refl _) hd).trans (dvd_of_eq he)
  have hp := (Nat.two_pow_pos s).trans_le h.1
  have hu := Nat.le_of_dvd hp ((dvd_mul_left _ _).trans hc)
  refine ⟨hc,?_⟩
  apply (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp
  rw [show 2*s+charges f L E n = s+(s+charges f L E n) by omega,pow_add]
  exact (Nat.mul_le_mul_left _ hu).trans_lt h.2.1

theorem dyadic_miss (hm : 2 ≤ m) (h : Uncovered (2^m) (2^m) s b (2^z) A) :
    ∃ (n : ℕ) (L X : ℕ → ℕ) (E : ℕ → ℕ → ℕ), Runs n L X E ∧
      X 0 = b ∧ s = n + totals L n ∧ Nat.gcd (2^z) A * (2^s*E 0 n) = 2^z ∧
      ∀ f, Price f →
        s+(∑ i ∈ Finset.range n, f (min (L i) (L (i+1)))) ≤ z := by
  obtain ⟨n,L,X,E,hr,hx,hs,he,hf⟩ := miss hm h
  refine ⟨n,L,X,E,hr,hx,hs,he,?_⟩
  intro f hf'
  have hd : E 0 n ∣ 2^z :=
    (dvd_mul_left (E 0 n) (2^s)).trans ((dvd_mul_left _ _).trans (dvd_of_eq he))
  rw [← all_dyadic hr hd f]
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    (Nat.le_of_dvd (Nat.two_pow_pos z) ((dvd_mul_left _ _).trans (hf f hf').1))

theorem moments_of_source (h : Artin.Source) (k : ℕ) :
    ∃ N : ℕ, ∀ {m s b P A : ℕ}, 2 ≤ m → Uncovered (2^m) (2^m) s b P A →
    ∃ (n : ℕ) (L X : ℕ → ℕ) (E : ℕ → ℕ → ℕ), Runs n L X E ∧
      X 0 = b ∧ s = n + totals L n ∧ Nat.gcd P A * (2^s*E 0 n) = P ∧
      2*s+charges (powerPrice k N) L E n < m := by
  obtain ⟨N,hN⟩ := powers_valid (Artin.rate_of_source h) k
  refine ⟨N,?_⟩
  intro m s b P A hm hu
  obtain ⟨n,L,X,E,hr,hx,hs,he,hf⟩ := miss hm hu
  exact ⟨n,L,X,E,hr,hx,hs,he,(hf _ hN).2⟩

#print axioms exact_budget
#print axioms pack
#print axioms local_test
#print axioms finite_valid
#print axioms powers_valid
#print axioms single
#print axioms path
#print axioms all_dyadic
#print axioms miss
#print axioms dyadic_miss
#print axioms moments_of_source

end OrbitChain.Spacing.JumpProfile
