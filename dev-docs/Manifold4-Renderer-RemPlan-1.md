# Manifold4 Renderer — Merged verdict and remediation plan 1

Status: **NO-GO at de970973ffe707e4c5c811dc93a4e1f21bba4275** after both independent axes returned NO-GO. No release acceptance or publication.

## Authority and scope

User requested a release-ready Python OpenSCAD supporting latest Manifold, Gearu setup and announcement, then explicitly requested a review loop against the full Manifold rendering system because there may be holes. Follow C:/Users/gianni/.codex/skills/review-loop/SKILL.md. This is the first merged remediation patch (maximum two remediation rounds). Preserve legacy source, workzone bootstrap staging, local Polygon experiment and unfinished helper. Qt/Metal, unrelated viewer UI, optional new modeling wrappers and external publication remain out of scope.

Both original reports are filed verbatim beside this plan:
- Manifold4-Renderer-ReviewCode.md
- Manifold4-Renderer-ReviewState.md

## Lane-owner blocker-boundary adjudication

All P2 roots concern reachable behavior owned by the adapter: supported operands/parameters, dimensional propagation, transform ownership or sequential rendering. Each has a concrete failing example and a localized correction/test. None makes a new backend, optional operation, independent external verifier or new concurrency guarantee a prerequisite. Adopt all blocking roots.

There are **14 unique blocking roots**, after deduplicating 21 P2 report entries and the overlapping named-color P3. Eight roots were independently found by both axes (including named transparent color, ranked P3 by Code and P2 by State). That blind convergence strengthens those findings. Adopt named-color normalization as P2 because a specifically supported entry crashes. State's separate hex-color documentation issue is P3, nonblocking, and can be clarified in docs rather than expanding parser functionality.

## One-patch finding dispositions and closure requirements

| Root | Original IDs | Disposition | Required closure |
|---|---|---|---|
| M1 Operand grouping | Code P2-1; State P2-2 | Fix child union-before-intersection | Re-run exact disjoint-union/containing-box examples in 2D and 3D; volume/area 2; reorder/transformed operands and distributive comparison. |
| M2 Multi-child reduction | Code P2-2; State P2-1 | Remove accidental tuple wrapping in projection/offset/fill | Exact two-child forms, projection/cut branch, extruded volumes 2/18/2. |
| M3 Euler mapping | Code P2-3 | Fix X/Y mapping preserving documented composition | Asymmetric single-axis bounds and independently computed mixed-axis vertices. Volume alone insufficient. |
| M4 Scalar rotation | Code P2-4 | Use documented Z-axis default | Asymmetric 2D bounds/area; extruded volume 2; scalar equals explicit Z. |
| M5 2D resize | Code P2-5; State P2-6 | Dimension-aware transformed bounds and scale | Both reviewers' examples (volumes 8 and 4), auto scaling, translated/rotated profiles, 2-component size. Preserve 3D. |
| M6 Negative revolve | Code P2-6 | Normalize supported negative-X profiles correctly | Full mirrored annulus equality; partial angular placement independently checked; crossing-axis behavior retained. |
| M7 Planar modifiers | Code P2-7; State P2-5 | Preserve dimensional modifier state without Manifold-only property calls | DEBUG retains solid; BACKGROUND/TRANSPARENT shell survives extrusion and stays out of solid export; transformed/grouped inputs, finite boundary data. |
| M8 Disabled dimensionality | Code P2-8; State P2-7 | Ignore disabled wrappers without imposing 3D on 2D union | Enabled/disabled child permutations; Translate/Rotate/Scale/Color wrappers; all-disabled case. |
| M9 Explicit zero scale | Code P2-9; State P2-4 | Default only on None | 0, 0.0 and [0,0] pyramid volume 4; omitted scale prism volume 12; inspect apex/bounds. |
| M10 Empty propagation | Code P2-10; State P2-8 | Handle absent solids before reduce/bounds | Fill/offset/projection/intersection/linear/revolve extrusion: disabled-only/no-child inputs, output dimension, successful emptiness; background-only projection. |
| M11 Named transparent | Code P3-1; State P2-10 | Normalize RGB/RGBA and alpha override | Four-channel transparent alpha 0; explicit alpha override; RGB names unchanged. |
| M12 Render traversal state | State P2-3 | Scope SHOW_ONLY to top-level render, restore on success/failure | Exact same-renderer successful+modifier-removal and failure+recovery sequences; later cube volume 1; same-traversal sibling suppression still works. |
| M13 Consolidation ownership | State P2-9 | Bake transform once and clear pending ownership | Repeated to_single_solid bounds/volume/STL vertices; translated/rotated/scaled solids and shells; original context unchanged. |
| M14 Context insertion | State P2-11 | Correct helper calls and transform ownership | with_solid/with_shell in translated context; disjoint solid volume, separate shell, original immutable. |
| D1 Hex color docs | State P3-1 | Clarify backend-specific supported color forms; no parser expansion required | Cold public docs accurately state supported named/vector forms and limitation. Nonblocking. |

Implement regressions that fail on the reviewed baseline before fixes, then one consolidated patch plus tests/docs. Every report finding receives this disposition; none is silently dropped. No implementer self-closure: reviewer verification required.

## Revised package and re-review

Implementer returns an exact committed revised snapshot with clean status, changed-range summary, test logs and refreshed wheel/sdist evidence, and syncs only intended changes into live workzone preserving user edits. No commits of live bootstrap/experiments. Rebuild artifacts after final source change and verify fresh installed wheel with Manifold4 on Python 3.10/3.12 plus original gallery/export.

The loop must use at most two reviewer agents on any revision. If remediation changes shared context/mutation/traversal boundaries or reviewed call graph, skill Step 5.5 requires a fresh pair for the new numbered round; they inherit each axis's original report and re-run all original counterexamples. Otherwise continue the original two for their focused re-verdicts. The lane owner decides which applies from the actual patch. Never dispatch extra closure reviewers.

A third new architectural root cause is a stop/redesign decision under the skill; do not silently turn bounded remediation into architecture work. Keep roots, changes, probes and residuals explicit.

No publication, remote tags, pushes or GitHub Releases are authorized by this plan.

