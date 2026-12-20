;; nc.lsp — negative control for the headless interference test on the saved pump assembly
(load "E:/auto cad ai/_work/acad4/wf4_gear_pump.lsp")
(defun c:NC (/ g1 g2 body c gi2 gi3)
  (setq *gp-log* (open "E:/auto cad ai/_work/acad4/nc.log" "w"))
  (setvar "CMDECHO" 0) (setvar "OSMODE" 0) (setvar "FILEDIA" 0) (setvar "CMDDIA" 0) (setvar "COPYMODE" 1)
  (setq g1 (ssname (ssget "_X" '((0 . "3DSOLID") (8 . "P-GEAR-D"))) 0))
  (setq g2 (ssname (ssget "_X" '((0 . "3DSOLID") (8 . "P-GEAR-I"))) 0))
  (setq body (ssname (ssget "_X" '((0 . "3DSOLID") (8 . "P-BODY"))) 0))
  (gp:log (strcat "BASE|g1=" (if g1 "ok" "nil") " g2=" (if g2 "ok" "nil") " body=" (if body "ok" "nil")))
  ;; 1) positive control: gear-D vs a 40 mm cylinder through its axis -> must be > 0
  (setq c (gp:cyl 27 0 -30 20 90))
  (gp:interf g1 c "NEGCTRL_CYL_EXPECT_POSITIVE")
  (vl-cmdf "_.ERASE" c "")
  ;; 2) wrong-phase idler: copy idler, rotate -20 deg about its axis -> teeth collide with gear-D
  (setq gi2 (gp:copy g2 0 0 0))
  (vl-cmdf "_.ROTATE" gi2 "" "54,0,0" "-10")
  (gp:interf g1 gi2 "NEGCTRL_WRONG_PHASE_EXPECT_POSITIVE")
  (vl-cmdf "_.ERASE" gi2 "")
  ;; 3) same-phase copy -> 0
  (setq gi3 (gp:copy g2 0 0 0))
  (gp:interf g1 gi3 "CTRL_SAME_PHASE_EXPECT_ZERO")
  (vl-cmdf "_.ERASE" gi3 "")
  (close *gp-log*) (setq *gp-log* nil)
  (princ))
