import OrbitFour

/- A fixed local obstruction for five positive powers of two.
   All finite checks are performed by kernel reduction. -/
namespace OrbitChain.Contact.Five

def sum5 (a b c d : ℕ) := 1 + 2^a + 2^b + 2^c + 2^d

abbrev four (a b c d A B C D : ℕ) : Prop :=
  a = A ∧ b = B ∧ c = C ∧ d = D

abbrev sorted12 (a b c d : ℕ) : Prop :=
  four a b c d 0 4 7 10 ∨ four a b c d 2 2 6 9 ∨
  four a b c d 3 5 5 9 ∨ four a b c d 3 6 8 8

set_option maxHeartbeats 6000000 in
theorem check12 : ∀ a b c d : Fin 12,
    a.val ≤ b.val → b.val ≤ c.val → c.val ≤ d.val →
    let s := sum5 a.val b.val c.val d.val
    s % 195 = 0 → (s+1)%7 ≠ 0 → (s+2)%7 ≠ 0 → (s+4)%7 ≠ 0 →
    sorted12 a.val b.val c.val d.val := by decide +kernel

abbrev Table (R t p A B C D x y z u : ℕ) : Prop :=
  ∀ i j k l : Fin t, let a := R*i.val+A
                     let b := R*j.val+B
                     let c := R*k.val+C
                     let d := R*l.val+D
                     sum5 a b c d % p = 0 → four a b c d x y z u

section Certificates
set_option maxHeartbeats 12000000
set_option maxRecDepth 8192

theorem first : Table 12 5 671 0 4 10 7 0 16 46 31 := by decide +kernel
theorem nine : Table 60 3 3439 0 16 46 31 0 136 46 91 := by decide +kernel
theorem seven : Table 60 7 2576099 0 16 46 31 0 316 106 211 := by decide +kernel
theorem eleven : Table 60 11 44287 0 16 46 31 0 496 166 331 := by decide +kernel
theorem thirteen : Table 60 13 6943 0 16 46 31 0 196 586 391 := by decide +kernel

abbrev Hits (s : ℕ) : Prop :=
  (s+2^0)%17 = 0 ∨ (s+2^1)%17 = 0 ∨ (s+2^2)%17 = 0 ∨ (s+2^6)%17 = 0 ∨ (s+2^7)%17 = 0 ∨
  (s+2^3)%353 = 0 ∨ (s+2^43)%353 = 0 ∨ (s+2^47)%353 = 0 ∨ (s+2^87)%353 = 0 ∨
  (s+2^12)%1009 = 0 ∨ (s+2^264)%1009 = 0 ∨
  (s+2^29)%1873 = 0 ∨ (s+2^146)%1873 = 0 ∨ (s+2^263)%1873 = 0 ∨ (s+2^380)%1873 = 0

theorem end16 : ∀ i j k l : Fin 2,
    Hits (sum5 (36036*i.val) (36036*j.val+27028)
      (36036*k.val+9010) (36036*l.val+18019)) := by decide +kernel

def R := 356430847981938430188345
def Q := 28296055212464815281650138085746655
def N := 360360

theorem period : 2^N ≡ 1 [MOD Q] := by decide +kernel

#print axioms check12
#print axioms thirteen
#print axioms end16
#print axioms period

end Certificates
end OrbitChain.Contact.Five
