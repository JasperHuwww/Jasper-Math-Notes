import OrbitSeedScale

/- Distinct divisors at the original scale. Large primes cannot be reused
   even at nonadjacent positions of a composite path. -/
namespace OrbitChain.SeedWord

open Period Centers
variable {s i j p b n K r H : ℕ} {w u : ℕ → ℕ}

theorem section_dvd (w : ℕ → ℕ) (h : i+j ≤ s) :
    productAt w i j ∣ total w s := by
  have ha : productAt w i j ∣ total w (i+j) := by
    unfold total
    rw [Finset.prod_range_add]
    exact dvd_mul_left _ _
  apply ha.trans
  conv_rhs => unfold total; rw [← Nat.add_sub_of_le h,Finset.prod_range_add]
  exact dvd_mul_right _ _

theorem repeated_small (hw : Legal w s) (hu : ∀ l < s, u l + 1 = w l * u (l+1))
    (hij : i < j) (hj : j ≤ s) (hi' : p ∣ u i) (hj' : p ∣ u j) :
    p < productAt w i (j-i) ∧ productAt w i (j-i) ≤ total w s := by
  have he := section_eq (i := i) (t := j-i) hu (by omega)
  rw [Nat.add_sub_of_le hij.le] at he
  have hd : p ∣ offsetAt w i (j-i) := by
    rw [← Nat.dvd_add_right hi',he]
    exact dvd_mul_of_dvd_right hj' _
  have hp : 1 ≤ offsetAt w i (j-i) := by
    have hh := Finset.single_le_sum (f := productAt w i)
      (fun l (_ : l ∈ Finset.range (j-i)) => Nat.zero_le _)
      (Finset.mem_range.mpr (show 0 < j-i by omega))
    simpa [productAt,offsetAt] using hh
  have hc := Returns.prod_offset (w := w) (i := i) (t := j-i)
    (fun l hl => (hw l hl).2) (by omega)
  exact ⟨(Nat.le_of_dvd hp hd).trans_lt hc,
    Nat.le_of_dvd (Nat.pos_of_ne_zero (nonzero hw)) (section_dvd w (by omega))⟩

def ManyHits : Prop :=
  ∀ K r H : ℕ, 1 ≤ K → 2 ≤ r → 1 ≤ H → ∃ N : ℕ, ∀ n ≥ N,
    let d := radius (K*r) n
    ∀ (w : ℕ → ℕ) (b : ℕ), Legal w d → (total w d)^r < 2^n →
      2^n < b → b < 2^(n+1) →
      (∀ p : ℕ, p.Prime → p ≤ total w d → Good w d b p) →
      ∃ S : Finset ℕ, H ≤ S.card ∧ ∀ p ∈ S, p.Prime ∧ total w d < p ∧
        Root r n p ∧ ¬ Good w d b p

theorem block_length (hk : 1 ≤ K) (hr : 2 ≤ r) (hh : 1 ≤ H)
    (hn : 32*(K*r)*H ≤ n) :
    ∃ t : ℕ, 1 ≤ t ∧ H*(t+1) ≤ radius (K*r) n ∧ n ≤ 64*(K*r)*H*t := by
  let t := n/(32*(K*r)*H)
  have hk' : 1 ≤ K*r := by nlinarith
  have hm : 0 < 32*(K*r)*H := Nat.mul_pos (by omega) hh
  have ht : 1 ≤ t := (Nat.le_div_iff_mul_le hm).mpr (by simpa using hn)
  have he : t*(32*(K*r)*H) ≤ n := Nat.div_mul_le_self _ _
  refine ⟨t,ht,?_,?_⟩
  · apply (Nat.le_div_iff_mul_le (by omega : 0 < 16*(K*r))).mpr
    have := Nat.mul_le_mul_left (H*(16*(K*r))) (show t+1 ≤ 2*t by omega)
    nlinarith
  · have hl : n < t*(32*(K*r)*H)+32*(K*r)*H := Nat.lt_div_mul_add hm
    have := Nat.le_mul_of_pos_right (32*(K*r)*H) ht
    nlinarith

theorem many_of_cover (h : OrbitCover) : ManyHits := by
  intro K r H hk hr hh
  have hk' : 1 ≤ K*r := by nlinarith
  have hK : 1 ≤ 64*(K*r)*H := Nat.mul_pos (by omega) hh
  obtain ⟨N,hs⟩ := orbit_cover_iff_sublinear.mp h _ hK
  refine ⟨max (max N 2) (32*(K*r)*H),?_⟩
  intro n hn d w b hw hc hb hb' hsmall
  obtain ⟨t,_,ht,ht'⟩ := block_length hk hr hh (by omega : 32*(K*r)*H ≤ n)
  change H*(t+1) ≤ d at ht
  obtain ⟨u,he,hu⟩ := path hw (by omega : 1 ≤ b)
  have size := fun i (hi : i ≤ d) => sized hw hr (by omega : 2 ≤ n) hc hb hb' hu he hi
  have hbad (a : Fin H) :
      ∃ i : ℕ, a.val*(t+1) ≤ i ∧ i < (a.val+1)*(t+1) ∧ i ≤ d ∧ ¬ (u i).Prime := by
    have hc' := (Nat.mul_le_mul_right (t+1) a.isLt).trans ht
    rw [Nat.succ_mul] at hc'
    by_contra! hgood
    apply ht'.not_gt (hs n (by omega) t (fun j => u (a.val*(t+1)+j)) ?_)
    constructor
    · intro j hj
      have hh' := size (a.val*(t+1)+j) (by omega)
      exact ⟨hh'.1,hh'.2.1,hgood _ (by omega) (by rw [Nat.add_mul,one_mul]; omega) (by omega)⟩
    · intro j hj
      exact ⟨w (a.val*(t+1)+j),(hu _ (by omega : a.val*(t+1)+j < d)).trans
        (by rw [Nat.add_assoc,Nat.mul_comm])⟩
  choose i hlo hhi hi hnp using hbad
  let f := fun a => (u (i a)).minFac
  have hp (a : Fin H) : (f a).Prime := by
    have := (size _ (hi a)).1
    have := Nat.two_pow_pos n
    exact Nat.minFac_prime (by omega)
  have hmiss (a : Fin H) : ¬ Good w d b (f a) :=
    fun h => (iff_rough hu he).mp h _ (hi a) (Nat.minFac_dvd _)
  have hgt (a : Fin H) : total w d < f a :=
    lt_of_not_ge (fun h => hmiss a (hsmall _ (hp a) h))
  have hne (a c : Fin H) (hac : a < c) : f a ≠ f c := by
    intro heq
    have hij := (hhi a).trans_le ((Nat.mul_le_mul_right (t+1) (show a.val+1 ≤ c.val from hac)).trans
      (hlo c))
    have hda : f a ∣ u (i a) := Nat.minFac_dvd _
    have hdc : f a ∣ u (i c) := heq.symm ▸ (show f c ∣ u (i c) from Nat.minFac_dvd _)
    obtain ⟨hl,hu'⟩ := repeated_small hw hu hij (hi c) hda hdc
    exact (hgt a).not_ge (hl.le.trans hu')
  have hf : Function.Injective f := by
    intro a c h
    rcases lt_trichotomy a c with ha | ha | ha
    · exact (hne a c ha h).elim
    · exact ha
    · exact (hne c a ha h.symm).elim
  refine ⟨Finset.univ.image f,?_,?_⟩
  · rw [Finset.card_image_of_injective _ hf]
    simp
  intro p hmem
  obtain ⟨a,_,rfl⟩ := Finset.mem_image.mp hmem
  exact ⟨hp a,hgt a,(size _ (hi a)).2.2 (hnp a),hmiss a⟩

theorem cover_of_many (h : ManyHits) : OrbitCover := by
  apply orbit_cover_iff_bands.mpr
  intro L hl
  obtain ⟨N,hN⟩ := h L 2 1 hl le_rfl le_rfl
  refine ⟨L,2,N,le_rfl,le_rfl,?_⟩
  intro m hm I hI
  have hzero : I = ∅ := by
    apply Finset.eq_empty_iff_forall_notMem.mpr
    intro n hn
    obtain ⟨hn',_,w,b,hw,hc,hb,hb',hs⟩ := hI n hn
    have hl' (p : ℕ) (hp : p ≤ total w (radius (L*2) n)) : Root 2 n p := by
      unfold Root
      rw [pow_mul]
      have h' := Nat.pow_lt_pow_left ((Nat.pow_le_pow_left hp 2).trans_lt hc) (by decide : 2 ≠ 0)
      rw [← pow_mul (2:ℕ) n 2] at h'
      exact h'.trans_le (Nat.pow_le_pow_right (by decide) (by omega))
    obtain ⟨S,hS,hp⟩ := hN n (hm.trans hn') w b hw hc hb hb'
      (fun p hpr hle => hs p hpr (hl' p hle))
    obtain ⟨p,hmem⟩ := Finset.card_pos.mp hS
    obtain ⟨hpr,_,hr,hnp⟩ := hp p hmem
    exact hnp (hs p hpr hr)
  simp [hzero]

theorem orbit_cover_iff_many : OrbitCover ↔ ManyHits := ⟨many_of_cover,cover_of_many⟩

#print axioms section_dvd
#print axioms repeated_small
#print axioms block_length
#print axioms many_of_cover
#print axioms cover_of_many
#print axioms orbit_cover_iff_many

end OrbitChain.SeedWord
