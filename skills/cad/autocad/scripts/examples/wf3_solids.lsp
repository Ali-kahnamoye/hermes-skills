(defun c:WF3 (/ *wf* ss1 ss2 e pline1)
  (setq *wf* (open "C:/ProgramData/hermes/autocad/out/wf3.log" "w"))
  (defun _l (s) (write-line s *wf*) (princ (strcat "\n[WF3] " s)))
  (defun _t (label res) (_l (strcat label " => " (if res "OK" "FAIL"))))
  (setvar "CMDECHO" 0) (setvar "OSMODE" 0) (setvar "FILEDIA" 0) (setvar "CMDDIA" 0)
  (setvar "INSUNITS" 4) (setvar "MEASUREMENT" 1) (setvar "DELOBJ" 1)

  ;; solid 1: box minus cylinder
  (_t "box" (vl-cmdf "_.BOX" "0,0,0" "1000,1000" "500"))
  (setq ss1 (ssadd (entlast)))
  (_t "cylinder" (vl-cmdf "_.CYLINDER" "500,500,500" "200" "600"))
  (setq ss2 (ssadd (entlast)))
  (_t "subtract" (vl-cmdf "_.SUBTRACT" ss1 "" ss2 ""))

  ;; extrude an L-shaped closed polyline
  (_t "pline L" (vl-cmdf "_.PLINE" "2000,0" "3000,0" "3000,200" "2200,200" "2200,1000" "2000,1000" "_C"))
  (setq pline1 (entlast))
  (_t "extrude" (vl-cmdf "_.EXTRUDE" pline1 "" "300"))

  ;; loft between two circles at different heights
  (setvar "ELEVATION" 0)
  (_t "circle bottom" (vl-cmdf "_.CIRCLE" "4000,500" "300"))
  (setq ss1 (ssadd (entlast)))
  (setvar "ELEVATION" 800)
  (_t "circle top" (vl-cmdf "_.CIRCLE" "4000,500" "150"))
  (setvar "ELEVATION" 0)
  (setq ss2 (ssadd (entlast) ss1))
  (_t "loft" (vl-cmdf "_.LOFT" ss2 "" ""))

  ;; sweep: circle along a line
  (_t "path line" (vl-cmdf "_.LINE" "5200,0" "6000,0" ""))
  (_t "profile circle" (vl-cmdf "_.CIRCLE" "5200,0" "100"))
  (setq ss1 (ssadd (entlast)))
  (_t "sweep" (vl-cmdf "_.SWEEP" ss1 "" (ssname (ssget "_X" '((0 . "LINE"))) 0) ""))

  ;; revolve: closed profile around an axis
  (_t "revolve profile" (vl-cmdf "_.PLINE" "7000,0" "7300,0" "7300,100" "7150,100" "7150,400" "7000,400" "_C"))
  (setq pline1 (entlast))
  (_t "revolve" (vl-cmdf "_.REVOLVE" pline1 "" "7000,0" "7000,1000" "360"))

  ;; slice the box/cyl solid at Z=300 keep top
  (setq ss1 (ssadd (ssname (ssget "_X" '((0 . "3DSOLID"))) 0)))
  (_t "slice" (vl-cmdf "_.SLICE" ss1 "" "_XY" "0,0,300" "_B"))

  ;; view + audit + save
  (_t "vpoint" (vl-cmdf "_.-VPOINT" "1,-1,1"))
  (_t "zoom ext" (vl-cmdf "_.ZOOM" "_E"))
  (_t "massprop" (vl-cmdf "_.MASSPROP" (ssget "_X" '((0 . "3DSOLID"))) "" "_N"))
  (_t "saveas" (vl-cmdf "_.SAVEAS" "2018" "C:/ProgramData/hermes/autocad/out/wf3.dwg"))
  (_l (strcat "DWGNAME=" (getvar "DWGNAME")))
  (_l (strcat "solid count=" (itoa (sslength (ssget "_X" '((0 . "3DSOLID")))))))
  (_l (strcat "all entities=" (itoa (sslength (ssget "_X")))))
  (close *wf*)
  (princ "\nWF3 done\n") (princ))
