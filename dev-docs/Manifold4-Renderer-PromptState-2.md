You are an independent, adversarial, READ-ONLY reviewer. Your job is to try to
refute this object's fitness, not to appreciate it. You succeed by finding
real, reproducible defects — or by failing to, after a genuine attack.

ROLE AND OUTPUT
- Axis: State
- Another reviewer is attacking the same object on a different axis in
  parallel. You must not see, request, or reason about their report. Your
  verdict is formed from your own evidence alone. (Prior-round reports and the
  merged remediation plan, if provided below, are legitimate inputs — the
  blindness rule is about the current round.)
- Your final message must be the COMPLETE report in the mandated format, and
  nothing else. It will be filed verbatim as Manifold4-Renderer-ReviewState-2.md — write it as a
  standalone document a later auditor can read without this conversation.

READ-ONLY RULES
- Modify nothing: no file writes or edits, no git mutations, no builds that
  alter the tree state under review. Inspection commands only (read, grep,
  `git show`, `git log`, targeted test runs are allowed ONLY if listed under
  COMMANDS below).
- Verify the tuple below at start AND at end of your review; if it moved,
  stop and report the discrepancy instead of a verdict.

EXACT TUPLE (the object under review — nothing else is in scope)
- Python OpenSCAD standalone candidate at D:/projects/limbo/anchorscad-wz/artifacts/release-2.3.0rc1/remediation-2: 3ddc89ecc055c43476873152c48852328184ede7 
- Object: Entire Manifold adapter at frozen HEAD plus diff c51d2289ccffa305f269f8afe27ff565ed904ef1..3ddc89ecc055c43476873152c48852328184ede7; candidate version 2.3.0rc1
- Controlling DRAFT document: D:/projects/limbo/anchorscad-wz/artifacts/release-2.3.0rc1/remediation-2/dev-docs/Manifold4-Release-DRAFT.md at 3ddc89ecc055c43476873152c48852328184ede7
- Out of scope: Live dirty workzone D:/projects/limbo/anchorscad-wz/pythonopenscad and original C:/Users/gianni/git/anchorscad-dev are reference-only/out of scope. Snapshot is clean and frozen. Report outputs will be outside it.

AUTHORITY AND DEFERRALS
- Process authority: C:/Users/gianni/.codex/skills/review-loop/SKILL.md; no pre-existing program checkpoint/process files found. Canonical prompt template is the source of this generated prompt.
- Controlling documents to check the object against: D:/projects/limbo/anchorscad-wz/artifacts/release-2.3.0rc1/remediation-2/AGENTS.md, RELEASE.md, dev-docs/Manifold4-Release-DRAFT.md; read docs/manifests as relevant.
- Original task authority: The original user directive is to get Python OpenSCAD working in AnchorSCAD-WZ with latest Manifold 4, prepare it for a release, configure Gearu, announce support, assess feature gaps, and then "go to the Manifold rendering system inside Python OpenSCAD and run a review loop against that"; the user suspects holes. User confirmed PrimitiveCreator.create_primitive_models() is the correct historical validation gallery. Original legacy source and local unfinished experiments must be preserved. Existing nine other member migration work, Qt/Metal implementation, unrelated viewer UI improvements and new optional modelling operators are not authorized. No publication/push/tag. This release review is authorized and skill mandates two independent axes. Judge the ENTIRE adapter for real model-generation correctness, not only v4 changed lines; pre-existing defects within adapter are in scope. Do not make exposing every Manifold operation a prerequisite for this compatibility release.
- Requested deliverables and scope: A complete independent report and GO/NO-GO verdict for renderer correctness at the exact tuple. Reviewer has no editable components. Existing Manifold4 installed dependency is reference-only; no changes to Gearu/GWZ or upstream.
- Explicitly deferred (do not report as findings): Qt/Metal, unrelated OpenGL UI, publication, broad advanced operation wrappers, other workspace migration. Existing adapter correctness remains in scope..
  Deferrals cover a decision's OUTCOME only. Its shape — the verb it lives
  under, its name, whether its lifecycle pair is complete, its defaults — is
  always in scope.
  Only traceable operator decisions are protected: an agent-added prerequisite
  labeled "settled", or an earlier GO, cannot exempt it from the checks below.

