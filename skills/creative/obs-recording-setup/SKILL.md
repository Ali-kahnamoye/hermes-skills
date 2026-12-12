---
name: obs-recording-setup
description: Use when configuring OBS to record games or the screen.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [obs, screen-capture, gameplay-recording, nvenc, hybrid-gpu]
    related_skills: [video-editing, lol-clip-montage, computer-use]
---

# OBS recording setup (local, high quality, black-screen-proof)

## When to Use

- The user asks to record gameplay, the screen, or an app with OBS — or to "set up OBS".
- The user asks which encoder / bitrate / resolution / container is best for recording, or asks to apply "the best settings".
- The user wants a game handed to OBS as a recording source, or reports OBS capturing a black screen (especially on a laptop).
- Not for editing or montaging footage that already exists — that is `video-editing` / `lol-clip-montage`.

Class of task: "record my gameplay / record my screen with OBS", "find the best encoder and bitrate and apply them", "add the game as a source", "make sure it does not black-screen". Configure by writing OBS's config files and driving obs-websocket — not by clicking the GUI — then prove the pipeline with a real recording before reporting done.

## Always-on rules

- **Config files are the source of truth.** Profile INI + `recordEncoder.json` + the scene-collection JSON. Key map: `references/obs-config-map.md`.
- **Edit configs only while OBS is closed.** OBS rewrites `basic.ini`, `user.ini` and the scene JSON on exit; live edits get clobbered or fight the running state. Close gracefully with `ConfirmOnExit=false`, else `Stop-Process -Name obs64 -Force`.
- **Never guess a property value.** Enumerate with `GetInputPropertiesListPropertyItems`, then `SetInputSettings` with the exact `itemValue`. Guessed capture-mode/method values are the top cause of "it is configured but captures nothing".
- **Assume a second GPU.** On any laptop, force game + launcher + OBS onto one adapter via `UserGpuPreferences` and use WGC capture methods — see `references/hybrid-gpu-capture.md`. Do it even when the iGPU currently reports as absent, so a later MUX/Hybrid switch cannot create a black screen.
- **Done means a file on disk that parses.** `StartRecord` → `StopRecord` → probe the produced file (`scripts/probe_mp4.py`) plus `GetSourceActive` per capture source. A black preview is not proof of failure and a desktop screenshot is not proof of success.
- Answer in the user's language; state the settings applied **with the reason**, the output folder, and the one-click fallback if a source ever comes up black.

## Step 0 — inventory (never assume)

```bash
powershell -NoProfile -Command "Get-CimInstance Win32_VideoController | Select-Object Name,DriverVersion,VideoModeDescription | Format-List"
powershell -NoProfile -Command "Get-PnpDevice -Class Display | Select-Object Status,FriendlyName"
nvidia-smi | head -12            # Disp.A 'On' = this GPU drives the display
cat "$APPDATA/obs-studio/global.ini"
```

Also check: encoder support in the newest log (`[obs-nvenc] NVENC version ... AV1 supported`), the panel's native resolution and refresh, free space on the target disk (a data drive with hundreds of GB beats `C:`), and how many `obs64.exe` processes are running.

## Step 1 — choose settings for local recording

Default for a discrete NVENC GPU (verified end-to-end on an RTX 40-series laptop):

| Setting | Value | Why |
|---|---|---|
| Encoder | `obs_nvenc_hevc_tex` | hardware; ~40% smaller than H.264 at equal quality; plays natively on Windows with the HEVC extension |
| Rate control | `CQP`, `cqp: 22` | game footage is mostly static camera — constant quality beats constant bitrate |
| Preset / tuning | `p6` / `hq`, `multipass: qres`, `bf: 2`, `lookahead: false`, `adaptive_quantization: true` | best quality per watt while capturing |
| Keyframe | `keyint_sec: 2` | seekable for editing without wasting bitrate |
| Canvas | `BaseCX/CY = OutputCX/CY = panel native` (e.g. 2560x1600), FPS 60 | no downscale, no letterbox, sharpest VOD |
| Container | `RecFormat2=hybrid_mp4` | one crash-tolerant file that is already an MP4 — a non-technical user gets something that just plays |
| Audio | `RecTracks=3` (tracks 1+2); desktop → mixer 1, mic → mixer 2, 48 kHz stereo | voice stays separable for editing/review |

Pick differently when the user's constraint says so, and say why: `obs_nvenc_h264_tex` when the file must open in old editors or phones, `obs_nvenc_av1_tex` for best quality/bitrate on Ada+ if their editor handles AV1, an `1920x1200`-class output when they want small files instead of maximum sharpness.

## Step 2 — write the profile

Write `basic\profiles\<Name>\basic.ini` and `recordEncoder.json` (full key list in the reference), then point `user.ini` `[Basic]` at the profile/collection. The encoder settings file is read at record start, so it needs no Settings-dialog visit.

## Step 3 — build the scene collection over obs-websocket

Enable the server once (`server_enabled: true`, keep `auth_required: true`), launch OBS with `--profile <Name>`, then use `scripts/obsws.py`:

