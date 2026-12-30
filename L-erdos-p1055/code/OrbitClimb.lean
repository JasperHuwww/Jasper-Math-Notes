import OrbitTower

/- From ordinary prime descents to a tower estimate using a finite
   initial segment of the sweep data. -/
namespace OrbitChain.Spacing
open OrbitChain.Global

variable {x y z s d m n e f k r W A C b : ℕ}

inductive Up : ℕ → ℕ → ℕ → ℕ → Prop where
  | nil {x : ℕ} (hx : 3 < x) (hp : x.Prime) : Up x x 0 1
  | cons {x y z s d e : ℕ} (hx : 3 < x) (hp : x.Prime) (hd : 1 ≤ d)
      (he : y = 2*d*x-1) (rest : Up y z s e) : Up x z (s+1) (d*e)

theorem basic (h : Up x y s e) : 1 ≤ e ∧ 3 < x ∧ x.Prime ∧ 3 < y ∧ y.Prime ∧
    x+s ≤ y ∧ y ≤ x*e*2^s ∧ 2^s*(x-1)*e ≤ y-1 := by
  induction h with
  | nil hx hp => simp [hx,hp]
  | @cons x y z s d e hx hp hd he _ ih =>
    obtain ⟨hl,_,_,hz,hz',hg,hu,hb⟩ := ih
    have hh : x+1 ≤ y := by nlinarith [Nat.mul_le_mul_right x hd,
      show 2*d*x-1+1=2*d*x by have := Nat.mul_pos (by omega : 0 < 2*d) (by omega : 0 < x);omega]
    refine ⟨Nat.mul_pos hd hl,hx,hp,hz,hz',by omega,hu.trans ?_,le_trans ?_ hb⟩
    · have h1 : y ≤ 2*d*x := by omega
      exact (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ h1)).trans (by rw [pow_succ];exact le_of_eq (by ring))
    · have h1 : 2*d*(x-1) ≤ y-1 := by rw [Nat.mul_sub,Nat.mul_one];omega
      rw [pow_succ, show 2^s*2*(x-1)*(d*e) = 2^s*(2*d*(x-1))*e by ring]
      exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ h1)

theorem snoc (h : Up x y s e) (hd : 1 ≤ d) (he : z = 2*d*y-1) (hp : z.Prime) :
    Up x z (s+1) (e*d) := by
  induction h with
  | @nil t hx h =>
    rw [one_mul,← Nat.mul_one d]
    exact .cons hx h hd he (.nil (by have := Nat.mul_le_mul_right t (show 2 ≤ 2*d by omega);omega) hp)
  | cons hx hp' hd' he' _ ih =>
    rw [Nat.mul_assoc]
    exact .cons hx hp' hd' he' (ih he)

def front (v : ℕ) (g : ℕ → ℕ) : ℕ → ℕ
  | 0 => v
  | j+1 => g j

def extend (d : ℕ) (E : ℕ → ℕ → ℕ) : ℕ → ℕ → ℕ
  | 0, 0 => 1
  | 0, j+1 => d*E 0 j
  | i+1, j+1 => E i j
  | _+1, 0 => 1

