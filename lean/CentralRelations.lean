import Lean

namespace AgentX.Hodge

-- Elementary numerical consequences of central
-- finite-order relations in Lemma 6.4.
-- This does not formalize the Hecke operators.

theorem torsion_integer_zero
    (x n : Int)
    (positive : n > 0)
    (torsion : n * x = 0) :
    x = 0 := by
  rcases Int.mul_eq_zero.mp torsion with hn | hx
  · omega
  · exact hx

theorem determinant_valuation
    (c t d : Int)
    (central_zero : c = 0)
    (determinant_zero : t = 0)
    (relation : d = 3 * c + t) :
    d = 0 := by
  omega

theorem normalized_scalar_relation
    (b e d : Int)
    (determinant_zero : d = 0)
    (relation : d = 3 * b + e) :
    3 * b + e = 0 := by
  omega

theorem central_to_binary_slope
    (b e d s : Int)
    (determinant_zero : d = 0)
    (relation : d = 3 * b + e)
    (parameter : e = -3 ∨ e = 3)
    (slope : s = b + 1) :
    s = 0 ∨ s = 2 := by
  omega

#print axioms torsion_integer_zero
#print axioms determinant_valuation
#print axioms normalized_scalar_relation
#print axioms central_to_binary_slope

end AgentX.Hodge
