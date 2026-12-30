import OrbitDivisor

/- Small total displacement below the square-root scale forces
   divisibility by growing powers of two in the short side. -/
namespace OrbitChain.Divisor

variable {x y s i j k d c a b t K : ℕ}

def other (x : ℕ) := x / side x

theorem sides (hx : 0 < x) : side x * other x = x :=
  Nat.mul_div_cancel' (side_spec hx).1

theorem wide (h : 2*side x^2 < x) : 2*side x < other x := by
  have hx : 0 < x := by omega
  apply Nat.lt_of_mul_lt_mul_left (a := side x)
  rw [sides hx,show side x * (2*side x)=2*side x^2 by ring]
  exact h

theorem hole (hx : 0 < x) (h : a*b = x) (ha : side x < a) : b ≤ side x := by
  by_contra! hb
  rcases le_total a b with hl|hl
  · have := side_max hx (show a ∣ x from ⟨b,h.symm⟩)
      (by rw [← h,sq]; exact Nat.mul_le_mul_left _ hl)
    omega
  · have := side_max hx (show b ∣ x from ⟨a,by rw [Nat.mul_comm,h]⟩)
      (by rw [← h,sq]; exact Nat.mul_le_mul_right _ hl)
    omega

theorem small_dvd (h : 2*side x^2 < x) (hd : a ∣ x) (ha : a ≤ 2*side x) :
    a ≤ side x := by
  have hx : 0 < x := by omega
  obtain ⟨b,hb⟩ := hd
  by_contra! ht
  have hl := hole hx hb.symm ht
  have hh := Nat.mul_le_mul ha hl
  rw [← hb,Nat.mul_assoc,← sq] at hh
  omega

theorem other_odd (h : 2*side x^2 < x) : Odd (other x) := by
  have hx : 0 < x := by omega
  by_contra he
  have hd : 2 ∣ other x := by rw [Nat.odd_iff] at he;omega
  have hh := Nat.mul_dvd_mul_left (side x) hd
  rw [sides hx,Nat.mul_comm] at hh
  have := small_dvd h hh le_rfl
  have := side_pos hx
  omega

/-- No divisor in the interval (side x, 2 * side x] forces the short
    side to contain the entire 2-part of x. -/
theorem short_two (h : 2*side x^2 < x) (hi : 2^i ∣ x) : 2^i ∣ side x := by
  have hx : 0 < x := by omega
  have hc : Nat.Coprime (2^i) (other x) :=
    (Nat.coprime_two_left.mpr (other_odd h)).pow_left _
  exact hc.dvd_of_dvd_mul_right (by rw [sides hx];exact hi)

/-- If c is a proper factor of the long side then even after moving
    all the available twos to c it stays below the short side. -/
