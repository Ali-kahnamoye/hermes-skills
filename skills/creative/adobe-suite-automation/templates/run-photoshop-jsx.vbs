' Windows wrapper: run an ExtendScript file INSIDE an already-open Photoshop (COM).
' VERIFIED 2026-12-12 against Photoshop 2027 / 28.0.1 (COM object registers fine).
' Usage: cscript //nologo run-photoshop-jsx.vbs "C:\work\edit.jsx"
' The JSX argument MUST be an absolute path; relative paths fail with
'   "Illegal argument - Expected a reference to an existing File/Folder".
' Photoshop must be idle (no modal dialogs) or the call hangs forever.
' The script prints OK: <value of the JSX's last expression>.
Option Explicit
Dim args, jsxPath, fso, app, result

Set args = WScript.Arguments
Set fso = CreateObject("Scripting.FileSystemObject")

If args.Count < 1 Then
  WScript.Echo "ERROR: usage: cscript //nologo run-photoshop-jsx.vbs <absolute-path.jsx>"
  WScript.Quit 1
End If
jsxPath = args(0)
If Not fso.FileExists(jsxPath) Then
  WScript.Echo "ERROR: jsx not found: " & jsxPath
  WScript.Quit 1
End If

On Error Resume Next
Set app = CreateObject("Photoshop.Application")
If Err.Number <> 0 Then
  WScript.Echo "ERROR: Photoshop.Application unavailable (" & Err.Number & " " & Err.Description & ")"
  WScript.Quit 2
End If
result = app.DoJavaScriptFile(jsxPath)
If Err.Number <> 0 Then
  WScript.Echo "ERROR: DoJavaScriptFile failed (" & Err.Number & " " & Err.Description & ")"
  WScript.Quit 3
End If
On Error GoTo 0

WScript.Echo "OK: " & CStr(result)
WScript.Quit 0
