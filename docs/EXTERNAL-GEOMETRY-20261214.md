# External geometry intake — December 14, 2026

Status: TRANSFER_CANDIDATE. Accepted finite S3 and fixed-graph SU(2) records are unchanged. [Shared LEAN-FABRIC](https://github.com/JesseBrown1980/Gitram-3/tree/dab7858aa9788582271bbada58af62b3ee26b4e8/v3/lean-fabric).

[Family 379](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/379.md) defines spectral prices for shared tensor indices; [Family 381](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/381.md) concerns smooth four-spheres, not the Yang–Mills spectrum. [Family 382](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md) does not include the general arithmetic tensor inequalities in its stated Comparator scope. None provides an automatic transfer from finite gauge groups to continuous SU(2) or from fixed graphs to a continuum limit.

## Independent finite algebra control

The original two-plaquette trace basis (i,j,k) with 0<=k<=n and 0<=i,j<=n-k gives D(n)=sum_{j=1}^{n+1} j^2=(n+1)(n+2)(2n+3)/6. Exchange of i and j fixes F(n)=(n+1)(n+2)/2. Its even and odd dimensions are (D+F)/2 and (D-F)/2. At n=4: D=55, F=15, even=35, odd=20. The standalone Rust control independently enumerates every exchange orbit for n=0..27, checks coverage and closed forms. This verifies basis-label combinatorics, not Gram positivity or an energy bound. It uses the source basis in [native/ym/su2_two_plaquette_trace_tail.py](../native/ym/su2_two_plaquette_trace_tail.py).

Run: rustc +1.81.0 --edition 2021 --test native/ym/gr3_exchange_census.rs -o /tmp/gr3-exchange && /tmp/gr3-exchange

Next gate: exact Gram and Hamiltonian block construction in this basis, then independent residual and a nonzero symmetric Wilson transition weight; increase cutoff and compare tail estimates, then test 3/4-plaquette strips with explicit graph dependence. The new control is uncompiled here; do not promote a spectral result on its basis. No hosted run deliberately launched.
