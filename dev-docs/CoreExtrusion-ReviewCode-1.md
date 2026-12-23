# Core extrusion — CODE-AXIS REVIEW

**Review object:** Remediation 1, `dev-docs/CoreExtrusion-DRAFT.md`, amended DRAFT at `d6f2e85231abea18bdadf5c1d4716d8a4aac3173`  
**Baseline:** `fa3f92e47ce90bda4886a673ca6538f1e0c3fb0a`, read via checkout and `git diff HEAD^ HEAD`  
**Date:** 2026-12-22  
**Axis:** Architecture, interfaces, call graphs and compatibility. Independent, adversarial, read-only. Nothing here relies on the parallel axis. Filed verbatim by the lane owner.

**Verdict: NO-GO** — Two P2 findings block. I pre-commit to GO on a revision resolving P2-1 and P2-2 as specified.

## Prior-finding closure table

| ID | Disposition claimed | Verified on corrected tree | Status |
|---|---|---|---|
| C1 | Compatible offsets | Positive/negative mitres and both flexible helpers pass | Closed |
| C2 | Complete-section modifiers | A+B mitre +1 volume 36 | Closed |
| C3 | Positive winding | Both A windings yield 16 and 293.900877 | Closed |
| C4 | Canonical closure | Both A+B closures yield 12 and 220.42566 | Closed |
| C5 | Indexed native revolution | A+B volume 220.425657 | Closed |
| C6 | Retain cavity | Reversed closed A+B 220.425660, cavity probe empty | Closed |
| C7 | Valid empty cuts | Both routes produce 0, 8, 16 | Closed |

## Changed-range analysis

Shared ring conversion, component subtraction, winding, transform metadata, offsets and empty handling implement the dispositions. Test and fixture updates fit scope. Both additional roots are **nonarchitectural** inconsistencies in sampling existing geometry. No dependency redesign required.

## 0. Evidence base

HEAD matched and porcelain was empty before and after. Read DRAFT, prior Code report, merged plan, `extrude.py:720–755,949–1114,1419–1475,2561–2786,3177–3394,3699–3759`, flexible offset/render diff, Python OpenSCAD `m3dapi.py:1324–1438`, changed tests. Workzone Python `-I -B` imported frozen `round1/src/anchorscad`. Geometry suite **97 passed**, including four-island cases. Additional in-memory probes used its `profile` and `solid_for`.

## Problem, requirement provenance, and scope

The operator authorized correcting Core extrusion following baseline tests. DRAFT requires preservation of material, transforms and cuts. Both failures occur through supported Core inputs with existing dependencies. Local Core corrections and geometry tests suffice. No external verification prerequisite or expanded scope.

## 1. Findings

### [P2-1] Cutter samples a different profile

`extrude.py:3204–3228,3265–3275`. Bounding planes must enclose the rendered body. Build `PathBuilder().move((1,0)).line((5,0),name='side').arc_tangent_point((1,0),angle=90).build()`. Linear extrusion `h=1,path_fn=64,fn=5` with redundant `surface_args('side',post=tranZ(100))` reduces volume **6.280662→6.200096**, maximum Y **2→1.902113**, both routes. Bounding uses `fn` first and ignores inherited attributes. Use the body's effective path attributes and conservative sweep bounds. Test unchanged volume and bounds with redundant cuts and conflicting resolutions.

### [P2-2] Implicit closing edge escapes twist subdivision

`extrude.py:968–986,1013–1021,1419–1444,2685–2695,3272–3275`. Only explicit lines receive segmentation. For A=`[(1,0),(1,4),(5,4),(5,0)]`, linear `h=10,fn=8,slices=5,twist=90,use_polyhedrons=True`, cyclically shifting A one vertex changes volume **158.728756→154.711535**, section area at Z=1 **16.303740→15.222181**. Explicit closure yields **158.316733**. Native implicit versus explicit volumes also differ. Subdivide implicit closing edges consistently before sweeps. Test cyclic shifts and both closures against identical within-route section geometry.

## 2. Invariant analysis

Translated tangent override remained `(0,2)`. Hollow, nested, disconnected, erased and negative-radius profiles passed. Combined twist/taper preserved expected top bounds.

## 3. Risks and next action

Different fragment counts alone do not prove geometry defects. Add both failing regressions and make one localized remediation patch.
