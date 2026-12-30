import OrbitLongRuns

/- Add 7 to the moduli 11 and 13. The potential at residue r is
   64 plus the r-th base-512 digit. Reproduction in orbit_long_seven.py. -/
namespace OrbitChain.Spacing.LongRuns.Seven
open OrbitChain.Contact

variable {i j l r d x y n : ℕ} {L X : ℕ → ℕ} {E : ℕ → ℕ → ℕ}

def packed : ℕ := 14013803108901398886484537963969800353916254025336258567709303761339709976785020160697332530979164676430437386529861924428467136432948966874978933175794694174516545149830627791023310117435243801936952689641259631869627792990717260515884928162387390374264172217337041372642398343590936115297089040975141092875367164960050624995382819418497810207739232637026542458091850602429712037379262225582613129101503306985302615520700575420605753725090178735593830585405994852747129349776376472571296629911484122981203169982320159302780901083039360097933912066945723755946167190108426771421843809291589370060550028179085275216319045284064682231974871833812515656219355483991794764915637955917470985702531456573944964417944871427626039396034269371365084153119670117520965142089141166640461700701427716701382191205146312687521513568526085357984420187534580179564964984311836679279781699421949016091474680471912031055933497076800877517832103319491250387459416888483811538483857645093386817596219986043110009839792131969905660952936826348088660670616453425888889064613476123642507225291882889186730663819436381708952710501758225045811560632615652353741722906459729216946602819573342018444607132241810170635866719227168509815782918534875339348690029129839409101280454205214143676181497536366664313491830395401039092026426196641523645126182905577425205472877179641362904293298551282032255941509606853908365353683277653551409200186510212079495367954950698426534810835898523422381052525973289723467984710130024282388897940529132274593937172892971164219633327393492222539289909287379597831490818278262899756207689850522752972940553247234376507304345081154588802537013017626079276706717819251123833349085418400161306220934429575349848615086910249902042866170053607560661175604737825677780379186507600948828921484004691158647826814128099250082304202326765308089627088019990971829233012923065879215159111036616149450073426196066498785795297028496591379000939125439608560989068862483261270315588645172032072052870595130346236181471222337870108996875897096566166635859072017033656953487086835159241650136212755943218883591957493375081817873192555183144763665202394925528604969742923971564930381594415567163045015442077806249259013834889409208019652897276662054234456719194364783005974172469787798688272407402292341355175824424796083856648703677281650177300538336646745980923627738189087562632229001525772269329696398341872377662230381349492463063940818195226372876205272324764717496858087056241085610331967760019957321899661335875936869918893382227612079480336984632798003899725074454730128390721171679125136079373241231926621262175415050261734407397165452244842922790329685026096449345536

def w (r : ℕ) := min 392 (64 + packed / 512^r % 512)
def ok (l r : ℕ) : Bool :=
  (List.range (l+1)).all fun j =>
    decide ((1+2^j*r)%7 ≠ 0 ∧ (1+2^j*r)%11 ≠ 0 ∧ (1+2^j*r)%13 ≠ 0)
def dest (d l r : ℕ) := (2*d*(2^l*r)+2*(d-1))%1001
def check (r : ℕ) : Bool :=
  !ok 4 r || ((List.range 10).all fun j =>
    !ok (4+j) r || [16,46,61,76,91,106,121,136,151].all fun d =>
      let y := dest d (4+j) r
      !ok 4 y || decide (27 * w r ≤ d * w y))

set_option maxHeartbeats 20000000 in
set_option maxRecDepth 32768 in
theorem table : (List.range 1001).all check = true := by decide +kernel

