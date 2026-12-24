import Lean

namespace AgentX.Hodge

/-- Arithmetic model of the sign convention described in the withdrawal.
    This does not establish the geometric sign of a stabilization trace. -/
theorem claimedCancellation (m : Int) : -m + m = 0 := by
  omega

theorem correctedCount (m : Int) : -m - m = -2 * m := by
  omega

theorem correctedNonzero (m : Int) (hm : 0 < m) : -m - m ≠ 0 := by
  omega

theorem noNegativeTraceCorrection (m n : Int) (hm : 0 < m) (hn : 0 ≤ n) :
    -m - n ≠ 0 := by
  omega

#print axioms claimedCancellation
#print axioms correctedCount
#print axioms correctedNonzero
#print axioms noNegativeTraceCorrection

end AgentX.Hodge
