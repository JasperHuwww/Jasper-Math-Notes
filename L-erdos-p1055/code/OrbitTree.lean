import OrbitGlobal

/- A completely additive reformulation of the unrestricted path problem. -/
namespace OrbitChain.Tree
open OrbitChain.Global

variable {m n p q s K i : ℕ} {u : ℕ → ℕ}

def weight (n : ℕ) : ℕ :=
  if _h : 2 < n then Nat.log 2 n +
    (((n+1)/2).primeFactorsList.attach.map (fun q => weight q.val)).sum
  else 0
termination_by n
decreasing_by
  have hh := Nat.le_of_dvd (show 0 < (n+1)/2 by omega) (Nat.dvd_of_mem_primeFactorsList q.property)
  omega

def cost (n : ℕ) : ℕ := (n.primeFactorsList.map weight).sum

theorem cost_prime (hp : p.Prime) : cost p = weight p := by
  simp [cost,Nat.primeFactorsList_prime hp]

theorem cost_mul (hm : 0 < m) (hn : 0 < n) :
    cost (m*n) = cost m + cost n := by
  simpa [cost] using ((Nat.perm_primeFactorsList_mul hm.ne' hn.ne').map weight).sum_eq

@[simp] theorem cost_two : cost 2 = 0 := by
  rw [cost_prime Nat.prime_two,weight]
  simp

theorem recursion (hp : p.Prime) (hl : 2 < p) :
    cost p = Nat.log 2 p + cost ((p+1)/2) := by
  rw [cost_prime hp,weight,dite_eq_left hl]
  simp [cost]


