# Final ordinary remediation — implementer evidence

Submitted for independent focused re-verdict; no closure or acceptance claimed.

- Exact revised HEAD: `3ddc89ecc055c43476873152c48852328184ede7`.
- Parent: `3a9c913a70cd7217b2425756f7b0990410fd5608`.
- Checkout: `D:/projects/limbo/anchorscad-wz/artifacts/release-2.3.0rc1/remediation-2`.
- DRAFT: `dev-docs/Manifold4-Renderer-Remediation-2-DRAFT.md` at revised HEAD.
- Checkout and unchanged remediation-1 parent both verified clean at handoff.

## Evidence

New 71-case file run with frozen remediation-1 imports before correction:
**47 failed, 24 passed**. Revised full suite: **230 passed, one GUI deselected**.
Baseline: `artifacts/release-2.3.0rc1/final-round-baseline.log` and `.xml`.
Full source JUnit: `final-round-full-py310.xml` beside the checkouts.

Fresh non-editable wheels with Manifold **4.0.0** passed all **230** tests on
Python **3.10.16** and **3.12.11**, resolving imports under fresh site-packages.
The inherited historical gallery and per-part STL exports remain included.
Dependencies, strict Twine metadata checks, wheel/sdist archive audits and
Gearu's read-only plan passed. Every packaged Python file is byte-identical
to source at the committed checkpoint. No GUI was launched.

Artifacts in `remediation-2/dist/`:

- `pythonopenscad-2.3.0rc1-py3-none-any.whl`
  SHA256 `337d72c8b22af7374b26d4ec1037d46d9e7f232213fb4db9cee160490ef93594`
- `pythonopenscad-2.3.0rc1.tar.gz`
  SHA256 `08e64960fb61892f88c6be04b77b85786a61bf7d0df231e0d1921059cc3119f2`
- `wheel-tests-py310.xml`, `wheel-tests-py312.xml`, `artifact-contents.json`.

Logs beside the checkout: `final-round-wheel-py310.log`,
`final-round-wheel-py312.log`, `final-round-gearu-plan.log`,
`final-round-evidence.json`, and reviewable `final-round.patch`.

## Delta for Step 5.5 assessment

N1 restores concrete fixed-output skip checkers and statically infers skipped
wrapper dimension without running geometry. N2 normalizes only empty operand
types in existing reducers without deleting/reordering operands. N3 builds
unified geometry once, then sets existing vertex alpha via inverse profile
coordinates. N4 carries existing hull debug masks.

No public signatures, context/state fields, traversal state lifetimes, geometry
ownership or shared mutation boundaries change from remediation-1. New private
calls stay in the existing skip/reducer/extrusion boundaries; _extrude_planar
receives a private inverse-coordinate callback. The alpha setter copies property
data and changes only alpha. It does not split, extrude or retessellate solid
partitions for shading. Existing triangles interpolate seams, with numerical
boundary margin and conservative alpha at a collapsed apex, as documented/tested.

All 159 inherited tests remain. One inherited test's assumption of two separate
solid partitions was replaced by direct alpha assertions at the same debug and
normal regions. This preserves its intent while enforcing N3's unified geometry
requirement. New tests include exact overlaps/twist/slices, taper, transformed
profiles, canonical STL triangles, signed revolve, direct skips, nested empty
operand orders and hull highlight controls. The lane owner decides whether the
current pair may perform focused re-verdicts; the implementer does not approve.

Only intended corrections were synced to live source. All 163 legacy file
hashes, original live Polygon class, unfinished helper, generated SCAD, live
HEADs/indexes and bootstrap staging remain preserved. Old frozen snapshots and
reports are unchanged. No source edits after this checkpoint; no tag, push,
publication or third ordinary remediation round. PyOpenGL's existing warning
remains outside this bounded renderer patch.
