# Q4071: two commuting stable projections can have an unstable product

**Source.** Eduardo Dueñez and José Iovino, *Classification of bipartite observables I: stable and uniformly stable observables*, [authors’ November 11, 2026 revision, §12, printed/PDF p. 49](https://utsa-quantum-math.github.io/assets/notes/Qbipartite_1_stability.pdf#page=49) (the [source repository](https://github.com/utsa-quantum-math/utsa-quantum-math.github.io/blob/main/assets/notes/Qbipartite_1_stability.pdf) copy is identified by SHA-256 below; see also [arXiv v6 §12](https://arxiv.org/html/2610.11002v6#S12)). The question (Q3) asks:

> Is the operator system O of stable bounded operators closed under products, and hence a C*-algebra?

The adjacent (Q4) asks:

> Is the meet of two commuting stable projections stable?

[Catalog entry Q4071](https://github.com/10m-u/open-problems-catalog/blob/ca8d4d44ba3db527f19f28928c240168f545ecfe/problems/mathematics/functional-analysis-operator-theory-part-1.md#q4071).

**Answer to both:** No. Stability of an operator C on H⊗H means that for every pair of sequences of positive trace-one operators ρᵢ and σⱼ the iterated limits of Tr((ρᵢ⊗σⱼ)C) coincide when both exist.

## Proof

Let H have an orthonormal basis consisting of vectors a₁,b₁,a₂,b₂,…. Let F be the flip, F(e⊗f)=f⊗e. Let A be the orthogonal projection onto the closed span of aᵢ⊗bⱼ and bⱼ⊗aᵢ for all i<j. Then A is diagonal in the product basis and AF=FA. Put W=2A−I, a diagonal sign operator. Both F and FW are self-adjoint involutions and commute with each other.

**Weighted flips are stable.** For any bounded diagonal operator D on the product basis write dᵤᵥ for its coefficient on eᵤ⊗eᵥ. In the chosen orthonormal basis put ρᵤᵥ=⟨eᵤ,ρeᵥ⟩ and similarly for σ. Then
```text
Tr((ρ⊗σ)FD) = Σ_{u,v} d_uv ρ_uv σ_vu.
```
The sum is absolutely bounded by ||D||·||ρ||₂·||σ||₂, where ||·||₂ is the Hilbert–Schmidt norm, by Cauchy–Schwarz. The identity follows by summing the diagonal entries of the trace-class product in the tensor basis. This formula extends to a continuous bilinear pairing on two copies of the Hilbert–Schmidt space; in particular it is separately weakly continuous. Each density operator has Hilbert–Schmidt norm at most its trace norm, which equals 1. From two sequences choose weakly convergent subsequences, with limits ρ and σ in the Hilbert–Schmidt space. If both iterated limits of the original double sequence exist, neither changes on passing to those subsequences. Evaluating the inner and outer limits separately by weak continuity gives the same pairing at (ρ,σ) in both orders. This proves stability of FD, including the cases D=I and D=W.

Now let P=(I+F)/2 and Q=(I+FW)/2. They are commuting orthogonal projections. Each is stable: its expectation on density operators is one half plus one half of the corresponding weighted flip expectation. In particular the constant term never presents an issue of compatibility of iterated limits. Their product is
```text
PQ = (I+F)(I+FW)/4 = A(I+F)/2.
```
Test on ρᵢ=|aᵢ⟩⟨aᵢ| and σⱼ=|bⱼ⟩⟨bⱼ|. The flip term has zero diagonal entry there, so the expectation is ½·1[i<j]. Taking j→∞ first gives ½; taking i→∞ first gives 0. The product is not stable. Because P and Q commute, their meet is exactly PQ. This answers Q3 and Q4 with the same pair.

The example works for any two separable infinite-dimensional Hilbert spaces upon identifying each unitarily with H. The finite-block replay checks the projection/product identities and the half-graph matrix. The infinite double-limit argument is the proof of instability.

## Literature and version check (2026-11-29)

- The current arXiv record is [v6, November 3](https://arxiv.org/abs/2610.11002v6). It points explicitly to the authors’ group page for later revisions. I retrieved and inspected the site’s November 11 PDF (Git blob 9d83001ddc7451854511f3ea3c06bec1e4908608; SHA-256 fd51fe412249bba3b3d38109523d646dfa69ede7a3edca4bd324887f61072a05). Both questions remain stated on p. 49. No subsequent version or journal version surfaced.
- The source’s §4 identifies the ordinary swap pairing, Hilbert-factorable operators and the unstable order projection. We credit all three. Those facts alone do not assert that the weighted swap used here is stable or give the pair of commuting projections. Proposition 10.3 constructs an unstable meet from two projections in the minimal tensor product; the proof itself keeps all their finite alternating products stable. Its tilted nonorthogonal lines give noncommuting projections, so that meet example does not already answer either question. The diagonal sign weighting and the commuting symmetrizers above replace the tilted lines.
- Targeted searches for these questions, their commuting-meet variant, weighted swaps and Schur multiplier formulations, as well as searches of the authors’ [Part II](https://arxiv.org/abs/2610.12908) and [Part III](https://arxiv.org/abs/2610.22205), did not surface an earlier answer. No exhaustive priority or peer-review claim is made.
