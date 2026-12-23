# Second consolidated extrusion remediation

The two reviewers independently closed all fourteen original findings at d6f2e85231abea18bdadf5c1d4716d8a4aac3173. Both reported NO-GO on additional bounded P2 issues. Both found cutter underestimation, with distinct causes. All six roots are classified nonarchitectural. No dependency or public API changes planned.

| Report and ID | Disposition | Closure test |
|---|---|---|
| Code P2-1 | Use renderer-effective profile settings for the cutter. | test_redundant_cut_preserves_arc |
| Code P2-2 | Subdivide the implicit closing edge with the same line sampling policy. | test_twist_closure_invariance |
| State P2-1 | Invert arc sweep under planar reflection. | test_arc_transform, mirror |
| State P2-2 | Preserve explicit arc sampling on transform. | test_arc_transform, identity |
| State P2-3 | Enclose intermediate twist and taper positions, independent of backend slice count. | test_redundant_cut_preserves_twist |
| State P2-4 | Coalesce terminal apex or ridge vertices and remove collapsed faces. | test_collapsed_tip |

Require the new tests to reproduce the failures on round 1 before corrections and run the entire geometry suite on the revised snapshot. Recheck the original counterexamples directly. Retain all other baseline constraints.

Owner supplement to signed winding C3. OpenSCAD 2021.01 exported a standalone positive-volume polyhedron box and collapsed tips with inverted STL normals while direct Manifold required the current orientation. Keep internal normals and reverse only the SCAD representation for Core-generated extrusion and cutter polyhedra. Test with test_scad_face_orientation and compare actual CLI STL signed volumes. Python OpenSCAD source stays unchanged.