variable {L u : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

theorem head_run (h : Runs n L u E) (hx : 3 < x) (hp : x.Prime)
    (hu : u 0 = 2*x-1) :
    Runs n (front (L 0+1) (fun j => L (j+1))) (front x (fun j => u (j+1))) E := by
  refine ⟨?_,?_,h.mult⟩
  · intro i hi
    cases i with
    | succ i => exact h.pure _ hi
    | zero =>
      refine ⟨hx,?_⟩
      intro j hj
      change j ≤ L 0+1 at hj
      change (1+2^j*(x-1)).Prime
      cases j with
      | zero => simpa [show 1+(x-1)=x by omega] using hp
      | succ j =>
        rw [pow_succ,Nat.mul_assoc,show 2*(x-1)=u 0-1 by omega]
        exact (h.pure 0 (Nat.zero_le _)).2 j (by omega)
  · intro i hi
    cases i with
    | succ i => exact h.link _ hi
    | zero =>
      simp only [front,pow_succ,Nat.mul_assoc (2^(L 0)),show 2*(x-1)=u 0-1 by omega]
      exact h.link 0 hi

theorem new_run (h : Runs n L u E) (hx : 3 < x) (hp : x.Prime)
    (hu : u 0 = 2*d*x-1) (hd : 2 ≤ d) (h0 : E 0 0 = 1) :
    Runs (n+1) (front 0 L) (front x u) (extend d E) := by
  constructor
  · intro i hi
    cases i with
    | succ i => exact h.pure i (by omega)
    | zero =>
      refine ⟨hx,?_⟩
      intro j hj
      change j ≤ 0 at hj
      simpa [front,show j=0 by omega,show 1+(x-1)=x by omega] using hp
  · intro i hi
    cases i with
    | succ i => exact h.link i (by omega)
    | zero => simpa [front,extend,h0,show 1+(x-1)=x by omega] using And.intro hd hu
  · rintro (_|i) (_|k) (_|j) hik hkj hj <;> try omega
    · simp only [extend]
      rcases k with _|k
      · simp [h0]
      · rw [h.mult 0 (k+1) j (by omega) (by omega) (by omega),Nat.mul_assoc]
    · exact h.mult i k j (by omega) (by omega) (by omega)

def totals (L : ℕ → ℕ) (n : ℕ) := ∑ i ∈ Finset.range (n+1), L i

theorem size_split (L : ℕ → ℕ) (hn : 0 < n) :
    totals L n = L 0 + inner L 0 n + L n := by
  have he : Finset.range n = insert 0 (Finset.Ioo 0 n) := by
    ext t;simp;omega
  unfold totals inner
  rw [Finset.sum_range_succ,he,Finset.sum_insert (by simp)]

theorem pack (h : Up x y s e) :
    ∃ (n : ℕ) (L u : ℕ → ℕ) (E : ℕ → ℕ → ℕ), Runs n L u E ∧
      E 0 0 = 1 ∧ E 0 n = e ∧ u 0 = x ∧ s = n + totals L n ∧
      ∀ k ≤ n, L k ≤ s ∧ u k ≤ x*2^(s-L k)*e := by
  induction h with
  | @nil t hx hp =>
    refine ⟨0,fun _ => 0,fun _ => t,fun _ _ => 1,⟨?_,by simp,by simp⟩,
      rfl,rfl,rfl,by simp [totals],by simp⟩
    intro i hi
    refine ⟨hx,?_⟩
    intro j hj
    simpa [show j=0 by omega,show 1+(t-1)=t by omega] using hp
  | @cons x y z s d e hx hp hd he hrest ih =>
    obtain ⟨n,L,u,E,hr,h0,he',hu,hs,hk⟩ := ih
    have hl := (basic hrest).1
    have hstep (i : ℕ) (hi : i ≤ n) : u i ≤ x*2^(s+1-L i)*(d*e) := by
      obtain ⟨hh,h'⟩ := hk i hi
      have h1 : y ≤ 2*d*x := by omega
      apply h'.trans
      rw [show s+1-L i = s-L i+1 by omega,pow_succ]
      exact (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ h1)).trans (by exact le_of_eq (by ring))
    rcases hd.eq_or_lt with rfl|hd'
    · refine ⟨n,_,_,E,head_run hr hx hp (by omega),h0,by simpa, rfl,?_,?_⟩
      · unfold totals at *
        rw [Finset.sum_range_succ'] at hs ⊢
        simp only [front]
        omega
      · intro i hi
        cases i with
        | zero =>
          simp only [front,one_mul,Nat.add_sub_add_right]
          have hm := Nat.le_mul_of_pos_right x (Nat.two_pow_pos (s-L 0))
          exact ⟨by have := (hk 0 hi).1;omega,hm.trans (Nat.le_mul_of_pos_right _ hl)⟩
        | succ i =>
          exact ⟨(hk _ hi).1.trans (Nat.le_succ _),hstep _ hi⟩
    · refine ⟨n+1,_,_,_,new_run hr hx hp (by omega) hd' h0,rfl,by simp [extend,he'],rfl,?_,?_⟩
      · unfold totals at *
        rw [Finset.sum_range_succ']
        simp only [front]
        omega
      · intro i hi
        cases i with
        | zero =>
          refine ⟨Nat.zero_le _,?_⟩
          exact (Nat.le_mul_of_pos_right x (Nat.two_pow_pos (s+1))).trans
            (Nat.le_mul_of_pos_right _ (Nat.mul_pos hd'.le hl))
        | succ i =>
          exact ⟨(hk i (by omega)).1.trans (Nat.le_succ _),hstep i (by omega)⟩

theorem short (hs : Supply W) (h : Up x y s e) (he : e < 2^W) :
    s ≤ scale W*x := by
  obtain ⟨n,L,u,E,hr,_,he',_,hlen,hk⟩ := pack h
  have hw : Nat.log 2 (E 0 n) ≤ W := by
    rw [he']
    exact (Nat.log_lt_of_lt_pow (by have := (basic h).1;omega) he).le
  have hm : ∃ k ≤ n, s ≤ L k + (3*W^2+W) := by
    by_cases hn : 0 < n
    · obtain ⟨k,hk,hb⟩ := all_but_one hs hr hw hn
      have ht := budget hr hn le_rfl
      have hh := Nat.pow_le_pow_left hw 2
      rw [size_split L hn] at hlen
      exact ⟨k,hk,by omega⟩
    · have hn' : n=0 := by omega
      refine ⟨0,Nat.zero_le _,?_⟩
      simp [hn',totals] at hlen
      omega
  obtain ⟨k,hkn,hkm⟩ := hm
  obtain ⟨hl,hu⟩ := hk _ hkn
  exact short_segment (hr.pure k hkn) (by have := (basic h).2.1;omega)
    (by omega : s ≤ L k + (s-L k)) (by omega) (hu.trans (Nat.mul_le_mul_left _ he.le))

/-- The open prefix accumulates factors until the next edge reaches the
    block threshold. r includes the original start and any omitted tail. -/
theorem greedy (hs : Supply W) (hw : 1 ≤ W)
    (pref : Up x y m e) (he : e < 2^W) (rest : Up y z s f) (hr : r ≤ x+m+s) :
    ∃ k, Blocks (2^W) (scale W) x (e*f) k r := by
  induction rest generalizing x m e with
  | @nil y hy hp =>
    have ht := short hs pref he
    have hc := (scale_conditions hw).1
    have := Nat.le_mul_of_pos_left x (show 0 < scale W by omega)
    rw [mul_one]
    exact ⟨0,Blocks.last (basic pref).1 (by nlinarith)⟩
  | @cons y v z s d f hy hp hd hv hn ih =>
    obtain ⟨_,hv',hp',_⟩ := basic hn
    have step := snoc pref hd hv hp'
    rw [← Nat.mul_assoc]
    by_cases hlt : e*d < 2^W
    · exact ih step hlt (by omega)
    have h1 := (scale_conditions hw).2.1
    obtain ⟨k,hk⟩ := ih (Up.nil hv' hp') (by omega) (by have := (basic step).2.2.2.2.2.1;omega)
    rw [one_mul] at hk
    have ht := short hs pref he
    have hb := (basic step).2.2.2.2.2.2.1
    exact ⟨k+1,Blocks.step (by omega) (by omega)
      (hb.trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide)
        (Nat.succ_le_succ ht)))) hk⟩

theorem up_bound (hs : Supply W) (hw : 1 ≤ W) (hbase : 20*scale W*2^W ≤ tower b)
    (h : Up x y s e) (hx : 5 ≤ x) :
    ∃ d : ℕ, s+1 ≤ tower (b+d) ∧ 4*2^(s+W*d) < y := by
  obtain ⟨hc,ha,hu⟩ := scale_conditions hw
  obtain ⟨k,hk⟩ := greedy hs hw (Up.nil (by omega : 3 < x) (basic h).2.2.1) ha h
    (by omega : s+1 ≤ x+0+s)
  rw [one_mul] at hk
  obtain ⟨d,h1,h2⟩ := tower_product hk hc ha hu hx hbase
  have ht := (basic h).2.2.2.2.2.2.2
  have hh := Nat.mul_le_mul_right e (show 4*x ≤ 5*(x-1) by omega)
  have he : 4*(2^W)^d ≤ (x-1)*e := by nlinarith
  have := Nat.mul_le_mul_left (2^s) he
  have hy := (basic h).2.2.2.1
  have hlt : 2^s*(x-1)*e < y := by omega
  refine ⟨d,h1,?_⟩
  rw [pow_add,pow_mul]
  nlinarith

theorem to_up (h : Descent u s) (hl : ∀ i ≤ s, 5 ≤ u i) :
    ∃ e, Up (u s) (u 0) s e := by
  induction s with
  | zero => exact ⟨1,Up.nil (by have := hl 0 le_rfl;omega) (h.1 0 le_rfl)⟩
  | succ s ih =>
    have h0 : Descent u s := ⟨fun i hi => h.1 i (by omega),fun i hi => h.2 i (by omega)⟩
    obtain ⟨e,he⟩ := ih h0 (fun i hi => hl i (by omega))
    obtain ⟨hv,ht⟩ := h.2 s (by omega)
    obtain ⟨a,ha⟩ := hv
    have hu := hl (s+1) le_rfl
    have hp := h.1 (s+1) le_rfl
    have hd : 2 ∣ u s+1 := by
      have := hl s (by omega)
      have := (h.1 s (by omega)).eq_two_or_odd
      omega
    rw [ha] at hd
    have h2 := (Nat.prime_two.dvd_mul.mp hd).resolve_left (by have := hp.eq_two_or_odd;omega)
    obtain ⟨d,rfl⟩ := h2
    have hd' : 1 ≤ d := by by_contra! hh;rw [show d=0 by omega,mul_zero,mul_zero] at ha;omega
    exact ⟨d*e,Up.cons (by omega) hp hd' (by rw [Nat.mul_comm (2*d),← ha];omega) he⟩

/-- At most two vertices at the bottom have to be discarded to get a
    chain starting at a prime at least five. The tower still bounds the
    original number of vertices. -/
theorem descent_bound (hs : Supply W) (hw : 1 ≤ W) (hbase : 20*scale W*2^W ≤ tower b)
    (h : Descent u s) (hlen : 2 ≤ s) :
    ∃ d : ℕ, s+1 ≤ tower (b+d) ∧ 2^(s+W*d) < u 0 := by
  let m := s-2
  have hm : m ≤ s := Nat.sub_le _ _
  have hh : Descent u m := ⟨fun i hi => h.1 i (hi.trans hm),fun i hi => h.2 i (hi.trans_le hm)⟩
  have hl (i : ℕ) (hi : i ≤ m) : 5 ≤ u i := by
    have ht := size h (hi.trans hm)
    have h2 := Nat.pow_le_pow_right (by decide : 0 < 2) (by unfold m at hi;omega : 2 ≤ s-i)
    omega
  obtain ⟨e,he⟩ := to_up hh hl
  obtain ⟨hc,ha,hu⟩ := scale_conditions hw
  have hx := hl m le_rfl
  have hr : s+1 ≤ u m+0+m := by unfold m at *;omega
  obtain ⟨k,hk⟩ := greedy hs hw (Up.nil (by omega) (hh.1 m le_rfl)) ha he hr
  rw [one_mul] at hk
  have ht := (basic he).2.2.2.2.2.2.2
  have hy := hl 0 (Nat.zero_le _)
  have hg : 2^s*(u m-1)*e < 4*u 0 := by
    rw [show s=m+2 by unfold m;omega,pow_add]
    have hlt : 2^m*(u m-1)*e < u 0 := by omega
    nlinarith
  obtain ⟨d,h1,h2⟩ := tower_top hk hc ha hu hx hbase hg
  exact ⟨d,h1,by rw [pow_add,pow_mul];exact h2⟩

theorem descent_144 (hs : Supply 144) (h : Descent u s) (hlen : 2 ≤ s) :
    ∃ d : ℕ, s+1 ≤ tower (5+d) ∧ 2^(s+144*d) < u 0 :=
  descent_bound hs (by decide) base_five h hlen

theorem descent_2048 (hs : Supply 2048) (h : Descent u s) (hlen : 2 ≤ s) :
    ∃ d : ℕ, s+1 ≤ tower (6+d) ∧ 2^(s+2048*d) < u 0 :=
  descent_bound hs (by decide) base_six h hlen

theorem descent_four (h : Descent u s) (hlen : 2 ≤ s) :
    ∃ d : ℕ, s+1 ≤ tower (5+d) ∧ 2^(s+4*d) < u 0 :=
  descent_bound supply_four (by decide) (seed_of_limit (b := 4) (by decide +kernel)) h hlen

#print axioms basic
#print axioms snoc
#print axioms head_run
#print axioms new_run
#print axioms size_split
#print axioms pack
#print axioms short
#print axioms greedy
#print axioms up_bound
#print axioms to_up
#print axioms descent_bound
#print axioms descent_144
#print axioms descent_2048
#print axioms descent_four

end OrbitChain.Spacing
