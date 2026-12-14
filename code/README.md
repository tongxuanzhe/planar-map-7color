# Code

Currently in this directory:

- `manuscript-generator.py` — original script that assembled an earlier draft of the paper: it reads module metadata and the axiom-audit listing, extracts theorem headers from the Lean modules `F09`, `F14`, and `F15`, and builds the module index table.

Pending upload (follow-up commit):

- Lean 4 library: 15 modules `MapChromatic_F01` … `MapChromatic_F15` (5,413 lines, 64 public theorems, 0 `sorry`), checked with `leanprover/lean4:v4.36.0-rc1` and a local Mathlib4 checkout, as reported in the manuscript.
- 35 Python computational oracles `1A`–`9F`, as inventoried in Appendix B of the paper.

Until those sources land here, the verification claims in the paper rest on the theorem inventory, selected headers, and the full `#print axioms` listing reproduced in its appendices. Oracle outputs are computations, not proofs.