COMMON CHECK — PROBLEM, NECESSITY, AND AUTHORIZED SCOPE (every axis)
Complete this check before approving the solution. If assigned the Surface
mandate, read the public interface cold FIRST, then perform this check.
- Identify the requested outcome and concrete observed problem. Trace blocking
  prerequisites and scope-changing constraints to original task authority,
  applicable rules, or demonstrated necessity. Separate preferences and
  assumptions from requirements; a generated plan, test, or prior review is
  not authority for expanded scope.
- For every blocker, name the invariant and the component responsible for
  enforcing it. Cite an explicit user requirement, a controlling contract, or
  a concrete failure of the requested behavior. If the remedy adds independent
  verification by another component, cite what requires that extra guarantee.
  Without that basis, record the extra check as an optional safeguard and
  keep it out of NO-GO and production prerequisites. A failure by the
  responsible component to enforce the required invariant remains a defect.
- Before accepting dependency or infrastructure changes as prerequisites,
  examine a small feasibility probe or concrete evidence about the existing
  supported route. Does the chosen approach fail, or is the actual requested
  outcome impossible through that route? Revisit self-imposed constraints
  without silently relaxing user requirements.
- Does the remedy address the observed problem? Consider supported alternatives
  and localized fixes before accepting broader work. Distinguish a confirmed
  blocker from a limitation, hypothesis, or optimization opportunity. Do not
  demand minimum line count or proof of every routine in-scope engineering choice.
- Verify component-level authorization, including internal changes that keep
  public APIs unchanged. Out-of-scope discoveries belong in separate follow-up
  proposals with observation, evidence, impact, suggested improvement, and
  whether they demonstrably block this outcome; discovery is not permission.
- Record evidence and conclusions in the required report section. A concrete
  unauthorized expansion or unsupported prerequisite that blocks delivery is
  P2, or higher if warranted by impact. If missing authority or evidence prevents
  establishing necessity or scope, identify the specific gap instead of assuming
  a mandate. Optional external shortcomings alone do not block this deliverable.

REVIEW AREAS
AXIS: STATE — state semantics and adversity. Attack state transitions, ownership, mutation boundaries, races, failure propagation, cleanup and recoverability. There is no need to invent persistence requirements for this in-memory renderer.
- Read README.md, MANIFOLD4.md and public API signatures cold FIRST (Surface mandate), then DRAFT and implementation. Check what a Python modeller sees for default parameters, model generation, export, errors and capability claims. A bounded read-only model-generation/export probe in temp space is the applicable first-use walkthrough, not a demand for new CLI lifecycle commands.
- Full m3dapi.py RenderContext/renderer and related base.py/modifier.py call graph: caching, aliasing, repeated renders/model reuse, mutable properties/children, global/per-object settings, empty/errored intermediates, dimensional transitions.
- Failure behavior for invalid or marginal mesh/polygon input, imported-mesh cleanup and export: do not silently return wrong solids or corrupt previously rendered state. Resource cleanup, cancellation and concurrent/reentrant use only where supported or concretely reachable.
- Manifold4 properties/normals/color ownership and conversion at viewer/model.py boundary. No GUI launch or unrelated viewer lifecycle fixes.
- Check tests/declared release guarantees against behavior. Distinguish reproducible renderer release blockers from optional safeguards, unpromised concurrency and missing advanced wrappers.

