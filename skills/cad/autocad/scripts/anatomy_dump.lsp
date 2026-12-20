;;; anatomy_dump.lsp — measured anatomy dump of the currently open drawing.
;;; Writes KEY<TAB>VALUE lines to the file named by the global *an-out* (set by the driver).
;;; Driver pattern: (setvar "SECURELOAD" 0) (setq *an-out* "C:/.../out.txt") (load ".../anatomy_dump.lsp") ANATOMY QUIT Y
;;; Read-only: never saves the drawing.
;;;
;;; Line keys:
;;;   VERSION<TAB>3                         dump format version
;;;   HEADER<TAB>varname<TAB>value          drawing header / system variables
;;;   EXT<TAB>xmin<TAB>ymin<TAB>zmin<TAB>xmax<TAB>ymax<TAB>zmax<TAB>space
;;;   ENT<TAB>dxftype<TAB>count             entity histogram over (ssget "_X")  (all spaces)
;;;   ENTSPACE<TAB>space<TAB>count          entity count per space ("Model" or layout name)
;;;   ENTLAYER<TAB>layer<TAB>count          entity count per layer
;;;   ENT3D<TAB>dxftype<TAB>count           subset of ENT whose type contains SOLID/MESH/REGION/SURFACE/BODY
;;;   SOLIDVOL<TAB>sum<TAB>ok<TAB>bad<TAB>total   volume sum of up to 200 3DSOLIDs (drawing units^3)
;;;   LAYER<TAB>name<TAB>color62<TAB>linetype<TAB>lineweight370<TAB>flags70<TAB>truecolor420
;;;   STYLE<TAB>name<TAB>font<TAB>bigfont<TAB>height<TAB>width<TAB>oblique<TAB>flags70
;;;   DIMSTYLE<TAB>name<TAB>dimscale40<TAB>dimasz41<TAB>dimtxt140<TAB>dimdec271<TAB>flags70
;;;   BLOCK<TAB>name<TAB>flags70<TAB>entcount<TAB>insertcount<TAB>xreftype<TAB>path
;;;   XREF<TAB>name<TAB>flags70<TAB>path
;;;   LAYOUT<TAB>name<TAB>entcount<TAB>vpcount
;;;   TEXT<TAB>type<TAB>string               up to 60 unique TEXT/MTEXT/ATTRIB strings (<=80 chars)
;;;   TEXTTOTAL<TAB>count
;;;   ERROR<TAB>message                     only if the body failed mid-way
;;;   END<TAB>1

(defun _an-hex4 (n / s d)
  (setq s "")
  (while (> n 0)
    (setq d (rem n 16))
    (setq s (strcat (if (< d 10) (chr (+ 48 d)) (chr (+ 55 d))) s))
    (setq n (/ n 16)))
  (if (= s "") "0" s))

