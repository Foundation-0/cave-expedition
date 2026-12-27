/- Must-fail control for HiddenMixing.lean. Lean has to REJECT this file (exit 1).
   It claims the disagreements stay identical even when both worlds talked the same amount. False. -/
def talk (r m x : Rat) : Rat := r * x + (1 - r) * m
def world (t θ x : Rat) : Rat := θ + t * (x - θ)
theorem bad (t r θ m xi xj : Rat) (ht : t ≠ 0) :
    talk r (world t θ m) (world t θ xi) - talk r (world t θ m) (world t θ xj)
      = talk r m xi - talk r m xj := by simp only [talk, world]; grind
