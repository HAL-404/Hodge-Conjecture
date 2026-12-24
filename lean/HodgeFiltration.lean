import Lean

namespace AgentX.Hodge

-- Numerical core of Lemma 6.5.
-- Geometric and crystalline hypotheses are not formalized here.

theorem summand_balance
    (h1 h2 n1 n2 : Nat)
    (bound1 : h1 <= n1)
    (bound2 : h2 <= n2)
    (total : h1 + h2 = n1 + n2) :
    h1 = n1 ∧ h2 = n2 := by
  omega

theorem pure_slope_zero
    (h m : Nat)
    (balance : h = 0 * m) :
    h = 0 := by
  simpa using balance

theorem pure_slope_one
    (h m : Nat)
    (balance : h = 1 * m) :
    h = m := by
  simpa using balance

theorem binary_slope_purity
    (h m t : Nat)
    (binary : t = 0 ∨ t = 1)
    (balance : h = t * m) :
    (t = 0 ∧ h = 0) ∨
    (t = 1 ∧ h = m) := by
  rcases binary with ht | ht
  · left
    exact ⟨ht, by simpa [ht] using balance⟩
  · right
    exact ⟨ht, by simpa [ht] using balance⟩

#print axioms summand_balance
#print axioms pure_slope_zero
#print axioms pure_slope_one
#print axioms binary_slope_purity

end AgentX.Hodge
