(defun _wf_log (s) (write-line s *wf*))
(defun _wf_t (label res) (_wf_log (strcat label " => " (if res "OK" "FAIL"))))

(defun c:WF1 (/ *wf* r ss cEnt inner)
  (setq ss (ssadd))
  (setq *wf* (open "C:/ProgramData/hermes/autocad/out/wf1.log" "w"))
  (setvar "CMDECHO" 0) (setvar "OSMODE" 0) (setvar "DYNMODE" 0)
  (setvar "FILEDIA" 0) (setvar "CMDDIA" 0) (setvar "ATTDIA" 0) (setvar "ATTREQ" 1)
  (setvar "INSUNITS" 4) (setvar "MEASUREMENT" 1) (setvar "LUNITS" 2) (setvar "LUPREC" 0)
  (setvar "LTSCALE" 30.0) (setvar "PSLTSCALE" 1) (setvar "MSLTSCALE" 1)

  (_wf_t "linetypes" (vl-cmdf "_.-LINETYPE" "_L" "CENTER,DASHED,HIDDEN" "" ""))
  (_wf_t "layer A-WALL" (vl-cmdf "_.-LAYER" "_M" "A-WALL" "_C" "7" "A-WALL" "_LW" "0.50" "A-WALL" ""))
  (_wf_t "layer A-DOOR" (vl-cmdf "_.-LAYER" "_M" "A-DOOR" "_C" "3" "A-DOOR" "_LW" "0.25" "A-DOOR" ""))
  (_wf_t "layer A-DIMS" (vl-cmdf "_.-LAYER" "_M" "A-DIMS" "_C" "4" "A-DIMS" ""))
  (_wf_t "layer A-HATCH" (vl-cmdf "_.-LAYER" "_M" "A-HATCH" "_C" "8" "A-HATCH" ""))
  (_wf_t "layer A-TEXT" (vl-cmdf "_.-LAYER" "_M" "A-TEXT" "_C" "2" "A-TEXT" ""))
  (_wf_t "layer A-FURN" (vl-cmdf "_.-LAYER" "_M" "A-FURN" "_C" "6" "A-FURN" "_L" "DASHED" "A-FURN" ""))
  (_wf_t "layer set A-WALL" (vl-cmdf "_.-LAYER" "_S" "A-WALL" ""))

  ;; ---- walls ----
  (_wf_t "rect outer" (vl-cmdf "_.RECTANG" "0,0" "8000,6000"))
  (_wf_t "offset inner" (vl-cmdf "_.OFFSET" "200" (entlast) "4000,3000" ""))
  (setq inner (entlast))
  (_wf_log (strcat "entities after wall offset: " (itoa (sslength (ssget "_X")))))

  ;; door
  (_wf_t "set A-DOOR" (vl-cmdf "_.-LAYER" "_S" "A-DOOR" ""))
  (_wf_t "door jamb 1" (vl-cmdf "_.LINE" "1000,0" "1000,200" ""))
  (_wf_t "door jamb 2" (vl-cmdf "_.LINE" "1900,0" "1900,200" ""))
  (_wf_t "door leaf" (vl-cmdf "_.LINE" "1000,0" "1000,900" ""))
  (_wf_t "door swing arc" (vl-cmdf "_.ARC" "_C" "1000,0" "1900,0" "_A" "90"))

  ;; furniture
  (_wf_t "set A-FURN" (vl-cmdf "_.-LAYER" "_S" "A-FURN" ""))
  (_wf_t "table circle" (vl-cmdf "_.CIRCLE" "4000,3000" "450"))
  (_wf_t "chair pline" (vl-cmdf "_.PLINE" "6000,1000" "6900,1000" "6900,1900" "_C"))
  (_wf_t "sofa ellipse" (vl-cmdf "_.ELLIPSE" "_C" "2500,4300" "3300,4300" "350"))
  (_wf_t "hex polygon" (vl-cmdf "_.POLYGON" "6" "6700,4500" "_I" "500"))
  (_wf_t "spline" (vl-cmdf "_.SPLINE" "1000,5000" "2000,5500" "3000,4900" "3800,5300" "" "" ""))
  (_wf_t "donut" (vl-cmdf "_.DONUT" "150" "300" "5000,1500" ""))
  (_wf_t "xline" (vl-cmdf "_.XLINE" "_H" "4400,3000" ""))
  (_wf_t "point" (vl-cmdf "_.POINT" "5200,4200"))

  ;; text
  (_wf_t "set A-TEXT" (vl-cmdf "_.-LAYER" "_S" "A-TEXT" ""))
  (_wf_t "-text" (vl-cmdf "_.-TEXT" "1000,2600" "250" "0" "LIVING ROOM 24 m2"))
  (_wf_t "-mtext" (vl-cmdf "_.-MTEXT" "4500,2000" "7000,2700" "KITCHEN + DINING" ""))

  ;; hatch
  (_wf_t "set A-HATCH" (vl-cmdf "_.-LAYER" "_S" "A-HATCH" ""))
  (_wf_t "-hatch" (vl-cmdf "_.-HATCH" "_P" "ANSI31" "40" "0" "_S" inner "" ""))

  ;; dimensions
  (_wf_t "set A-DIMS" (vl-cmdf "_.-LAYER" "_S" "A-DIMS" ""))
  (setvar "DIMSCALE" 1.0) (setvar "DIMTXT" 200.0) (setvar "DIMASZ" 180.0) (setvar "DIMEXO" 100.0)
  (setvar "DIMEXE" 150.0) (setvar "DIMDEC" 0) (setvar "DIMGAP" 80.0) (setvar "DIMTAD" 1)
  (setvar "DIMTIH" 0) (setvar "DIMTOH" 0) (setvar "DIMCLRD" 256) (setvar "DIMCLRE" 256) (setvar "DIMCLRT" 256)
  (_wf_t "dimstyle save" (vl-cmdf "_.-DIMSTYLE" "_S" "ARCH-MM"))
  (_wf_log (strcat "dimstyle ARCH-MM exists: " (if (tblsearch "DIMSTYLE" "ARCH-MM") "yes" "no")))
  (_wf_t "dim linear h" (vl-cmdf "_.DIMLINEAR" "0,0" "8000,0" "4000,-1000"))
  (_wf_t "dim continue" (vl-cmdf "_.DIMCONTINUE" "10000,0" "" ""))
  (_wf_t "dim linear v" (vl-cmdf "_.DIMLINEAR" "8000,0" "8000,6000" "9200,3000"))
  (_wf_t "dim aligned" (vl-cmdf "_.DIMALIGNED" "6000,1000" "6900,1900" "7200,800"))

  ;; revision cloud
  (_wf_t "revcloud rect" (vl-cmdf "_.RECTANG" "5200,3200" "7600,4300"))
  (_wf_t "revcloud" (vl-cmdf "_.REVCLOUD" "_A" "40" "40" "_O" (entlast) ""))

  ;; ---- block with attribute ----
  (_wf_t "set A-DOOR(blk)" (vl-cmdf "_.-LAYER" "_S" "0" ""))
  (vl-cmdf "_.CIRCLE" "0,0" "100") (setq ss (ssadd (entlast) ss))
  (vl-cmdf "_.LINE" "-150,0" "150,0" "") (setq ss (ssadd (entlast) ss))
  (vl-cmdf "_.LINE" "0,-150" "0,150" "") (setq ss (ssadd (entlast) ss))
  (_wf_t "-attdef" (vl-cmdf "_.-ATTDEF" "" "NUM" "Number:" "A1" "0,130" "50" "0")) (setq ss (ssadd (entlast) ss))
  (_wf_log (strcat "block source objects: " (itoa (sslength ss))))
  (_wf_t "-block" (vl-cmdf "_.-BLOCK" "SYM" "0,0" ss ""))
  (_wf_t "-insert w/ attrib" (vl-cmdf "_.-INSERT" "SYM" "3000,3000" "1" "1" "0" "B7"))
  (_wf_t "-insert plain" (vl-cmdf "_.-INSERT" "SYM" "7000,5000" "1" "1" "0" "C2"))

  ;; save
  (_wf_t "saveas 2018" (vl-cmdf "_.SAVEAS" "2018" "C:/ProgramData/hermes/autocad/out/wf1.dwg"))
  (_wf_log (strcat "DWGNAME=" (getvar "DWGNAME")))

  ;; entity inventory
  (setq e (entnext) n 0)
  (while e
    (setq d (entget e))
    (setq n (1+ n))
    (_wf_log (strcat "ENT " (cdr (assoc 0 d)) " layer=" (cdr (assoc 8 d)) " handle=" (cdr (assoc 5 d))))
    (setq e (entnext e)))
  (_wf_log (strcat "TOTAL entities: " (itoa n)))
  (_wf_log (strcat "ssget _X: " (itoa (sslength (ssget "_X")))))
  (close *wf*)
  (princ "\nWF1 done\n") (princ))
