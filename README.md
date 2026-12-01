# An unstable product of commuting stable projections

[![Exact diagnostic](https://github.com/DannyExperiments/commuting-stable-projections/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/commuting-stable-projections/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/commuting-stable-projections/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/commuting-stable-projections/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/commuting-stable-projections/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/commuting-stable-projections/actions/workflows/pdf.yml) [![Repository verification](https://github.com/DannyExperiments/commuting-stable-projections/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/commuting-stable-projections/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24719951-blue)](https://doi.org/10.5281/zenodo.24719951)

A symmetric sign mask weights the flip on an infinite-dimensional tensor product. Its two stable symmetrizers commute, and their product has an unstable half-graph of expectations. This gives a negative answer to the product and commuting-meet questions.

[Paper](paper/main.pdf) · [Proof](proof/PROOF.md) · [Original question](https://arxiv.org/html/2610.11002v6#S12) · [Literature review](audits/LITERATURE.md)

## Illustrated example

![Animated mathematical illustration](figures/guide.gif)

[Interactive guide](figures/guide.html)

Each grid point represents a product state indexed by i and j. The raised points have i less than j. Along a row the sequence eventually has height one half. Along a column it eventually has height zero.

## Verification

Lean checks the doubled-projection and scaled product identities on each two-coordinate flip block. [Reproducibility](REPRODUCIBILITY.md) · [Evidence](CLAIMS_EVIDENCE_MATRIX.md) · [Status](STATUS.md)
