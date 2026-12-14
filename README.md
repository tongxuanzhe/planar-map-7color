# Planar Map 7-Color Problem: Continuous Nerve Engine and Sharp Frontiers

**Paper:** *Unconditional Continuous Nerve Engine, Complete (N4) Closure, and Sharp Single-Circle Frontiers for the Planar Map 7-Color Problem*
**Author:** XuanZhe Tong (independent researcher)
**Status:** AI-assisted research manuscript; independent expert review pending.

## What this repository contains

- `paper/map-7color-english-consolidated.pdf` — the consolidated academic-English manuscript (21 pages).
- `paper/main.tex` and `paper/figures/` — editable LaTeX source (compile with XeLaTeX).
- `code/manuscript-generator.py` — the original manuscript-generation script used to assemble an earlier draft, including theorem-header extraction and the axiom-audit listing builder. Note: it embeds the earlier Chinese-language draft text from which the English manuscript was consolidated.

## Claimed results (as stated in the manuscript)

1. A continuous barycentric nerve map eliminating the wild-boundary pathology (P2), yielding a complete Peak A `(N4)` closure without the Sokolov–Voronov side conditions `(fa)` and `(3col)`.
2. Peak B (at most four colors): sharp single-circle frontiers, including the `CE-9A` survivor at `k = 2`.
3. Peak C (`V6`/`V5`): extinction of the classical six-arc `CE-2` wheel and the 12-arc `CE-10` single-circle survivor.

The manuscript explicitly does **not** claim an unconditional proof of `χ_map(R²) = 7` or `χ(R²) = 7`. Remaining barriers are stated in the paper: all-`V4` global rigidity, `V4` endpoint networks, global `V5`/`V6` extinction, and a uniform density/coverage gap.

## Verification status — read before citing

- The manuscript reports a supporting package of 15 Lean 4 modules (`F01`–`F15`, 5,413 lines, 64 public theorems, 0 `sorry`, standard axioms only) and 35 Python computational oracles (`1A`–`9F`). The theorem inventory, selected theorem headers, and the full 64-theorem `#print axioms` listing are reproduced in the paper's appendices.
- **The Lean module sources and the 35 oracle scripts are not yet in this repository.** They will be added in a follow-up commit; until then, the formal-verification claims rest on the listings in the paper and have not been independently recompiled or rerun from this repository.
- Computational oracle results are labelled `[computation]` in the paper and are not proofs.
- No independent expert review has been completed. Treat all results as claims awaiting scrutiny, and please report gaps via GitHub issues.

## AI-use disclosure

Theorem discovery, counterexample checking, Python oracles, Lean 4 scripts, and draft preparation were AI-assisted, with human audit and machine verification as described in the manuscript. Final responsibility for the claims rests with the author.

## License

MIT — see `LICENSE`.