theorem difference (hp : p.Prime) (hl : 2 < p) :
    cost p = Nat.log 2 p + cost (p+1) := by
  have hd : 2 ∣ p+1 := by have := hp.eq_two_or_odd; omega
  have he := cost_mul (by decide : 0 < 2) (by omega : 0 < (p+1)/2)
  rw [Nat.mul_div_cancel' hd,cost_two,zero_add] at he
  rw [he,recursion hp hl]

theorem cost_dvd (hn : 0 < n) (hd : m ∣ n) : cost m ≤ cost n := by
  obtain ⟨k,rfl⟩ := hd
  have hk := Nat.pos_of_mul_pos_left hn
  have hm := Nat.pos_of_mul_pos_right hn
  rw [cost_mul hm hk]
  omega

theorem log_prod (hm : 0 < m) (hn : 0 < n) :
    Nat.log 2 m + Nat.log 2 n ≤ Nat.log 2 (m*n) := by
  apply Nat.le_log_of_pow_le (by decide)
  rw [pow_add]
  exact Nat.mul_le_mul (Nat.pow_log_le_self _ hm.ne') (Nat.pow_log_le_self _ hn.ne')

theorem average (l : List ℕ) (hl : ∀ p : ℕ, p ∈ l → 0 < p ∧ weight p ≤ s * Nat.log 2 p) : (l.map weight).sum ≤ s * Nat.log 2 l.prod := by
  induction l with
  | nil => simp
  | cons p t ih =>
    obtain ⟨hp,hcost⟩ := hl p (by simp)
    have ht (q : ℕ) (hq : q ∈ t) := hl q (by simp [hq])
    have ht0 : 0 < t.prod := Nat.pos_of_ne_zero (by
      intro hz
      have hh := List.prod_eq_zero_iff.mp hz
      exact (lt_irrefl 0) (ht 0 hh).1)
    have h := Nat.mul_le_mul_left s (log_prod hp ht0)
    rw [Nat.mul_add] at h
    simpa only [List.map_cons,List.sum_cons,List.prod_cons] using
      (Nat.add_le_add hcost (ih ht)).trans h

theorem high_factor (hn : 0 < n) (hh : s * Nat.log 2 n < cost n) :
    ∃ p : ℕ, p.Prime ∧ p ∣ n ∧ s * Nat.log 2 p < cost p := by
  by_contra! h
  have h1 := average (s := s) n.primeFactorsList (by
    intro p hp
    have hh := Nat.prime_of_mem_primeFactorsList hp
    exact ⟨hh.pos,by rw [← cost_prime hh];exact h p hh (Nat.dvd_of_mem_primeFactorsList hp)⟩)
  rw [Nat.prod_primeFactorsList hn.ne'] at h1
  exact hh.not_ge h1

theorem extract (hp : p.Prime) (hh : s * Nat.log 2 p < cost p) :
    ∃ u : ℕ → ℕ, u 0 = p ∧ Descent u s := by
  induction s generalizing p with
  | zero => exact ⟨fun _ => p,rfl,(fun _ _ => hp),by simp⟩
  | succ s ih =>
    have hl : 2 < p := by
      have := hp.two_le
      by_contra! hn
      rw [show p=2 by omega,cost_two] at hh
      omega
    rw [recursion hp hl,Nat.succ_mul] at hh
    have hlt : (p+1)/2 ≤ p := by omega
    have hh' : s * Nat.log 2 ((p+1)/2) < cost ((p+1)/2) :=
      lt_of_le_of_lt (Nat.mul_le_mul_left s (Nat.log_mono_right hlt)) (by omega)
    obtain ⟨q,hq,hd,hcost⟩ := high_factor (by omega) hh'
    obtain ⟨u,hu,hu'⟩ := ih hq hcost
    let v := fun i => match i with
      | 0 => p
      | j+1 => u j
    refine ⟨v,rfl,?_,?_⟩
    · intro i hi
      cases i with
      | zero => exact hp
      | succ i => exact hu'.1 i (by omega)
    · intro i hi
      cases i with
      | zero =>
        change u 0 ∣ p+1 ∧ 2*u 0 ≤ p+1
        rw [hu]
        have h2 : 2 ∣ p+1 := by have := hp.eq_two_or_odd; omega
        have := Nat.le_of_dvd (show 0 < (p+1)/2 by omega) hd
        exact ⟨hd.trans (Nat.div_dvd_of_dvd h2),by omega⟩
      | succ i => exact hu'.2 i (by omega)

theorem upper_chain (hn : 0 < n) (hh : s * Nat.log 2 n < cost n) :
    ∃ u : ℕ → ℕ, Descent u s ∧ u 0 ≤ n := by
  obtain ⟨p,hp,hd,hcost⟩ := high_factor hn hh
  obtain ⟨u,hu,hu'⟩ := extract hp hcost
  exact ⟨u,hu',hu ▸ Nat.le_of_dvd hn hd⟩

theorem lower_chain (hu : Descent u s) : s*(s+1) ≤ 2*cost (u 0) := by
  induction s generalizing u with
  | zero => simp
  | succ s ih =>
    have ht : Descent (fun i => u (i+1)) s := by
      exact ⟨fun i hi => hu.1 _ (by omega),fun i hi => hu.2 (i+1) (by omega)⟩
    have hq := ih ht
    have hs := size hu (i := 0) (Nat.zero_le _)
    rw [Nat.sub_zero] at hs
    have hlog := Nat.le_log_of_pow_le (by decide : 1 < 2) (Nat.le_of_succ_le hs)
    have h2 := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : 1 ≤ s+1)
    have hodd : 2 < u 0 := by omega
    have he := difference (hu.1 0 (Nat.zero_le _)) hodd
    have hd := cost_dvd (Nat.succ_pos _) (hu.2 0 (by omega)).1
    change s*(s+1) ≤ 2*cost (u 1) at hq
    nlinarith

/-- A uniform maximum up to a binary cutoff. -/
def Subquadratic : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∃ M : ℕ, ∀ m ≥ M, ∀ n : ℕ, 0 < n → n < 2^m →
    K * cost n ≤ m^2

theorem orbit_cover_iff_subquadratic : OrbitCover ↔ Subquadratic := by
  rw [orbit_cover_iff_growth]
  constructor
  · intro hg K hk
    obtain ⟨N,hN⟩ := hg (2*K) (by omega)
    refine ⟨K*(N+1),?_⟩
    intro m hm n hn hnm
    let s := m/K
    have hs : N+1 ≤ s := (Nat.le_div_iff_mul_le hk).mpr (by rwa [Nat.mul_comm])
    have hh : cost n ≤ s * Nat.log 2 n := by
      by_contra! ht
      obtain ⟨u,hu,hl⟩ := upper_chain hn ht
      have hpow := hN s (by omega) u hu
      have hms : m < (s+1)*K := (Nat.div_lt_iff_lt_mul hk).mp (Nat.lt_succ_self _)
      have h1 := Nat.le_mul_of_pos_right K (show 0 < s by omega)
      have h2 : m ≤ 2*K*s := by nlinarith
      exact hnm.not_ge ((Nat.pow_le_pow_right (by decide : 0 < 2) h2).trans (hpow.trans hl))
    have hlog := Nat.log_lt_of_lt_pow hn.ne' hnm
    have hl : K*s ≤ m := Nat.mul_div_le _ _
    rw [sq]
    exact (Nat.mul_le_mul_left K hh).trans (by
      rw [← Nat.mul_assoc]
      exact Nat.mul_le_mul hl hlog.le)
  · intro hc k hk
    obtain ⟨N,hN⟩ := hc (2*k^2) (Nat.mul_pos (by decide) (pow_pos hk _))
    refine ⟨max N 1,?_⟩
    intro s hs u hu
    by_contra! ht
    have h1 := Nat.le_mul_of_pos_left s hk
    have hh := hN (k*s) (by omega) _ (hu.1 0 (Nat.zero_le _)).pos ht
    have hl := Nat.mul_le_mul_left (k^2) (lower_chain hu)
    have hpos : 0 < k^2*s := Nat.mul_pos (pow_pos hk _) (by omega)
    nlinarith only [hl,hh,hpos]

@[simp] theorem cost_one : cost 1 = 0 := by simp [cost]

theorem cost_two_pow (m : ℕ) : cost (2^m) = 0 := by
  induction m with
  | zero => simp
  | succ m ih => rw [pow_succ,cost_mul (Nat.two_pow_pos _) (by decide),ih,cost_two]

theorem universal (hn : 0 < n) :
    2*cost n ≤ Nat.log 2 n * (Nat.log 2 n+1) := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    by_cases h1 : n = 1
    · simp [h1]
    by_cases h2 : n = 2
    · simp [h2]
    have hn' : 2 < n := by omega
    by_cases hp : n.Prime
    · let m := Nat.log 2 n
      have hh := Nat.lt_pow_succ_log_self (by decide : 1 < 2) n
      rw [pow_succ] at hh
      have hm : (n+1)/2 ≤ 2^m := by unfold m; omega
      change 2*cost n ≤ m*(m+1)
      rw [recursion hp hn']
      change 2*(m + cost ((n+1)/2)) ≤ _
      rcases hm.eq_or_lt with he|hl
      · rw [he,cost_two_pow]
        have h1 : 1 ≤ m := Nat.le_log_of_pow_le (by decide) (by simp; omega)
        nlinarith
      have hl' := Nat.log_lt_of_lt_pow (by omega : (n+1)/2 ≠ 0) hl
      have hi := ih ((n+1)/2) (by omega) (by omega)
      have := Nat.mul_le_mul hl'.le hl'
      nlinarith
    · let p := n.minFac
      have hpr : p.Prime := Nat.minFac_prime h1
      have hd : p ∣ n := Nat.minFac_dvd _
      have hpn := Nat.le_of_dvd hn hd
      have hl : p < n := lt_of_le_of_ne hpn (by rintro h; exact hp (h ▸ hpr))
      obtain ⟨k,hk⟩ := hd
      have hk0 : 0 < k := Nat.pos_of_mul_pos_left (show 0 < p*k by omega)
      have hkn : k < n := by
        have := Nat.mul_lt_mul_of_pos_right hpr.one_lt hk0
        omega
      have hl1 := ih p hl hpr.pos
      have hl2 := ih k hkn hk0
      have h3 := log_prod hpr.pos hk0
      rw [hk,cost_mul hpr.pos hk0]
      have h4 := Nat.mul_le_mul h3 (Nat.succ_le_succ h3)
      nlinarith

theorem attained {d : ℕ} (hp : p.Prime) (hl : 2 < p) (hd : n = d*p) (hh : 0 < d) :
    cost n = cost (n+d) + Nat.log 2 p := by
  rw [hd,show d*p+d=d*(p+1) by ring,cost_mul hh hp.pos,cost_mul hh (show 0 < p+1 by omega),
    difference hp hl]
  omega

/-- Replace a chosen prime factor p of x by p+1. There is no condition on
    the smaller prime factors, or on how the choices are made. -/
def Moves (B s : ℕ) (x : ℕ → ℕ) : Prop :=
  ∀ i < s, ∃ d p : ℕ, 0 < d ∧ p.Prime ∧ B < p ∧ x i = d*p ∧ x (i+1) = x i + d

theorem charges {x : ℕ → ℕ} (hm : 1 ≤ m) (hh : Moves (2^m) s x) :
    m*s + cost (x s) ≤ cost (x 0) := by
  induction s with
  | zero => simp
  | succ s ih =>
    obtain ⟨d,p,hd,hp,hl,he,hx⟩ := hh s (by omega)
    have h2 : 2 ≤ 2^m := by simpa using Nat.pow_le_pow_right (by decide : 0 < 2) hm
    have hu := attained hp (by omega) he hd
    have ht := Nat.le_log_of_pow_le (by decide : 1 < 2) hl.le
    have hi := ih (fun i hi => hh i (by omega))
    rw [hx,Nat.mul_succ]
    omega

def Fast : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∃ N : ℕ, ∀ s ≥ N, ∀ x : ℕ → ℕ,
    Moves (2^s) s x → 2^(K*s) ≤ x 0

theorem fast_of_subquadratic (hc : Subquadratic) : Fast := by
  intro K hk
  obtain ⟨N,hN⟩ := hc (K^2+1) (by omega)
  refine ⟨N+1,?_⟩
  intro s hs x hx
  by_contra! h
  obtain ⟨d,p,hd,hp,_,he,_⟩ := hx 0 (by omega)
  have h0 : 0 < x 0 := he ▸ Nat.mul_pos hd hp.pos
  have hh := hN (K*s) (by have := Nat.le_mul_of_pos_left s hk; omega) (x 0) h0 h
  have hch := charges (by omega) hx
  have h1 := Nat.mul_le_mul_left (K^2+1) (show s*s ≤ cost (x 0) by omega)
  have h2 : 0 < s*s := Nat.mul_pos (by omega) (by omega)
  nlinarith only [h1,h2,hh]

/-- Every descent supplies moves by preserving all previous cofactors. -/
theorem descent_moves {B : ℕ} (hu : Descent u s) (hl : ∀ i < s, B < u i) :
    ∃ x : ℕ → ℕ, x 0 = u 0 ∧ Moves B s x := by
  let r := fun j => (u j+1)/u (j+1)
  let d := fun i => ∏ j ∈ Finset.range i, r j
  have hr (j : ℕ) (hj : j < s) : r j * u (j+1) = u j + 1 :=
    Nat.div_mul_cancel (hu.2 j hj).1
  have hd (i : ℕ) (hi : i ≤ s) : 0 < d i := by
    refine Finset.prod_pos ?_
    intro j hj
    have he := hr j ((Finset.mem_range.mp hj).trans_le hi)
    exact Nat.pos_of_mul_pos_right (show 0 < r j * u (j+1) by omega)
  refine ⟨fun i => d i * u i,by simp [d],?_⟩
  intro i hi
  refine ⟨d i,u i,hd i hi.le,hu.1 i hi.le,hl i hi,rfl,?_⟩
  change d (i+1)*u (i+1) = d i*u i+d i
  rw [show d (i+1) = d i * r i from Finset.prod_range_succ _ _,Nat.mul_assoc,hr i hi,Nat.mul_add,mul_one]

theorem growth_of_fast (hf : Fast) : Growth := by
  intro K hk
  obtain ⟨N,hN⟩ := hf (3*K) (by omega)
  refine ⟨2*(N+1),?_⟩
  intro s hs u hu
  let d := s/2
  have hd : d ≤ s := Nat.div_le_self _ _
  have hu' : Descent u d := ⟨fun i hi => hu.1 i (hi.trans hd),fun i hi => hu.2 i (hi.trans_le hd)⟩
  have hl (i : ℕ) (hi : i < d) : 2^d < u i := by
    have ht := size hu (hi.le.trans hd)
    have hdi : d ≤ s-i := by unfold d at *; omega
    have := Nat.pow_le_pow_right (by decide : 0 < 2) hdi
    omega
  obtain ⟨x,he,hx⟩ := descent_moves hu' hl
  have hh := hN d (by unfold d; omega) x hx
  rw [he] at hh
  have hsd : s ≤ 3*d := by unfold d; omega
  exact le_trans (Nat.pow_le_pow_right (by decide) (by nlinarith : K*s ≤ 3*K*d)) hh

theorem orbit_cover_iff_fast : OrbitCover ↔ Fast :=
  ⟨fun h => fast_of_subquadratic (orbit_cover_iff_subquadratic.mp h),
   fun h => orbit_cover_iff_growth.mpr (growth_of_fast h)⟩

#print axioms cost_prime
#print axioms cost_mul
#print axioms cost_two
#print axioms recursion
#print axioms difference
#print axioms cost_dvd
#print axioms log_prod
#print axioms average
#print axioms high_factor
#print axioms extract
#print axioms upper_chain
#print axioms lower_chain
#print axioms orbit_cover_iff_subquadratic
#print axioms cost_one
#print axioms cost_two_pow
#print axioms universal
#print axioms attained
#print axioms charges
#print axioms fast_of_subquadratic
#print axioms descent_moves
#print axioms growth_of_fast
#print axioms orbit_cover_iff_fast

end OrbitChain.Tree
