# مود رسمی — دستورهای اجرایی

هدف: تمیز، قابل‌اعتماد، بدون هیچ چیزِ جلب‌توجه. هر عدد پایین در همین ماشین با ffmpeg 9.0.1 سنجیده شده.

## ۱. برش مکث‌ها (با تنفس)

```bash
python scripts/edl_cut.py talk.mp4 cut.mp4 --mode formal      # سکوت >= 0.6s، pad=0.10s
# کنترل دستی:
python scripts/edl_cut.py talk.mp4 cut.mp4 --mode formal --min-silence 0.8 --pad 0.15 --noise -35dB
python scripts/edl_cut.py talk.mp4 cut.mp4 --mode formal --dry-run   # فقط گزارش EDL
```

- `--noise` را از −۳۲dB شروع کن؛ اگر سکوت‌ها را از دست داد −۳۵dB، اگر روی نفس گوینده گیر کرد −۲۸dB.
- هاله (`--pad`) جدا نشدنی است: بدون آن کات‌ها «بریده» شنیده می‌شوند.
- بخش `plan` در خروجی را در `edl.json` نگه دار.

## ۲. حرکت نرم کادر (۱۰۵٪ → ۱۱۰٪ هر ۱۵–۲۰ ثانیه)

روی هر شات رندر جدا بزن (نه روی کل تایم‌لاین)، بعد concat کن:

```bash
ffmpeg -y -ss IN -to OUT -i cut.mp4 -vf "\
  scale=3840:2160:flags=lanczos,\
  zoompan=z='1.05+0.05*min(it/(DUR*FPS),1)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=30,\
  format=yuv420p" -c:v libx264 -crf 18 -preset medium -an shot_01.mp4
```

- قبل از `zoompan` دو برابر اسکیل کن (اینجا ۲×۱۰۸۰p) وگرنه لرزش مختصات عددصحیح دیده می‌شود.
- `d=1` الزامی است؛ بدون آن هر فریم تکرار می‌شود و مدت چند برابر می‌شود.
- `1.05 → 1.10` خیلی ملایم است؛ اگر چشم متوجه شد، `1.03 → 1.07` بگذار.
- برای شات‌های ثابت (اسلاید، نمودار) از همین الگو با `1.05` ثابت استفاده کن — حرکت صفر روی اسلاید، خواب‌آور است.

## ۳. Lower third و زیرنویس — با ASS نه drawtext

قالب ASS با استایل جدا برای نام/عنوان (چپ‌چین، پایین-چپ) و کپشن (وسط، پایین):

```
Style: Name,Tahoma,44,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,2,1,1,80,80,120,1
Style: Role,Tahoma,32,&H00D0D0D0,&H00D0D0D0,&H00101010,&H80000000,0,0,0,0,100,100,0,0,1,2,1,1,80,80,168,1
Style: Cap,Tahoma,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,2,0,2,120,120,60,1

Dialogue: 0,0:00:01.20,0:00:07.50,Name,,0,0,0,,<نام>
Dialogue: 0,0:00:01.20,0:00:07.50,Role,,0,0,0,,<عنوان>
```

- کپشن مود رسمی: `make_captions.py --style formal` — یک ایونت کامل per جمله، بدون هایلایت.
- حداکثر دو خط؛ اگر بیشتر شد جمله را بشکن یا `--max-chars` را کم کن.
- فونت: `Tahoma` (وزیرمتن نصب نیست). برای هر چیز فارسی، `ass` بزن؛ `drawtext` بیدی را در این بیلد درست می‌دهد ولی استایل‌دهی‌اش دردسر است.

## ۴. صدا: بد محیطی + داکینگ

```bash
ffmpeg -y -i cut.mp4 -f lavfi -t 600 -i "aevalsrc='0.06*sin(2*PI*110*t)*(0.7+0.3*sin(2*PI*0.18*t))+0.03*sin(2*PI*220*t)':s=48000" \
 -filter_complex "\
 [1:a]volume=0.5[bed];\
 [bed][0:a]sidechaincompress=threshold=0.02:ratio=8:attack=25:release=450[duck];\
 [duck][0:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.79[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

- هدف: بد در −۲۴ تا −۲۸dBFS، و ۶ تا ۹ دسی‌بل افت هنگام صحبت.
- اندازه‌گیری داکینگ **روی باس موسیقی**، نه میکس نهایی:
  ```bash
  ffmpeg -hide_banner -nostats -i bed_only.m4a -af "atrim=3.2:3.9,astats=measure_perchannel=0:measure_overall=RMS_level" -f null - 2>&1 | grep "RMS level"
  ```
  پنجره‌ی سکوت را با پنجره‌ی گفتار مقایسه کن. میانگین گرفته‌شده در میکس نهایی، کاهش موسیقی را پنهان می‌کند.
- `alimiter=limit=0.95` پیک را تا −۰٫۵dBFS می‌برد؛ برای −۲dBFS از `0.79` استفاده کن (سنجیده شد).
- لودنس نهایی برای یوتیوب: `-af loudnorm=I=-16:TP=-1.5:LRA=11` (یک پاس، بعد دوباره اندازه بگیر).

## ۵. QC عددی قبل از تحویل

```bash
ffprobe -v error -show_entries format=duration:stream=codec_type,width,height,r_frame_rate -of default=nw=1 out.mp4
ffmpeg -hide_banner -nostats -i out.mp4 -af "astats=measure_perchannel=0:measure_overall=RMS_level+Peak_level" -f null - 2>&1 | grep -E "RMS level|Peak level"
ffmpeg -y -ss 12 -i out.mp4 -frames:v 1 qc_12s.png     # بعد با vision_analyze نگاه کن
```

معیار قبولی: هم‌مدت با EDL (±۰٫۱s)، رزولوشن دقیق، نبود فریم سیاه/فریز، پیک زیر −۱dBFS، کپشن داخل ناحیه‌ی امن.