theorem transfer (h : 2*side x^2 < x) (hi : 2^i ∣ side x)
    (ha : a*b = other x) (hb : 1 < b) : 2^i*a ≤ side x := by
  have hx : 0 < x := by omega
  induction i with
  | zero =>
    rw [pow_zero,one_mul]
    apply hole (a := side x*b) hx
    · rw [Nat.mul_assoc,Nat.mul_comm b,ha,sides hx]
    · simpa only [Nat.mul_one] using Nat.mul_lt_mul_of_pos_left hb (side_pos hx)
  | succ i ih =>
    have hl := ih ((pow_dvd_pow 2 (Nat.le_succ i)).trans hi)
    apply small_dvd h
    · have ht := Nat.mul_dvd_mul hi (show a ∣ other x from ⟨b,ha.symm⟩)
      rwa [sides hx] at ht
    · rw [pow_succ',Nat.mul_assoc]
      exact Nat.mul_le_mul_left _ hl

theorem prime_or_cube (h : 2*side x^2 < x) (hi : 2^i ∣ side x) :
    (other x).Prime ∨ 4^i*x ≤ side x^3 := by
  have hx : 0 < x := by omega
  have hc : 1 < other x := by have := wide h;have := side_pos hx;omega
  by_cases hp : (other x).Prime
  · exact Or.inl hp
  right
  let a := (other x).minFac
  have ha : 1 < a := (Nat.minFac_prime hc.ne').one_lt
  obtain ⟨b,hb⟩ := Nat.minFac_dvd (other x)
  change other x = a*b at hb
  have hsq : a^2 ≤ other x := Nat.minFac_sq_le_self (by omega) hp
  rw [hb,sq] at hsq
  have hb' := ha.trans_le (Nat.le_of_mul_le_mul_left hsq (by omega))
  have hh := Nat.mul_le_mul (transfer h hi hb.symm hb')
    (transfer h hi ((Nat.mul_comm b a).trans hb.symm) ha)
  calc
    4^i*x = side x * ((2^i*a)*(2^i*b)) := by
      rw [show (2^i*a)*(2^i*b) = (2*2)^i*(a*b) by rw [mul_pow];ring,← hb,
        Nat.mul_left_comm, sides hx]
    _ ≤ _ := (Nat.mul_le_mul_left (side x) hh).trans (le_of_eq (by ring))

theorem step_product (hx : 0 < x) : next x = side x * (other x + 1) := by
  rw [Nat.mul_add,Nat.mul_one,sides hx];rfl

theorem next_two (h : 2*side x^2 < x) : 2*side x ∣ next x := by
  have hx : 0 < x := by omega
  have hd : 2 ∣ other x + 1 := by have := other_odd h;rw [Nat.odd_iff] at this;omega
  rw [step_product hx,Nat.mul_comm]
  exact Nat.mul_dvd_mul_left _ hd

def Slow (x s : ℕ) := 2*(gap x s)^2 < x

theorem Slow.wide_gap (h : Slow x s) (hi : i < s) :
    2*(side (next^[i] x))^2 < next^[i] x :=
  ((Nat.mul_le_mul_left 2 (Nat.pow_le_pow_left (side_small hi) 2)).trans_lt
    (show 2*(gap x s)^2 < x from h)).trans_le (iter_ge x i)

theorem Slow.factor (h : Slow x s) (hi : i < s) :
    2^i ∣ side (next^[i] x) := by
  induction i with
  | zero => simp
  | succ i ih =>
    apply short_two (h.wide_gap hi)
    rw [pow_succ',Function.iterate_succ_apply']
    exact (Nat.mul_dvd_mul_left _ (ih (by omega))).trans (next_two (h.wide_gap (by omega)))

theorem Slow.twice (h : Slow x s) (hi : i+1 < s) :
    2*side (next^[i] x) ≤ side (next^[i+1] x) := by
  have hx := iter_ge x (i+1)
  have ht := side_small (x := x) (show i<s by omega)
  have ht' := side_small (x := x) hi
  have hd : 2*side (next^[i] x) ∣ next^[i+1] x := by
    rw [Function.iterate_succ_apply']
    exact next_two (h.wide_gap (by omega))
  obtain ⟨b,hb⟩ := hd
  unfold Slow at h
  by_contra! hlt
  have hb' := hole (by omega : 0 < next^[i+1] x) hb.symm hlt
  have hh := Nat.mul_le_mul (Nat.mul_le_mul_left 2 ht) (hb'.trans ht')
  rw [← hb,Nat.mul_assoc,← sq] at hh
  omega

theorem Slow.tail (h : Slow x s) (hi : i+k < s) :
    2^k * side (next^[i] x) ≤ side (next^[i+k] x) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ',Nat.mul_assoc,← Nat.add_assoc]
    exact (Nat.mul_le_mul_left _ (ih (by omega))).trans (h.twice hi)

theorem Slow.link (h : Slow x s) (hi : i+1 < s)
    (hp : (other (next^[i+1] x)).Prime) :
    other (next^[i+1] x) ∣ other (next^[i] x)+1 ∧
    2*other (next^[i+1] x) ≤ other (next^[i] x)+1 := by
  have hx : 0 < x := by unfold Slow at h;omega
  have hpos := hx.trans_le (iter_ge x i)
  have hbig := wide (h.wide_gap hi)
  have ht := h.twice hi
  have hd : other (next^[i+1] x) ∣ side (next^[i] x)*(other (next^[i] x)+1) := by
    rw [← step_product hpos,← Function.iterate_succ_apply' next i x]
    exact ⟨side (next^[i+1] x),by rw [Nat.mul_comm,sides (hx.trans_le (iter_ge _ _))]⟩
  have hd' := (hp.dvd_mul.mp hd).resolve_left (fun hl =>
    (by omega : side (next^[i] x) < other (next^[i+1] x)).not_ge
      (Nat.le_of_dvd (side_pos hpos) hl))
  have ho : Nat.Coprime 2 (other (next^[i+1] x)) :=
    Nat.coprime_two_left.mpr (other_odd (h.wide_gap hi))
  have he : 2 ∣ other (next^[i] x)+1 := by
    have := other_odd (h.wide_gap (show i<s by omega));rw [Nat.odd_iff] at this;omega
  exact ⟨hd', Nat.le_of_dvd (by omega) (ho.mul_dvd_of_dvd_of_dvd he hd')⟩

/-- A composite cofactor at i has a cost at the final scale. -/
theorem Slow.price (h : Slow x (s+1)) (hi : i ≤ s)
    (hp : ¬ (other (next^[i] x)).Prime) :
    2^(3*s)*x ≤ 2^i*(gap x (s+1))^3 := by
  have hi' : i < s+1 := Nat.lt_succ_of_le hi
  have hh := (prime_or_cube (h.wide_gap hi') (h.factor hi')).resolve_left hp
  have ht := h.tail (show i+(s-i) < s+1 by omega)
  rw [Nat.add_sub_of_le hi] at ht
  have hl := ht.trans (side_small (Nat.lt_succ_self s))
  have hs : 3*s = i+((s-i)*3+2*i) := by omega
  calc
    2^(3*s)*x = 2^i * (2^((s-i)*3) * (4^i*x)) := by
      rw [hs,pow_add,pow_add (2:ℕ) ((s-i)*3),pow_mul 2 2 i]
      simp only [Nat.mul_assoc]; rfl
    _ ≤ 2^i * (2^((s-i)*3) * (side (next^[i] x))^3) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ ((Nat.mul_le_mul_left _ (iter_ge x i)).trans hh))
    _ ≤ 2^i * gap x (s+1)^3 := by
      rw [pow_mul,← mul_pow]
      exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hl 3)

theorem Slow.prefix (h : Slow x (s+1)) (ht : t ≤ s)
    (hh : 2^t * gap x (s+1)^3 < 2^(3*s)*x) :
    Global.Descent (fun i => other (next^[i] x)) t := by
  have hp (i : ℕ) (hi : i ≤ t) : (other (next^[i] x)).Prime := by
    by_contra hn
    have := (h.price (hi.trans ht) hn).trans
      (Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide : 0<2) hi))
    exact hh.not_ge this
  exact ⟨hp,fun i hi => h.link (by omega : i+1<s+1) (hp _ hi)⟩

