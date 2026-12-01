import FormalAtlas.Challenge

/-
FormalAtlas.AtlasGraph: Pure-Init Lean 4.36.0 formalization of biconnected
open-problem atlas invariants:
1. Canonical alias-deduplication idempotence & reachability preservation.
2. Bridge cut-set obstruction (bridge removal breaks connectivity).
3. Biconnectivity / 2-edge-connectivity stability under chord addition.
4. Positive-conjunct NonVacuity witnesses.
-/

namespace FormalAtlas.AtlasGraph

open FormalAtlas.Challenge

theorem canonEdge_idempotent (canon : Nat → Nat) (hid : isIdempotent canon)
    (e : Nat × Nat) :
    canonEdge canon (canonEdge canon e) = canonEdge canon e := by
  simp only [canonEdge, hid e.1, hid e.2]

example : spec_canonEdge_idempotent :=
  fun canon hid e => canonEdge_idempotent canon hid e

theorem canonEdges_preserves_reachability (canon : Nat → Nat)
    (G : List (Nat × Nat)) (u v : Nat)
    (h : UndirReach G u v) :
    UndirReach (G.map (canonEdge canon)) (canon u) (canon v) := by
  induction h with
  | refl x => exact UndirReach.refl _ (canon x)
  | stepFwd x y z hmem _ ih =>
      apply UndirReach.stepFwd _ (canon x) (canon y) (canon z)
      · exact List.mem_map_of_mem hmem
      · exact ih
  | stepBwd x y z hmem _ ih =>
      apply UndirReach.stepBwd _ (canon x) (canon y) (canon z)
      · exact List.mem_map_of_mem hmem
      · exact ih

def edgeIn (e : Nat × Nat) : List (Nat × Nat) → Bool
  | [] => false
  | x :: xs => ((e.1 == x.1) && (e.2 == x.2)) || edgeIn e xs

private theorem edgeEq_true {a b : Nat × Nat} (h : ((a.1 == b.1) && (a.2 == b.2)) = true) : a = b := by
  cases a with | mk a1 a2 =>
  cases b with | mk b1 b2 =>
  dsimp only at h
  cases h1 : (a1 == b1) <;> cases h2 : (a2 == b2)
  · rw [h1] at h; cases h
  · rw [h1] at h; cases h
  · rw [h1, h2] at h; cases h
  · rw [Nat.eq_of_beq_eq_true h1, Nat.eq_of_beq_eq_true h2]

private theorem edgeEq_self (a : Nat × Nat) : ((a.1 == a.1) && (a.2 == a.2)) = true := by
  change (Nat.beq a.1 a.1 && Nat.beq a.2 a.2) = true
  rw [Nat.beq_refl, Nat.beq_refl]; rfl

private theorem edgeIn_true_iff (e : Nat × Nat) (es : List (Nat × Nat)) :
    edgeIn e es = true ↔ e ∈ es := by
  induction es with
  | nil => constructor <;> intro h <;> cases h
  | cons x xs ih =>
      dsimp only [edgeIn]
      cases h1 : (e.1 == x.1) && (e.2 == x.2)
      · constructor
        · intro h
          exact List.mem_cons_of_mem x (ih.mp h)
        · intro h
          cases h with
          | head => rw [edgeEq_self e] at h1; cases h1
          | tail _ ht => exact ih.mpr ht
      · constructor
        · intro _
          rw [edgeEq_true h1]
          exact List.Mem.head xs
        · intro _
          rfl

def dedupEdges : List (Nat × Nat) → List (Nat × Nat)
  | [] => []
  | e :: es =>
      match edgeIn e (dedupEdges es) with
      | true => dedupEdges es
      | false => e :: dedupEdges es

theorem dedupEdges_mem_iff (es : List (Nat × Nat)) (e : Nat × Nat) :
    e ∈ dedupEdges es ↔ e ∈ es := by
  induction es with
  | nil => constructor <;> intro h <;> exact h
  | cons x xs ih =>
      dsimp only [dedupEdges]
      cases h : edgeIn x (dedupEdges xs)
      · dsimp only
        constructor
        · intro hmem
          cases hmem with
          | head => exact List.Mem.head xs
          | tail _ ht => exact List.mem_cons_of_mem x (ih.mp ht)
        · intro hmem
          cases hmem with
          | head => exact List.Mem.head _
          | tail _ ht => exact List.mem_cons_of_mem x (ih.mpr ht)
      · dsimp only
        have hx : x ∈ dedupEdges xs := (edgeIn_true_iff x (dedupEdges xs)).mp h
        constructor
        · intro hmem
          exact List.mem_cons_of_mem x (ih.mp hmem)
        · intro hmem
          cases hmem with
          | head => exact hx
          | tail _ ht => exact ih.mpr ht

