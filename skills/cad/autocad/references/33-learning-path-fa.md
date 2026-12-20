# مسیر یادگیری اتوکد ۲۰۲۶ — برنامهٔ مطالعاتی و تمرین‌ها (فارسی)

این فایل برای خودِ کاربر نوشته شده: یک نقشهٔ راه فشرده تا با استفاده از همین اسکیل، اتوکد ۲۰۲۶ را
از صفر تا سطح حرفه‌ای (۲بعدی، ابعادگذاری، چاپ، بلوک، XREF، سه‌بعدی، اتوماسیون) یاد بگیری. هر ماژول → فایل مرجع
مرتبط در همین پوشه `references/` + تمرین قابل انجام در اتوکد.

> همهٔ دستورات با نام انگلیسی نوشته شده‌اند (در اتوکد فارسی هم همان نام‌ها را تایپ می‌کنی؛ پیشوند `_` برای اطمینان
> در نسخه‌های غیرانگلیسی است). میان‌برهای مفید: `L`=LINE, `PL`=PLINE, `C`=CIRCLE, `TR`=TRIM, `O`=OFFSET,
> `CO`=COPY, `M`=MOVE, `H`=HATCH, `D`=DIMSTYLE(دیالوگ) — جدول کامل: `data/aliases.tsv` یا `19-customization-cui-pgp.md`.

---

## برنامهٔ ۶ ساعته (مسیر اصلی)

| ساعت | موضوع | مرجع | تمرین |
|---|---|---|---|
| ۰:۰۰–۰:۳۰ | رابط کاربری، خط فرمان، ورودی داینامیک، مختصات (مطلق/نسبی `@`/قطبی `@d<a`)، UCS، اسمپ‌ها (OSNAP: END, MID, CEN, INT, PER, TAN, QUA, NEA, NOD, INS, EXT, PAR)، انتخاب اشیا (پنجره، کراسینگ، QSELECT، FILTER) | `01-interface-input-coords.md` | یک مستطیل ۸۰۰۰×۶۰۰۰ و یک دایرهٔ وسط آن را فقط با تایپ مختصات دقیق بکش |
| ۰:۳۰–۱:۳۰ | دستورات ترسیم: LINE, PLINE, RECTANG, CIRCLE (۲P/۳P/TTR), ARC (سه‌نقطه، مرکز+زاویه)، ELLIPSE, POLYGON, SPLINE, DONUT, XLINE, POINT, DIVIDE/MEASURE, HELIX, REVCLOUD | `02-draw.md` | پلان یک اتاق با در (خط+کمان ۹۰°) و میز و صندلی |
| ۱:۳۰–۲:۳۰ | ویرایش: MOVE, COPY, ROTATE, SCALE (Reference), MIRROR, OFFSET, ARRAY (مستطیلی/قطبی/مسیری), TRIM, EXTEND, FILLET, CHAMFER, JOIN, BREAK, STRETCH, LENGTHEN, EXPLODE, PEDIT, ALIGN | `03-modify.md` | همان پلان را با OFFSET دیوار ۲۰۰mm بزن؛ ARRAY صندلی دور میز؛ FILLET گوشه‌ها |
| ۲:۳۰–۳:۰۰ | لایه‌ها و خصوصیات: `-LAYER` (Make/Color/Ltype/LWeight)، لین‌تایپ‌ها (`-LINETYPE`، LTSCALE)، وزن خط (LWDISPLAY) | `06-layers-properties.md` | لایه‌های A-WALL(0.50)، A-DOOR(0.25)، A-DIMS(0.18)، A-HATCH(0.13)، A-TEXT را بساز |
| ۳:۰۰–۳:۳۰ | متن و ابعاد: TEXT/-TEXT, MTEXT (+کدهای قالب‌بندی `\P`, `\H`, `\L`)، STYLE، DIMLINEAR/DIMALIGNED/DIMCONTINUE/DIMRADIUS، DIMSTYLE (DIMSCALE, DIMTXT, DIMASZ, DIMEXO, DIMEXE, DIMDEC) و یا روش Annotative | `08-text-fields-tables.md`، `09-dimensions-leaders.md` | استایل ابعاد ARCH-MM بساز و پلان را کامل ابعادگذاری کن |
| ۳:۳۰–۴:۰۰ | هاشور و ابزارهای ناحیه: `-HATCH` (P→الگو، scale، angle، S→انتخاب)، HATCHEDIT، BOUNDARY، REGION، WIPEOUT، REVCLOUD | `10-hatch-boundary.md` | دیوارها را با ANSI31 (یا BRICK) هاشور بزن؛ یک ابر بازنگری روی بخش اصلاحی بکش |
| ۴:۰۰–۴:۳۰ | بلوک‌ها: `-BLOCK`، `-INSERT`، ATTDEF/ATTRIB، WBLOCK، BEDIT، بلوک داینامیک (BPARAMETER/Visibility states) | `07-blocks-attributes.md` | بلوک «صندلی» با اتریبیوت NUM بساز و ۴ بار درج کن |
| ۴:۳۰–۵:۰۰ | چیدمان و چاپ: TILEMODE 0، `-LAYOUT`، MVIEW، `MSPACE → ZOOM 1:50XP → PSPACE`، کادر و عنوان، PAGESETUP/-PLOT به PDF با `monochrome.ctb` و `DWG To PDF.pc3` | `11-layouts-viewports-plot.md`، `21-workflows-2d.md` | یک برگهٔ A4 افقی با کادر، نما در مقیاس ۱:۵۰ و خروجی PDF |
| ۵:۰۰–۵:۳۰ | XREF و آندرلی: XATTACH/XREF، XCLIP، BIND، PDFATTACH/PDFIMPORT، IMAGEATTACH | `12-xrefs-underlays.md` | یک پلان دوم بساز و به‌صورت XREF به فایل اصلی لینک کن |
| ۵:۳۰–۶:۰۰ | سه‌بعدی مقدماتی: BOX/CYLINDER، EXTRUDE، REVOLVE، LOFT، SWEEP، UNION/SUBTRACT/INTERSECT، SLICE، VPOINT و Visual Styles، MASSPROP | `13-3d-modeling.md`، `22-workflows-3d.md` | یک قطعهٔ فلزی (مکعب منهای استوانه) بساز و جرم/حجم را با MASSPROP بگیر |

