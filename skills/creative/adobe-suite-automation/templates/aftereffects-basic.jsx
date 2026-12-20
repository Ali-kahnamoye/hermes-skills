// After Effects starter — VERIFIED 2026-12-12 on After Effects 2027 (reports 27.0x78).
// Run: "C:/Program Files/Adobe/Adobe After Effects 2027/Support Files/AfterFX.exe" -r "C:\work\ae.jsx"
//       (absolute path; if AE is already open the job is forwarded into THAT instance)
// Builds a comp in the OPEN project, reuses/creates one render-queue item, renders, logs.
// Poll for the log file from bash afterwards — the exe returns before the render finishes.

var DIR = "C:/work/";                       // writable dir
var COMP_NAME = "hermes-demo";
var log = [];

function findComp(name) {
    for (var i = 1; i <= app.project.numItems; i++) {
        var it = app.project.item(i);
        if (it instanceof CompItem && it.name === name) return it;
    }
    return null;
}

try {
    if (!app.project) throw new Error("no project open");

    var comp = findComp(COMP_NAME);
    if (!comp) {
        app.beginUndoGroup("hermes: build " + COMP_NAME);
        comp = app.project.items.addComp(COMP_NAME, 1280, 720, 1, 1.0, 24);  // short comps render fast
        var bg = comp.layers.addSolid([0.086, 0.086, 0.118], "bg", 1280, 720, 1);
        var tl = comp.layers.addText("TITLE");
        var src = tl.property("Source Text");
        var td = src.value;
        td.fontSize = 110;
        td.fillColor = [0.749, 0.792, 0.961];
        try { td.font = "Arial-BoldMT"; } catch (fe) { }        // missing font would abort
        src.setValue(td);
        tl.property("Transform").property("Position").setValue([120, 500]);
        tl.property("Transform").property("Opacity").setValueAtTime(0, 0);
        tl.property("Transform").property("Opacity").setValueAtTime(0.6, 100);
        app.endUndoGroup();
        log.push("built=" + comp.name);
    } else { log.push("reused_comp=" + comp.name); }

    var rq = app.project.renderQueue;
    var item = null;
    for (var j = 1; j <= rq.numItems; j++) {
        var ri = rq.item(j);
        if (ri.comp && ri.comp.name === COMP_NAME) { item = ri; log.push("reused_rq_item=" + j); break; }
    }
    if (!item) { item = rq.items.add(comp); log.push("added_rq_item"); }

    var om = item.outputModule(1);       // om.name is read-only: never set it
    var tmpl = "";
    var ts = om.templates;               // machine-specific names; match exactly
    for (var k = 0; k < ts.length; k++) {
        if (String(ts[k]).toUpperCase().indexOf("PNG") === 0) { tmpl = ts[k]; break; }
    }
    if (tmpl) { try { om.applyTemplate(tmpl); log.push("template=" + tmpl); } catch (ae1) { log.push("apply_err=" + ae1); } }

    // pick the file extension that matches the template this item carries
    om.file = new File(DIR + (tmpl ? "ae-demo_[#####].png" : "ae-demo.mp4"));
    log.push("out=" + om.file.fsName);

    rq.render();
    log.push("render_done");
} catch (err) {
    log.push("ERROR=" + err.toString() + " line=" + err.line);
    try {                                        // fallback: one still, no render queue
        var c2 = findComp(COMP_NAME);
        if (c2) { var f2 = new File(DIR + "ae-still.png"); c2.saveFrameToPng(0.7, f2); log.push("still=" + f2.length); }
    } catch (e3) { log.push("fallback_err=" + e3); }
}

try {
    var f = new File(DIR + "ae-log.txt");
    f.encoding = "UTF-8";
    if (f.open("w")) { f.write(log.join("\n") + "\n"); f.close(); }
} catch (e4) { }
