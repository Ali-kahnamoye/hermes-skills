;;; utilities.lsp — small, headless-friendly AutoLISP helpers for AutoCAD 2026.
;;; Each function is a command: MKLAYERS, CNTBLK, TEXTS2CSV, HATCHALL, LAYSUM
;;; Output files go to the folder of the current drawing (DWGPREFIX) or the temp folder.

(defun _u_out (name / dir dn)
  ;; folder: *u_outdir* if set, else the drawing's folder (falls back to TEMP for .dwt templates)
  (setq dn (strcase (getvar "DWGNAME")))
  (if (and *u_outdir* (= (type *u_outdir*) 'STR))
    (setq dir *u_outdir*)
    (progn
      (setq dir (getvar "DWGPREFIX"))
      (if (or (null dir) (= dir "") (wcmatch dn "*.DWT")) (setq dir (getvar "TEMPPREFIX")))))
  (if (not (wcmatch dir "*[/\\]")) (setq dir (strcat dir "/")))
  (strcat dir name))

(defun c:MKLAYERS (/ data)
  ;; (name color ltype lineweight-mm)
  (setq data '(("A-WALL" 7 "Continuous" 0.50) ("A-DOOR" 3 "Continuous" 0.25)
               ("A-DIMS" 4 "Continuous" 0.18) ("A-HATCH" 8 "Continuous" 0.13)
               ("A-TEXT" 2 "Continuous" 0.25) ("A-CENTER" 1 "CENTER" 0.25)))
  (if (not (tblsearch "LTYPE" "CENTER"))
    (vl-cmdf "_.-LINETYPE" "_L" "CENTER" "" ""))
  (foreach l data
    (if (not (tblsearch "LAYER" (car l)))
      (entmake (list '(0 . "LAYER") '(100 . "AcDbSymbolTableRecord") '(100 . "AcDbLayerTableRecord")
                     (cons 2 (car l)) '(70 . 0) (cons 62 (cadr l)) (cons 6 (caddr l))
                     (cons 370 (fix (* 100.0 (cadddr l))))))))
  (princ (strcat "\nMKLAYERS: " (itoa (cdr (assoc 70 (tblsearch "LAYER" "A-WALL")))) " -> layers exist\n"))
  (princ))

(defun c:CNTBLK (/ ss i e n tbl key f row)
  (setq tbl nil ss (ssget "_X" '((0 . "INSERT"))) i 0)
  (if ss (repeat (sslength ss)
           (setq e (ssname ss i) n (cdr (assoc 2 (entget e))) i (1+ i))
           (if (assoc n tbl) (setq tbl (subst (cons n (1+ (cdr (assoc n tbl)))) (assoc n tbl) tbl))
                              (setq tbl (cons (cons n 1) tbl)))))
  (setq f (open (_u_out "block_counts.txt") "w") row 0)
  (foreach p tbl (write-line (strcat (car p) "\t" (itoa (cdr p))) f) (setq row (1+ row)))
  (close f)
  (princ (strcat "\nCNTBLK: " (itoa row) " block names -> " (_u_out "block_counts.txt") "\n"))
  (princ))

(defun c:TEXTS2CSV (/ ss i e d f n)
  ;; exports TEXT and MTEXT: type, layer, x, y, string  (tab separated)
  (setq ss (ssget "_X" '((0 . "TEXT,MTEXT"))) i 0 n 0)
  (setq f (open (_u_out "texts.csv") "w"))
  (write-line "type\tlayer\tx\ty\tstring" f)
  (if ss (repeat (sslength ss)
           (setq e (ssname ss i) d (entget e) i (1+ i))
           (write-line (strcat (cdr (assoc 0 d)) "\t" (cdr (assoc 8 d)) "\t"
                               (rtos (car (cdr (assoc 10 d))) 2 3) "\t" (rtos (cadr (cdr (assoc 10 d))) 2 3) "\t"
                               (vl-string-translate "\r\n" "  " (cdr (assoc 1 d)))) f)
           (setq n (1+ n))))
  (close f)
  (princ (strcat "\nTEXTS2CSV: " (itoa n) " texts -> " (_u_out "texts.csv") "\n"))
  (princ))

(defun c:HATCHALL (/ ss i e lay)
  ;; hatches every CLOSED LWPOLYLINE (one per entity) with the current pattern via -HATCH "_S"
  (setq ss (ssget "_X" '((0 . "LWPOLYLINE") (70 . 1))) i 0)
  (if ss (repeat (sslength ss)
           (setq e (ssname ss i) i (1+ i) lay (cdr (assoc 8 (entget e))))
           (if (not (wcmatch lay "A-HATCH,A-DIMS"))   ;; skip annotation layers
             (vl-cmdf "_.-HATCH" "_P" (getvar "HPNAME") (rtos (getvar "HPSCALE") 2 2) "0" "_S" e "" ""))))
  (princ (strcat "\nHATCHALL: done, hatch entities = " (itoa (if (setq ss (ssget "_X" '((0 . "HATCH")))) (sslength ss) 0)) "\n"))
  (princ))

(defun c:LAYSUM (/ f e d n)
  ;; layer summary: name, color, ltype, lineweight, on/off
  (setq f (open (_u_out "layers.txt") "w") n 0 e (tblnext "LAYER" T))
  (while e
    (setq d e)
    (write-line (strcat (cdr (assoc 2 d)) "\t" (itoa (cdr (assoc 62 d))) "\t" (cdr (assoc 6 d)) "\t"
                        (vl-princ-to-string (cdr (assoc 370 d))) "\t" (vl-princ-to-string (cdr (assoc 70 d)))) f)
    (setq n (1+ n) e (tblnext "LAYER")))
  (close f)
  (princ (strcat "\nLAYSUM: " (itoa n) " layers -> " (_u_out "layers.txt") "\n"))
  (princ))
