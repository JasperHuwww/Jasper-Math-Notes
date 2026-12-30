import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Local verification of the private-block count and the scalar
    induction. The projected forests and triangle incidences are inputs. -/
namespace RamseyPeeling

/-- Two counts made in the forests of the blocks with a private point.
    J counts joins and B counts angles with just one such block.
    P counts angles with two such blocks. -/
theorem incidence (A a B P C J J₀ L l : ℤ)
    (angles : A = a+B+P) (triangles : L-l = B+2*P-C-P)
    (total : 3*L = J₀+J+P)
    (paths : J+2*P = 2*(B+2*P-C))
    (crossing : J ≤ 2*B) (inner : J₀ ≤ 4*a) :
    (3*L-2*A)-(3*l-2*a) = A-a-3*C ∧ 3*L-2*A ≤ 2*a-C := by
  constructor <;> linarith

noncomputable def alpha : ℝ := (5 - Real.sqrt 21) / 2

theorem scalar :
    0 < alpha ∧ alpha < 1 ∧ alpha*(5-alpha)=1 := by
  have sq := Real.sq_sqrt (show (0:ℝ) ≤ 21 by norm_num)
  have nn := Real.sqrt_nonneg (21:ℝ)
  unfold alpha
  constructor
  · nlinarith
  constructor <;> nlinarith

/-- Induction step after removing all blocks with a private point. -/
theorem inductionStep (A a C E e : ℝ) (prev : e ≤ alpha*a)
    (count : E-e = A-a-3*C) (internal : E ≤ 2*a-C)
    (budget : E+6 ≤ C) : E ≤ alpha*A := by
  obtain ⟨pos,lt,eq⟩ := scalar
  have h : E ≤ a := by linarith
  have he := mul_le_mul_of_nonneg_left h (show 0 ≤ 1-alpha by linarith)
  have bound : (5-alpha)*E ≤ A := by linarith
  have q := mul_le_mul_of_nonneg_left bound pos.le
  rwa [← mul_assoc, eq, one_mul] at q

/-- Goodman comparison after peeling. V is the limiting mean square
    deviation of the red shadow degree from one half. -/
theorem bias (D V : ℝ) (degree : D = 1/2+2*V)
    (goodman : 3*D/2-1/2 ≤ (2+alpha)*D/4) :
    V ≤ (2*Real.sqrt 21-9)/12 := by
  have sq := Real.sq_sqrt (show (0:ℝ) ≤ 21 by norm_num)
  have h : 0 < 4-alpha := by linarith [scalar.2.1]
  apply le_of_mul_le_mul_left _ h
  unfold alpha at *
  nlinarith [congrArg (fun x : ℝ => x*Real.sqrt 21) degree]

/-- Finite inequality. T is the sum of the two triangle densities,
    M and B are normalized by the cube of the order, X is the number
    of counted configurations times choose(k,2) with the same scaling.
    The quantity t is k-2 and z is the reciprocal of the order. -/
theorem finiteCount (T V η M B X t z : ℝ)
    (low : 3*(1/2+2*V)/2-1/2-3*η ≤ T)
    (high : T ≤ 6*M+2*(2+alpha)*((1/2+2*V)/8-3*M/2)+2*(2-alpha)*B)
    (rare : B ≤ X+t*M/2) (hm : M ≤ z/6) (pm : 0 ≤ M) (pt : 0 ≤ t) :
    (4-alpha)/2*(V-(2*Real.sqrt 21-9)/12)-3*η-(2-alpha)*t*z/6 ≤
      2*(2-alpha)*X := by
  obtain ⟨pos,lt,_⟩ := scalar
  have eq : (4-alpha)/2*((2*Real.sqrt 21-9)/12) = alpha/8 := by
    unfold alpha
    nlinarith [Real.sq_sqrt (show (0:ℝ) ≤ 21 by norm_num)]
  have q := mul_le_mul_of_nonneg_left rare (show 0 ≤ 2-alpha by linarith)
  have w := mul_le_mul_of_nonneg_left hm
      (mul_nonneg (show 0 ≤ 2-alpha by linarith) pt)
  linarith only [low, high, q, w, eq, mul_nonneg pos.le pm]

end RamseyPeeling
#print axioms RamseyPeeling.incidence
#print axioms RamseyPeeling.scalar
#print axioms RamseyPeeling.inductionStep
#print axioms RamseyPeeling.bias
#print axioms RamseyPeeling.finiteCount
