import OrbitChain

/- A count of two-sided centers, with an exact reduction to sparse scales. This uses the total drop and does not
   require a bound on any single multiplier. -/
namespace OrbitChain.Centers

variable {B K m n s i j : ℕ} {f u : ℕ → ℕ}

def Left (f : ℕ → ℕ) (B i : ℕ) : Prop :=
  ∀ j ≤ i, f j ≤ f i + B*(i-j)

def Right (f : ℕ → ℕ) (B s i : ℕ) : Prop :=
  ∀ j, i ≤ j → j ≤ s → f i ≤ f j + B*(j-i)

def Falling (f : ℕ → ℕ) (s : ℕ) : Prop :=
  ∀ i j, i ≤ j → j ≤ s → f j ≤ f i

theorem left_bound (hf : Falling f s) (B : ℕ) :
    ∃ E : Finset ℕ, B*E.card + f s ≤ f 0 ∧ ∀ i ≤ s, i ∉ E → Left f B i := by
  induction s using Nat.strong_induction_on with
  | ind s ih =>
    by_cases h : Left f B s
    · cases s with
      | zero => exact ⟨∅,by simp,fun i hi _ => by rwa [show i=0 by omega]⟩
      | succ t =>
        obtain ⟨E,he,hg⟩ := ih t (by omega) (fun i j hij hj => hf i j hij (by omega))
        refine ⟨E,by have := hf t (t+1) (by omega) le_rfl; omega,?_⟩
        intro i hi hi'
        rcases hi.eq_or_lt with rfl|hh
        · exact h
        exact hg i (by omega) hi'
    · unfold Left at h
      push Not at h
      obtain ⟨t,ht,ht'⟩ := h
      have hts : t < s := by
        rcases ht.eq_or_lt with rfl|h
        · simp at ht'
        exact h
      obtain ⟨E,he,hg⟩ := ih t hts (fun i j hij hj => hf i j hij (by omega))
      refine ⟨E ∪ Finset.Ioc t s,?_,?_⟩
      · have hb := Nat.mul_le_mul_left B (Finset.card_union_le E (Finset.Ioc t s))
        rw [Nat.card_Ioc,Nat.mul_add] at hb
        omega
      · intro i hi hn
        simp only [Finset.mem_union,Finset.mem_Ioc,not_or] at hn
        exact hg i (by omega) hn.1

theorem right_bound (hf : Falling f s) (B : ℕ) :
    ∃ E : Finset ℕ, B*E.card + f s ≤ f 0 ∧ ∀ i ≤ s, i ∉ E → Right f B s i := by
  let g (j : ℕ) := f 0 - f (s-j)
  have hg : Falling g s := by
    intro i j hij hj
    have := hf (s-j) (s-i) (by omega) (by omega)
    unfold g
    omega
  obtain ⟨E,he,hl⟩ := left_bound hg B
  refine ⟨E.image (s-·),?_,?_⟩
  · have := Nat.mul_le_mul_left B (Finset.card_image_le (s := E) (f := (s-·)))
    have := hf 0 s (Nat.zero_le _) le_rfl
    simp [g] at he
    omega
  · intro i hi hn j hij hj
    have hn' : s-i ∉ E := fun h => hn (Finset.mem_image.mpr ⟨s-i,h,Nat.sub_sub_self hi⟩)
    have h := hl (s-i) (by omega) hn' (s-j) (by omega)
    unfold g at h
    rw [Nat.sub_sub_self hi,Nat.sub_sub_self hj,show s-i-(s-j)=j-i by omega] at h
    have := hf 0 i (Nat.zero_le _) hi
    have := hf 0 j (Nat.zero_le _) hj
    omega