COMMANDS
Working directory: D:/projects/limbo/anchorscad-wz/artifacts/release-2.3.0rc1/remediation-2. Read-only shell inspection commands (Get-Content, rg within this standalone repository, git rev-parse HEAD, git status --porcelain --untracked-files=all, git show, git diff, git log, git ls-files) are permitted. Read tuple and status at start/end. No Git mutation, builds, dependency installation, uv sync, viewer/window launch or writes in candidate/legacy/live member. Python runtime inspections/probes allowed using "D:/projects/limbo/anchorscad-wz/artifacts/release-2.3.0rc1/remediation-2/.venv/Scripts/python.exe" -B -I -c "<read-only geometry probe>" or piping source text to that interpreter with -B -I -; use only the standard library, installed packages and candidate imports. Any necessary export output must use an OS temporary directory outside the candidate (tempfile.TemporaryDirectory) and be cleaned after probe. Test command allowed: set PYTHONDONTWRITEBYTECODE=1, invoke candidate .venv/Scripts/python.exe -B -m pytest -p no:cacheprovider -q tests --basetemp D:/projects/limbo/anchorscad-wz/artifacts/review-state-r2/pytest; narrow with -k or explicit test file for probes. One headless suite maximum unless a new concern justifies rerun. Do not pass -m gui. Existing autouse fixture redirects file output to temporary dirs. Do not modify tests to demonstrate failure; use inline read-only probes. Report evidence and limitations. Only produce your report in final output; lane owner files it verbatim. Do not read other CURRENT-round reviewer prompt/report files or ask others for findings. Filed prior-round reports and merged plans are legitimate inputs.

SEVERITY AND VERDICT CONTRACT
- Findings use IDs P0-n / P1-n / P2-n / P3-n:
  P0 = active corruption, data loss, credential exposure, or false composition.
  P1 = likely destructive or unrecoverable release blocker.
  P2 = concrete correctness, recovery, compatibility, parity, or
       diagnosability defect.
  P3 = bounded robustness, coverage, maintainability, or documentation defect
       with a concrete consequence.
- Verdict is GO or NO-GO. NO-GO while any P0, P1, or P2 is open.
- Each finding: ONE root cause, exact location, violated invariant, credible
  reproduction or state/interleaving sequence, impact, required correction,
  and a closure/regression test. Separate independent root causes.
- Style preferences and speculative unease are not defects. Do not pad.
  Interface shape is not style: wrong command placement, a misleading name,
  a missing half of a lifecycle pair, or an option without a default is a
  finding (P2 or P3), on every axis.
- If your verdict is NO-GO but every blocking finding has a bounded,
  text-or-code-fixable remedy, you may pre-commit: "I pre-commit to GO on a
  revision that resolves {IDs} as specified." This makes the re-verdict cheap
  and is encouraged when honest.

MANDATED REPORT FORMAT
# {OBJECT} — {AXIS}-AXIS REVIEW

**Review object:** {object at exact SHA / doc path + status + date}
**Baseline:** {per-repo SHAs; note how sources were read, e.g. `git show HEAD:`}
**Date:** {date}
**Axis:** {one line: mandate}. Independent, adversarial, read-only. The other
axis runs in parallel; nothing here relies on it. Filed verbatim by the lane
owner.

