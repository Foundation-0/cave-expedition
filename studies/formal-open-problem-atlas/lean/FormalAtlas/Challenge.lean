/-
FormalAtlas Challenge specification module (pure Init, zero axioms).
Contains problem specifications isolated from solution proofs.
-/

namespace FormalAtlas.Challenge

def canonEdge (canon : Nat → Nat) (e : Nat × Nat) : Nat × Nat :=
  (canon e.1, canon e.2)

def isIdempotent (canon : Nat → Nat) : Prop :=
  ∀ u : Nat, canon (canon u) = canon u

inductive UndirReach : List (Nat × Nat) → Nat → Nat → Prop where
  | refl (G : List (Nat × Nat)) (u : Nat) : UndirReach G u u
  | stepFwd (G : List (Nat × Nat)) (u v w : Nat) :
      (u, v) ∈ G → UndirReach G v w → UndirReach G u w
  | stepBwd (G : List (Nat × Nat)) (u v w : Nat) :
      (v, u) ∈ G → UndirReach G v w → UndirReach G u w

def removeEdge (G : List (Nat × Nat)) (a b : Nat) : List (Nat × Nat) :=
  G.filter (fun e => !((e.1 == a && e.2 == b) || (e.1 == b && e.2 == a)))

def isBridge (G : List (Nat × Nat)) (a b : Nat) : Prop :=
  ((a, b) ∈ G ∨ (b, a) ∈ G) ∧ ¬ UndirReach (removeEdge G a b) a b

def twoEdgeConnectedOn (G : List (Nat × Nat)) (verts : List Nat) : Prop :=
  (∀ u v, u ∈ verts → v ∈ verts → UndirReach G u v) ∧
  (∀ a b, ((a, b) ∈ G ∨ (b, a) ∈ G) → UndirReach (removeEdge G a b) a b)

inductive EpistemicStatus where
  | OPEN
  | CONJECTURED
  | PARTIAL
  | FALSIFIED
  | PROVED
  | QUARANTINED
  deriving DecidableEq, Repr

inductive NoveltyTier where
  | N0
  | N1
  | N2
  deriving DecidableEq, Repr

inductive DepStatus where
  | VERIFIED
  | RETRACTED
  | QUARANTINED
  deriving DecidableEq, Repr

def isCompromised : DepStatus → Bool
  | .VERIFIED => false
  | .RETRACTED => true
  | .QUARANTINED => true

inductive TransDep (deps : Nat → List Nat) : Nat → Nat → Prop where
  | direct (r u : Nat) : r ∈ deps u → TransDep deps r u
  | step (r m u : Nat) : TransDep deps r m → m ∈ deps u → TransDep deps r u

def allDepsVerified (status : Nat → DepStatus) (deps : Nat → List Nat) (u : Nat) : Prop :=
  isCompromised (status u) = false ∧
  (∀ r, TransDep deps r u → isCompromised (status r) = false)

def canonUndirEdge (e : Nat × Nat) : Nat × Nat :=
  if e.1 ≤ e.2 then e else (e.2, e.1)

def spec_canonEdge_idempotent : Prop :=
  ∀ (canon : Nat → Nat), isIdempotent canon → ∀ (e : Nat × Nat),
    canonEdge canon (canonEdge canon e) = canonEdge canon e

def spec_bridge_disconnects : Prop :=
  ∀ (G : List (Nat × Nat)) (a b : Nat), isBridge G a b →
    UndirReach G a b ∧ ¬ UndirReach (removeEdge G a b) a b

def spec_chord_stability_twoEdgeConnected : Prop :=
  ∀ (G : List (Nat × Nat)) (verts : List Nat) (x y : Nat),
    x ∈ verts → y ∈ verts → twoEdgeConnectedOn G verts →
    twoEdgeConnectedOn ((x, y) :: G) verts

def spec_retraction_propagates_transitive : Prop :=
  ∀ (status : Nat → DepStatus) (deps : Nat → List Nat) (root u : Nat),
    TransDep deps root u → isCompromised (status root) = true → ¬ allDepsVerified status deps u

end FormalAtlas.Challenge
