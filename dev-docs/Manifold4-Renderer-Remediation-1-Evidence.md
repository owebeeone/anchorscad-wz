# Manifold4 renderer — remediation 1 evidence (implementer)

This is evidence for independent re-review, not a closure or acceptance verdict.

- Revised checkpoint: `3a9c913a70cd7217b2425756f7b0990410fd5608`.
- Reviewed parent: `de970973ffe707e4c5c811dc93a4e1f21bba4275`.
- Original package baseline: `c51d2289ccffa305f269f8afe27ff565ed904ef1`.
- Settled checkout: `D:/projects/limbo/anchorscad-wz/artifacts/release-2.3.0rc1/remediation-1`.
- Controlling revised DRAFT: `dev-docs/Manifold4-Renderer-Remediation-1-DRAFT.md`
  at the revised checkpoint. It incorporates the original release DRAFT and
  references the lane owner's RemPlan-1 and both verbatim reports.
- Snapshot and original frozen candidate both verified clean at handoff.

## Regression and artifact results

The same 72 targeted cases reproduced **66 failures and 6 passing controls**
using the old frozen candidate's interpreter/imports before fixes. Baseline
evidence: `artifacts/release-2.3.0rc1/remediation-baseline.log` and `.xml`.

Revised source and fresh wheel environments: **159 passed, one GUI deselected**.
Fresh wheel installs used Manifold **4.0.0** on Python **3.10.16** and **3.12.11**.
Both import probes resolved into temporary environment site-packages; dependency
checks passed. Historical 17-context gallery generation and per-part STL
round-trip volume checks remain included. No GUI was opened for remediation.

The wheel was built from the sdist after final source changes. Both archives
passed the content/metadata/experiment/local-path audit and strict Twine checks.
Every shipped Python module is byte-identical to the committed checkpoint.
Artifacts are under the settled checkout's `dist/`:

- `pythonopenscad-2.3.0rc1-py3-none-any.whl`
  SHA256 `9feaa794795285d2e2310fd9337a0a498cf603e2812e837828de4e957aeca349`
- `pythonopenscad-2.3.0rc1.tar.gz`
  SHA256 `ac1396383b74ac2e5feb9abc6df280f9820dfb7b2c7c76c6b395a69ae6df42b5`
- `wheel-tests-py310.xml`, `wheel-tests-py312.xml`, `artifact-contents.json`.

Detailed log outputs beside the checkout:
`remediation-wheel-py310.log`, `remediation-wheel-py312.log`,
`remediation-full-py310.xml`, `remediation-gearu-plan.log`,
and `remediation-evidence.json`.
Gearu's read-only plan passed at the revised commit against upstream master.

## Scope and review implications

The single checkpoint changes seven files: renderer, Color documentation,
mapped regression tests, README/changelog, controlled stager test allowlist,
and the revised DRAFT. All M1--M14 proposed corrections and D1 documentation
are mapped in that DRAFT. No new optional modeling operations or viewer UI work.

Shared context/call-graph changes: grouped intersection uses consolidated
per-operand contexts; union bakes transforms once; context replacement preserves
concrete type and new trailing defaulted debug-region metadata; extrusion has
a shared planar-to-Manifold helper. Shared mutation-boundary change: renderer
depth scopes SHOW_ONLY state and restores it on both success and failure.
These changes warrant fresh peer-blind reviewers under skill Step 5.5. They
must inherit the original reports and re-run all original counterexamples.

Only intended corrections were synchronized to the live member, with guarded
pre-copy comparisons. Legacy baseline hashes (all 163), the live original
Polygon class, unfinished helper and generated SCAD were verified preserved.
No live member/root commits or staging changes were made. Existing bootstrap
staging remains. The old frozen candidate was not modified. No tag, push,
publication or self-approval occurred. The existing PyOpenGL warning remains.