/-- All cofactors along the selected steps are prime if the height
    times 4^s is above the cube of the total displacement. -/
theorem Slow.whole (h : Slow x (s+1)) (hh : gap x (s+1)^3 < 4^s*x) :
    Global.Descent (fun i => other (next^[i] x)) s := by
  apply h.prefix le_rfl
  have he : 2^s*4^s = 2^(3*s) := by rw [← mul_pow,pow_mul];rfl
  exact (Nat.mul_lt_mul_of_pos_left hh (Nat.two_pow_pos s)).trans_eq (by rw [← Nat.mul_assoc,he])

theorem Slow.fourth (h : Slow x (s+1)) (hx : x ≤ 2^(4*s+3)) :
    Global.Descent (fun i => other (next^[i] x)) s := by
  apply h.whole
  have hk : gap x (s+1) < 2*4^s := by
    by_contra! hbad
    have := Nat.mul_le_mul_left 2 (Nat.pow_le_pow_left hbad 2)
    rw [show 2*((2:ℕ)*4^s)^2 = 2^(4*s+3) by
      rw [pow_add,pow_mul, mul_pow,← pow_mul, Nat.mul_comm s 2,pow_mul];ring] at this
    unfold Slow at h
    omega
  have hh := Nat.mul_lt_mul_of_pos_left (show 2*gap x (s+1)^2 < x from h) (by positivity : 0 < 4^s)
  calc
    gap x (s+1)^3 = gap x (s+1)*gap x (s+1)^2 := by ring
    _ ≤ (2*4^s)*gap x (s+1)^2 := Nat.mul_le_mul_right _ hk.le
    _ = 4^s*(2*gap x (s+1)^2) := by ring
    _ < _ := hh

