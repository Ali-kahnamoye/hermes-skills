(defun c:DUMPS (/ f e ss)
  (setq f (open "C:/ProgramData/hermes/autocad/out/entity_dxf_dump.txt" "w"))
  (setvar "CMDECHO" 0) (setvar "OSMODE" 0) (setvar "FILEDIA" 0) (setvar "CMDDIA" 0)
  (setvar "ATTDIA" 0) (setvar "ATTREQ" 1) (setvar "INSUNITS" 4)

  (defun SEC (s) (write-line (strcat "\n### " s) f))
  (defun W (e / d) (if e (progn (setq d (entget e)) (write-line (strcat (cdr (assoc 0 d)) ": " (vl-prin1-to-string d)) f))))
  (defun TRY (label fn / r) (setq r (vl-catch-all-apply fn nil)) (write-line (strcat "-- " label " -> " (if (vl-catch-all-error-p r) (strcat "ERR " (vl-catch-all-error-message r)) "ok")) f))

  ;; 2D primitives
  (vl-cmdf "_.LINE" "0,0" "100,0" "") (SEC "LINE") (W (entlast))
  (vl-cmdf "_.PLINE" "0,10" "50,10" "50,40" "") (SEC "LWPOLYLINE (PLINE 3 pts)") (W (entlast))
  (entmake '((0 . "LWPOLYLINE") (100 . "AcDbEntity") (8 . "0") (100 . "AcDbPolyline") (90 . 3) (70 . 1) (43 . 0.0)
             (10 0.0 20.0) (42 . 0.5) (10 50.0 20.0) (10 25.0 50.0))) (SEC "LWPOLYLINE entmake closed+bulge") (W (entlast))
  (vl-cmdf "_.CIRCLE" "200,0" "25") (SEC "CIRCLE") (W (entlast))
  (vl-cmdf "_.ARC" "_C" "300,0" "330,0" "_A" "90") (SEC "ARC") (W (entlast))
  (vl-cmdf "_.ELLIPSE" "_C" "400,0" "460,0" "20") (SEC "ELLIPSE") (W (entlast))
  (vl-cmdf "_.SPLINE" "500,0" "540,30" "580,-10" "620,20" "" "" "") (SEC "SPLINE") (W (entlast))
  (vl-cmdf "_.POINT" "50,50") (SEC "POINT") (W (entlast))
  (vl-cmdf "_.XLINE" "_H" "0,80" "") (SEC "XLINE") (W (entlast))
  (vl-cmdf "_.RAY" "0,90" "50,95" "") (SEC "RAY") (W (entlast))
  (vl-cmdf "_.DONUT" "5" "10" "80,80" "") (SEC "DONUT (LWPOLYLINE)") (W (entlast))
  (entmake '((0 . "SOLID") (100 . "AcDbEntity") (8 . "0") (100 . "AcDbTrace") (10 0.0 0.0 0.0) (11 10.0 0.0 0.0) (12 0.0 10.0 0.0) (13 10.0 10.0 0.0))) (SEC "SOLID (2D filled)") (W (entlast))
  (vl-cmdf "_.3DFACE" "0,0,0" "10,0,0" "10,10,5" "0,10,5" "") (SEC "3DFACE") (W (entlast))
  (vl-cmdf "_.3DPOLY" "0,0,0" "10,0,10" "10,10,20" "") (SEC "POLYLINE (3D poly)") (W (entlast))
  (vl-cmdf "_.MLINE" "0,40" "60,40" "") (SEC "MLINE") (W (entlast))
  (vl-cmdf "_.RECTANG" "700,0" "760,40") (SEC "LWPOLYLINE (rectangle)") (W (entlast))

  ;; text
  (vl-cmdf "_.-TEXT" "0,120" "5" "0" "SAMPLE TEXT") (SEC "TEXT") (W (entlast))
  (vl-cmdf "_.-MTEXT" "0,130" "100,160" "SAMPLE MTEXT LINE1\\PLINE2" "") (SEC "MTEXT") (W (entlast))
  (vl-cmdf "_.-MTEXT" "0,180" "120,230" "{\\fArial|b1|i0;MTEXT} with \\Lunderline\\l and \\H2.5x;big\\~and \\U+00B0 symbol" "") (SEC "MTEXT (formatted)") (W (entlast))

  ;; hatch + region
  (vl-cmdf "_.CIRCLE" "150,60" "25") (setq ss (entlast))
  (vl-cmdf "_.-HATCH" "_P" "ANSI31" "1" "0" "_S" ss "" "") (SEC "HATCH") (W (entlast))
  (vl-cmdf "_.REGION" ss "") (SEC "REGION") (W (entlast))

  ;; dimensions
  (vl-cmdf "_.DIMLINEAR" "0,0" "100,0" "50,-20") (SEC "DIMENSION (linear/rotated)") (W (entlast))
  (vl-cmdf "_.DIMALIGNED" "0,10" "50,10" "25,25") (SEC "DIMENSION (aligned)") (W (entlast))

  ;; block + attributes
  (vl-cmdf "_.CIRCLE" "900,900" "10")
  (setq ss (ssadd (entlast) (ssadd)))
  (vl-cmdf "_.-ATTDEF" "" "TAGX" "Prompt" "DEFVAL" "900,920" "3" "0")
  (setq ss (ssadd (entlast) ss))
  (vl-cmdf "_.-BLOCK" "DXFTEST" "900,900" ss "")
  (vl-cmdf "_.-INSERT" "DXFTEST" "1000,900" "1" "1" "0" "VAL1")
  (SEC "INSERT + ATTRIB + SEQEND")
  (setq e (entlast)) (W e)
  (if (= "SEQEND" (cdr (assoc 0 (entget e)))) (progn (W (entnext e)) (W (entnext (entnext e)))))

  ;; 3D solids
  (vl-cmdf "_.BOX" "0,0,0" "100,100" "50") (SEC "3DSOLID (BOX)") (W (entlast))
  (vl-cmdf "_.CYLINDER" "50,50,50" "20" "60") (SEC "3DSOLID (CYLINDER)") (W (entlast))
  (setq a (ssget "_X" '((0 . "3DSOLID") (8 . "0"))))
  (if a (progn (vl-cmdf "_.UNION" a "") (SEC "3DSOLID after UNION") (W (entlast))))

  ;; table records
  (foreach tb '("LAYER" "LTYPE" "STYLE" "DIMSTYLE" "UCS" "VIEW" "VPORT" "APPID" "BLOCK")
    (write-line (strcat "\n@@@ TABLE " tb) f)
    (setq e (tblnext tb T))
    (while e (write-line (vl-prin1-to-string e) f) (setq e (tblnext tb))))
  (write-line "\n@@@ MLINESTYLE dict" f)
  (write-line (vl-prin1-to-string (dictsearch (namedobjdict) "ACAD_MLINESTYLE")) f)
  (write-line "\n@@@ LAYOUT dict" f)
  (write-line (vl-prin1-to-string (dictsearch (namedobjdict) "ACAD_LAYOUT")) f)
  (close f)
  (princ "\nDUMPS done\n") (princ))
