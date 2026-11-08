# Demonstration production — 6 November 2026

The How It Works simulator has been replaced by a video player. The current delivered video is a short positioning preview, not the requested complete 55–60 second film. Other sections are unchanged by this phase.

The supplied module and watch GLBs are used with the licensed CC0 Innerscene Sam carrying-walk rig retained in `blender/models/innerscene-sam-carry.glb`. Only one actual CAD watch is instantiated, at the left wrist. The stick follows the right-hand pose. The old two-watch props and communication paths are removed.

Following the user's mounting clarification, the shaft meets the existing circular opening at the module's left end. The module rotates so the inferred aperture axis follows the shaft. No CAD geometry is modified. Aperture center is estimated from the leftmost CAD cross-section; diameter, insertion depth, hand grip and watch attachment remain provisional. The watch source contains no strap.

`blender/scripts/tsi_demonstration.py` generates the preview and a seven-scene 58-second production sequence (24 fps, 1920 × 1080). Default mode renders 48 preview frames. `TSI_FILM_MODE=final` selects the full sequence. Optional `TSI_MOUNT_CONFIG` JSON supplies `moduleOffsetMetres`, `moduleRotationRadians`, `watchOffsetMetres`, and `watchRotationRadians`. All dimensions are marked provisional. The editable scene is `blender/tsi-demonstration-production.blend`.

Preview inspection found an inherited hidden-human flag and incorrect watch scale; both were corrected before the delivered preview. The user authorized a provisional fit through the existing left-end circular opening, with no new hole or CAD changes. Exact diameter and insertion depth remain unverified and do not block the positioning workflow.

The full sequence still needs shot-by-shot camera, gripping and attachment refinement, right-module/left-watch scene inspection, a response performance, final brand reveal and sound production. Its script is a production starting point, not proof of a finished film. Do not describe the full film as complete.

Delivered preview: `client/public/assets/tsi-demonstration-preview.mp4`, H.264, 1920 × 1080, 24 fps, 48 frames / 2 seconds. Poster: `client/public/assets/tsi-demonstration-poster.jpg`. Browser verified duration, full video dimensions, muted playback and replay, five main sections, no 390px overflow and no console errors. TypeScript, production build and both existing API tests pass. Browser media emulation for reduced motion was unavailable; its manual-play fallback was reviewed in source. Preview is silent. Full 58-second film and audio are not delivered yet.