/-- If the displacement stays small and the initial integer has
    no prime factor exceeding its square root, the full gain is
    unconditional. -/
theorem balanced_price (h : Slow x (s+1))
    (hb : ∀ p : ℕ, p.Prime → p ∣ x → p^2 ≤ x) :
    2^(3*s)*x ≤ gap x (s+1)^3 := by
  have hx : 0 < x := by unfold Slow at h;omega
  have hw : 2*side x^2 < x := h.wide_gap (by omega : 0<s+1)
  have hc : ¬ (other x).Prime := by
    intro hp
    have hh := hb _ hp ⟨side x,(sides hx).symm.trans (Nat.mul_comm _ _)⟩
    rw [sq] at hh
    have := Nat.le_of_mul_le_mul_right (hh.trans (sides hx).symm.le) hp.pos
    have := wide hw
    omega
  simpa only [pow_zero,one_mul] using h.price (Nat.zero_le s) hc

/-- If the node holds, square-root-scale escape occurs within
    (1/6+o(1)) log₂ x steps. The stronger alternative below is itself
    equivalent to the node. -/
def Boost : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∀ J : ℕ, 1 ≤ J → ∃ N : ℕ, ∀ s ≥ N, ∀ x : ℕ,
    x < 2^(K*s) → Slow x (s+1) →
    2^(3*s)*x ≤ 2^(s/J)*gap x (s+1)^3

theorem boost_of_growth (hg : Global.Growth) : Boost := by
  intro K hK J hJ
  obtain ⟨N,hN⟩ := hg (K*(2*J)) (by have := Nat.mul_pos hK hJ; nlinarith)
  refine ⟨(N+1)*J,?_⟩
  intro s hs x hx h
  by_contra! hh
  let t := s/J
  have ht : N+1 ≤ t := (Nat.le_div_iff_mul_le hJ).mpr hs
  have hl : s ≤ 2*J*t := by
    have hh' : s < (t+1)*J := (Nat.div_lt_iff_lt_mul hJ).mp (by unfold t;omega)
    nlinarith [Nat.mul_le_mul_right J (show t+1 ≤ 2*t by omega)]
  have he := h.prefix (Nat.div_le_self s J) hh
  have hu := hN t (by omega) _ he
  have hk : K*s ≤ K*(2*J)*t := by rw [Nat.mul_assoc]; exact Nat.mul_le_mul_left _ hl
  have ho : other x ≤ x := Nat.div_le_self _ _
  exact hx.not_ge ((Nat.pow_le_pow_right (by decide : 0<2) hk).trans (hu.trans ho))

