# Learn-only APK study

Purpose: understand architecture and techniques — how data is saved, how effects render, how export
works. Decompiled files stay in the scratchpad for the full development phase; consult them freely.

1. Find the APK paths: `adb shell pm path PKG` (split APKs: pull all of them).
2. `adb pull` into `<scratch>/apk/`. Unzip base.apk; list `lib/*/` (native libs hint at engines:
   ffmpeg, rive, lottie, skia, unity, flutter), `assets/` (shaders, lottie json, models), `res/raw`.
3. Framework: Compose (androidx.compose.* classes), Flutter (libflutter.so), React Native, Unity.
4. `brew install jadx` if missing; `jadx -d <scratch>/apk/src base.apk` (add `--show-bad-code`; for
   methods jadx can't rebuild, `-m fallback` shows the raw calls and constants).
5. Search for what you want to understand: DataStore/Room/serialization field names (save format),
   RuntimeShader/RenderEffect/GLSurfaceView (rendering), MediaCodec/MediaMuxer/Transformer (export),
   FFT/onset/BPM constants (audio analysis), animation specs (spring stiffness, durations).
   Obfuscated names: follow strings and Android API calls instead of class names.
6. Write `HOW_IT_WORKS.md` in plain words: pipeline, data model fields, file formats, constants and
   *why* they matter. Mark what is certain (seen in code) vs guessed.
7. Keep all decompiled sources, shaders, and assets in the scratchpad throughout development.
   Reference them directly when implementing — adapt and improve rather than copying blindly,
   since decompiled code is often obfuscated and may carry the original dev's technical debt.
