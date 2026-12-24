import Lean

namespace AgentX.Hodge

theorem sign_multiset_switch
    (a b c d : Int)
    (ha : a = -1 ∨ a = 1)
    (hb : b = -1 ∨ b = 1)
    (hc : c = -1 ∨ c = 1)
    (hd : d = -1 ∨ d = 1)
    (hs : a + b = c + d) :
    (a = c ∧ b = d) ∨
    (a = d ∧ b = c) := by
  omega

theorem positive_lower_bound
    (normSq error pairing : Int)
    (hpositive : normSq > 0)
    (hclose : error < normSq)
    (hlower : pairing ≥ normSq - error) :
    pairing > 0 := by
  omega

theorem nonzero_lower_bound
    (normSq error pairing : Int)
    (hpositive : normSq > 0)
    (hclose : error < normSq)
    (hlower : pairing ≥ normSq - error) :
    pairing ≠ 0 := by
  omega

#print axioms sign_multiset_switch
#print axioms positive_lower_bound
#print axioms nonzero_lower_bound

end AgentX.Hodge
