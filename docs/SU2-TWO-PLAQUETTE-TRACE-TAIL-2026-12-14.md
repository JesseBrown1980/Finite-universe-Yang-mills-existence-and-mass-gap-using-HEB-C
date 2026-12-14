# Interacting two-plaquette SU(2) spectral enclosure at t=1

This supplements the spin-network basis note. Orient both plaquette holonomies A and B using the common link in the same inverse direction. On the open two-square graph a tree gauge identifies the physical space with simultaneous conjugation invariant L²(SU(2)^2). Haar measure is product Haar. The traces x=tr A, y=tr B, z=tr(AB^-1) generate invariant polynomials. The three exterior links of each plaquette contribute three copies of its Casimir; the shared link acts by simultaneous right multiplication on A and B. z is unchanged by that action.

Use coordinates q_A,q_B in S³, x=2q_A0, y=2q_B0, z=2 q_A dot q_B. On each sphere the Casimir is -Delta/4. Its gradient pairings are (4-x²), (4-z²), (2y-xz) for x,z on A, and the corresponding y,z pair on B. For the shared simultaneous action the x,y pairing is 2z-xy, with z invariant. The differential operator is therefore

 H_E = 3x d_x + 3y d_y + (9/2)z d_z
       -(4-x²)d_x² -(4-y²)d_y² -(3/2)(4-z²)d_z²
       -(1/2)(2z-xy)d_x d_y -(3/2)(2y-xz)d_x d_z
       -(3/2)(2x-yz)d_y d_z.

Add the nonnegative potential 4-x-y. This accounts for the shared electric link, unlike a tensor product of independent one-square Hamiltonians.

Retain exterior twice-spins a,b<=4, with all shared spin labels satisfying the triangle rule, not a cutoff on s. The monomials x^i y^j z^k with i+k,j+k<=4 belong to this Peter-Weyl subspace by tensor-product degree. They are linearly independent since the three traces range over a set with interior; the count 55 equals sum_{a,b=0}^4(min(a,b)+1), hence they span the physical subspace. No orthogonalization or phase choices are needed: use exact Gram G and operator H in the same nonorthogonal basis.

Given q_A0=u and q_B0=v, z=2(uv+sqrt(1-u²)sqrt(1-v²)c), where c is uniform on [-1,1] independently of u,v (relative S² direction). Expand its integer powers; odd c moments vanish and even moments are 1/(2l+1). The S³ marginal moments E[u^(2a)(1-u²)^l] are (2a-1)!! (2l+1)!! / product_{j=0}^{a+l-1}(4+2j). Thus all Gram/action entries are exact rationals. Verify positive Gram, symmetric action, and the shared-link cross term H_E(xy)=(13/2)xy-z.

The omitted electric sector is at least mu=105/4, because at least one exterior twice-spin >=5 has three link contributions. The electric operator commutes with P, and V>=0. The off-block magnetic norm is at most 4. For E<mu, the full Schur form lies between H_PP-(E+16/(mu-E))G and H_PP-E G. Compact resolvent follows from the electric eigenvalues and finite multiplicity with bounded potential. Negative inertia at a lower-form threshold bounds the count of full eigenvalues below that energy; positive nonsingular bounds also exclude equality at the lower thresholds. Ritz inertia bounds the count from below. The exact rational Bareiss checker yields:
 E1 in (13/5,17/5), E2 in (59/10,69/10), hence gap in (5/2,43/10).
The upper threshold 69/10 also bounds E3. Local exact computation confirmed the four inertia counts; hosted acceptance pending. These are deliberately conservative full-operator bounds at one fixed graph, not the continuum mass gap. A stronger certificate should use the boundary-supported correction, larger exterior cutoff, or signed recoupling.
