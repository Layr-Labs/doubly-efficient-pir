# Lean companion and scope

Compiler leanprover/lean4:v4.36.0-rc2 commit
b35cb10cf2ced51a2fd1880cfdbf75c71ab7a35a; mathlib4
81b8ee05f619c9b5391314751fd8fa2c9587e1a9. Pins are in
lean-toolchain/lake-manifest.json. Copy formal/ outside submission; run
lake build PIRProof and lake env lean Audit.lean. All23 Lean files/pins are
byte-identical to predecessor47/46/45 and both source-matching45 build receipts.
No new Lean build is claimed when reusing those exact verified inputs.
Only standard propext/Classical.choice/Quot.sound axioms; no custom axiom,
sorry or native_decide. Audit selects roots, not the whole operational system.

PIRFormal/Quadratic/Concrete/Support/Reduction/Volume/Growth supply their stated
raw algebra, support, exact entropy and growth facts; PIRCounter/Traversal
provide generic charged ripple and enumeration facts. Other packed/planner
modules are retained legacy helper statements, not actual persistent layouts.
Actual raw states, header reads, messages and all operation-cost links,
including blocked setup and mod4 counters, are WRITTEN in proof.md/setup.md.
functional.py checks finite functional identities, not a formal bit-RAM.
