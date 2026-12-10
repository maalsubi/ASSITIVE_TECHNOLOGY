# Supplied-video enhancement and How It Works integration

The user's supplied `gemini_generated_video_8c5061d2.mp4` is preserved unchanged. A 20-second, 1280 × 720, 24 fps H.264/AAC edit is integrated into the existing How It Works section. The exported movie is approximately 3.2 MB and its WebP poster is approximately 52 KB.

## Editorial choices

- The original generated footage contains a wide shot with the watch on the same arm holding the stick. That shot is excluded. The conflicting wrist visible at the edge of the module macro is hidden by the editorial text panel. This is an edit of the existing picture, not a corrected anatomical re-render.
- Separate, readable right and left sequences explicitly state which device vibrates and which stays inactive. The opening states normal walking leaves both devices inactive. No simultaneous-obstacle behavior is added.
- Selected shots are extended with held frames so the labels can be read. This is not a newly rendered 60-second animation.
- The original's garbled captions and closing invented smartwatch detail/logo are replaced with clean labels and a supplied real-product photograph plus actual TSI logo.
- Optional narration uses the already available macOS Samantha voice. Original generated audio is not included. No software or assets were downloaded or installed.
- Generated product shapes, human poses and detection effects remain illustrative. The edit is not an exact CAD-derived product film. It does not validate mechanical fit or actual sensor operation. The public section and film both identify it as an illustrative demonstration.

## Website behavior

The existing heading, branding, section order and light theme remain. The video has native play/pause, timeline, sound, caption selection and fullscreen controls, plus an explicit replay button. It starts muted when at least half visible and pauses when outside the viewport or the document is hidden. A user pause is respected. Reduced-motion preferences prevent automatic playback; manual playback remains available. Browser autoplay restrictions leave the native play button available.

The movie includes readable on-screen labels. An optional English WebVTT caption track supplies narration captions; it is not enabled by default to avoid duplicate text over the open captions. An expandable descriptive transcript and readable right/left explanations keep the working principle accessible without playback. A poster/text fallback handles a media error.

## Website files changed in this phase

- `client/src/sections/HowItWorks.tsx`
- `client/src/styles/how-it-works.css` (appended scoped video styles)
- New `client/public/media/tsi-working-demo.mp4`
- New `client/public/media/tsi-working-demo.webp`
- New `client/public/media/tsi-working-demo.en.vtt`

The pre-existing logo replacement and earlier prototype files are preserved. No unrelated components, global styles, configuration, backend, contact behavior, original STEP files or source GLBs were changed. `preservation-result.json` records the file comparison against the start of this phase.

## Checks

- Production build passed. Existing dependency annotation and CAD bundle-size warnings remain.
- Encoded 480 frames; decoded opening, module, watch and closing sample frames.
- Browser confirmed approximately 20-second duration and playable media, with muted autoplay, replay, sound toggle, native fullscreen, English captions, keyboard pause and seeking, expandable transcript and pause after navigating out of view.
- Desktop and 390 px mobile checked. Mobile page width matches viewport width with no horizontal overflow. Screenshots are `website-desktop.png` and `website-mobile.png`.
- No browser errors/warnings were reported during this focused test. This was not a fresh end-to-end contact submission or full CAD interaction test; those unrelated files were verified unchanged. Reduced-motion handling was reviewed in code, not tested through an OS preference change.
- No public deployment performed.

Run with `npm run dev`; build with `npm run build`.

## Editing sources

`extract.py` uses installed Blender to decode the supplied video into `source-frames/`. `edit.py` creates the composited edit in `edited-frames/`. `encode.py` creates the MP4 and saves `tsi-working-edit.blend`, an editing timeline that references the local frames and narration files. The source files must remain alongside it when reopening or reproducing the edit.
