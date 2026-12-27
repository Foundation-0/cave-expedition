/- Agents hold signals x_i = θ + error. After talk: y_i = r*x_i + (1-r)*m, m = group mean.
   r = 1: no talk. r = 0: full consensus. Exact rationals, any number of agents. -/
def sum : List Rat → Rat
  | [] => 0
  | a :: l => a + sum l

def talk (r m x : Rat) : Rat := r * x + (1 - r) * m
/-- Another possible world: every original error is t times larger. -/
def world (t θ x : Rat) : Rat := θ + t * (x - θ)

/-- Scaling every error by t scales the total (hence mean) error by t, for any group size. -/
theorem group_error_scales (t θ : Rat) (l : List Rat) :
    sum (l.map (fun x => world t θ x - θ)) = t * sum (l.map (fun x => x - θ)) := by
  induction l with
  | nil => simp [sum]
  | cons a l ih =>
    have h : world t θ a - θ = t * (a - θ) := by simp only [world]; grind
    simp only [List.map, sum]
    rw [ih, h]; grind

/-- HIDDEN MIXING: worlds whose errors differ by any factor t ≠ 0 show identical disagreements
    after talk, if the second world talked more (r/t in place of r). -/
theorem disagreements_identical (t r θ m xi xj : Rat) (ht : t ≠ 0) :
    talk (r/t) (world t θ m) (world t θ xi) - talk (r/t) (world t θ m) (world t θ xj)
      = talk r m xi - talk r m xj := by
  simp only [talk, world]; grind

/-- KNOWN MIXING: if r ≠ 0 is known, original disagreements are exactly recoverable. -/
theorem recoverable (r m xi xj : Rat) (hr : r ≠ 0) :
    (talk r m xi - talk r m xj) / r = xi - xj := by
  simp only [talk]; grind

/-- FULL CONSENSUS: all disagreement is gone, whatever the original errors were. -/
theorem consensus_blind (m xi xj : Rat) : talk 0 m xi - talk 0 m xj = 0 := by
  simp only [talk]; grind

#print axioms group_error_scales
#print axioms disagreements_identical
#print axioms recoverable
#print axioms consensus_blind
