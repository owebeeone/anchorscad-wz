# Direct distance calculations in AnchorSCAD Linear

The user requested the same treatment as the two intersections. Adopt direct point–point and signed point–plane calculations, document them, benchmark, regression test and review for accuracy and stability. The old code overflows on a representable 5e200 norm and gives 0.75 instead of sqrt(0.5) after a shared 1e15 translation. Preserve frame origins, signed world distance and existing sub-1e-20 zero cleanup. Compatible finite real 4x4 GMatrix inputs are the subject. No arbitrary-precision output guarantee. Public invalid-state expectations in README.

Editable scope is Linear's two functions, helpers, tests and docs plus review evidence. Core, Python OpenSCAD, Path and Lofter are read-only references. No live git operations, release or external dependencies requested. Follow workspace AGENTS.md and AGENTS_GWZ.md, Linear AGENTS.md and review-loop. Dual independent review of the isolated diff only.