theorem escape_of_boost (h : Boost) : Escape := by
  intro K hK
  obtain ⟨N,hN⟩ := h (2*K) (by omega) 1 le_rfl
  refine ⟨N+4,?_⟩
  intro s hs x hx hu
  by_contra! hsmall
  have hh : Slow x s := by
    have ht := Nat.mul_le_mul_right (gap x s ^ 2) (show 2 ≤ gap x s by have := gap_ge hx s;omega)
    rw [← pow_succ'] at ht
    exact ht.trans_lt hsmall
  have hu' : x < 2^(2*K*(s-1)) := by
    have hlt : s ≤ (s-1)*2 := by omega
    apply hu.trans_le
    apply Nat.pow_le_pow_right (by decide : 0<2)
    nlinarith [Nat.mul_le_mul_left K hlt]
  have h1 := hN (s-1) (by omega) x hu' (by rwa [Nat.sub_add_cancel (by omega : 1 ≤ s)])
  rw [Nat.sub_add_cancel (by omega : 1 ≤ s),Nat.div_one] at h1
  have h2 := Nat.mul_lt_mul_of_pos_left hsmall (Nat.two_pow_pos (s-1))
  have h3 := Nat.mul_le_mul_right x
    (Nat.pow_le_pow_right (by decide : 0<2) (by omega : s-1 ≤ 3*(s-1)))
  exact (h1.trans_lt h2).not_ge h3

theorem orbit_cover_iff_boost : OrbitCover ↔ Boost :=
  ⟨fun h => boost_of_growth (Global.orbit_cover_iff_growth.mp h),
   fun h => orbit_cover_iff_escape.mpr (escape_of_boost h)⟩

theorem Slow.size (h : Slow x (s+1)) (ht : t ≤ 3*s)
    (hh : 2^(3*s)*x ≤ 2^t * gap x (s+1)^3) :
    2^(2*(3*s-t)+3) < x := by
  let r := 3*s-t
  let D := gap x (s+1)
  have he : 2^(3*s)*x = 2^t * (2^r*x) := by
    rw [← Nat.mul_assoc,← pow_add,Nat.add_sub_of_le ht]
  rw [he] at hh
  have hh' : 2^r*x ≤ D^3 := Nat.le_of_mul_le_mul_left hh (Nat.two_pow_pos t)
  have hs : 2*D^2 < x := h
  have hD : 0 < D := by
    by_contra! h0
    rw [show D=0 by omega] at hh'
    have hpos := Nat.mul_pos (Nat.two_pow_pos r) (show 0<x by omega)
    simp at hh'
    omega
  have hl : 2^(r+1) < D := by
    have := (Nat.mul_le_mul_left 2 hh').trans_lt
      ((show 2*D^3 = D*(2*D^2) by ring).trans_lt (Nat.mul_lt_mul_of_pos_left hs hD))
    rw [← Nat.mul_assoc,← pow_succ'] at this
    exact Nat.lt_of_mul_lt_mul_right this
  have hl' := Nat.mul_le_mul_left 2 (Nat.pow_le_pow_left hl.le 2)
  rw [← pow_mul,← pow_succ',show (r+1)*2+1=2*r+3 by omega] at hl'
  exact hl'.trans_lt hs

theorem balanced_sixth (hx : x ≤ 2^(6*s+3)) (hb : ∀ p : ℕ, p.Prime → p ∣ x → p^2 ≤ x) :
    x ≤ 2*gap x (s+1)^2 := by
  by_contra! h
  have h' : Slow x (s+1) := h
  have hh := h'.size (Nat.zero_le (3*s)) (by simpa only [pow_zero,one_mul] using balanced_price h' hb)
  rw [show 2*(3*s-0)+3 = 6*s+3 by omega] at hh
  exact hh.not_ge hx

theorem sixth_of_cover (ho : OrbitCover) (J : ℕ) (hJ : 1 ≤ J) :
    ∃ N : ℕ, ∀ s ≥ N, ∀ x ≤ 2^(2*(3*s-s/J)+3), x ≤ 2*gap x (s+1)^2 := by
  obtain ⟨N,hN⟩ := orbit_cover_iff_boost.mp ho 7 (by decide) J hJ
  refine ⟨N+4,?_⟩
  intro s hs x hx
  by_contra! h
  have h' : Slow x (s+1) := h
  have hdiv := Nat.div_le_self s J
  have hsub : 3*s-s/J ≤ 3*s := Nat.sub_le _ _
  have he : 2*(3*s-s/J)+3 < 7*s := by omega
  have hl : x < 2^(7*s) :=
    hx.trans_lt (Nat.pow_lt_pow_right (by decide) he)
  exact hx.not_gt (h'.size (by omega) (hN s (by omega) x hl h'))

#print axioms sides
#print axioms wide
#print axioms hole
#print axioms small_dvd
#print axioms other_odd
#print axioms short_two
#print axioms transfer
#print axioms prime_or_cube
#print axioms step_product
#print axioms next_two
#print axioms Slow.wide_gap
#print axioms Slow.factor
#print axioms Slow.twice
#print axioms Slow.tail
#print axioms Slow.link
#print axioms Slow.price
#print axioms Slow.prefix
#print axioms Slow.whole
#print axioms Slow.fourth
#print axioms balanced_price
#print axioms boost_of_growth
#print axioms escape_of_boost
#print axioms orbit_cover_iff_boost
#print axioms Slow.size
#print axioms balanced_sixth
#print axioms sixth_of_cover

end OrbitChain.Divisor
