import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.NumberTheory.PrimeCounting
import Mathlib.Topology.Algebra.InfiniteSum.Basic

namespace OrbitChain.Spacing.Density.Artin
open Filter Topology
noncomputable section

def term (p : ℕ) : ℝ := 1 - 1 / ((p:ℝ)*(p-1))
def product : ℝ := ∏' p : Nat.Primes, term p.val
def partialProd : ℝ := ∏ p ∈ Nat.primesLE 500, term p

def den (p : ℕ) := p*(p-1)
def num (p : ℕ) := den p-1

set_option maxHeartbeats 2200000 in
set_option maxRecDepth 8192 in
theorem integer_test :
    3736*998*(∏ p ∈ Nat.primesLE 500, den p) <
    10000*997*(∏ p ∈ Nat.primesLE 500, num p) := by decide +kernel

#print axioms integer_test
end
end OrbitChain.Spacing.Density.Artin
