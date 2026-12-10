# TSI Phase 2 — revised approval prototype

Seven seconds, 1920 × 1080, 24 fps, silent H.264 MP4. This is a positioning and camera prototype for approval. It is not the final directional-feedback demonstration. No obstacles or vibration are depicted; both products remain inactive.

The friend's website recording informed the large product framing, connected wide-to-macro composition and smooth camera transitions. Its graphics, branding and page layout were not copied. The uploaded real-product video and photographs informed surface colors and the watch's visible face/band.

## Corrections

- Actual existing STEP-derived module and watch GLBs, with their source mesh vertices and relative component positions retained.
- Right anatomical hand carries the module and stick. Exactly one watch follows the left anatomical wrist.
- The shaft now follows the actual angled cylindrical opening, rather than incorrectly assuming the opening follows the module's long axis. STEP cylinder entity #16928 specifies radius 12 mm, origin (-16.3457575002, -73.1050359887, 15) mm and axis (0.7071067812, 0.7071067812, 0). The export centering transform is applied before attachment. No hole was created and no source CAD was modified.
- More plausible handle placement and modest finger curl adjustments; black textured enclosure and red button materials.
- The watch retains the original CAD enclosure/electronics. Separate red face, band, attachment pieces and orange tab were reconstructed from the supplied photos. These are approximate visual additions, not STEP-derived parts or verified manufacturing dimensions. Visible fixing recesses on the reconstructed face are a photographic representation.
- The source scene contains the baked seven-second character, product and camera transforms. It can be played on its timeline without rerunning the render script. Render source and encoder are supplied alongside it.

## Remaining limitations

The supplied character and animation are somewhat stylized rather than photorealistic. The finger adjustment is not a collision-constrained grasp; finger contact and possible intersections still require manual refinement. The fixed vertical shaft and gait need a planted-foot/cane-contact pass; sliding and loop transitions may remain. Do not treat this as a finished natural-walking demonstration.

The chosen shaft radius (11.8 mm) and insertion (18 mm) are provisional fits, not measured hardware dimensions. The cylinder axis/radius come from STEP; the chosen shaft and ergonomic position do not establish a verified assembly. The physical photographs show fasteners and a tightening knob whose complete appearance is not faithfully represented by the reusable CAD export; no replacement CAD was fabricated.

The watch cover/band/tab are photo-based reconstructions. Band fit around the sleeve, fastening arrangement, surface detail and exact clearances remain provisional. These pieces are named `PHOTO reconstruction` in the Blender scene and can be adjusted independently of the source CAD. Internal CAD details may remain visible around the reconstructed panel edge.

The clean colonnade setting uses simple locally authored geometry. It is an approval environment, not a finished exterior location. Both devices remain inactive, so the prototype does not validate the final right/left obstacle storytelling.

## Files and reproduction

- `tsi-phase2-v2.mp4` — seven-second approval video.
- `poster.jpg` — module close-up.
- `tsi-phase2-v2.blend` — packed Blender scene with baked timeline (frames 1–168).
- `render.py` — scene preparation and 168-frame render using installed Blender. `TSI_PILOT=1` renders only three inspection frames.
- `encode.py` — H.264 encoding with the installed Blender's built-in FFmpeg, plus first/module/watch decode checks.
- `mounting.json` — axis source and provisional fit parameters.
- `video-validation.json` — encoded-video checks.
- `preservation-check.json` — original STEP hashes and unrelated tracked-file preservation result.
- `logo-desktop.png` / `logo-mobile.png` — screenshots of the new logo in the existing website.

No software, plugins, models, fonts or dependencies were downloaded or installed. Existing files in the earlier prototype directory remain intact. Original STEP files are read-only inputs. The only website changes are the explicitly requested shared logo image and its `Brand.tsx` reference/alternative text; How It Works and all other website components/styles remain untouched.

Run the website with `npm run dev`; build it with `npm run build`. The production build passed, with existing dependency annotation and CAD bundle-size warnings. The logo was verified in the local production preview at mobile and desktop widths.

The complete 55–60 second film and How It Works integration await approval of this prototype. Nothing has been deployed.