theorem bounds (r : ℕ) : 64 ≤ w r ∧ w r ≤ 392 := by unfold w;omega
theorem valid (hx : x = 1 ∨ Pure l x) (hl : 4 ≤ l) :
    ok l ((x-1)%1001) = true := by
  apply List.all_eq_true.mpr
  intro j hj
  apply decide_eq_true
  rcases hx with rfl|hx
  · simp
  have h1 := FiniteCost.fifteen hx (by omega)
  have := hx.1
  have h2 := hx.2 j (by have := List.mem_range.mp hj;omega)
  have h3 := Nat.le_mul_of_pos_left (x-1) (Nat.two_pow_pos j)
  have h4 : 15 < 1+2^j*(x-1) := by omega
  have he : 1+2^j*((x-1)%1001) ≡ 1+2^j*(x-1) [MOD 1001] :=
    ((Nat.mod_modEq _ _).mul_left _).add_left _
  have h7 := he.of_dvd (by decide : 7 ∣ 1001)
  have h5 := he.of_dvd (by decide : 11 ∣ 1001)
  have h6 := he.of_dvd (by decide : 13 ∣ 1001)
  unfold Nat.ModEq at h7 h5 h6
  rw [h7,h5,h6]
  constructor
  · intro hn
    rcases h2.eq_one_or_self_of_dvd 7 (Nat.dvd_iff_mod_eq_zero.mpr hn) with h|h <;> omega
  constructor
  · intro hn
    rcases h2.eq_one_or_self_of_dvd 11 (Nat.dvd_iff_mod_eq_zero.mpr hn) with h|h <;> omega
  · intro hn
    rcases h2.eq_one_or_self_of_dvd 13 (Nat.dvd_iff_mod_eq_zero.mpr hn) with h|h <;> omega


theorem shorten_mod (hx : x = 1 ∨ Pure l x) (hl : 4 ≤ l) :
    ∃ t, 4 ≤ t ∧ t < 14 ∧ t ≤ l ∧
      2^t*(x-1) ≡ 2^l*(x-1) [MOD 1001] := by
  induction l using Nat.strong_induction_on with
  | ind l ih =>
    by_cases h : l < 14
    · exact ⟨l,hl,h,le_rfl,Nat.ModEq.refl _⟩
    have hh : 143 ∣ x-1 := by
      rcases hx with rfl|hx
      · simp
      have := FiniteCost.fifteen hx (by omega)
      have := hx.1
      have h₁ : 11 ∣ x-1 := sweep_dvd (by decide) (by omega) (by decide +kernel) (by omega) hx.2
      have h₂ : 13 ∣ x-1 := sweep_dvd (by decide) (by omega) (by decide +kernel) (by omega) hx.2
      omega
    obtain ⟨t,ha,hb,hc,he⟩ := ih (l-3) (by omega) (shorten hx (by omega)) (by omega)
    refine ⟨t,ha,hb,by omega,he.trans ?_⟩
    have hm : 2^l*(x-1) = 8*(2^(l-3)*(x-1)) := by
      rw [← Nat.mul_assoc 8,show (8:ℕ)=2^3 by decide,← pow_add,Nat.add_sub_of_le (by omega : 3≤l)]
    rw [hm]
    have := dvd_mul_of_dvd_right hh (2^(l-3))
    unfold Nat.ModEq
    omega


