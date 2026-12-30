import Mathlib.Tactic.Linarith
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum

/-! Arithmetic in the connected component reduction. Adjacency, induction
    on a tree, and the finite census are combinatorial inputs. -/
namespace RamseyClusters

/-- Two leaf supports fit after both leaves are removed. -/
theorem fill (t base one left right : ℤ)
    (small : one < t) (exclusive : base + 5 ≤ one)
    (lhs : left ≤ 3) (rhs : right ≤ 3) :
    base + left + right ≤ t := by omega

/-- The nonconcurrent case in the four-block cover calculation. -/
theorem coverCase (m p L a l : ℤ)
    (size : 9 ≤ m) (cost : p ≤ m-6) (lower : 2*(m-1) ≤ L)
    (upper : L+2*l ≤ 4*a) (type : a=5 ∧ 1≤l ∨ a=6 ∧ 3≤l)
    (privateLoss : p < 4 → L+2*l ≤ 4*a-4) :
    m = 10 ∧ p = 4 ∧ L = 18 ∧ (a=5 ∧ l=1 ∨ a=6 ∧ l=3) := by
  omega

/-- If a connected set of components has nonnegative excess,
    the repeated block count is at most five through order sixteen. -/
theorem clusterBound (m p R E : ℤ)
    (small : m ≤ 16) (hp : 0 ≤ p) (nonneg : 0 ≤ E)
    (pairs : 2*(m+2*p) ≤ (p+3)*(p+2))
    (fans : E ≤ m-p-6-R) :
    R ≤ 5 ∧ (5 ≤ R → m = 16 ∧ p = 5 ∧ R = 5 ∧ E = 0) := by
  by_cases h : 5 ≤ R
  · have hu : p ≤ 5 := by omega
    interval_cases p <;> norm_num at * <;> omega
  · omega

/-- Arithmetic alternative when a short support calculation supplies
    the lower bound for repeated blocks at a positive member. -/
theorem positiveCase (m p R E q : ℤ)
    (small : m ≤ 16) (le : q ≤ p) (nonneg : 0 ≤ E)
    (fans : E ≤ m-p-6-R)
    (witness : 5 ≤ R ∨ 11 ≤ q+R) : 5 ≤ R := by
  omega

/-- Three nonnegative members would already exceed the repetition budget. -/
theorem threeMembers (m R a b c : ℤ) (small : m ≤ 16) (bound : R ≤ 5)
    (ha : 9 ≤ a) (hb : 9 ≤ b) (hc : 9 ≤ c)
    (total : a+b+c ≤ m+R) : False := by omega

end RamseyClusters
#print axioms RamseyClusters.fill
#print axioms RamseyClusters.coverCase
#print axioms RamseyClusters.clusterBound
#print axioms RamseyClusters.positiveCase
#print axioms RamseyClusters.threeMembers