1. `CreateSceneCollection` → `CreateScene` per view (game / launcher / display).
2. `CreateInput` per capture source, then discover and set its settings (Step 4 / reference).
3. `GetSceneItemId` + `SetSceneItemTransform` with `boundsType: OBS_BOUNDS_SCALE_INNER`, bounds = canvas, `alignment: 5`.
4. `SetCurrentProgramScene` to the game scene; remove the default empty scene with `RemoveScene` (there is no `DeleteScene`).

Source pattern that survives title changes and hybrid GPUs — primary and hidden fallback in the *same* scene, so the fix is one checkbox:

- `game_capture`, `capture_mode: any_fullscreen`, `anti_cheat_hook: false`, `capture_audio: false` → no window binding at all.
- `window_capture`, `method: 2` (WGC), `priority: 2` (fall back to same executable), window string `title:class:exe` even with a guessed title → still binds when the title differs.

## Step 4 — audio devices cannot be created over the websocket

Global desktop/mic sources live in the scene-collection JSON as `DesktopAudioDevice1` / `AuxAudioDevice1` (`id: wasapi_output_capture` / `wasapi_input_capture`, `device_id: "default"`, `mixers` = track bitmask). Until they exist, `GetSpecialInputs` returns all `null` and recordings carry no audio. So: close OBS, patch the JSON, relaunch, then confirm `GetSpecialInputs` names both and `RecTracks`/`TrackIndex` match.

## Step 5 — a black preview is normal

With `game_capture` on `any_fullscreen` and no game running, the scene renders black — expected, not a bug; say so before the user panics. Prove capture with `GetSourceActive` (`videoActive`) on a source that has a live window, and with the pixel check below, not by staring at the preview.

## Step 6 — verify

```bash
python scripts/obsws.py                                          # video settings, profile params, special inputs
python scripts/probe_mp4.py "E:/Recordings/LoL/<file>.mp4"        # codec, resolution, audio tracks
```

Expect the requested base/output resolution and fps, `RecEncoder`/`RecFormat2`/`RecFilePath`/`RecTracks` matching the plan, one video track with the right codec and resolution, and one audio track per enabled mixer (`mp4a`, 48 kHz). `GetStats` should show `outputSkippedFrames: 0` and single-digit CPU. Delete the smoke-test files afterwards so the folder starts empty.

For "is it really showing content, not black?", measure pixels on a window grab (mean brightness, count of near-white pixels) rather than a vision model — cloud `vision_analyze` times out on full-screen grabs.

## Pitfalls

- **Auto-remux leaves the original `.mkv` beside the `.mp4`.** `AutoRemux=true` with `RecFormat2=mkv` doubles disk use over a long session; use `hybrid_mp4` and leave remux off unless MKV is wanted.
- **`hybrid_mp4` writes `hev1`, a remuxed MKV→MP4 is `hvc1`.** Both play on Windows/YouTube; `hvc1` is the safer tag for QuickTime/Apple editors. Say it before the user blames the file.
- **A second OBS instance kills the websocket:** after an auto-update the new instance logs `Listen failed: Only one usage of each socket address`. Kill every `obs64.exe`, relaunch once, confirm `netstat -ano | grep 4455` before scripting.
- **An unclean kill makes the next start show a modal "Crash Detected" dialog**, which blocks startup and therefore the websocket. Set `ConfirmOnExit=false` while OBS is closed; if the dialog appears, clear it instead of assuming the app hung.
- **`SaveSourceScreenshot` returns `Failed to render screenshot` unless the source is rendering in the active program scene** — use a real recording plus `GetSourceActive` as proof.
- **The same input cannot live in two scenes.** Global audio devices are the exception, which is why they belong in the JSON, not as scene inputs.
- **Anti-cheat launchers refuse to start unelevated** (`LeagueClient.exe`, Vanguard-protected clients: `Access is denied`). Do not fight it — bind the capture source with exe fallback and let the user click Play.
- **Duplicate keys across `[AdvOut]` and `[SimpleOutput]` are normal**; OBS writes both. Do not "clean up" the INI.
- **A source that renders black compresses to almost nothing** (~0.02 MB/s), so a tiny smoke-test file is itself evidence of a black/unbound source rather than a static scene.

## Environment notes for this host

The home directory contains a backtick (`C:\Users\nightmare``). Inside bash double quotes a backtick starts command substitution and the command dies with `unexpected EOF while looking for matching \`` — use single-quoted paths, `write_file`/`read_file`, or a `.ps1` run with `-File`. `taskkill //IM obs64.exe` is rejected here; use `powershell -NoProfile -Command "Stop-Process -Name obs64 -Force"`.

## Support files

- `references/obs-config-map.md` — profile/scene/encoder keys, valid values, encoder ids, scene-JSON audio shape.
- `references/hybrid-gpu-capture.md` — dual-GPU diagnosis, `UserGpuPreferences` fix, capture-method matrix.
- `scripts/obsws.py` — authenticated obs-websocket v5 client (password read from the plugin config, no secret stored).
- `scripts/probe_mp4.py` — MP4 box parser: codec, resolution, audio tracks; no ffprobe needed.
- `scripts/set_gpu_preference.ps1` — set High-performance GPU for a list of executables.
