import Std

/-! Exact scalar checks for horizontal-match §§6–12. This file checks only
closed rational inequalities, independently of the Python checker. -/
namespace Ramsey.HorizontalMatch

private def lower (p x : Rat) : Rat := ((p*p+1)*x-1)/(p-1)
private def slope (p x : Rat) : Rat :=
  p/(p-1)+1/p+x/(p*(p-1)*(1-p*x))

private def cap (p x : Rat) : Rat :=
  (p/(p-1)-p*x+x/p) / slope p x

private def base (p : Rat) : Bool :=
  let x := 1/(2*p-1)
  let y := 1/(2*p-2)
  let l := lower p x
  let u := cap p x
  let d := u-l
  let k := (p+1)/(p-1)
  let m := max ((p*p+1)*y/(p-1)) ((p/(p-1))^2-(p*p+1)*x/(p-1))
  let cost := max ((p+3)*k/2) ((7*(p+3)+p*(p+1))/(4*(p-1)))
  let gap := 2*l*(l-y)/(p-1)-m*(k+cost)*d
  decide (x ≤ y ∧ y < 1/p ∧ l > 9/20 ∧ u ≥ l ∧
          gap > 0 ∧ gap^2 > m^2*2*d*u/(p-1))

private def vertex (p x d v : Rat) : Bool :=
  let h := 1/(p-1)
  let c := p*h
  let k := (p+1)*h
  let l := lower p x
  let u := cap p x
  let y := min (h/2) ((1+(p-1)*u)/(p*p+1))
  let m := max (u+h) (c*c-(p*p+1)*x*h)
  let b₀ := (1+p^3*h-(p+1)*(p*p+1)*x)*h/2
  let b₁ := m*(1+(p+1)*p/2)
  let cost := fun (s t : Rat) =>
    let a := (1+t)/2
    h*(1-p*s)*(b₀*(1+a+a^2)+a^2*(1+t+t^2)*
         (b₁-b₀+m*(p^2-1)*p*t^2/(2*(1-p*t^2))))
  let small := max (cost (-1/p) (-1/p)) (cost (-1/p^2) (1/p^2))
  let e := c-p*x+x/p
  let eta := (c-1/p+x*(c^2-1)/(c*(1-p*x)))*l-(c+1/p)/4
  let sig := e*(u-l-d)-eta*v
  let upperT := y*(h*u+(c+1)*(u-l)/(2*k))/(c*(1-p*y))
  let r := 2*h*d+k*v
  let j := 2*h*(d-v)
  let charge := fun (z a : Rat) => (a*j+z/a)/2
  let mixed := (c^2-h)*(u*(d-v)+charge r (7/4))+
    c*upperT*(c*(d-v)+(d+v)/p)+c^2*charge v 1/2+c*charge (c*sig) (3/20)
  let total := mixed+(u+h)*r+small*(d-k*v)+k^2*b₀*v
  decide (0 < x ∧ x ≤ y ∧ y < 1/p ∧ l > 9/20 ∧ l > y ∧ l ≤ u ∧
          0 < b₀ ∧ b₀ < b₁ ∧ 0 < e ∧ 0 < eta ∧ 0 ≤ sig ∧
          0 ≤ v ∧ k*v ≤ d ∧ total < 2*h*l*(l-y))

private def sharp (p x : Rat) : Bool :=
  let c := p/(p-1)
  let k := (p+1)/(p-1)
  let d₀ := cap p x-lower p x
  let e := c-p*x+x/p
  let eta := (c-1/p+x*(c^2-1)/(c*(1-p*x)))*lower p x-(c+1/p)/4
  let z := d₀*e/(k*e+eta)
  vertex p x 0 0 && vertex p x d₀ 0 && vertex p x (k*z) z

set_option maxRecDepth 8192
set_option maxHeartbeats 3000000

theorem initial : base 3 = true := by decide +kernel

theorem exceptional :
    [5,7,11,13,17].all (fun (p : Rat) => sharp p (1/(2*p-1))) = true := by
  decide +kernel

theorem medium :
    (List.range 82).all (fun i => base ((i : Rat)+19)) = true := by
  decide +kernel

theorem numerical : sharp 3 (19818/100000) && sharp 5 (11101/100000) := by
  decide +kernel

#print axioms initial
#print axioms exceptional
#print axioms medium
#print axioms numerical

-- Independent check of horizontal-margin at all odd integers through 99.
-- Use the three-vertex test even when the basic test would suffice.
set_option maxHeartbeats 12000000 in
theorem margin :
    (List.range 49).all (fun i =>
       let p : Rat := 2*(i : Rat)+3
       sharp p (1/(2*p-1)-1/(80*p^3))) = true := by
  decide +kernel

#print axioms margin

end Ramsey.HorizontalMatch
