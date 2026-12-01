import Std

abbrev Block := Int × Int

def twiceP : Block → Block
  | (x, y) => (x + y, y + x)

def twiceQ (mask : Bool) : Block → Block
  | (x, y) => if mask then (x + y, y + x) else (x - y, y - x)

theorem flipBlockProjections (mask : Bool) (v : Block) :
    twiceQ mask (twiceQ mask v) =
      (2 * (twiceQ mask v).1, 2 * (twiceQ mask v).2) := by
  cases mask <;> rcases v with ⟨x,y⟩ <;> apply Prod.ext <;>
    simp [twiceQ] <;> omega

theorem flipBlockProduct (mask : Bool) (v : Block) :
    twiceP (twiceQ mask v) = twiceQ mask (twiceP v) ∧
    twiceP (twiceQ mask v) =
      (if mask then (2 * (twiceP v).1, 2 * (twiceP v).2) else (0,0)) := by
  cases mask <;> rcases v with ⟨x,y⟩ <;> constructor <;>
    apply Prod.ext <;> simp [twiceP, twiceQ] <;> omega

#print axioms flipBlockProjections
#print axioms flipBlockProduct
