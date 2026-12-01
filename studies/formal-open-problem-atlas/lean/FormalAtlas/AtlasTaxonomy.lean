import FormalAtlas.Challenge

/-
FormalAtlas.AtlasTaxonomy: Pure-Init Lean 4.36.0 formalization of Law-4 epistemic
status monotonicity, novelty tiering, and fail-closed citation-retraction
propagation.
-/

namespace FormalAtlas.AtlasTaxonomy

open FormalAtlas.Challenge

def statusRank : EpistemicStatus → Nat
  | .QUARANTINED => 0
  | .OPEN => 1
  | .CONJECTURED => 2
  | .PARTIAL => 3
  | .FALSIFIED => 4
  | .PROVED => 5

def statusLe (a b : EpistemicStatus) : Prop :=
  statusRank a ≤ statusRank b

theorem statusLe_refl (a : EpistemicStatus) : statusLe a a :=
  Nat.le_refl _

theorem statusLe_trans (a b c : EpistemicStatus)
    (hab : statusLe a b) (hbc : statusLe b c) : statusLe a c :=
  Nat.le_trans hab hbc

theorem quarantined_bottom (s : EpistemicStatus) : statusLe .QUARANTINED s :=
  Nat.zero_le _

def noveltyRank : NoveltyTier → Nat
  | .N0 => 0
  | .N1 => 1
  | .N2 => 2

def noveltyLe (a b : NoveltyTier) : Prop :=
  noveltyRank a ≤ noveltyRank b

theorem noveltyLe_trans (a b c : NoveltyTier)
    (hab : noveltyLe a b) (hbc : noveltyLe b c) : noveltyLe a c :=
  Nat.le_trans hab hbc

theorem noveltyTier_chain : noveltyLe .N0 .N1 ∧ noveltyLe .N1 .N2 := by
  exact ⟨Nat.le_succ 0, Nat.le_succ 1⟩

theorem retraction_propagates_transitive (status : Nat → DepStatus)
    (deps : Nat → List Nat) (root u : Nat)
    (hdep : TransDep deps root u)
    (hcomp : isCompromised (status root) = true) :
    ¬ allDepsVerified status deps u := by
  intro hall
  have hroot := hall.2 root hdep
  rw [hcomp] at hroot
  cases hroot

example : spec_retraction_propagates_transitive :=
  fun status deps root u hdep hcomp =>
    retraction_propagates_transitive status deps root u hdep hcomp

theorem quarantined_node_fails_verified (status : Nat → DepStatus)
    (deps : Nat → List Nat) (u : Nat)
    (hstat : status u = .QUARANTINED) :
    ¬ allDepsVerified status deps u := by
  intro hall
  have hown := hall.1
  rw [hstat] at hown
  cases hown

theorem nonvacuity_taxonomy :
    statusLe .QUARANTINED .PROVED ∧
    noveltyLe .N0 .N2 ∧
    (∃ (status : Nat → DepStatus) (deps : Nat → List Nat),
      TransDep deps 0 2 ∧
      isCompromised (status 0) = true ∧
      ¬ allDepsVerified status deps 2) := by
  refine ⟨Nat.zero_le 5, Nat.zero_le 2, ?_⟩
  refine ⟨fun n => if n == 0 then .RETRACTED else .VERIFIED,
          fun n => if n == 2 then [1] else if n == 1 then [0] else [],
          ?_, rfl, ?_⟩
  · apply TransDep.step 0 1 2
    · exact TransDep.direct 0 1 (List.Mem.head _)
    · exact List.Mem.head _
  · apply retraction_propagates_transitive
    · apply TransDep.step 0 1 2
      · exact TransDep.direct 0 1 (List.Mem.head _)
      · exact List.Mem.head _
    · rfl

end FormalAtlas.AtlasTaxonomy
