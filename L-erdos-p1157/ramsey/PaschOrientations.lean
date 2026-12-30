import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Arithmetic in pasch-intersections, pasch-orientations, hole-components.
The incidence pairings, graph estimates and asymptotic arguments are separate. -/
namespace Ramsey.PaschOrientations

theorem outsideAngles (p q A t : ℝ)
    (h : 6*p+q ≤ A) (g : t ≤ 2*(A-q)) :
    p+q ≤ A-5/12*t := by linarith

theorem freeTwo (p q r A t h e F D z : ℝ)
    (u : 6*p+q ≤ A) (v : t ≤ 2*(A-q))
    (i : h ≤ F+3*z) (j : F+9*r ≤ D) (k : 4*p+2*q-h-e ≤ t) :
    9*(p+q+r) ≤ D+7*A+3*z+e-25/12*t := by linarith

theorem cut (a : ℝ) :
    a^2/2 + 7*(1-2*a)^2/8 - 9*5/624*(1+a+a^2)
      = (817*a^2-743*a+167)/208 := by ring

theorem root (a : ℝ) :
    (1634*a-743)^2-6293 = 3268*(817*a^2-743*a+167) := by ring

theorem arrows (F z0 z1 z2 J : ℝ)
    (h : 3*F=3*z0+2*z1+z2) (g : J=2*z1+2*z2) :
    3*F-J=3*z0-z2 ∧ 3*(F-z2)=3*z0+2*z1-2*z2 := by
  constructor <;> linarith

theorem point (N p j L : ℝ)
    (h : L=N/2-12*p+2*j) (g : 0 ≤ j) :
    N/24-L/12 ≤ p := by linarith

theorem marked (W N D D' L C F : ℝ)
    (h : 12*W+3*D+2*D' ≤ 5*N/2+18*C+936*F)
    (g : N*L ≤ 2*D) (i : 0 ≤ D') :
    24*W+3*N*L ≤ 5*N+36*C+1872*F := by linarith

theorem bothDeficits (p r M L W d f z C b u x : ℝ)
    (h : 624*p+6*d+4*f=30*M+36*z+128*r-10*L)
    (w : W=624*p-12*(b+u))
    (t : 36*z ≤ 36*C+12*b) (s : 128*r=16*x+32/3*u) :
    W+6*d+4*f+4/3*u ≤ 30*M+36*C+16*x-10*L := by linarith

theorem gramMargin (w : ℝ) (h : 1/10 ≤ w) :
    (1/2500 : ℝ)^2 < w*(1/600)^2 := by linarith

theorem fixedIndex {α : Type*} (p q : α → α) (i : α)
    (inv : ∀ t, p (p t) = t)
    (hit : p (p i) = q i ∨ p (q i) = p i ∨ q (p i) = p i) :
    ∃ j, q j = j := by
  rcases hit with h | h | h
  · exact ⟨i, h.symm.trans (inv i)⟩
  · exact ⟨i, (inv (q i)).symm.trans ((congrArg p h).trans (inv i))⟩
  · exact ⟨p i, h⟩

theorem involutions {α : Type*} (p q r : α → α)
    (ip : ∀ t, p (p t) = t) (iq : ∀ t, q (q t) = t)
    (ir : ∀ t, r (r t) = t) (hit : ∀ t, p (q t) = r t) (t : α) :
    p (q t) = q (p t) ∧ p (r t) = r (p t) ∧ q (r t) = r (q t) := by
  have rev (x : α) : q (p x) = r x := by
    calc
      q (p x) = r (r (q (p x))) := (ir _).symm
      _ = r x := by rw [← hit (q (p x)), iq, ip]
  constructor
  · exact (hit t).trans (rev t).symm
  constructor
  · rw [← hit t, ip, ← rev (p t), ip]
  · rw [← rev t, iq, ← hit (q t), iq]

#print axioms outsideAngles
#print axioms freeTwo
#print axioms cut
#print axioms root
#print axioms arrows
#print axioms point
#print axioms marked
#print axioms bothDeficits
#print axioms gramMargin
#print axioms fixedIndex
#print axioms involutions
end Ramsey.PaschOrientations