theorem dedupEdges_len_le (es : List (Nat × Nat)) :
    (dedupEdges es).length ≤ es.length := by
  induction es with
  | nil => exact Nat.le_refl 0
  | cons x xs ih =>
      dsimp only [dedupEdges]
      cases edgeIn x (dedupEdges xs)
      · exact Nat.succ_le_succ ih
      · exact Nat.le_trans ih (Nat.le_succ _)

theorem reach_mono (G1 G2 : List (Nat × Nat))
    (hsub : ∀ e, e ∈ G1 → e ∈ G2) (u v : Nat)
    (h : UndirReach G1 u v) : UndirReach G2 u v := by
  induction h with
  | refl x => exact UndirReach.refl _ x
  | stepFwd x y z hmem _ ih =>
      exact UndirReach.stepFwd _ x y z (hsub _ hmem) ih
  | stepBwd x y z hmem _ ih =>
      exact UndirReach.stepBwd _ x y z (hsub _ hmem) ih

theorem dedupEdges_preserves_reachability (G : List (Nat × Nat)) (u v : Nat) :
    UndirReach (dedupEdges G) u v ↔ UndirReach G u v := by
  constructor
  · intro h
    exact reach_mono (dedupEdges G) G (fun e he => (dedupEdges_mem_iff G e).mp he) u v h
  · intro h
    exact reach_mono G (dedupEdges G) (fun e he => (dedupEdges_mem_iff G e).mpr he) u v h

theorem bridge_disconnects (G : List (Nat × Nat)) (a b : Nat)
    (h : isBridge G a b) :
    UndirReach G a b ∧ ¬ UndirReach (removeEdge G a b) a b := by
  constructor
  · cases h.1 with
    | inl hab => exact UndirReach.stepFwd G a b b hab (UndirReach.refl G b)
    | inr hba => exact UndirReach.stepBwd G a b b hba (UndirReach.refl G b)
  · exact h.2

example : spec_bridge_disconnects :=
  fun G a b h => bridge_disconnects G a b h

theorem undirReach_symm (G : List (Nat × Nat)) (u v : Nat)
    (h : UndirReach G u v) : UndirReach G v u := by
  induction h with
  | refl x => exact UndirReach.refl _ x
  | stepFwd x y z hmem _ ih =>
      exact reach_trans G z y x ih (UndirReach.stepBwd G y x x hmem (UndirReach.refl G x))
  | stepBwd x y z hmem _ ih =>
      exact reach_trans G z y x ih (UndirReach.stepFwd G y x x hmem (UndirReach.refl G x))
where
  reach_trans (G : List (Nat × Nat)) (a b c : Nat)
      (h1 : UndirReach G a b) (h2 : UndirReach G b c) : UndirReach G a c := by
    induction h1 with
    | refl _ => exact h2
    | stepFwd x y z hmem _ ih => exact UndirReach.stepFwd G x y c hmem (ih h2)
    | stepBwd x y z hmem _ ih => exact UndirReach.stepBwd G x y c hmem (ih h2)

theorem chord_preserves_reach (G : List (Nat × Nat)) (x y u v : Nat)
    (h : UndirReach G u v) : UndirReach ((x, y) :: G) u v :=
  reach_mono G ((x, y) :: G) (fun _ he => List.mem_cons_of_mem (x, y) he) u v h

private theorem mem_removeEdge_of_mem (G : List (Nat × Nat)) (a b : Nat) (e : Nat × Nat)
    (he : e ∈ G) (hne1 : ¬(e.1 == a && e.2 == b) = true)
    (hne2 : ¬(e.1 == b && e.2 == a) = true) :
    e ∈ removeEdge G a b := by
  apply List.mem_filter.mpr
  refine ⟨he, ?_⟩
  cases h1 : (e.1 == a && e.2 == b)
  · cases h2 : (e.1 == b && e.2 == a)
    · rfl
    · exfalso; exact hne2 h2
  · exfalso; exact hne1 h1