theorem price27 (hx : x = 1 ∨ Pure l x) (hy : Pure r y) (hl : 4 ≤ l)
    (hr : 4 ≤ r) (hd : 2 ≤ d) (he : y = 2*d*(1+2^l*(x-1))-1) :
    27 * w ((x-1)%1001) ≤ d * w ((y-1)%1001) := by
  by_cases hh : 166 ≤ d
  · have := Nat.mul_le_mul hh (bounds ((y-1)%1001)).1
    have := (bounds ((x-1)%1001)).2
    omega
  have hx' : 15 ∣ x-1 := hx.elim (by rintro rfl;simp)
    (fun h => FiniteCost.fifteen h (by omega))
  have hy' := FiniteCost.fifteen hy (by omega)
  have hz := dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hx' (2^l)) (2*d)
  have h1 : y-1 = 2*d*(2^l*(x-1))+2*(d-1) := by
    rw [he,Nat.mul_add,Nat.mul_one];omega
  have hmem : d ∈ [16,46,61,76,91,106,121,136,151] := by
    simp only [List.mem_cons,List.not_mem_nil,or_false]
    have := gap hx hy hl hr hd he
    omega
  obtain ⟨t,ha,hb,hc,hm⟩ := shorten_mod hx hl
  have ht : dest d t ((x-1)%1001) = (y-1)%1001 := by
    rw [h1]
    exact ((((Nat.mod_modEq _ 1001).mul_left (2^t)).trans hm).mul_left (2*d)).add_right _
  have htest := List.all_eq_true.mp table ((x-1)%1001)
    (List.mem_range.mpr (by omega))
  simp only [check,valid (shorten hx hl) le_rfl,Bool.not_true,Bool.false_or] at htest
  have hh' := List.all_eq_true.mp htest (t-4) (List.mem_range.mpr (by omega))
  simp only [Nat.add_sub_of_le ha,valid (shorten hx hc) ha,Bool.not_true,Bool.false_or] at hh'
  have hfinal := List.all_eq_true.mp hh' d hmem
  have hyr : y = 1 ∨ Pure r y := Or.inr hy
  simpa only [ht,valid (shorten hyr hr) le_rfl,Bool.not_true,Bool.false_or,
    decide_eq_true_eq] using hfinal


