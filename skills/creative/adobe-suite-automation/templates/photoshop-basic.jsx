// Photoshop starter — VERIFIED 2026-12-12 on Photoshop 2027 / 28.0.1 (Windows, via COM).
// Run: cscript //nologo run-photoshop-jsx.vbs "C:\work\build.jsx"   (absolute path!)
// Builds a poster from scratch, exports a PNG COPY, closes with no documents left open.
// The last expression is a string, so the VBScript prints it: OK: HB:: ...
#target photoshop

var OUT = new File("C:/work/out.png");   // change to a real writable dir
var log = [];

app.bringToFront();

// close leftovers from a previous failed run by name (a throw leaves docs open)
for (var i = app.documents.length - 1; i >= 0; i--) {
    var d0 = app.documents[i];
    if (d0.name.indexOf("hermes-") === 0) {
        var nm = d0.name;                 // read before close: the object goes invalid
        d0.close(SaveOptions.DONOTSAVECHANGES);
        log.push("cleanup:" + nm);
    }
}

try {
    var doc = app.documents.add(1200, 630, 72, "hermes-demo", NewDocumentMode.RGB, DocumentFill.WHITE);

    doc.selection.selectAll();
    var bg = new SolidColor(); bg.rgb.hexValue = "16161E";
    doc.selection.fill(bg); doc.selection.deselect();

    var t = doc.artLayers.add();
    t.kind = LayerKind.TEXT;
    var ti = t.textItem;
    ti.kind = TextType.POINTTEXT;
    ti.contents = "HEADLINE";            // ASCII only here: Persian needs a UTF-8 data file
    ti.font = "ArialMT";
    ti.size = UnitValue(96, "pt");
    ti.color.rgb.hexValue = "C0CAF5";
    ti.justification = Justification.LEFT;
    // FLAT point, not [Array(x,y)]:
    try { ti.position = Array(80, 230); } catch (e1) { t.translate(80, 230); }

    var opts = new PNGSaveOptions();
    opts.compression = 6;
    doc.saveAs(OUT, opts, true, Extension.LOWERCASE);   // asCopy=true: source untouched
    log.push("png=" + OUT.fsName + " bytes=" + OUT.length);

    doc.close(SaveOptions.DONOTSAVECHANGES);
    log.push("docs_left=" + app.documents.length);
} catch (err) {
    log.push("ERROR=" + err.message + " line=" + err.line);
}

// Opening an existing file? Do it as a copy and never save over it:
//   var src = app.open(new File("C:/work/in.psd"));
//   ... work ... src.saveAs(new File("C:/work/out.psd"), null, true);

"HB:: " + log.join(" | ");