private theorem mem_removeEdge_mono (G : List (Nat × Nat)) (x y a b : Nat) (e : Nat × Nat)
    (he : e ∈ removeEdge G a b) :
    e ∈ removeEdge ((x, y) :: G) a b := by
  have h := List.mem_filter.mp he
  exact List.mem_filter.mpr ⟨List.mem_cons_of_mem (x, y) h.1, h.2⟩

theorem chord_stability_twoEdgeConnected (G : List (Nat × Nat)) (verts : List Nat)
    (x y : Nat) (hx : x ∈ verts) (hy : y ∈ verts)
    (h2ec : twoEdgeConnectedOn G verts) :
    twoEdgeConnectedOn ((x, y) :: G) verts := by
  constructor
  · intro u v hu hv
    exact chord_preserves_reach G x y u v (h2ec.1 u v hu hv)
  · intro a b hmem
    cases hmem with
    | inl hab =>
        cases hab with
        | head =>
            cases hxy1 : edgeIn (x, y) G
            · cases hxy2 : edgeIn (y, x) G
              · have hsub : ∀ e, e ∈ G → e ∈ removeEdge ((x, y) :: G) x y := by
                  intro e he
                  apply mem_removeEdge_of_mem ((x, y) :: G) x y e (List.mem_cons_of_mem (x, y) he)
                  · intro hq
                    have heq := @edgeEq_true e (x, y) hq
                    rw [heq] at he
                    have ht := (edgeIn_true_iff (x, y) G).mpr he
                    rw [ht] at hxy1; cases hxy1
                  · intro hq
                    have heq := @edgeEq_true e (y, x) hq
                    rw [heq] at he
                    have ht := (edgeIn_true_iff (y, x) G).mpr he
                    rw [ht] at hxy2; cases hxy2
                exact reach_mono G (removeEdge ((x, y) :: G) x y) hsub x y (h2ec.1 x y hx hy)
              · exact reach_mono (removeEdge G x y) (removeEdge ((x, y) :: G) x y)
                  (fun e he => mem_removeEdge_mono G x y x y e he) x y
                  (h2ec.2 x y (Or.inr ((edgeIn_true_iff (y, x) G).mp hxy2)))
            · exact reach_mono (removeEdge G x y) (removeEdge ((x, y) :: G) x y)
                (fun e he => mem_removeEdge_mono G x y x y e he) x y
                (h2ec.2 x y (Or.inl ((edgeIn_true_iff (x, y) G).mp hxy1)))
        | tail _ htail =>
            exact reach_mono (removeEdge G a b) (removeEdge ((x, y) :: G) a b)
              (fun e he => mem_removeEdge_mono G x y a b e he) a b (h2ec.2 a b (Or.inl htail))
    | inr hba =>
        cases hba with
        | head =>
            apply undirReach_symm
            cases hxy1 : edgeIn (x, y) G
            · cases hxy2 : edgeIn (y, x) G
              · have hsub : ∀ e, e ∈ G → e ∈ removeEdge ((x, y) :: G) y x := by
                  intro e he
                  apply mem_removeEdge_of_mem ((x, y) :: G) y x e (List.mem_cons_of_mem (x, y) he)
                  · intro hq
                    have heq := @edgeEq_true e (y, x) hq
                    rw [heq] at he
                    have ht := (edgeIn_true_iff (y, x) G).mpr he
                    rw [ht] at hxy2; cases hxy2
                  · intro hq
                    have heq := @edgeEq_true e (x, y) hq
                    rw [heq] at he
                    have ht := (edgeIn_true_iff (x, y) G).mpr he
                    rw [ht] at hxy1; cases hxy1
                exact reach_mono G (removeEdge ((x, y) :: G) y x) hsub x y (h2ec.1 x y hx hy)
              · exact undirReach_symm _ _ _ (reach_mono (removeEdge G y x) (removeEdge ((x, y) :: G) y x)
                  (fun e he => mem_removeEdge_mono G x y y x e he) y x
                  (h2ec.2 y x (Or.inl ((edgeIn_true_iff (y, x) G).mp hxy2))))
            · exact undirReach_symm _ _ _ (reach_mono (removeEdge G y x) (removeEdge ((x, y) :: G) y x)
                (fun e he => mem_removeEdge_mono G x y y x e he) y x
                (h2ec.2 y x (Or.inr ((edgeIn_true_iff (x, y) G).mp hxy1))))
        | tail _ htail =>
            exact reach_mono (removeEdge G a b) (removeEdge ((x, y) :: G) a b)
              (fun e he => mem_removeEdge_mono G x y a b e he) a b (h2ec.2 a b (Or.inr htail))