/-- The subinterval can begin or end inside a longer path. -/
theorem segment (hi : i < j)
    (hx : ∀ a, i ≤ a → a ≤ j → X a = 1 ∨ Pure (L a) (X a))
    (hy : ∀ a, i < a → a ≤ j → Pure (L a) (X a))
    (hl : ∀ a, i ≤ a → a ≤ j → 4 ≤ L a)
    (he : ∀ a, i ≤ a → a < j → 2 ≤ E a (a+1) ∧
      X (a+1) = 2*E a (a+1)*(1+2^L a*(X a-1))-1)
    (hm' : ∀ a b, i < a → a < b → b ≤ j → E i b = E i a * E a b) :
    27^(j-i) * w ((X i-1)%1001) ≤ E i j * w ((X j-1)%1001) ∧
    (E i j = 16^(j-i) ∨ 2*16^(j-i) ≤ E i j) := by
  induction j with
  | zero => omega
  | succ j ih =>
    have h1 := hx j (by omega) (by omega)
    have h2 := hy (j+1) hi le_rfl
    have h3 := hl j (by omega) (by omega)
    have h4 := hl (j+1) hi.le le_rfl
    obtain ⟨hd,hlink⟩ := he j (by omega) (by omega)
    have hp := price27 h1 h2 h3 h4 hd hlink
    have hgap := gap h1 h2 h3 h4 hd hlink
    have hd' : E j (j+1) = 16 ∨ 2*16 ≤ E j (j+1) := by omega
    rcases (show i ≤ j by omega).eq_or_lt with rfl|hij
    · simpa only [show i+1-i=1 by omega,pow_one] using And.intro hp hd'
    obtain ⟨hleft,hright⟩ := ih hij
      (fun a ha hb => hx a ha (by omega))
      (fun a ha hb => hy a ha (by omega))
      (fun a ha hb => hl a ha (by omega))
      (fun a ha hb => he a ha (by omega))
      (fun a b ha hb hc => hm' a b ha hb (by omega))
    rw [hm' j _ hij (by omega) le_rfl,show j+1-i=j-i+1 by omega,pow_succ,pow_succ 16]
    constructor
    · rw [Nat.mul_right_comm, Nat.mul_assoc (E i j)]
      calc
        _ ≤ E i j * w ((X j-1)%1001) * 27 := Nat.mul_le_mul_right _ hleft
        _ = E i j * (27 * w ((X j-1)%1001)) := by ring
        _ ≤ _ := Nat.mul_le_mul_left _ hp
    · rcases hright with ha|ha
      · rw [ha]
        rcases hd' with hb|hb
        · exact Or.inl (by rw [hb])
        right
        rw [Nat.mul_left_comm 2]
        exact Nat.mul_le_mul_left _ hb
      right
      rw [← Nat.mul_assoc]
      exact Nat.mul_le_mul ha (by omega)



def Bound (n e : ℕ) : Prop :=
  8 * 27^n ≤ 49 * e ∧ (e < 2^(4*n+1) → n ≤ 3)

theorem estimate {e a b : ℕ} (h : 27^n * w a ≤ e * w b)
    (hg : e = 16^n ∨ 2*16^n ≤ e) : Bound n e := by
  have hh := (Nat.mul_le_mul_left _ (bounds a).1).trans
    (h.trans (Nat.mul_le_mul_left _ (bounds b).2))
  have hl : 8 * 27^n ≤ 49 * e := by omega
  refine ⟨hl,?_⟩
  intro hc
  rw [pow_succ',pow_mul] at hc
  have he := hg.resolve_right hc.not_ge
  rw [he] at hl
  by_contra! h4
  obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le (show 4 ≤ n by omega)
  rw [hk,pow_add,pow_add] at hl
  have := Nat.pow_le_pow_left (show 16 ≤ 27 by decide) k
  have := Nat.pow_pos (by decide : 0 < 16) (n:=k)
  omega

theorem real (h : Runs n L X E) (hi : i < j) (hj : j ≤ n)
    (hl : ∀ a, i ≤ a → a ≤ j → 4 ≤ L a) : Bound (j-i) (E i j) := by
  have hs := segment hi (X:=X) (E:=E)
    (fun a _ hb => Or.inr (h.pure a (by omega)))
    (fun a _ hb => h.pure a (by omega)) hl
    (fun a _ hb => h.link a (by omega))
    (fun a b ha hb hc => h.mult i a b ha hb (by omega))
  exact estimate hs.1 hs.2

theorem marked (h : Marked n L X E) (hi : i < j) (hj : j ≤ n)
    (hl : ∀ a, i ≤ a → a ≤ j → 4 ≤ L a) : Bound (j-i) (E i j) := by
  have hs := segment hi (X:=X) (E:=E)
    (fun a _ hb => by
      by_cases ha : a=0
      · exact Or.inl (ha.symm ▸ h.first)
      exact Or.inr (h.pure a (by omega) (by omega)))
    (fun a ha hb => h.pure a (by omega) (by omega)) hl
    (fun a _ hb => h.link a (by omega))
    (fun a b ha hb hc => h.mult i a b ha hb (by omega))
  exact estimate hs.1 hs.2

theorem eight {e : ℕ} (h : Bound 8 e) : 2^35 < e := by
  have := h.1
  omega

theorem dyadic {e : ℕ} (h : Bound n e) : 2^(19*n) < 2^11 * e^4 := by
  have ht := Nat.pow_le_pow_left h.1 4
  rw [mul_pow,mul_pow,← pow_mul,Nat.mul_comm n,pow_mul] at ht
  have hh := Nat.pow_le_pow_left (by decide : 2^19 ≤ (27:ℕ)^4) n
  rw [pow_mul]
  have hu : 0 < e := by
    have := h.1
    have := Nat.pow_pos (by decide : 0<27) (n:=n)
    omega
  have := Nat.pow_pos hu (n:=4)
  omega

/-- Only steps touching a short run incur a correction. -/
def factor (l r : ℕ) :=
  if 4 ≤ r then (if 4 ≤ l then 1 else 14) else 83

def value (l x : ℕ) := if 4 ≤ l then w ((x-1)%1001) else 64

def losses (L : ℕ → ℕ) (n : ℕ) :=
  ∏ i ∈ Finset.range n, factor (L i) (L (i+1))

theorem extremes (l x : ℕ) :
    64 ≤ value l x ∧ value l x ≤ 392 := by
  unfold value
  split
  · exact bounds _
  · decide

theorem any_edge (hx : Pure l x) (hy : Pure r y) (hd : 2 ≤ d)
    (he : y = 2*d*(1+2^l*(x-1))-1) :
    27 * value l x ≤ (d*factor l r) * value r y := by
  have hh := Nat.mul_le_mul (hd) (extremes r y).1
  have h1 := (extremes l x).2
  rw [Nat.mul_right_comm (d)]
  by_cases hr : 4 ≤ r
  · by_cases hl : 4 ≤ l
    · simpa only [factor,value,ite_eq_left hr,ite_eq_left hl,Nat.mul_one] using
        price27 (.inr hx) hy hl hr hd he
    simp only [factor,ite_eq_left hr,ite_eq_right hl]
    rw [show value l x = 64 by simp [value,hl]]
    omega
  simp only [factor,ite_eq_right hr]
  omega

theorem path (h : Runs n L X E) (he : E 0 0 = 1) (hj : j ≤ n) :
    8 * 27^j ≤ 49 * (E 0 j * losses L j) := by
  have H (k : ℕ) (hk : k ≤ n) :
      27^k * value (L 0) (X 0) ≤ (E 0 k * losses L k) * value (L k) (X k) := by
    induction k with
    | zero => simp [he,losses]
    | succ k ih =>
      have hh := ih (by omega)
      obtain ⟨hd,hlink⟩ := h.link k hk
      have hp := any_edge (h.pure k (by omega)) (h.pure _ hk) hd hlink
      have heq : E 0 (k+1) = E 0 k * E k (k+1) := by
        by_cases h0 : k=0
        · simp [h0,he]
        exact h.mult 0 k _ (by omega) (by omega) hk
      have hl : losses L (k+1) = losses L k * factor (L k) (L (k+1)) :=
        Finset.prod_range_succ _ _
      rw [pow_succ,Nat.mul_right_comm,heq,hl]
      apply (Nat.mul_le_mul_right _ hh).trans
      rw [show E 0 k * E k (k+1) * (losses L k * factor (L k) (L (k+1))) =
        (E 0 k * losses L k) * (E k (k+1) * factor (L k) (L (k+1))) by ac_rfl,
        Nat.mul_assoc,Nat.mul_assoc (E 0 k * losses L k), Nat.mul_comm _ 27]
      exact Nat.mul_le_mul_left _ hp
  have hh := (Nat.mul_le_mul_left _ (extremes (L 0) (X 0)).1).trans
    ((H j hj).trans (Nat.mul_le_mul_left _ (extremes (L j) (X j)).2))
  omega

theorem miss {m s b P A : ℕ} (hm : 2 ≤ m)
    (h : Uncovered (2^m) (2^m) s b P A) :
    ∃ (n : ℕ) (L X : ℕ → ℕ) (E : ℕ → ℕ → ℕ), Runs n L X E ∧
      X 0 = b ∧ s = n + totals L n ∧ 2^s*E 0 n ≤ P ∧
      (2^s) * (8 * 27^n) ≤ 49 * (P * losses L n) := by
  obtain ⟨_,y,e,he,hlim,_⟩ := Density.real_path hm h
  obtain ⟨n,L,X,E,hr,h0,he',hx,hs,_⟩ := ReturnCost.Flank.Plans.pack_range he
  rw [← he'] at hlim
  refine ⟨n,L,X,E,hr,hx,hs,hlim,?_⟩
  apply (Nat.mul_le_mul_left _ (path hr h0 le_rfl)).trans
  apply le_trans _ (Nat.mul_le_mul_left 49
    (Nat.mul_le_mul_right _ (hlim)))
  exact le_of_eq (by ac_rfl)

#print axioms table
#print axioms bounds
#print axioms valid
#print axioms shorten_mod
#print axioms price27
#print axioms segment
#print axioms estimate
#print axioms real
#print axioms marked
#print axioms eight
#print axioms dyadic
#print axioms extremes
#print axioms any_edge
#print axioms path
#print axioms miss

end OrbitChain.Spacing.LongRuns.Seven