theorem many (hf : Falling f s) (hc : f 0 < f s+K*s) :
    ∃ G : Finset ℕ, s < 2*G.card ∧ ∀ i ∈ G, s/8 ≤ i ∧ i+s/8 ≤ s ∧
      Left f (8*K) i ∧ Right f (8*K) s i := by
  obtain ⟨E,he,hl⟩ := left_bound hf (8*K)
  obtain ⟨F,hf,hr⟩ := right_bound hf (8*K)
  let R := Finset.Icc (s/8) (s-s/8)
  refine ⟨R \ (E ∪ F),?_,?_⟩
  · have h1 : 8*E.card < s := Nat.lt_of_mul_lt_mul_left (a := K) (by nlinarith)
    have h2 : 8*F.card < s := Nat.lt_of_mul_lt_mul_left (a := K) (by nlinarith)
    have hd := Finset.le_card_sdiff (t := R) (s := E ∪ F)
    have hu := Finset.card_union_le E F
    have heq : R.card = s-s/8+1-s/8 := Nat.card_Icc _ _
    omega
  · intro i hi
    simp only [Finset.mem_sdiff,R,Finset.mem_Icc,Finset.mem_union,not_or] at hi
    exact ⟨by omega,by omega,hl i (by omega) hi.2.1,hr i (by omega) hi.2.2⟩

def rank (u : ℕ → ℕ) (i : ℕ) := Nat.log 2 (u i)

theorem rank_bounds (hm : 1 ≤ m) (h : Path (2^m) s u) (hi : i ≤ s) :
    m ≤ rank u i ∧ rank u i < 2*m ∧ 2^rank u i < u i ∧ u i < 2^(rank u i+1) := by
  obtain ⟨hl,hh,hp⟩ := h.1 i hi
  rw [← pow_mul,Nat.mul_comm m] at hh
  have hm' : m ≤ rank u i := Nat.le_log_of_pow_le (by decide) hl.le
  refine ⟨hm',Nat.log_lt_of_lt_pow hp.ne_zero hh,?_,Nat.lt_pow_succ_log_self (by decide) _⟩
  apply lt_of_le_of_ne (Nat.pow_log_le_self _ hp.ne_zero)
  intro he
  have hd : 2 ∣ u i := he ▸ (by simpa using Nat.pow_dvd_pow 2 (show 1 ≤ rank u i by omega) :
    2 ∣ 2^rank u i)
  have heq := (Nat.prime_dvd_prime_iff_eq Nat.prime_two hp).mp hd
  have : 2 ≤ 2^m := by simpa using Nat.pow_le_pow_right (by decide : 0 < 2) hm
  omega