example : spec_chord_stability_twoEdgeConnected :=
  fun G verts x y hx hy h2ec => chord_stability_twoEdgeConnected G verts x y hx hy h2ec

theorem nonvacuity_atlas_graph :
    (∃ f : Nat → Nat, isIdempotent f ∧ canonEdge f (canonEdge f (3, 5)) = canonEdge f (3, 5)) ∧
    isBridge [(0, 1)] 0 1 ∧
    (∀ u v, u ∈ [0, 1] → v ∈ [0, 1] → UndirReach [(0, 1)] u v) := by
  refine ⟨⟨fun n => n % 2, ?_, ?_⟩, ?_, ?_⟩
  · intro u
    exact Nat.mod_mod u 2
  · simp [canonEdge]
  · refine ⟨Or.inl (List.Mem.head _), ?_⟩
    intro h
    have hnil : removeEdge [(0, 1)] 0 1 = [] := by decide
    rw [hnil] at h
    cases h <;> simp_all
  · intro u v hu hv
    simp only [List.mem_cons, List.mem_nil_iff, or_false] at hu hv
    rcases hu with rfl | rfl <;> rcases hv with rfl | rfl
    · exact UndirReach.refl _ 0
    · exact UndirReach.stepFwd _ 0 1 1 (List.Mem.head _) (UndirReach.refl _ 1)
    · exact UndirReach.stepBwd _ 1 0 0 (List.Mem.head _) (UndirReach.refl _ 0)
    · exact UndirReach.refl _ 1

def dedupUndirEdges (es : List (Nat × Nat)) : List (Nat × Nat) :=
  dedupEdges (es.map canonUndirEdge)

theorem dedupUndirEdges_mem_iff (es : List (Nat × Nat)) (e : Nat × Nat) :
    e ∈ dedupUndirEdges es ↔ e ∈ es.map canonUndirEdge := by
  exact dedupEdges_mem_iff (es.map canonUndirEdge) e

theorem canonUndirEdge_preserves_reachability (G : List (Nat × Nat)) (u v : Nat)
    (h : UndirReach G u v) : UndirReach (G.map canonUndirEdge) u v := by
  induction h with
  | refl x => exact UndirReach.refl _ x
  | stepFwd x y z hmem _ ih =>
      by_cases hle : x ≤ y
      · have heq : canonUndirEdge (x, y) = (x, y) := by simp [canonUndirEdge, hle]
        have hm : (x, y) ∈ G.map canonUndirEdge := by
          rw [← heq]
          exact List.mem_map_of_mem hmem
        exact UndirReach.stepFwd _ x y z hm ih
      · have heq : canonUndirEdge (x, y) = (y, x) := by simp [canonUndirEdge, hle]
        have hm : (y, x) ∈ G.map canonUndirEdge := by
          rw [← heq]
          exact List.mem_map_of_mem hmem
        exact UndirReach.stepBwd _ x y z hm ih
  | stepBwd x y z hmem _ ih =>
      by_cases hle : y ≤ x
      · have heq : canonUndirEdge (y, x) = (y, x) := by simp [canonUndirEdge, hle]
        have hm : (y, x) ∈ G.map canonUndirEdge := by
          rw [← heq]
          exact List.mem_map_of_mem hmem
        exact UndirReach.stepBwd _ x y z hm ih
      · have heq : canonUndirEdge (y, x) = (x, y) := by simp [canonUndirEdge, hle]
        have hm : (x, y) ∈ G.map canonUndirEdge := by
          rw [← heq]
          exact List.mem_map_of_mem hmem
        exact UndirReach.stepFwd _ x y z hm ih

theorem dedupUndirEdges_preserves_reachability (G : List (Nat × Nat)) (u v : Nat)
    (h : UndirReach G u v) : UndirReach (dedupUndirEdges G) u v := by
  exact (dedupEdges_preserves_reachability (G.map canonUndirEdge) u v).mpr
    (canonUndirEdge_preserves_reachability G u v h)

end FormalAtlas.AtlasGraph
