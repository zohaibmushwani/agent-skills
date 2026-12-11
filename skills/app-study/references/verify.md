# Verifying the build against the reference

1. Build/install the app (prefer a separate copy of the repo if another session is working in it).
2. Crawl it with crawl.sh using the same screen names as the reference crawl.
3. `compare.py ref/NAME.png build/NAME.png out/NAME_cmp.png` — side by side + red difference map and
   the % of differing pixels; the rows band tells where layouts drift. Text and content differences
   are expected; look for spacing, sizes, colours, missing elements.
4. Motion: run the same `motion.py` command on both apps' recordings; table "reference vs build".
5. Time-based features: synthetic signal + `pulse`/`sync`; for exports, measure the exported file too
   (ffprobe: resolution, fps, frame count, audio length).
6. Check states the crawl skipped: empty, loading, error, long text, small phone (360 × 640 dp), dark.
7. Report: works / differs (numbers) / not verified. Send findings to the build session if one is
   running, rather than editing its checkout.
