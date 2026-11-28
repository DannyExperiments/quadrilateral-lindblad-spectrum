import Lean
import Std
open Lean.Grind

namespace Q3190

theorem cubic_factor {R : Type} [CommRing R] (x c t : R) :
    x^3 - (2*c^2-1)*x^2 - (c^2-t^2)*x + (c^2+t^2) =
    (x+1)*(x^2-2*c^2*x+c^2+t^2) := by grind


theorem quadratic_modulus_sq {R : Type} [CommRing R] (p q c t : R)
    (hre : p^2-q^2-2*c^2*p+c^2+t^2 = 0)
    (hbranch : p = c^2) : p^2+q^2 = c^2+t^2 := by grind

theorem discriminant_negative_form {R : Type} [CommRing R] (c t : R) :
    (2*c^2)^2 - 4*(c^2+t^2) = -4*(c^2*(1-c^2)+t^2) := by grind

theorem normalized_diagonal_lower (c2 t2 : Rat) (hc : c2 < 1) (ht : 0 ≤ t2) :
    -8 < -6 - 2*c2 + 2*t2 := by grind

theorem normalized_diagonal_upper (c2 t2 : Rat) (hc : 0 ≤ c2) (ht : t2 < 1) :
    -6 - 2*c2 + 2*t2 < -4 := by grind

#print axioms cubic_factor
#print axioms quadratic_modulus_sq
#print axioms discriminant_negative_form
#print axioms normalized_diagonal_lower
#print axioms normalized_diagonal_upper

end Q3190