## ماژول‌های تکمیلی (بعد از ۶ ساعت)

| موضوع | مرجع | چرا مهم است |
|---|---|---|
| رندر و ویژوال استایل‌ها: MATERIALS، LIGHT، SUN، CAMERA، RENDER | `14-rendering-visualization.md` | ارائهٔ سه‌بعدی حرفه‌ای |
| پارامتریک: GEOMCONSTRAINT، DIMCONSTRAINT، PARAMETERS، AUTOCONSTRAIN | `15-parametrics.md` | نقشه‌های هوشمند که با تغییر اندازه خودشان را تنظیم می‌کنند |
| اتوماسیون: اسکریپت `.scr`، Action Recorder، `accoreconsole`، AutoLISP پایه (`defun`, `setq`, `command`, `entget/entmake`, `ssget`) | `16-automation-scripts-macros.md`، `17-autolisp-reference.md` | حذف کارهای تکراری؛ ساخت ابزار شخصی |
| ActiveX/DCL: `vl-load-com`, `vla-add*`, دیالوگ سفارشی | `18-vla-and-dcl.md` | ساخت پلاگین و پنجرهٔ سفارشی |
| سفارشی‌سازی: `acad.pgp` (میان‌برهای شخصی)، CUIx (منو/ریبون/میان‌بر صفحه‌کلید)، الگوهای `.pat`/`.lin`، DWT | `19-customization-cui-pgp.md` | اتوکد را اندازهٔ خودت کن |
| تبادل داده: DXF، DATAEXTRACTION، ATTEXT، ETRANSMIT، AUDIT/PURGE/RECOVER | `20-data-exchange-files.md`، `04-objects-and-dxf.md` | خروجی گرفتن از نقشه‌ها (Excel/CSV) و تحویل ایمن پروژه |
| Express Tools | `24-express-tools.md` | ابزارهای اضافه (TEXTFIT، BURST، LAYISO، …) |
| رفع اشکال | `23-troubleshooting.md` | «هاشور نمی‌خورد»، «خط‌چین دیده نمی‌شود»، «چاپ خالی است» و… |

## چک‌لیست تسلط (وقتی همهٔ موارد ✅ شد، اتوکد را «بلدی»)

- [ ] می‌توانم بدون موس، فقط با تایپ، یک پلان ۸×۶ متری با دیوارهای ۲۰۰mm و در ۹۰۰mm بکشم.
- [ ] لایه‌بندی استاندارد می‌سازم و هر شیء را در لایهٔ خودش قرار می‌دهم (ByLayer).
- [ ] استایل ابعاد می‌سازم و چهار نوع ابعاد (خطی، هم‌تراز، شعاع/قطر، زاویه‌ای) را درست می‌گذارم.
- [ ] هاشور را با انتخاب الگو/مقیاس/زاویه می‌زنم و بلدم چرا بعضی وقت‌ها نمی‌خورد.
- [ ] بلوک با اتریبیوت می‌سازم، درج می‌کنم و مقادیر اتریبیوت را ویرایش می‌کنم (EATTEDIT/ATTSYNC).
- [ ] چیدمان A4/A3 با کادر و نما در مقیاس دلخواه می‌سازم و با استایل چاپی دلخواه PDF می‌گیرم.
- [ ] XREF را Attach می‌کنم، لایه‌هایش را کنترل می‌کنم و برای تحویل Bind می‌کنم.
- [ ] یک قطعهٔ سه‌بعدی با EXTRUDE و عملگرهای بولین می‌سازم و از آن view یا اندازه‌گیری می‌گیرم.
- [ ] یک اسکریپت یا AutoLISP کوچک می‌نویسم و در `accoreconsole` اجرا و تست می‌کنم.
- [ ] می‌دانم AUDIT، PURGE، OVERKILL، RECOVER و ETRANSMIT کجا استفاده می‌شوند.

## نکته‌های طلایی که مبتدی‌ها دیر یاد می‌گیرند

1. **اول واحد و لایه، بعد ترسیم.** قبل از خط اول، `UNITS`/`INSUNITS` و لایه‌ها را تعیین کن.
2. **OSNAP را بفهم، نه حفظ.** برای هر اسمپ بدان «چه نقطه‌ای» را می‌گیرد؛ `OSNAP` + `F3` روشن/خاموش.
3. **مختصات نسبی `@` و قطبی `@طول<زاویه`** کار را ۱۰ برابر سریع‌تر می‌کند.
4. **DIMSCALE یا Annotative؟** یکی را انتخاب کن. اگر Annotative: `CANNOSCALE` و مقیاس ویوپورت را ست کن؛ اگر قدیمی: DIMSCALE را ضرب کن.
5. **چاپ درست = مقیاس درست ویوپورت + Plot Style.** برای نقشهٔ تک‌رنگ `monochrome.ctb`، برای رنگی `acad.ctb`.
6. **هنگام خروجی DXF/بلوک، INSUNITS را چک کن** تا مقیاس خراب نشود.
7. **قبل از تحویل: `AUDIT` → `PURGE` → `OVERKILL` → `ETRANSMIT`.**