theorem twice (hm : 1 ≤ m) (h : Path (2^m) s u) (hi : i < s) :
    2*u (i+1) ≤ u i+1 := by
  have hd := h.2 i hi
  obtain ⟨hl,hh,hp⟩ := h.1 i hi.le
  have hl' := (h.1 (i+1) hi).1
  have hp' := (h.1 (i+1) hi).2.2
  have h2 : 2 ≤ 2^m := by simpa using Nat.pow_le_pow_right (by decide : 0 < 2) hm
  have ho := hp.eq_two_or_odd.resolve_left (by omega)
  have ha : 2 ∣ u i+1 := by omega
  exact Nat.le_of_dvd (show 0 < u i+1 by omega)
    (((Nat.coprime_primes Nat.prime_two hp').mpr (by omega)).mul_dvd_of_dvd_of_dvd ha hd)

theorem rank_step (hm : 1 ≤ m) (h : Path (2^m) s u) (hi : i < s) :
    rank u (i+1) < rank u i := by
  have := twice hm h hi
  have := (rank_bounds hm h (i := i+1) hi).2.2.1
  apply Nat.le_log_of_pow_le (by decide : 1 < 2) (x := rank u (i+1)+1) (y := u i)
  rw [pow_succ]
  omega

theorem rank_strict (hm : 1 ≤ m) (h : Path (2^m) s u) (hij : i < j) (hj : j ≤ s) :
    rank u j < rank u i := by
  induction j, hij using Nat.le_induction with
  | base => exact rank_step hm h hj
  | succ j _ ih => exact lt_trans (rank_step hm h hj) (ih (by omega))

def radius (K n : ℕ) := n / (16*K)

/-- At the center b there is a path v going up and a forced path
    going down. The cost bounds hold at every distance, on both sides. -/
def Center (K n b : ℕ) : Prop :=
  b.Prime ∧ 2^n < b ∧ b < 2^(n+1) ∧
  (∃ v : ℕ → ℕ, v 0 = b ∧
    (∀ j ≤ radius K n, (v j).Prime ∧ v j < 2^(n+8*K*j+1)) ∧
    (∀ j < radius K n, v j ∣ v (j+1)+1 ∧ 2*v j ≤ v (j+1)+1)) ∧
  (∀ j ≤ radius K n, 2^n < 2^(8*K*j)*step^[j] b)

theorem at_center (hm : 1 ≤ m) (hk : 1 ≤ K) (hms : m ≤ K*s) (h : Path (2^m) s u)
    (hi : s/8 ≤ i) (hi' : i+s/8 ≤ s) (hl : Left (rank u) (8*K) i)
    (hr : Right (rank u) (8*K) s i) : Center K (rank u i) (u i) := by
  obtain ⟨_,hn,hx,hy⟩ := rank_bounds hm h (show i ≤ s by omega)
  have hd : radius K (rank u i) ≤ s/8 := by
    have hh := Nat.div_mul_le_self (rank u i) (16*K)
    have hc : 8*radius K (rank u i) ≤ s := by
      unfold radius
      apply Nat.le_of_mul_le_mul_left _ (show 0 < 2*K by omega)
      nlinarith
    omega
  refine ⟨(h.1 i (by omega)).2.2,hx,hy,⟨fun j => u (i-j),rfl,?_,?_⟩,?_⟩
  · intro j hj
    have hb := rank_bounds hm h (i := i-j) (by omega)
    have hh := hl (i-j) (by omega)
    rw [Nat.sub_sub_self (show j ≤ i by omega)] at hh
    exact ⟨(h.1 _ (by omega)).2.2,hb.2.2.2.trans_le (Nat.pow_le_pow_right (by decide) (by omega))⟩
  · intro j hj
    have h1 := h.2 (i-(j+1)) (by omega)
    have h2 := twice hm h (i := i-(j+1)) (by omega)
    rw [show i-(j+1)+1=i-j by omega] at h1 h2
    exact ⟨h1,h2⟩
  · intro j hj
    have hs : step^[j] (u i) = u (i+j) := by
      induction j with
      | zero => rfl
      | succ j ih =>
        rw [Function.iterate_succ_apply', ih (by omega), ← Nat.add_assoc]
        have hv := h.1 (i+j+1) (by omega)
        exact forced_step (h.1 (i+j) (by omega)).2.1 hv.1 hv.2.2 (h.2 _ (by omega))
    rw [hs]
    have he := hr (i+j) (by omega) (by omega)
    rw [Nat.add_sub_cancel_left] at he
    have hv := (rank_bounds hm h (i := i+j) (by omega)).2.2.1
    apply lt_of_le_of_lt (Nat.pow_le_pow_right (by decide : 0 < 2) he)
    rw [Nat.add_comm (rank u (i+j)),pow_add]
    exact Nat.mul_lt_mul_of_pos_left hv (Nat.two_pow_pos _)

theorem bands (hm : 1 ≤ m) (hk : 1 ≤ K) (hms : m ≤ K*s) (h : Path (2^m) s u) :
    ∃ T : Finset ℕ, m < 2*K*T.card ∧ s < 2*T.card ∧
      ∀ n ∈ T, m ≤ n ∧ n < 2*m ∧ ∃ b, Center K n b := by
  have hf : Falling (rank u) s := by
    intro i j hij hj
    rcases hij.eq_or_lt with rfl|hij
    · exact le_rfl
    exact (rank_strict hm h hij hj).le
  have hc : rank u 0 < rank u s + K*s := by
    have := rank_bounds hm h (i := 0) (by omega)
    have := rank_bounds hm h le_rfl
    omega
  obtain ⟨G,hg,hc⟩ := many hf hc
  have inj : Set.InjOn (rank u) ↑G := by
    intro i hi j hj he
    have hi' := (hc i hi).2.1
    have hj' := (hc j hj).2.1
    rcases lt_trichotomy i j with hij|hij|hij
    · exact False.elim ((rank_strict hm h hij (by omega)).ne he.symm)
    · exact hij
    · exact False.elim ((rank_strict hm h hij (by omega)).ne he)
  refine ⟨G.image (rank u),?_,?_,?_⟩
  · rw [Finset.card_image_iff.mpr inj]
    have := Nat.mul_lt_mul_of_pos_left hg (show 0 < K by omega)
    nlinarith
  · rwa [Finset.card_image_iff.mpr inj]
  · intro n hn
    obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp hn
    obtain ⟨hl,hr,hf,hb⟩ := hc i hi
    have hh := rank_bounds hm h (i := i) (by omega)
    exact ⟨hh.1,hh.2.1,u i,at_center hm hk hms h hl hr hf hb⟩

/-- For an arbitrarily prescribed exponent r, retain all incoming
    lengths with 16 K r d ≤ n. -/
def ShortMiss (n d b r : ℕ) : Prop :=
  ∃ D A : ℕ, Nat.gcd D A = 1 ∧ D^r < 2^n ∧ Uncovered (2^n) (2^n) d b D A

def Family (K r n : ℕ) : Prop :=
  ∃ b : ℕ, Center K n b ∧ ∀ d : ℕ, 1 ≤ d → 16*K*r*d ≤ n → ShortMiss n d b r

variable {b d r : ℕ}

theorem incoming (hk : 1 ≤ K) (hr : 1 ≤ r) (hc : Center K n b)
    (hd : 1 ≤ d) (hd' : 16*K*r*d ≤ n) :
    ∃ u : ℕ → ℕ, Path (2^n) d u ∧ u d = b ∧ u 0 < 2^(n+8*K*d+1) := by
  obtain ⟨_,hb,_,⟨v,h0,hv,he⟩,_⟩ := hc
  have hh : d ≤ radius K n := by
    apply (Nat.le_div_iff_mul_le (by omega : 0 < 16*K)).mpr
    have := Nat.mul_le_mul_right d (Nat.le_mul_of_pos_right (16*K) hr)
    nlinarith
  have ha (j : ℕ) (hj : j ≤ d) : 2^n < v j := by
    induction j with
    | zero => rwa [h0]
    | succ j ih =>
      have := ih (by omega)
      have := (he j (by omega)).2
      omega
  have ha' : 8*K*d+1 ≤ n := by
    have := Nat.mul_le_mul_right d (Nat.le_mul_of_pos_right (16*K) hr)
    have := Nat.le_mul_of_pos_right K hd
    nlinarith
  refine ⟨fun i => v (d-i),⟨?_,?_⟩,by simpa using h0,(hv _ hh).2⟩
  · intro j hj
    have h1 := hv (d-j) (by omega)
    refine ⟨ha _ (by omega),h1.2.trans_le ?_,h1.1⟩
    rw [← pow_mul]
    have := Nat.mul_le_mul_left (8*K) (Nat.sub_le d j)
    exact Nat.pow_le_pow_right (by decide) (by omega)
  · intro j hj
    have h1 := (he (d-(j+1)) (by omega)).1
    rwa [show d-(j+1)+1=d-j by omega] at h1

theorem product_control (hn : 1 ≤ n) (h : Path (2^n) d u)
    (ht : u 0 < 2^(n+B)) :
    ∃ a : ℕ → ℕ, (∀ i < d, 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1)) ∧
      (∏ i ∈ Finset.range d, a i) < 2^B := by
  let a := fun i => (u i+1) / u (i+1)
  have he (i : ℕ) (hi : i < d) : 2 ∣ a i ∧ 2 ≤ a i ∧ u i + 1 = a i * u (i+1) := by
    have hm : u i+1 = a i * u (i+1) :=
      (Nat.mul_div_cancel' (h.2 i hi)).symm.trans (Nat.mul_comm _ _)
    have hle : 2 ≤ a i := by
      apply Nat.le_of_mul_le_mul_right _ (h.1 (i+1) hi).2.2.pos
      rw [← hm]
      exact twice hn h hi
    have ho (j : ℕ) (hj : j ≤ d) : u j % 2 = 1 := by
      have := (h.1 j hj).1
      have : 2 ≤ 2^n := by simpa using Nat.pow_le_pow_right (by decide : 0 < 2) hn
      exact (h.1 j hj).2.2.eq_two_or_odd.resolve_left (by omega)
    have hh : 2 ∣ a i * u (i+1) := by rw [← hm]; have := ho i hi.le; omega
    exact ⟨(Nat.prime_two.dvd_mul.mp hh).resolve_right (by have := ho (i+1) hi; omega),hle,hm⟩
  refine ⟨a,he,?_⟩
  have hc (j : ℕ) (hj : j ≤ d) :
      (∏ i ∈ Finset.range j, a i) * (u j-1) ≤ u 0-1 := by
    induction j with
    | zero => simp
    | succ j ih =>
      rw [Finset.prod_range_succ,Nat.mul_assoc]
      apply le_trans _ (ih (by omega))
      apply Nat.mul_le_mul_left
      obtain ⟨_,hl,hm⟩ := he j hj
      rw [Nat.mul_sub,Nat.mul_one,← hm]
      omega
  have hb : 2^n ≤ u d-1 := by have := (h.1 d le_rfl).1; omega
  have hh := (Nat.mul_le_mul_left _ hb).trans (hc d le_rfl)
  rw [Nat.add_comm n B,pow_add] at ht
  exact Nat.lt_of_mul_lt_mul_right (hh.trans_lt (by omega))

theorem short_miss (hk : 1 ≤ K) (hr : 1 ≤ r) (hc : Center K n b)
    (hd : 1 ≤ d) (hd' : 16*K*r*d ≤ n) : ShortMiss n d b r := by
  obtain ⟨u,h,he,ht⟩ := incoming hk hr hc hd hd'
  have hp := Nat.le_mul_of_pos_right (K*d) hr
  have hp' := Nat.le_mul_of_pos_left d hk
  have hr' := Nat.le_mul_of_pos_left r (show 0 < K*d by omega)
  have hn : 1 ≤ n := by nlinarith
  have h1 : d+(8*K*d+1) ≤ n := by nlinarith
  have h2 : (8*K*d+1)*r ≤ n := by nlinarith
  rw [Nat.add_assoc n] at ht
  obtain ⟨a,ha,ha'⟩ := product_control hn h ht
  let D := ∏ i ∈ Finset.range d, a i
  have hbudget : 2^d*D < 2^n := by
    apply lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_left ha' (Nat.two_pow_pos d))
    rw [← pow_add]
    exact Nat.pow_le_pow_right (by decide) h1
  have hcost : D^r < 2^n := by
    apply lt_of_lt_of_le (Nat.pow_lt_pow_left ha' (by omega : r ≠ 0))
    rw [← pow_mul]
    exact Nat.pow_le_pow_right (by decide) h2
  have hrough (i : ℕ) (hi : i ≤ d) := rough_of_prime (h.1 i hi).1 (h.1 i hi).2.2
  have hcop (i : ℕ) (hi : i ≤ d) : (u i).Coprime D := by
    apply (h.1 i hi).2.2.coprime_iff_not_dvd.mpr
    intro hdv
    have hpos : 0 < D := Finset.prod_pos fun i hi =>
      lt_of_lt_of_le (by decide : 0 < 2) (ha _ (Finset.mem_range.mp hi)).2.1
    exact (h.1 i hi).1.not_ge ((Nat.le_of_dvd hpos hdv).trans
      ((Nat.le_mul_of_pos_left D (Nat.two_pow_pos d)).trans hbudget.le))
  have hh := exact_of_rough u u a he hc.1 hc.2.1 (h.1 0 (Nat.zero_le _)).2.1
    ha hbudget hcop hrough (fun i hi => (ha i hi).2.2) hrough
  exact ⟨D,D*b-u 0,hh.1,hcost,hh.2⟩

theorem families {L : ℕ} (hm : 1 ≤ m) (hl : 1 ≤ L) (hlk : L ≤ K)
    (hr : 1 ≤ r) (hms : m ≤ L*s) (h : Path (2^m) s u) :
    ∃ T : Finset ℕ, m < 2*L*T.card ∧ s < 2*T.card ∧
      ∀ n ∈ T, m ≤ n ∧ n < 2*m ∧ Family K r n := by
  have hk : 1 ≤ K := by omega
  obtain ⟨T,_,ht,hg⟩ := bands hm hk (hms.trans (Nat.mul_le_mul_right _ hlk)) h
  refine ⟨T,?_,ht,?_⟩
  · have := Nat.mul_lt_mul_of_pos_left ht hl
    nlinarith
  · intro n hn
    obtain ⟨h1,h2,b,hc⟩ := hg n hn
    exact ⟨h1,h2,b,hc,fun _ => short_miss hk hr hc⟩

/-- Only one choice of K and r for each desired density is required.
    Each bad band is counted once, irrespective of how many primes
    or different orbits it supplies. -/
def Sparse : Prop :=
  ∀ L : ℕ, 1 ≤ L → ∃ K r N : ℕ, L ≤ K ∧ 1 ≤ r ∧
    ∀ m ≥ N, ∀ T : Finset ℕ, (∀ n ∈ T, m ≤ n ∧ n < 2*m ∧ Family K r n) →
      2*L*T.card ≤ m

theorem radius_fits (hk : 1 ≤ K) (hn : 16*K ≤ n) :
    1 ≤ radius K n ∧ 16*K*radius K n ≤ n ∧ n ≤ 32*K*radius K n := by
  have h0 := Nat.div_add_mod n (16*K)
  have h1 := Nat.mod_lt n (by omega : 0 < 16*K)
  have hr : 1 ≤ radius K n := (Nat.le_div_iff_mul_le (by omega : 0 < 16*K)).mpr
    (by simpa using hn)
  have h2 := Nat.le_mul_of_pos_right (16*K) hr
  have h3 : 32*K*radius K n = 2*(16*K*radius K n) := by ring
  unfold radius at *
  omega

theorem no_centers (ho : OrbitCover) (hk : 1 ≤ K) :
    ∃ N : ℕ, ∀ n ≥ N, ∀ b : ℕ, ¬ Center K n b := by
  obtain ⟨N,h⟩ := orbit_cover_iff_sublinear.mp ho (32*K) (by omega)
  refine ⟨max N (16*K),?_⟩
  intro n hn b hc
  obtain ⟨hd,h1,h2⟩ := radius_fits hk (n := n) (by omega)
  obtain ⟨u,hp,_⟩ := incoming hk (r := 1) le_rfl hc hd (by simpa using h1)
  exact h2.not_gt (h n (by omega) _ _ hp)

theorem orbit_cover_iff_sparse : OrbitCover ↔ Sparse := by
  constructor
  · intro ho L hL
    obtain ⟨N,h⟩ := no_centers ho hL
    refine ⟨L,1,N,le_rfl,le_rfl,?_⟩
    intro m hm T hT
    have ht : T = ∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro n hn
      obtain ⟨hl,_,b,hc,_⟩ := hT n hn
      exact h n (by omega) b hc
    simp [ht]
  · intro hs
    apply orbit_cover_iff_sublinear.mpr
    intro L hL
    obtain ⟨K,r,N,hk,hr,ht⟩ := hs L hL
    refine ⟨N+1,?_⟩
    intro m hm s u hpath
    by_contra! hms
    obtain ⟨T,hl,_,hh⟩ := families (by omega) hL hk hr hms hpath
    exact hl.not_ge (ht m (by omega) T hh)

/-- A formulation that only tests a single length at each scale.
    It has no reference to two-sided centers or to a descending path. -/
def One (K r n : ℕ) : Prop :=
  ∃ b : ℕ, 2^n < b ∧ b < 2^(n+1) ∧ ShortMiss n (radius (K*r) n) b r

def SingleSparse : Prop :=
  ∀ L : ℕ, 1 ≤ L → ∃ K r N : ℕ, L ≤ K ∧ 1 ≤ r ∧
    ∀ m ≥ N, ∀ T : Finset ℕ, (∀ n ∈ T, m ≤ n ∧ n < 2*m ∧ One K r n) →
      2*L*T.card ≤ m

theorem no_single (ho : OrbitCover) (hk : 1 ≤ K) (hr : 1 ≤ r) :
    ∃ N : ℕ, ∀ n ≥ N, ¬ One K r n := by
  have hkr : 1 ≤ K*r := hk.trans (Nat.le_mul_of_pos_right _ hr)
  obtain ⟨N,h⟩ := orbit_cover_iff_sublinear.mp ho (32*(K*r)) (by omega)
  refine ⟨max N (16*(K*r)),?_⟩
  rintro n hn ⟨b,_,_,D,A,_,_,hh⟩
  have hm : Miss (2^n) (radius (K*r) n) b := ⟨D,A,hh⟩
  obtain ⟨u,hp⟩ := path_of_chain (miss_iff_chain.mp hm)
  exact (radius_fits hkr (n := n) (by omega)).2.2.not_gt (h n (by omega) _ _ hp)

theorem orbit_cover_iff_single : OrbitCover ↔ SingleSparse := by
  constructor
  · intro ho L hL
    obtain ⟨N,h⟩ := no_single ho hL (r := 1) le_rfl
    refine ⟨L,1,N,le_rfl,le_rfl,?_⟩
    intro m hm T hT
    have ht : T = ∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro n hn
      obtain ⟨hl,_,he⟩ := hT n hn
      exact h n (by omega) he
    simp [ht]
  · intro hs
    apply orbit_cover_iff_sparse.mpr
    intro L hL
    obtain ⟨K,r,N,hk,hr,ht⟩ := hs L hL
    refine ⟨K,r,max N (16*(K*r)),hk,hr,?_⟩
    intro m hm T hT
    apply ht m (by omega)
    intro n hn
    obtain ⟨hl,hu,b,hc,hf⟩ := hT n hn
    obtain ⟨hd,h1,_⟩ := radius_fits ((show 1 ≤ K by omega).trans (Nat.le_mul_of_pos_right K hr)) (n := n) (by omega)
    rw [← Nat.mul_assoc 16 K r] at h1
    exact ⟨hl,hu,b,hc.2.1,hc.2.2.1,hf _ hd h1⟩

#print axioms left_bound
#print axioms right_bound
#print axioms many
#print axioms rank_bounds
#print axioms twice
#print axioms rank_step
#print axioms rank_strict
#print axioms at_center
#print axioms bands
#print axioms incoming
#print axioms product_control
#print axioms short_miss
#print axioms families
#print axioms radius_fits
#print axioms no_centers
#print axioms orbit_cover_iff_sparse
#print axioms no_single
#print axioms orbit_cover_iff_single
end OrbitChain.Centers
