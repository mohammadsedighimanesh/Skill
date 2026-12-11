# Folder layout that worked

EPISODE/
  00_دفتر_تولید/        locked decisions, progress table, film-order list, rules
  03_مرجع_مکان/          location refs (views, reverse view)
  0x_مرجع_شخصیت/         character refs (face q45/p90, body front/back, expressions)
  05_سکانس‌ها/NN_Sxx_name/SHyyy/
      01_قاب_آغاز.png             approved start frame
      prompt_image.txt / prompt_video.txt
      تنظیمات.txt                 duration (مدت ساخت: N), model, refs
      00_وضعیت.md                 status lines: Blender / راکورد قاب / video / voice
      03_بلندر_حرکت_همقاب.mp4     Blender matched motion
      03_بلندر_همقاب_روی_عکس.png  overlay check
      04_ویدئو_v1.mp4
      _بایگانی/                   replaced files
    _بلندر_سکانس/ , _راکورد_قاب/  per-scene reports + evidence pairs
  12_بلندر/   scripts + .blend per location/scene
گزارش‌ها/  dated reports + پرونده_پروژه.md (append-only journal)
