# OBS 32/33 config surface

Everything under `%APPDATA%\obs-studio\`.

| What | Path |
|---|---|
| profile | `basic\profiles\<ProfileName>\basic.ini` |
| advanced-mode encoder settings | `basic\profiles\<ProfileName>\recordEncoder.json` (and `streamEncoder.json`) |
| scene collection | `basic\scenes\<CollectionName>.json` — spaces become underscores (`LoL Recording` → `LoL_Recording.json`) |
| active profile / collection | `user.ini` → `[Basic] Profile, ProfileDir, SceneCollection, SceneCollectionFile`; `[General] FirstRun=false, ConfirmOnExit=false` |
| websocket server | `plugin_config\obs-websocket\config.json` (`server_enabled`, `auth_required`, `server_password`, `server_port` = 4455) |
| global | `global.ini` (`[Video] Renderer`, `[General] EnableAutoUpdates`, `[Audio] DisableAudioDucking`) |

## `basic.ini`

```ini
[Output]
Mode=Advanced

[AdvOut]
RecType=Standard                  ; Standard | FFmpeg
RecEncoder=obs_nvenc_hevc_tex
RecAudioEncoder=ffmpeg_aac
RecFormat2=hybrid_mp4             ; mkv | mp4 | mov | flv | ts | hybrid_mp4 | hybrid_mov
RecFilePath=E:\Recordings\LoL
RecFileNameWithoutSpace=false
RecTracks=3                       ; BITMASK of enabled tracks: 1=track1, 3=tracks 1+2, 7=1+2+3
TrackIndex=1                      ; primary track
Track1Bitrate=256                 ; Kbps, keys Track1..Track6Bitrate
Track2Bitrate=192
RecRB=false                       ; replay buffer
RecSplitFile=false
FFOutputToFile=false

[Video]
BaseCX=2560
BaseCY=1600
OutputCX=2560                     ; equal to BaseCX = no scaling
OutputCY=1600
FPSType=0
FPSCommon=60
ScaleType=lanczos
ColorFormat=NV12
ColorSpace=709
ColorRange=Partial
SdrWhiteLevel=300
AutoRemux=true                    ; keep false with hybrid_mp4

[Audio]
SampleRate=48000
ChannelSetup=Stereo
DesktopAudioDevice=default
AuxAudioDevice1=default
DesktopAudioDevice2=disabled
```

OBS also writes a `[SimpleOutput]` block with its own `RecFormat2`/`RecTracks`/`RecEncoder` — dead weight in Advanced mode. Duplicate keys across sections are normal; leave them.

Encoder ids seen in the log: `obs_nvenc_h264_tex`, `obs_nvenc_hevc_tex`, `obs_nvenc_av1_tex`, `obs_x264`, `ffmpeg_aac`, `ffmpeg_opus`, `ffmpeg_pcm_s16le/s24le/f32le`, `ffmpeg_flac`, `ffmpeg_alac`, plus `ffmpeg_svt_av1` / `ffmpeg_aom_av1` (software).

## `recordEncoder.json` (NVENC)

OBS applies this file over the encoder defaults when a recording starts, so it takes effect without opening Settings.

| Key | Valid values | Production default |
|---|---|---|
| `rate_control` | `CBR` `CQP` `VBR` `CQVBR` `lossless` | `CQP` |
| `cqp` | 1..51 (AV1 1..63) | `22` |
| `bitrate` / `max_bitrate` | Kbps (only for CBR/VBR) | unused with CQP |
| `target_quality` | 1..51 (AV1 1..63) | unused with CQP |
| `keyint_sec` | 0..10 | `2` |
| `preset` | `p1`..`p7` | `p6` |
| `tune` | `uhq` `hq` `ll` `ull` | `hq` |
| `multipass` | `disabled` `qres` `fullres` | `qres` |
| `profile` | H.264 `high`/`main`/`baseline` (+`high10`), HEVC `main`/`main10`, AV1 `main` | `main` (HEVC) |
| `lookahead` | bool | `false` |
| `adaptive_quantization` | bool | `true` |
| `bf` | 0..GPU max (Ada: 4) | `2` |
| `device` | -1 or adapter index | `0` |
| `repeat_headers`, `opts` | bool / free text | `false` / `""` |

## Scene collection JSON

Audio devices (created only here — the websocket cannot make them):

```json
"DesktopAudioDevice1": {
  "id": "wasapi_output_capture", "versioned_id": "wasapi_output_capture",
  "name": "Desktop Audio", "uuid": "<uuid4>",
  "settings": {"device_id": "default"},
  "mixers": 1,                 // track bitmask: 1 = track 1, 2 = track 2, 3 = both
  "volume": 1.0, "balance": 0.5, "enabled": true, "muted": false,
  "sync": 0, "flags": 0, "monitoring_type": 0, "private_settings": {},
  "push-to-mute": false, "push-to-talk": false, "hotkeys": {"libobs.mute": [], "libobs.unmute": [], "libobs.push-to-mute": [], "libobs.push-to-talk": []}
},
"AuxAudioDevice1": { "id": "wasapi_input_capture", "name": "Mic/Aux", "mixers": 2, ... }
```

(`prev_ver`, `deinterlace_mode`, `deinterlace_field_order` also appear; defaults are fine.) Sources and scenes are a flat `sources` list plus `scene_order`; scene items carry `pos`/`scale`/`alignment` and reference sources by `name` + `source_uuid`.

## Runtime discovery instead of guessing

`GetInputPropertiesListPropertyItems(inputName, propertyName)` returns `{itemName, itemValue, itemEnabled}` — always pick the `itemValue`:

| Source kind | Property | Values |
|---|---|---|
| `game_capture` | `capture_mode` | `any_fullscreen`, `window`, `hotkey` |
| `game_capture` / `window_capture` | `priority` | `1` title must match, `0` match title else same type, `2` match title else same executable |
| `window_capture` | `method` | `0` Automatic, `1` BitBlt, `2` Windows 10 (1903+) = **WGC** |
| `monitor_capture` | `method` | `0` Automatic, `1` DXGI Desktop Duplication, `2` Windows 10 (1903+) = **WGC** |
| `monitor_capture` | `monitor_id` | long `\\?\DISPLAY#...` path — choose the item whose name contains `Primary` |
| `window_capture` | `window` | `title:class:exe` (e.g. `Riot Client:Chrome_WidgetWin_1:Riot Client.exe`) |

Useful request types: `GetVersion`, `GetProfileList`, `GetSceneCollectionList`, `CreateSceneCollection`, `CreateScene`, `RemoveScene`, `CreateInput`, `SetInputSettings`, `GetInputSettings`, `GetInputPropertiesListPropertyItems`, `GetSceneItemId`, `SetSceneItemTransform`, `SetSceneItemEnabled`, `GetSceneItemList`, `SetCurrentProgramScene`, `GetSceneList`, `GetSpecialInputs`, `GetSourceActive`, `StartRecord`, `StopRecord`, `GetRecordStatus`, `GetRecordDirectory`, `GetVideoSettings`, `GetProfileParameter` / `SetProfileParameter` (category = INI section, e.g. `AdvOut`), `GetStats`.