(defun _an-clean (s / i c code out)
  ;; tab/newline -> space, backslash -> \\, non-ASCII -> \uNNNN;  (decoded by the python driver)
  (if (not (= (type s) 'STR)) (setq s ""))
  (setq i 1 out "")
  (while (<= i (strlen s))
    (setq c (substr s i 1) code (ascii c))
    (cond
      ((or (= code 9) (= code 10) (= code 13)) (setq out (strcat out " ")))
      ((= code 92) (setq out (strcat out "\\\\")))
      ((< code 32) (setq out (strcat out " ")))
      ((> code 126) (setq out (strcat out "\\u" (_an-hex4 code) ";")))
      (t (setq out (strcat out c))))
    (setq i (1+ i)))
  out)

(defun _an-num (v)
  (if (numberp v)
    (cond ((> (abs v) 1.0e12) (rtos v 2 0))
          ((> (abs v) 1.0e6) (rtos v 2 2))
          (t (rtos v 2 6)))
    ""))

(defun _an-field (x)
  (cond ((null x) "")
        ((and (numberp x) (= x (fix x)) (< (abs x) 1.0e15)) (itoa (fix x)))
        ((numberp x) (_an-num x))
        ((= (type x) 'STR) (_an-clean x))
        (t (_an-clean (vl-princ-to-string x)))))

(defun _an-line (lst / s)
  (setq s "")
  (foreach x lst
    (setq s (if (= s "") (_an-field x) (strcat s "\t" (_an-field x)))))
  (write-line s *an-f*))

(defun _an-bump (key hist / old)
  (setq old (assoc key hist))
  (if old
    (subst (cons key (1+ (cdr old))) old hist)
    (cons (cons key 1) hist)))

(defun _an-mtext (s / i n c nxt out code skip)
  ;; crude MTEXT format-code stripper: \P and \~ -> space, {...} dropped, \X; codes dropped
  (if (not (= (type s) 'STR)) (setq s ""))
  (setq i 1 n (strlen s) out "")
  (while (<= i n)
    (setq c (substr s i 1) code (ascii c))
    (cond
      ((= code 92) ; backslash
       (if (< i n)
         (progn
           (setq nxt (substr s (1+ i) 1))
           (cond
             ((= (strcase nxt) "P") (setq out (strcat out " ") i (+ i 2)))
             ((= nxt "~") (setq out (strcat out " ") i (+ i 2)))
             ((= nxt "\\") (setq out (strcat out "\\") i (+ i 2)))
             ((= nxt "{") (setq out (strcat out "{") i (+ i 2)))
             ((= nxt "}") (setq out (strcat out "}") i (+ i 2)))
             ((or (and (>= (ascii (strcase nxt)) 65) (<= (ascii (strcase nxt)) 90))
                  (and (>= (ascii nxt) 48) (<= (ascii nxt) 57)))
              (progn
                (setq skip (vl-string-search ";" s i))
                (if skip (setq i (+ skip 2)) (setq i (+ i 2)))))
             (t (setq i (+ i 2)))))
         (setq i (1+ i))))
      ((or (= code 123) (= code 125)) (setq i (1+ i))) ; { }
      (t (setq out (strcat out c) i (1+ i)))))
  out)

(defun _an-after (tag lst)
  ;; sublist after the (100 . tag) marker in an entget list
  (cond ((null lst) nil)
        ((and (= (car (car lst)) 100) (= (cdr (car lst)) tag)) (cdr lst))
        (t (_an-after tag (cdr lst)))))

(defun _an-layouts (/ d e ed tail nm tab res)
  ;; layout names from the ACAD_LAYOUT dictionary (layoulist / COM are unavailable in accoreconsole).
  ;; dictnext on a dictionary returns the entry's DXF list directly (not an ename); two group-1
  ;; entries exist (plot config + layout name), the layout name follows (100 . "AcDbLayout").
  (setq d (cdr (assoc -1 (dictsearch (namedobjdict) "ACAD_LAYOUT"))))
  (setq e (dictnext d T) res nil)
  (while e
    (setq ed e)
    (if (listp ed)
      (progn
        (setq tail (_an-after "AcDbLayout" ed))
        (if tail
          (progn
            (setq nm (cdr (assoc 1 tail)) tab (cdr (assoc 71 tail)))
            (if nm (setq res (cons (cons nm (if tab tab 0)) res)))))))
    (setq e (dictnext d)))
  (mapcar 'car (vl-sort res '(lambda (a b) (< (cdr a) (cdr b))))))

(defun _an-mtext-raw (d / s)
  (setq s "")
  (foreach g d (if (= (car g) 3) (setq s (strcat s (cdr g)))))
  (strcat s (cdr (assoc 1 d))))

(defun _an-emitb (kind nm typ s / key str)
  ;; collect unique text found inside block definitions (BTEXT) or INSERT attributes (ATTR)
  (if (< *an-bcnt* 300)
    (progn
      (setq str (_an-clean s))
      (setq str (vl-string-trim " \t" str))
      (if (> (strlen str) 80) (setq str (substr str 1 80)))
      (setq key (strcat kind "|" (strcase nm) "|" (strcase str)))
      (if (and (> (strlen str) 1) (not (member key *an-bseen*)))
        (progn
          (setq *an-bseen* (cons key *an-bseen*) *an-bcnt* (1+ *an-bcnt*))
          (_an-line (list kind nm typ str)))))))

(defun _an-var (name)
  (vl-catch-all-apply 'getvar (list name)))

(defun c:ANATOMY-BODY (/ ss n i e d tp hist lhist lhist2 ins-hist tp2 nm fl path bc e2 lays lname ec vc vps
                         mn mx extspace ok ext ss3 sum okv badv total3d r txt seen s key font big hgt wid obl flg
                         l sty ds bl xr ty cnt d2 e3 tag val)
  (setvar "CMDECHO" 0)
  (setvar "FILEDIA" 0)
  (setvar "CMDDIA" 0)
  (setvar "ATTDIA" 0)
  (vl-catch-all-apply 'vl-load-com nil)

  ;; ---------------- header ----------------
  (_an-line (list "VERSION" "3"))
  (_an-line (list "HEADER" "DWGNAME" (getvar "DWGNAME")))
  (_an-line (list "HEADER" "DWGPREFIX" (getvar "DWGPREFIX")))
  (foreach v '("ACADVER" "ACADMAINTVER" "DWGCODEPAGE" "INSUNITS" "LUNITS" "LUPREC" "AUNITS" "MEASUREMENT"
               "TILEMODE" "CTAB" "CLAYER" "CELTYPE" "CECOLOR" "CELWEIGHT" "TEXTSTYLE" "DIMSTYLE" "DIMSCALE"
               "LTSCALE" "PSLTSCALE" "MSLTSCALE" "ANNOALLVISIBLE" "CANNOSCALE" "INSBASE" "UCSORG"
               "VISRETAIN" "XLOADCTL" "PROJECTNAME" "LASTSAVEDBY" "PLINEWID" "FILLMODE" "OSMODE" "PDMODE")
    (setq r (_an-var v))
    (if (not (vl-catch-all-error-p r))
      (_an-line (list "HEADER" v (if (listp r) (vl-princ-to-string r) r)))))

  ;; ---------------- entity histogram over ssget "_X" ----------------
  (setq ss (ssget "_X") hist nil lhist nil ins-hist nil n 0 *an-bseen* nil *an-bcnt* 0)
  (if ss
    (progn
      (setq n (sslength ss) i 0)
      (while (< i n)
        (setq e (ssname ss i) d (entget e) tp (cdr (assoc 0 d)))
        (setq hist (_an-bump tp hist))
        (setq lhist (_an-bump (cdr (assoc 8 d)) lhist))
        (if (= tp "INSERT")
          (progn
            (setq ins-hist (_an-bump (cdr (assoc 2 d)) ins-hist))
            (if (and (= (cdr (assoc 66 d)) 1) (< *an-bcnt* 300))
              (progn
                (setq e3 (entnext e))
                (while (and e3 (= (cdr (assoc 0 (entget e3))) "ATTRIB"))
                  (setq d2 (entget e3) tag (cdr (assoc 2 d2)) val (cdr (assoc 1 d2)))
                  (_an-emitb "ATTR" tag "ATTRIB" val)
                  (setq e3 (entnext e3)))))))
        (setq i (1+ i))))
    (setq n 0))
  (foreach p hist (_an-line (list "ENT" (car p) (cdr p))))
  (foreach p lhist (_an-line (list "ENTLAYER" (car p) (cdr p))))
  (foreach p hist
    (if (and (/= (strcase (car p)) "SOLID")   ; 2D filled SOLID is not 3D content
             (or (wcmatch (strcase (car p)) "3DSOLID") (wcmatch (strcase (car p)) "*MESH*")
                 (wcmatch (strcase (car p)) "*REGION*") (wcmatch (strcase (car p)) "*SURFACE*")
                 (wcmatch (strcase (car p)) "*BODY*")))
      (_an-line (list "ENT3D" (car p) (cdr p)))))

  ;; ---------------- entity count per space + layouts/viewports ----------------
  (setq lays (vl-catch-all-apply '_an-layouts nil))
  (if (vl-catch-all-error-p lays) (setq lays '("Model")))
  (_an-line (list "HEADER" "LAYOUTLIST_RAW" (vl-princ-to-string lays)))
  (if (not (member "Model" lays)) (setq lays (cons "Model" lays)))
  (foreach lname lays
    (setq ec 0 vc 0)
    (if (setq ss (ssget "_X" (list (cons 410 lname)))) (setq ec (sslength ss)))
    (if (setq ss (ssget "_X" (list '(0 . "VIEWPORT") (cons 410 lname)))) (setq vc (sslength ss)))
    (_an-line (list "LAYOUT" lname ec vc)))

  ;; ---------------- extents (zoom extents in model space, fallback to current layout) ----------------
  (setq mn nil mx nil extspace "Model")
  (vl-catch-all-apply 'setvar (list "TILEMODE" 1))
  (vl-catch-all-apply 'vl-cmdf (list "_.ZOOM" "_E"))
  (setq mn (getvar "EXTMIN") mx (getvar "EXTMAX"))
  (if (or (null mn) (null mx) (> (abs (car mn)) 1.0e19) (> (abs (car mx)) 1.0e19))
    (progn
      (vl-catch-all-apply 'setvar (list "TILEMODE" 0))
      (setq extspace (strcat "Layout:" (getvar "CTAB")))
      (vl-catch-all-apply 'vl-cmdf (list "_.ZOOM" "_E"))
      (setq mn (getvar "EXTMIN") mx (getvar "EXTMAX"))))
  (if (and mn mx)
    (_an-line (list "EXT" (car mn) (cadr mn) (caddr mn) (car mx) (cadr mx) (caddr mx) extspace)))
  ;; also raw header extents before zoom (often stale but sometimes informative)
  (setq mn (_an-var "EXTMIN") mx (_an-var "EXTMAX"))
  (if (and (not (vl-catch-all-error-p mn)) (not (vl-catch-all-error-p mx)) (listp mn) (listp mx))
    (_an-line (list "EXTRAW" (car mn) (cadr mn) (caddr mn) (car mx) (cadr mx) (caddr mx))))

  ;; ---------------- 3DSOLID volume via MASSPROP ----------------
  ;; COM / vlax-ename->vla-object are unavailable in accoreconsole, so volume comes from MASSPROP
  ;; (run on model-space 3DSOLIDs, capped at 100; result read from the .mpr file by the driver).
  (vl-catch-all-apply 'setvar (list "TILEMODE" 1))
  (setq ss3 (ssget "_X" '((0 . "3DSOLID") (410 . "Model"))))
  (if ss3
    (progn
      (setq total3d (sslength ss3) sub nil k 0)
      (while (and (< k total3d) (< k 100))
        (setq sub (if sub (ssadd (ssname ss3 k) sub) (ssadd (ssname ss3 k))))
        (setq k (1+ k)))
      (setq r (vl-catch-all-apply 'vl-cmdf (list "_.MASSPROP" sub "" "_Y" *an-mass*)))
      (_an-line (list "MASSPROP" total3d (if (vl-catch-all-error-p r) "error" "ok")))
      (if (and (numberp r) (setq r nil)) nil)))

  ;; ---------------- layers ----------------
  ;; tblnext returns only (0 2 70 62 6); lineweight (370), truecolor (420) and plot flag (290)
  ;; need the full table record via (entget (tblobjname "LAYER" name)).
  (setq l (tblnext "LAYER" T))
  (while l
    (setq nm (cdr (assoc 2 l)))
    (setq d2 (vl-catch-all-apply 'entget (list (tblobjname "LAYER" nm))))
    (if (or (vl-catch-all-error-p d2) (null d2)) (setq d2 l))
    (_an-line (list "LAYER" nm (cdr (assoc 62 d2)) (cdr (assoc 6 d2))
                    (cdr (assoc 370 d2)) (cdr (assoc 70 d2)) (cdr (assoc 420 d2)) (cdr (assoc 290 d2))))
    (setq l (tblnext "LAYER")))

  ;; ---------------- text styles ----------------
  (setq l (tblnext "STYLE" T))
  (while l
    (_an-line (list "STYLE" (cdr (assoc 2 l)) (cdr (assoc 3 l)) (cdr (assoc 4 l))
                    (cdr (assoc 40 l)) (cdr (assoc 41 l)) (cdr (assoc 50 l)) (cdr (assoc 70 l))))
    (setq l (tblnext "STYLE")))

  ;; ---------------- dim styles ----------------
  (setq l (tblnext "DIMSTYLE" T))
  (while l
    (_an-line (list "DIMSTYLE" (cdr (assoc 2 l)) (cdr (assoc 40 l)) (cdr (assoc 41 l))
                    (cdr (assoc 140 l)) (cdr (assoc 271 l)) (cdr (assoc 70 l))))
    (setq l (tblnext "DIMSTYLE")))

  ;; ---------------- block definitions + insert counts + xrefs ----------------
  (setq bl (tblnext "BLOCK" T))
  (while bl
    (setq nm (cdr (assoc 2 bl)) fl (cdr (assoc 70 bl)) path (cdr (assoc 1 bl)))
    (if (and nm (not (wcmatch (strcase nm) "*MODEL_SPACE*,*PAPER_SPACE*")))
      (progn
        (setq xr (cond ((and fl (= (logand fl 8) 8)) "overlay")
                       ((and fl (= (logand fl 4) 4)) "attach")
                       (t "")))
        (setq bc "")
        (if (= xr "")
          (progn
            (setq bc 0 e2 (cdr (assoc -2 bl)))
            (while (and e2 (/= (cdr (assoc 0 (entget e2))) "ENDBLK"))
              (setq bc (1+ bc) e2 (entnext e2)))))
        (_an-line (list "BLOCK" nm fl bc (cdr (assoc nm ins-hist)) xr path))
        (if (/= xr "") (_an-line (list "XREF" nm fl path)))))
    (setq bl (tblnext "BLOCK")))

  ;; ---------------- text / mtext / attrib strings (up to 60 unique) ----------------
  (setq seen nil cnt 0 txt 0)
  (if (setq ss (ssget "_X" '((0 . "TEXT,MTEXT,ATTRIB"))))
    (progn
      (setq n (sslength ss) i 0 txt n)
      (while (and (< i n) (< cnt 60))
        (setq d (entget (ssname ss i)) tp (cdr (assoc 0 d)))
        (setq s (cond ((= tp "MTEXT") (_an-mtext-raw d))
                      (t (cdr (assoc 1 d)))))
        (if (= tp "MTEXT") (setq s (_an-mtext s)))
        (setq s (_an-clean s))
        ;; trim
        (setq s (vl-string-trim " \t" s))
        (if (> (strlen s) 80) (setq s (substr s 1 80)))
        (setq key (strcase s))
        (if (and (> (strlen s) 1) (not (member key seen)))
          (progn
            (setq seen (cons key seen) cnt (1+ cnt))
            (_an-line (list "TEXT" tp s))))
        (setq i (1+ i)))))
  (_an-line (list "TEXTTOTAL" txt))

  ;; ---------------- text inside block definitions (title blocks, tags, ATTDEFs) ----------------
  (setq bl (tblnext "BLOCK" T))
  (while bl
    (setq nm (cdr (assoc 2 bl)) fl (cdr (assoc 70 bl)))
    (if (and nm (/= (substr nm 1 1) "*") (not (wcmatch (strcase nm) "*MODEL_SPACE*,*PAPER_SPACE*")))
      (progn
        (setq e2 (cdr (assoc -2 bl)))
        (while (and e2 (/= (cdr (assoc 0 (entget e2))) "ENDBLK"))
          (setq d2 (entget e2) tp2 (cdr (assoc 0 d2)))
          (cond
            ((member tp2 '("TEXT" "ATTRIB")) (_an-emitb "BTEXT" nm tp2 (cdr (assoc 1 d2))))
            ((= tp2 "MTEXT") (_an-emitb "BTEXT" nm "MTEXT" (_an-mtext-raw d2)))
            ((= tp2 "ATTDEF")
             (_an-emitb "BTEXT" nm "ATTDEF" (cdr (assoc 1 d2)))
             (_an-emitb "BTEXT" nm "ATTDEF_PROMPT" (cdr (assoc 3 d2)))
             (_an-emitb "BTEXT" nm "ATTDEF_TAG" (cdr (assoc 2 d2)))))
          (setq e2 (entnext e2)))))
    (setq bl (tblnext "BLOCK")))

  (princ "\nANATOMY body done")
  T)

(defun c:ANATOMY (/ res)
  (setq *an-f* (open *an-out* "w"))
  (if (null *an-f*)
    (princ "\nANATOMY: cannot open output file")
    (progn
      (setq res (vl-catch-all-apply 'c:ANATOMY-BODY nil))
      (if (vl-catch-all-error-p res)
        (_an-line (list "ERROR" (vl-catch-all-error-message res))))
      (_an-line (list "END" "1"))
      (close *an-f*)
      (setq *an-f* nil)))
  (princ))

(princ "\nanatomy_dump.lsp loaded")
(princ)
