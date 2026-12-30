import OrbitParityNumbers
namespace OrbitChain.Spacing.ReturnCost.Duration.Parity

variable {a b w h x y t : ℕ}

def testAt (a b w t : ℕ) : Bool :=
  decide (side a t = 0 ∨ side b t = 0 ∨ side a t + side b t + t ≤ G w)

def small (a b w : ℕ) : Bool :=
  testAt a b w (min 2 (H a)) && testAt a b w (min 8 (H a)) &&
  testAt a b w (min 10 (H a)) && testAt a b w (H a)

def joinCheck (w : ℕ) : Bool :=
  (List.range (w/2+1)).all fun a =>
    let b := w-a
    decide (T a+T b ≤ T w) &&
    if 18 ≤ a then decide (G a + G b + H a ≤ G w) else small a b w

set_option maxHeartbeats 54000000
set_option maxRecDepth 16384

private theorem part0 : Meet.Batch joinCheck 0 24 := by decide +kernel
private theorem part24 : Meet.Batch joinCheck 24 48 := by decide +kernel
private theorem part48 : Meet.Batch joinCheck 48 72 := by decide +kernel
private theorem part72 : Meet.Batch joinCheck 72 96 := by decide +kernel
private theorem part96 : Meet.Batch joinCheck 96 120 := by decide +kernel
private theorem part120 : Meet.Batch joinCheck 120 144 := by decide +kernel
private theorem part144 : Meet.Batch joinCheck 144 168 := by decide +kernel
private theorem part168 : Meet.Batch joinCheck 168 192 := by decide +kernel
private theorem part192 : Meet.Batch joinCheck 192 216 := by decide +kernel
private theorem part216 : Meet.Batch joinCheck 216 240 := by decide +kernel
private theorem part240 : Meet.Batch joinCheck 240 264 := by decide +kernel
private theorem part264 : Meet.Batch joinCheck 264 288 := by decide +kernel
private theorem part288 : Meet.Batch joinCheck 288 312 := by decide +kernel
private theorem part312 : Meet.Batch joinCheck 312 336 := by decide +kernel
private theorem part336 : Meet.Batch joinCheck 336 360 := by decide +kernel
private theorem part360 : Meet.Batch joinCheck 360 384 := by decide +kernel
private theorem part384 : Meet.Batch joinCheck 384 408 := by decide +kernel
private theorem part408 : Meet.Batch joinCheck 408 432 := by decide +kernel
private theorem part432 : Meet.Batch joinCheck 432 456 := by decide +kernel
private theorem part456 : Meet.Batch joinCheck 456 480 := by decide +kernel
private theorem part480 : Meet.Batch joinCheck 480 504 := by decide +kernel
private theorem part504 : Meet.Batch joinCheck 504 528 := by decide +kernel
private theorem part528 : Meet.Batch joinCheck 528 552 := by decide +kernel
private theorem part552 : Meet.Batch joinCheck 552 576 := by decide +kernel
private theorem part576 : Meet.Batch joinCheck 576 600 := by decide +kernel
private theorem part600 : Meet.Batch joinCheck 600 624 := by decide +kernel
private theorem part624 : Meet.Batch joinCheck 624 648 := by decide +kernel
private theorem part648 : Meet.Batch joinCheck 648 672 := by decide +kernel
private theorem part672 : Meet.Batch joinCheck 672 696 := by decide +kernel
private theorem part696 : Meet.Batch joinCheck 696 720 := by decide +kernel
private theorem part720 : Meet.Batch joinCheck 720 744 := by decide +kernel
private theorem part744 : Meet.Batch joinCheck 744 772 := by decide +kernel

theorem joins : (List.range 772).all joinCheck = true :=
  Meet.Batch.all (Meet.Batch.join (Meet.Batch.join (Meet.Batch.join (Meet.Batch.join (Meet.Batch.join part0 part24) (Meet.Batch.join part48 part72)) (Meet.Batch.join (Meet.Batch.join part96 part120) (Meet.Batch.join part144 part168))) (Meet.Batch.join (Meet.Batch.join (Meet.Batch.join part192 part216) (Meet.Batch.join part240 part264)) (Meet.Batch.join (Meet.Batch.join part288 part312) (Meet.Batch.join part336 part360)))) (Meet.Batch.join (Meet.Batch.join (Meet.Batch.join (Meet.Batch.join part384 part408) (Meet.Batch.join part432 part456)) (Meet.Batch.join (Meet.Batch.join part480 part504) (Meet.Batch.join part528 part552))) (Meet.Batch.join (Meet.Batch.join (Meet.Batch.join part576 part600) (Meet.Batch.join part624 part648)) (Meet.Batch.join (Meet.Batch.join part672 part696) (Meet.Batch.join part720 part744)))))

#print axioms joins
end OrbitChain.Spacing.ReturnCost.Duration.Parity
