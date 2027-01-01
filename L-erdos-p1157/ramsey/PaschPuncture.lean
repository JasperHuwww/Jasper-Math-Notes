import Init

/-!
Finite normalized calculation for pasch-gluing §3. Letters 1, 2 and 3
are the nonzero binary pairs, with addition given by Nat.xor.
Charts on the three edges through vertex 0 agree. The common linear
normalization gives constant 1 at that vertex. Only the two possible
splits at 01 and 02 are used.
-/

namespace Ramsey.PaschPuncture

def letters : List Nat := [1,2,3]
def codes : List Nat := [0,1,2,3,4,5]

/-- Images of the three letters in lexicographic order. -/
def perm (code x : Nat) : Nat :=
  match code with
  | 0 => x
  | 1 => if x == 1 then 1 else 5 - x
  | 2 => if x == 3 then 3 else 3 - x
  | 3 => if x == 3 then 1 else x+1
  | 4 => if x == 1 then 3 else x-1
  | _ => 4-x

def inv (c : Nat) : Nat := if c == 3 then 4 else if c == 4 then 3 else c

/-- Split between 0 and j. The other vertices are r and s.
A, B and C denote the transitions r to j, s to j and r to s. -/
def hasSplit (A B C cj cr cs : Nat) : Bool :=
  letters.any fun v => letters.any fun x => letters.any fun y =>
    let a := cr ^^^ v ^^^ x
    let b := cs ^^^ perm C v ^^^ y
    let z := 1 ^^^ x ^^^ y
    a != 0 && b != 0 && z != 0 &&
    (let w := cj ^^^ perm A a ^^^ perm B b
     w != 0 && z != w)

/-- a, b and c denote the charts 21, 31 and 32. -/
def certified (a b c i j k : Nat) : Bool :=
  (a == 0 && b == 0 && c == 0 && (1 ^^^ i ^^^ j ^^^ k) == 0) ||
  hasSplit a b (inv c) i j k || hasSplit (inv a) c (inv b) j i k

def checkFirst (a : Nat) : Bool :=
  codes.all fun b => codes.all fun c => letters.all fun i =>
    letters.all fun j => letters.all fun k => certified a b c i j k

set_option maxHeartbeats 6000000 in
theorem check0 : checkFirst 0 = true := by decide +kernel

set_option maxHeartbeats 6000000 in
theorem check1 : checkFirst 1 = true := by decide +kernel

set_option maxHeartbeats 6000000 in
theorem check2 : checkFirst 2 = true := by decide +kernel

set_option maxHeartbeats 6000000 in
theorem check3 : checkFirst 3 = true := by decide +kernel

set_option maxHeartbeats 6000000 in
theorem check4 : checkFirst 4 = true := by decide +kernel

set_option maxHeartbeats 6000000 in
theorem check5 : checkFirst 5 = true := by decide +kernel

theorem allCharts : codes.all checkFirst = true := by
  simp only [codes, List.all_cons, check0, check1, check2, check3, check4, check5]
  rfl

theorem normalized (a b c i j k : Nat) (ha : a ∈ codes) (hb : b ∈ codes) (hc : c ∈ codes)
    (hi : i ∈ letters) (hj : j ∈ letters) (hk : k ∈ letters)
    (h01 : hasSplit a b (inv c) i j k = false)
    (h02 : hasSplit (inv a) c (inv b) j i k = false) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ (1 ^^^ i ^^^ j ^^^ k) = 0 := by
  have H := List.all_eq_true.mp allCharts a ha
  unfold checkFirst at H
  simp only [List.all_eq_true] at H
  have h := H b hb c hc i hi j hj k hk
  simpa [certified, h01, h02, and_assoc] using h

#print axioms normalized

end Ramsey.PaschPuncture