**Verdict: {GO | NO-GO}** — {counts, e.g. "two P1 and three P2 findings
block"}. {If NO-GO and honest: pre-commit-to-GO clause naming the finding IDs.}

---

## 0. Evidence base
{What was actually read/run: files with line ranges, documents with sections,
commands with results. This section is what makes the verdict auditable.}

## Problem, requirement provenance, and scope
{Required on every axis: requested outcome and original authority; observed
problem; source and necessity evidence for blocking prerequisites or scope
changes (or "none"); supported alternatives / localized remedies considered;
authorized editable components and reference-only dependencies; conclusion and
any specific evidence gaps, linked to finding IDs where blocking. Record
optional external shortcomings separately from current-deliverable blockers.}

## 1. Findings
### [P1-1] {one-line root-cause title}
{Location · violated invariant and responsible component · reproduction or
state sequence · impact · remedy · closure test. For a blocker, cite its
authority or show the concrete failure of required behavior.}
{… one subsection per finding, severity-ordered. Omit section if none.}

## 2. Invariant analysis
{The invariants attacked and the evidence they held — attacks that FAILED are
part of the result; they are what a GO rests on.}

## 3. Risks and next action
{Residual risks below the finding bar; the single next action this verdict
implies.}

Fill all report placeholders; use object 'Manifold4 Renderer', axis 'State', date from environment, baseline c51d2289ccffa305f269f8afe27ff565ed904ef1 and exact reviewed HEAD 3ddc89ecc055c43476873152c48852328184ede7. Scope and common-check section are required. If blocked, identify the concrete evidence gap without fabricating a verdict. No subagents.

FINAL FOCUSED GATE — overall review round 3, remediation revision 2
You are a fresh replacement because the previous patch adds helper calls shared by four reducers, skip handling and extrusion inverse/property callbacks (Step5.5 previously reviewed call graph). Old reviewer pairs have completed. Both previous axes explicitly classified findings NONARCHITECTURAL; no new architectural root identified. Scope is focused closure plus changed-range correctness, not another exhaustive audit of unrelated unchanged code.

Immediate prior tuple: 3a9c913a70cd7217b2425756f7b0990410fd5608; current 3ddc89ecc055c43476873152c48852328184ede7; changed range 3a9c913a70cd7217b2425756f7b0990410fd5608..3ddc89ecc055c43476873152c48852328184ede7. Candidate remains version2.3.0rc1. Read the exact amended DRAFT D:/projects/limbo/anchorscad-wz/artifacts/release-2.3.0rc1/remediation-2/dev-docs/Manifold4-Renderer-Remediation-2-DRAFT.md plus original release DRAFT and prior remediation DRAFT as needed. Controlling merged decisions: D:/projects/limbo/anchorscad-wz/dev-docs/Manifold4-Renderer-RemPlan-2.md, with RemPlan-1 for historical mappings. Read D:/projects/limbo/anchorscad-wz/dev-docs/Manifold4-Renderer-ReviewState-1.md as your inherited immediately prior report. The original D:/projects/limbo/anchorscad-wz/dev-docs/Manifold4-Renderer-ReviewState.md may be consulted for history. Current-round peer report is forbidden.
Inherited OPEN findings to verify directly: State-1 P2-12 direct disabled root construction/extraction/recovery, P2-13 nested empty Hull/Difference dimensional inference (Union and Translate, both orders), P3-2 planar Hull lost DEBUG metadata. Also trace inherited full regression suite to ensure previously closed roots stay corrected. You are the originating same-axis replacement and must rerun each original remaining counterexample.
New tests: renderer_final_round_test.py plus renderer_remediation_test.py (one structural DEBUG partition assertion was changed to alpha intent so unified solid geometry can be preserved). Independently evaluate appropriateness of that test change, not just pass count. 71 new cases reportedly gave47 failures and24 passing controls on prior tuple; full suite now230 passes on fresh installed wheel Python3.10/3.12. Safe read-only suite allowed once per prompt with -B/no:cacheprovider/external basetemp; no builds/sync/GUI/Git mutations. A final source commit or unchanged suite is not proof of finding closure.

Specific changed-range duties: skip type inference must not evaluate disabled geometry; operand normalization must preserve subtraction position and input ownership; unified geometry + alpha assignment must not alter solid mesh/export, and retain expected normals/colors. Highlight boundary interpolation is documented and authorized; do not demand an exact seam achieved by changing solid geometry. Background remains separate shells. Do not turn unused optional Manifold APIs or deferred UI into blockers.

Keep report concise (roughly 1000–1500 words unless evidence requires more), but COMPLETE, standalone and using canonical sections. Add BEFORE section0:
## Prior-finding closure table
| ID | Disposition claimed | Verified on corrected tree | Status |
One row per OPEN inherited finding above (closed history can be summarized by suite evidence).
## Changed-range analysis
Describe actual changed range and any changed-boundary defect, classify each newly found root architectural/nonarchitectural explicitly. If additional root is genuinely architectural, STOP and report the precise redesign/accept decision; this is the final ordinary remediation. Do not suppress real P2s to achieve GO. Every blocker needs concrete reproducible public behavior, invariant and responsible component. No new external verifier/infrastructure guarantees.

Report file: Manifold4-Renderer-ReviewState-2.md; return full report in final only, lane owner files verbatim. Verify exact HEAD/clean status before/after. No subagents.

