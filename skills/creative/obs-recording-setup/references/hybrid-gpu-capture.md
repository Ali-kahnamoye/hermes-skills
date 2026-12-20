# Hybrid / dual-GPU capture: why OBS shows black and how to make it impossible

## Diagnose first

```bash
powershell -NoProfile -Command "Get-CimInstance Win32_VideoController | Select-Object Name,DriverVersion | Format-List"
powershell -NoProfile -Command "Get-PnpDevice -Class Display | Select-Object Status,FriendlyName"
nvidia-smi | head -12
```

Reading the result:

- `Get-PnpDevice` shows the Intel/AMD iGPU with `Status: Unknown` and `Problem: CM_PROB_PHANTOM` (Code 45) → the display is MUX-switched to the discrete GPU only. `nvidia-smi` shows `Disp.A: On` on the dGPU. **No dual-GPU black screen is possible in that state** — say so plainly instead of implying a risk that is not there.
- Both adapters `OK` + iGPU driving the panel (Optimus/Hybrid) → black screen is a real risk: the game renders on one adapter, OBS composites on the other, and DXGI/Duplication capture cannot see it.
- OBS's own log lists the adapters it loaded on: `Loading up D3D11 on adapter <name> (0)`.

## The fix that removes the whole class of problem

Force every process in the chain onto the same adapter with Windows' per-app GPU preference (this is what drives Modern Optimus/"High performance"):

```powershell
$key = 'HKCU:\Software\Microsoft\DirectX\UserGpuPreferences'
New-ItemProperty -Path $key -Name 'C:\path\to\game.exe' -Value 'GpuPreference=2;' -PropertyType String -Force
```

`GpuPreference=2` = High performance (discrete), `1` = power saving (iGPU). Use `scripts/set_gpu_preference.ps1` and apply it to: the game executable, the launcher/patcher, the anti-cheat client that owns the window, and `obs64.exe`. Verify by reading the key back.

## Capture-method matrix

| Source | Setting | Use for |
|---|---|---|
| `game_capture` | `capture_mode: any_fullscreen` | primary for exclusive/fullscreen games — no window binding, survives title changes |
| `game_capture` | `capture_mode: window`, `priority: 2` | when the game is windowed/borderless and you know the exe |
| `window_capture` | `method: 2` (WGC), `priority: 2` | borderless games, launchers (Chromium/Electron clients), anything you want to capture even when occluded |
| `monitor_capture` | `method: 2` (WGC) | full-screen fallback / desktop, laptop-safe |
| `monitor_capture` | `method: 1` (DXGI Duplication) | fastest, but **this is the method that goes black on hybrid GPUs** — avoid on laptops |

WGC (Windows Graphics Capture) goes through the compositor, so it does not care which adapter the OBS window is on — it is the reason a "display/window capture is black" problem can be solved without touching drivers.

## Make the fallback one click, not a support session

Put the hidden fallback in the same scene as the primary (`sceneItemEnabled: false`) and bind it with `priority: 2` so it matches by executable even if the window title differs or changes between patches. Hand-off line to the user: "if it ever comes up black, untick `Game Capture` and tick `… (WGC fallback)`".

## Verified failure modes and their checks

- Source bound to nothing → `GetSourceActive` returns `videoActive: false`, and a recording of it is ~0.02 MB/s (pure black compresses to nothing).
- Window capture of a Chromium client works with WGC; DXGI/BitBlt against an off-screen or occluded window does not.
- Runtime/proton/anti-cheat protected clients cannot be launched unelevated; bind by exe fallback instead of requiring the window to exist at setup time.
