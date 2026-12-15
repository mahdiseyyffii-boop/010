# Kathoey Reboot
# Episode 1 — Second Chances
# - Mi Kha is 23; May Kha is 31; Aiyden is 35.

default mi_helped_oliver_carwash = False
default may_told_oliver_about_work = False
default mi_held_oliver_hand = False
default may_woke_oliver = False
default may_flirted_aiyden = False
default may_acted_shy_aiyden = False
default may_looked_closer_aiyden = False
default may_admitted_to_hazel = False
default may_interested_aiyden = False

label episode1:
    scene black with dissolve

label DefineOliverName_EP1:
    $ oname = renpy.input("نام کوچک دوست‌پسر مِی خا چیست؟").strip()
    if oname == "":
        "لطفاً یک نام وارد کنید."
        jump DefineOliverName_EP1

    "دوست‌پسر مِی خا، [oname] ویلیامز است."

    # -------------------------------------------------------------------------
    # COLD OPEN — MI KHA'S NIGHTMARE
    # -------------------------------------------------------------------------

    scene 1 with dissolve:
        xpos 0.5 ypos 0.5 xanchor 0.5 yanchor 0.5 zoom 2
        linear 10 zoom 1

    mi "(سه ماه.)"

    scene 1

    mi "(گاهی خودم را غافلگیر می‌کنم که دارم نگاه می‌کنم.)"

    mi "(مثل این است که منتظر کسی مانده‌ام تا به من بگوید این واقعاً مال من نیست.)"

    scene 2

    mi "(اما هست.)"

    mi "(بدنم. زندگیم.)"

    scene 3 with dissolve

    mi "(خدا... اینقدر منتظر این لحظه بودم.)"

    scene 4

    mi "(فکر می‌کردم به نحوی احساس دیگری داشته باشم. کاملاً تازه. بی‌ترس.)"

    mi "(می‌بینم که هنوز خودم هستم.)"

    scene 5

    mi "(همان عادت‌های بد. همان نگرانی‌های احمقانه.)"

    mi "(فقط... خوشحال‌تر.)"

    scene 6 with dissolve

    mi "ماما!"

    scene 7 with dissolve

    ma "هی!"

    scene 8
    pause
    scene 9
    pause

    scene 11

    b1 "هی... نگاه کن به زنِ لباس سفید."

    b2 "وای. فوق‌العاده زیباست."

    scene 14 with hpunch

    bl "صبر کن."

    bl "این مرد است."

    scene 13 with dissolve

    p "تو."

    p "می‌دانی چه مقدار شرم به خانواده آورده‌ای؟"

    p "من یک [MiKhaisPhoneKha] بزرگ کردم."

    p "هرچه الآن می‌خوانی خودت را، انتظار نداشته باش که وانمود کنم این طبیعی است."

    scene 12 with dissolve

    bl "می‌توانی موهایت را تغییر دهی، لباس‌هایت را، بدنت را... هرچه بخواهی."

    bl "باز هم مردم خواهند فهمید."

    scene 15
    pause

    scene 16
    pause

    scene 17 with dissolve

    mi "نه..."

    scene 18 with hpunch

    mi "نه!"

    # -------------------------------------------------------------------------
    # TITLE / PRESENT DAY
    # -------------------------------------------------------------------------

    scene black with dissolve
    pause 0.5

    centered "{size=60}کاتوی{/size}\n{size=34}قسمت ۱ — فرصت‌های دوباره{/size}"

    jump MiKhaPOV_EP1


label MiKhaPOV_EP1:

    scene day_kha_house
    "{i}دیدگاه می خا{/i}"

    scene 19 with dissolve

    mi "(دوباره...)"

    scene 20

    mi "(باشه، می. اینجایی. امنی.)"

    mi "(آن زندگی حالا هزاران کیلومتر دورتر است.)"

    mi "(تو می خا هستی. بیست‌و سه‌ساله‌ای. یک زن هستی. و این زندگی توست.)"

    scene 21
    pause

    scene 22

    mi "(صبح بخیر، آمریکا.)"

    mi "(هنوز عادت نمی‌کنم که این را بگویم.)"

    scene 23

    mi "(بسیار خوب. اول مراقبت‌های بهبود.)"

    scene 23b

    mi "(الان سه ماه گذشته، و گشاد کردن هنوز دقیقاً سرگرم‌کننده‌ترین کار صبح من نیست.)"

    mi "آهسته..."

    scene 23c with dissolve

    mi "عجله نکن."

    scene 24 with dissolve

    pause

    scene 25 with dissolve

    pause

    scene 26 with dissolve

    mi "(مِی خا قبلاً به من گفته بود بهبود یک مسابقه نیست.)"

    scene 27

    mi "آخ..."

    mi "(باشه. امروز کافی‌ست.)"

    mi "(از بیرون شاید بهبود یافته به نظر برسم، اما درون هنوز باید خودش را به روز پس بزند.)"

    scene black with dissolve
    pause 0.5

    # -------------------------------------------------------------------------
    # BREAKFAST — MAY KHA / OLIVER / FINANCES
    # -------------------------------------------------------------------------

    scene 28 with dissolve

    mi "صبح بخیر، دکتر. هیچ وقت نمی‌خوابی؟"

    scene 29

    ma "می‌خوابم. فقط تو دیرتر از خواب بیدار می‌شوی تا ببینی."

    scene 30

    mi "آهان، این هم ساعت زنگ‌دار شخصی من."

    ma "و خیلی گران. قبل از رفتن صبحانه بخور."

    scene 31 with dissolve
    pause

    scene 32
    pause

    scene 33

    mi "زیبا هستی، ماما."

    ma "ممنون. تو هم همینطور."

    scene 34

    mi "درباره وضعیت مالی‌مان بیشتر فکر کرده‌ای؟"

    ma "بیشتر از آنچه دوست دارم."

    ma "[oname] هنوز منتظر پاسخ باشگاه محلی است. نباید او را مجبور می‌کردم قبل از پیدا کردن کار اینجا بیاید."

    mi "از خودت انتقاد نکن. خودش می‌خواست بیاید."

    mi "و کاری پیدا می‌کند."

    mi "من هم می‌خواهم کمک کنم."

    scene 35

    ma "می، تازه سه ماه از جراحی اصلی گذشت."

    ma "کار تو الان این است که خوب شوی."

    mi "من بیست‌و سه‌ساله‌ام، ماما. نمی‌توانی مثل این که دوازده‌سالمه با من رفتار کنی."

    ma "پس ببین که می‌کنم."

    mi "جدی می‌گویم."

    mi "چطور است که یکی از اتاق‌های خالی را اجاره بدهیم؟"

    mi "تو این خانه و ماشین را خریدی و هزینه‌های درمان مرا را هم پرداختی... و حالا همه بار روی دوشت است در حالی که [oname] دنبال کار می‌گردد."

    scene 36

    ma "بهبود تو بدهی‌ای نیست که به من بدهکاری."

    mi "می‌دانم."

    mi "اما حالا این خانه مال من هم هست. بگذار مشارکت کنم."

    mi "اتاق‌های خالی داریم. یک مستاجر می‌تواند تا وقتی اوضاع آرام شود کمی از فشار کم کند."

    scene 39

    o "صبح بخیر، خانم‌ها."

    o "چرا ناگهان حس می‌کنم وارد جلسه‌ای درباره خودم شده‌ام؟"

    scene 37

    mi "چون حس قوی داری."

    ma "صبح بخیر. برنامه امروز چیه؟"

    scene 38

    o "اول این ماشین تازه‌تان را در بهترین کارواش رایگان ایالت می‌شویم."

    mi "خوب، یک قدم حرفه‌ای و ارزشمند."

    o "الان بخند. وقتی مدیر منطقه‌ای راه‌ورودی شدم حسرت می‌خوری."

    ma "بعدش؟"

    o "از خویشاوند خودم در بیمارستان خبر می‌گیرم، چند تماس می‌زنم و همچنان دنبال کار می‌گردم."

    scene 41 with dissolve

    ma "می..."

    ma "ایده مستاجر دادن شاید واقعاً منطقی باشد."

    mi "جدی؟"

    ma "بله. می‌توانی پیگیرش شوی؟"

    mi "حتماً."

    ma "ممنون."

    scene 40 with dissolve

    ma "دارم می‌روم. می؟"

    mi "بله، دکتر؟"

    ma "مراقب باش. خوب بهبود پیدا می‌کنی، اما هنوز در حال بهبود هستی."

    mi "بله، خانم دکتر."

    menu:
        "به [oname] برای شستن ماشین کمک می‌کنی؟"

        "کمکش می‌کنم":
            $ mi_helped_oliver_carwash = True
            jump yescarwash_EP1

        "به خودش واگذار می‌کنم":
            $ mi_helped_oliver_carwash = False
            jump nocarwash_EP1


label yescarwash_EP1:

    scene 42

    mi "این دست‌های غول‌پیکر کار چندان قابل تحسینی انجام نمی‌دهند."

    o "عذر می‌خواهم؟"

    mi "فقط دارم می‌گویم. شاید این ماشین به کسی نیاز دارد که واقعاً هنر دارد."

    scene 43 with hpunch

    o "واقعاً هنر؟"

    scene 44 with dissolve

    mi "هی!"

    scene 45 with dissolve

    o "چی گفتی؟"

    mi "شلنگ را بده به من."

    scene 46

    o "بیا و بگیرش."

    scene 47 with dissolve

    mi "بعداً پشیمان می‌شوی."

    scene 48 with hpunch

    mi "[oname]!"

    o "خیلی کندی."

    scene 49
    pause

    scene 50 with hpunch

    mi "آه!"

    o "می!"

    scene 51 with dissolve:
        xpos 0.5 ypos 0.5 xanchor 0.5 yanchor 0.5 zoom 2
        linear 10 zoom 1

    pause

    scene 51

    mi "(باشه...)"

    mi "(از آنچه فکر می‌کردم نزدیک‌تر بود.)"

    scene 52 with dissolve
    pause

    scene 53
    pause

    scene 55 with dissolve:
        xpos 0.5 ypos 0.5 xanchor 0.5 yanchor 0.5 zoom 2
        linear 10 zoom 1

    mi "..."

    scene 55

    mi "(چرا ناگهان اینقدر عصبی‌ام؟)"

    scene 54

    o "خوبی؟"

    scene 53
    pause

    scene 56 with dissolve

    mi "وقارم زیر آب رفت."

    scene 57

    o "فکر کنم تو را بیشتر از ماشین شستیم."

    scene 58 with hpunch

    mi "یک کلمه دیگر بگو و دوباره شلنگ را به سمتت می‌گیرم."

    scene black with dissolve
    pause 0.5

    scene 59 with dissolve

    mi "(آن چی بود؟)"

    scene 100 with hpunch

    ma "می؟ چرا اینقدر خیس هستی؟"

    scene 99

    mi "شستن ماشین."

    mi "مسابقه شد..."

    scene 100

    ma "بدیهی است."

    ma "قبلاً دیرم شده. سعی کن تا وقتی نیستم چیزی را خراب نکنی."

    mi "دوستت دارم، ماما."

    ma "من هم دوستت دارم."

    jump aftercarwash_EP1


label nocarwash_EP1:

    scene black with dissolve
    pause 0.5

    scene 59b with dissolve
    pause

    scene 100

    ma "می، دیرم شده. دارم می‌روم."

    mi "روز خوبی داشته باشی، ماما. دوستت دارم."

    ma "من هم دوستت دارم."

    jump aftercarwash_EP1


label aftercarwash_EP1:

    if mi_helped_oliver_carwash:
        scene 60
    else:
        scene 60b
    pause

    if mi_helped_oliver_carwash:
        scene 61 with dissolve
    else:
        scene 61b with dissolve
    pause

    if mi_helped_oliver_carwash:
        scene 62 with dissolve
    else:
        scene 62b with dissolve

    mi "(ماما...)"

    jump flashback1_EP1


label flashback1_EP1:

    scene white with dissolve
    pause 0.4

    scene 63 with dissolve
    "{i}سال‌ها پیش{/i}"

    scene 64 with dissolve

    mi "(روزی با لباسی مثل این زیبا به نظر می‌رسم؟)"

    scene 65

    mi "(شاید...)"

    scene 66 with hpunch

    p "Nay Kha!"

    p "چند بار بهت گفته‌ام این‌طور لباس نپوشی؟"

    mi "[PhoneKhaisKhas]..."

    p "بر برو عوضش کن."

    scene 67 with dissolve

    p "موهات هم همین‌طور است. نگاه کن بهش."

    p "می‌خواهم کوتاه‌اش کنی و رنگ طبیعی‌اش را برگردانی."

    mi "مدرسه‌ام اجازه می‌دهد."

    p "به اجازهٔ مدرسه‌ات کاری ندارم."

    p "زیر سقف خانهٔ من زندگی می‌کنی."

    p "تلاش‌های بی‌شمارم برایت را به حسرت تبدیل نکن."

    scene 68 with hpunch

    p "متوجه حرفم هستی؟"

    scene 69b

    mi "بله، [PhoneKhaisKhas]."

    p "این دامن از کجا آمده؟"

    scene 69

    ma "مال من است."

    p "May Kha، وارد این کار نشو."

    ma "فقط دارم حقیقت را می‌گویم."

    p "پس تو هم نباید دامن این‌قدر کوتاه بپوشی."

    p "هر دو تان باید احترام را یاد بگیرید."

    scene 70 with dissolve

    ma "قراره برای محل کار دیرت شود."

    ma "من خودم این‌کار را انجام می‌دهم. قول می‌دهم."

    ma "Nay Kha، فعلاً برو اتاق من."

    scene 71 with dissolve

    "*بام!*"

    scene black with dissolve
    pause 0.5

    scene 72 with dissolve
    pause

    scene 73

    ma "هی. گریه نکن."

    mi "چرا بهش گفتی دامن مال تو بوده؟"

    mi "حالا هم از تو عصبانی است."

    scene 74

    ma "چون من بزرگ‌ترم."

    ma "می‌تونم تحمل کنم که از من عصبانی باشد."

    mi "نمی‌دونم آیا می‌تونم باز هم وانمود کردن را ادامه بدهم، ماما."

    mi "به آینه نگاه می‌کنم و حس می‌کنم زندگی کسی دیگر را تماشا می‌کنم."

    ma "پس جلوی من بازی نکن."

    mi "اگه همیشه این‌طور باشم؟"

    ma "مثلاً چه؟"

    mi "متفاوت."

    ma "متفاوت بودن با اشتباه بودن یکی نیست."

    mi "کاش می‌توانستم دوباره از نو شروع کنم."

    ma "پس شاید اسم دیگری لازم داری؛ اسمی که برای شخصی که می‌خواهی شوی، مناسب باشد."

    mi "یک اسم؟"

    ma "Mi Kha."

    mami "مثل May Kha و Malikha، دو رود دوقلو که به هم می‌پیوندند و رود ایراوادی را تشکیل می‌دهند."

    mi "Mi Kha..."

    scene 75

    ma "و اگر واقعاً این همان کسی هستی که هستی، لازم نیست منتظر زندگی دیگری باشی."

    ma "قرار است پزشک شوم."

    ma "روزی که بزرگ‌تر شویم و بتوانیم خودمان تصمیم بگیریم، کمکت می‌کنم افراد مناسب و درمان درست را پیدا کنی."

    mi "جدی می‌گویی؟"

    ma "جدی می‌گویم."

    mi "اما اگر نتوانیم هزینه اش را بدهیم؟"

    scene 76 with dissolve

    ma "پس راهش را پیدا می‌کنیم."

    ma "یک مشکل در هر لحظه."

    scene 77

    mi "Mi Kha..."

    ma "Mi Kha."

    scene 78 with dissolve

    mi "دوستت دارم، ماما."

    ma "من هم دوستت دارم."

    scene white with dissolve
    pause 0.4

    jump MayKhaPOV_EP1


label MayKhaPOV_EP1:

    scene day_kha_house

    "{i}دیدگاه می کها{/i}"
    "{i}امروز{/i}"

    scene 79 with dissolve

    ma "هنوز نمی‌دانم آیا هرگز به این وضعیت عادت می‌کنم یا نه. تو، برهنه و گرم، همین‌جا کنار من."

    ma "شروع خطرناکی برای صبح است، [oname]."

    scene 80 with dissolve

    ma "[oname]؟"

    scene 81

    ma "هی. چشم‌هایت را باز کن. می‌خواهی توی تخت بمانی، یا باید برات بیدارت کنم؟"

    menu:
        "او را بیدار کن؟"

        "او را بیدار کن":
            $ may_woke_oliver = True
            jump YesPlayOliverDickD1

        "بگذار بخوابد":
            $ may_woke_oliver = False
            jump NoPlayOliverDickD1

label YesPlayOliverDickD1:

    scene 83 with dissolve

    o "بیدار شدم. به‌سختی."

    ma "سخت بیدار شده‌ای و این‌همه آماده‌ای."

    ma "این برانگیختگی صبحگاهی را ببین. همیشه همین است. من نمی‌توانم قوانین طبیعت را تغییر دهم."

    ma "می‌توانم کمکت کنم. فقط اگر خودت بخواهی."

    o "بله. انجام بده."

    scene 84anim with dissolve

    ma "پسر خوب."

    scene 85 with dissolve

    pause

    scene 86

    o "هی… عزیزم. آنجا را ول نکن."

    scene 87 with dissolve

    ma "آرام، ببین. این فقط بیدارکردن بود، نه تمام صبح."

    scene 88 with dissolve

    ma "فراموش نکن دوست‌دخترت پزشک است؟ روز طاقت‌فرسایی در پیش داریم."

    ma "بقیه را برای وقتی نگه دار که بتوانم واقعاً وقت کافی برایت بگذارم."

    scene 89

    o "بی‌رحمانه است. می‌خواستم بیشترش را داشته باشم."

    scene 90

    ma "اگر همچنان این‌طور به من نگاه کنی، اصلاً نمی‌رسم تمرین کنم."

    ma "به جای آن، پسر بد، تو را زنده‌زنده می‌خورم."

    scene 91

    o "ها. پس منو بخور."

    ma "اول تمرین. می‌توانی تا شب تحمل کنی."

    jump AfterOliverMorning_EP1

label NoPlayOliverDickD1:

    scene black with dissolve
    pause 1.0

    ma "بخواب. من به روش عادی برات بیدارت می‌کنم."

    jump AfterOliverMorning_EP1

label AfterOliverMorning_EP1:

    scene 92 with dissolve

    ma "(و همین‌طور، دوباره واقعیت.)"

    scene 93
    pause

    scene 94

    ma "(هزینه‌های درمان Mi Kha. خانه. ماشین.)"

    ma "(این زندگی را خیلی می‌خواستم. فقط انتظار نداشتم همهٔ بخش‌هایش یک‌جا برسند.)"

    scene 95 with dissolve

    ma "([oname] شغل پیدا خواهد کرد.)"

    ma "(باید این کار را کند.)"

    scene 96 with dissolve

    ma "(نه. این منصفانه نیست.)"

    ma "(او دارد تلاش می‌کند. هر دوی ما داریم تلاش می‌کنیم.)"

    scene 97 with dissolve

    ma "(سی‌ویک‌ساله‌ام، و به نظر می‌رسد هنوز یاد می‌گیرم که دوست داشتن کسی یعنی مجبور نیستم هر مشکلش را برایش حل کنم.)"

    scene 98 with dissolve
    pause

    scene black with dissolve
    pause 0.5

    scene 101

    if mi_helped_oliver_carwash:
        ma "(این دو نفر هر چیزی را به هم ریخته و آشفته می‌کنند.)"

    if mi_helped_oliver_carwash:
        scene 102
        o "حداقل قبول کن که ماشین خوب شده."

        ma "ماشین خوب شده."

        ma "اما تو مثل اینی که توی استخر افتاده باشی."

        o "خطر شغل است."

        ma "ممنون که انجامش دادی."

        o "هر وقت بخواهی."

        ma "دوستت دارم. شب می‌بینمت."

        o "من هم دوستت دارم."

    else:
        scene 102b
        o "ماشین تمیز شد."

        scene 104

        ma "ممنون."

        ma "دوستت دارم. شب می‌بینمت."

        o "من هم دوستت دارم."

    # -------------------------------------------------------------------------
    # HOSPITAL — AIYDEN
    # -------------------------------------------------------------------------

    scene black with dissolve
    pause 0.5

    scene 105 with dissolve
    pause

    scene 106 with dissolve

    ma "(روز تازه. یک بیمار در هر نوبت.)"

    scene day_hospital with dissolve
    pause

    scene 107 with dissolve

    ma "Hazel، لطفاً بیمار بعدی را بفرست."

    scene 108 with dissolve

    ma "بفرمایید داخل. بنشینید."

    ma "(به نظر مضطرب می‌رسد.)"

    scene 110 with dissolve

    ma "من دکتر May Kha هستم."

    ma "Aiyden، سی‌وپنج ساله؟ درست است؟"

    a "بله."

    ma "خوب. چه کمکی می‌توانم به شما کنم؟"

    scene 111

    a "..."

    scene 110

    ma "خودتان را راحت بگیرید."

    ma "هرچه اینجا مطرح شود محرمانه است."

    scene 111

    a "می‌تونم چیزی بگویم که احتمالاً نباید بگویم؟"

    scene 114

    ma "طوری شروع کردی که انگار واقعاً نباید صحبتش می‌کردی."

    a "خیلی زیبا هستید."

    scene 115 with dissolve

    ma "و واقعاً در دور زدن از اینکه چرا آمده‌ای سرآمدی."

    a "حق با تو است."

    scene 112

    a "برای… رسیدن به نعوظ مشکل دارم."

    scene 114

    ma "خوب."

    ma "از چیزی که فکر می‌کنید رایج‌تر است، و درخواست کمک هم اصلاً خجالت‌آور نیست."

    scene 116 with dissolve

    ma "چقدر است که این مشکل وجود دارد؟"

    scene 113

    a "حدود هشت ماه."

    a "مادرم فوت کرد. زیاد مشروب شروع کردم خوردن."

    a "بعد دوست‌دخترم مرا ترک کرد."

    a "بعدش… همه‌چیز تقریبا فروپاشید."

    scene 116

    ma "Aiyden، برای فوت مادرت متأسفم."

    ma "اما می‌خواهم از توصیف زندگیت مانند اینکه تمام شده دست برداری."

    ma "هشت ماه بدی داشتی. این فرق دارد با اینکه زندگی‌ات بد باشد."

    scene 112

    a "همیشه این‌طور با بیماران صحبت می‌کنید؟"

    scene 110

    ma "فقط با آن‌های سرسخت."

    a "پس فکر می‌کنید این حالت بهتر می‌شود؟"

    scene 114

    ma "علل احتمالی زیادی وجود دارد و بسیاری از آن‌ها قابل درمان هستند."

    ma "قبل از پیدا کردن پاسخ وعده نمی‌دهم."

    a "منصفانه است."

    menu:
        "می کها چگونه با آیدن برخورد کند؟"

        "کاملاً حرفه‌ای رفتار کن":
            $ may_interested_aiyden = False
            $ may_flirted_aiyden = False
            $ may_acted_shy_aiyden = False
            $ may_looked_closer_aiyden = False
            $ may_admitted_to_hazel = False

            ma "چند مورد هست که دوست دارم بررسی‌اش کنم، اما لازم نیست امروز همه‌چیز را انجام دهیم."

            ma "آزمون‌های مناسب را هماهنگ می‌کنم و در مراجعهٔ بعدی ادامه می‌دهیم."

            a "باشه. ممنون، دکتر."

            ma "خواهش می‌کنم."

            scene black with dissolve
            pause 1.0

            jump Office_EP1

        "نشانه‌ای از علاقه به آیدن نشان بده":
            $ may_interested_aiyden = True

            ma "برای رد کردن چند مورد، با معاینهٔ فیزیکی اولیه شروع می‌کنیم."

            ma "باید لباس‌هات را در بیاوری و روی تخت دراز بکشی. Hazel در اتاق می‌ماند."

    scene black with dissolve
    pause 0.5

    scene 117 with dissolve

    a "واقعاً باید؟ همین‌جا؟"

    ma "فقط اگر راحت هستی. این یک معاینهٔ معمولی است و هر زمان خواستی می‌توانی مرا متوقف کنی."

    scene 118

    a "...باشه. انجامش بده."

    scene 119 with hpunch

    ma "Hazel، بهش کمک کن روی تخت بخوابد. باید دستکش‌هایم را بزنم."

    h "او... بله، بله. ببخشید، دکتر."

    scene 119b

    h "هی مرد قوی‌هیکل، لطفاً همین‌جا دراز بکش."

    ma "(Hazel...)"

    a "باشه، ممنون."

    scene 120

    ma "بگذار ببینم..."

    scene 121 with dissolve
    pause

    scene 122 with dissolve

    ma "(...)"

    scene 123 with hpunch

    a "دکتر، همه‌چیز خوب است؟ مشکلی هست؟"

    ma "نه! نه. همه‌چیز خوب است."

    scene 124

    ma "(تمرکز کن، می خا.)"

    menu:
        "دستش مانع می‌شود."

        "دستش را کنار بگذار":
            scene 125 with dissolve

            ma "فقط دارم این را کنار می‌زنم، خوب؟"

            a "حتماً، دکتر."

        "ازش بخواه دستش را کنار بگذارد":
            scene 126 with dissolve

            ma "لطفاً دستتان را کنار بگذارید."

            a "بله، دکتر."

    scene 127 with dissolve

    ma "(الان نه. خودت را جمع و جور کن.)"

    scene 128
    pause

    scene 129 with dissolve

    ma "(یک چیز دیگر برای بررسی مانده.)"

    menu:
        "چطور باید به او بگوید؟"

        "رسمی":
            $ may_flirted_aiyden = False
            $ may_acted_shy_aiyden = False

            scene 130 with dissolve

            ma "حالا دارم اندام تناسلی‌تان را معاینه می‌کنم. اگر جایی درد داشت به من بگویید."

            a "باشه."

        "مختصر باشد":
            $ may_flirted_aiyden = False
            $ may_acted_shy_aiyden = False

            scene 130 with dissolve

            ma "بخش آخر. آماده‌ای؟"

            a "آماده‌ام."

        "شوخی عاشقانه":
            $ may_flirted_aiyden = True
            $ may_acted_shy_aiyden = False

            scene 130 with dissolve

            ma "حالا بخش حساس‌ترش. موافقی؟"

            a "اِ... باشه، دکتر."

        "شرمگینانه":
            $ may_flirted_aiyden = False
            $ may_acted_shy_aiyden = True

            scene 130 with dissolve

            ma "من... حالا دارم آن را بررسی می‌کنم. اگر اشکالی ندارد."

            a "هر کاری لازم است انجام بده، دکتر."

    scene 131 with dissolve

    ma "(از بیرون، چیزی آشکارا غیرطبیعی نیست.)"

    menu:
        "از نزدیک‌تر نگاه کنیم؟"

        "بله":
            $ may_looked_closer_aiyden = True
            scene 132 with dissolve

            ma "(...)"

            scene 133 with dissolve

            ma "(این... اندازهٔ طبیعی ندارد.)"

            a "دکتر، حالتان خوب است؟"

            ma "طبیعی نیست!"

            a "چطور؟"

            scene 134 with hpunch

            ma "وای!"

            scene 135

            ma "ب-ببخشید! منظوری چیزی هم نیست. یعنی طبیعی است. از بیرون. هیچ غیرطبیعی دیده نمی‌شود."

            scene 136 with hpunch

            "*پاف!*"

            h "*زمزمه* خدایا..."

            ma "همه‌چیز خوب به نظر می‌رسد. هنوز چند سؤال دارم؛ دوست دارم برای مراجعهٔ پیگیری دوباره برگردید."

            a "ممنون، دکتر."

        "خیر":
            $ may_looked_closer_aiyden = False
            scene 136 with dissolve

            ma "همه‌چیز خوب به نظر می‌رسد. هنوز چند سؤال دارم؛ دوست دارم برای مراجعهٔ پیگیری دوباره برگردید."

            a "ممنون، دکتر."

    scene black with dissolve
    pause 1.0

    scene 137 with dissolve
    pause

    scene 138 with dissolve

    h "هی هی هی... دکتر خا. آن را دیدی؟"

    h "ماشین گران‌قیمت و بزرگی که سوخت ندارد. این‌همه ول‌ش‌کردن خانه واقعاً اسراف است."

    h "تظاهر هم نکن. چشم‌هایت را دیدم."

    scene 139

    h "فقط قبول کن که خوش‌ات آمده."

    scene 140

    ma "هیزل. این حرفه‌ای نیست."

    scene 139

    h "بفرما. قبولش کن."

    menu:
        "اعتراف می‌کند؟"

        "اعتراف کن":
            $ may_admitted_to_hazel = True
            scene 141

            ma "باشه. واقعاً... به‌یادماندنی بود."

            ma "او هنوز بیمار من است. و من قصد ازدواج دارم."

            h "دیدی؟ خیلی هم سخت نبود."

            ma "هیزل."

            h "بله، بله، دارم می‌روم."

        "انکار کن":
            $ may_admitted_to_hazel = False

            ma "برو کارت را انجام بده، هیزل."

            ma "او هنوز بیمار من است. و قرار است ازدواج کنم."

            h "بله، خانم دکتر."

            ma "(آشوبگر.)"

    jump Office_EP1


label Office_EP1:

    scene black with dissolve
    pause 0.5

    scene 142 with dissolve

    ma "می‌خواستید مرا ببینید، آقای اسمیت؟"

    r "دکتر خا. بیایید تو. بنشینید."

    scene 143 with hpunch

    r "روی آن صندلی نه!"

    r "منظورم این است که... نور خورشید مستقیماً از آن پنجره می‌تابد. روی آن یکی بنشینید."

    ma "(خُب... عجیبی بود. البته رئیس‌ها همیشه کمی عجیب‌اند.)"

    scene 144

    pause

    scene 145

    r "اوضاع چطور است؟"

    ma "پُرکار، اما خوب."

    scene 146

    r "خوب."

    r "برای شما یک فرصت دارم."

    ma "چه نوع فرصتی؟"

    scene 152

    r "هِم..."

    scene 153 with hpunch

    ma "آقای اسمیت؟ حالتان خوب است؟"

    scene 152 with dissolve

    r "خوبم. حال‌ام خوب است. قهوه بد بود. کجا بودم؟"

    scene 151 with dissolve

    r "بیمارستان دچار فشار مالی است."

    r "آمار ما دارد به سمت اشتباه پیش می‌رود و هیئت مدیره نگران شده است."

    scene 146

    ma "متأسفم که این را می‌شنوم."

    ma "اگر کار قانونی‌ای باشد که بتوانم برای کمک انجام دهم، قطعاً انجامش می‌دهم."

    scene 151

    r "برای همین شما را صدا زدم."

    r "به پزشکانی نیاز دارم که بتوانم به آن‌ها اعتماد کنم."

    r "پزشکانی که بفهمند گاهی برای بقایمان لازم است... انعطاف داشته باشیم."

    ma "انعطاف؟"

    r "تازه خانه‌ای خریده‌اید. ماشین."

    r "خرج خانواده را می‌دهید و شنیده‌ام می‌خواهید ازدواج کنید."

    r "این‌ها ارزان نیستند."

    ma "دقیقاً چه پیشنهادی به من می‌دهید؟"

    r "پنج برابر حقوق فعلیتان."

    ma "در مقابل چه؟"

    r "اصلاح پرونده‌ها."

    ma "اصلاح؟"

    r "تشخیص‌ها. اقدامات درمانی. کدهای صورتحساب."

    r "شرکت‌های بیمه با محروم کردن مردم از درمان ثروت می‌اندوزند."

    r "این را جبران‌کردن کفه‌های ترازو بدانید."

    scene 147

    ma "از من می‌خواهید پرونده‌های پزشکی را جعل کنم."

    scene 151

    r "از شما می‌خواهم به بقای این بیمارستان کمک کنید."

    scene 147

    ma "با ارتکاب کلاهبرداری بیمه‌ای؟"

    r "هر نامی که می‌خواهی بهش بده تا راحت بخوابی."

    ma "نه."

    scene 148 with dissolve

    r "حسابش را هم با آن پول نکردی."

    ma "به جواز پزشکی‌ام فکر کردم."

    ma "و به بیمارانم."

    r "پزشکان دیگر وضعیت را درک می‌کنند."

    ma "پس با آن‌ها صحبت کنید."

    scene 151

    r "ماهر هستی، دکتر خا."

    r "اما مهارت تنها چیزی نیست که در جایی مثل این تعیین می‌کند چه کسی باقی می‌ماند."

    r "وفاداری مهم است."

    ma "قانون هم مهم است."

    r "پزشکان زیادی منتظر یک فرصت هستند."

    r "دقت کن که واقعاً چقدر جایگاهت امن است."

    scene 149 with dissolve

    ma "این تهدید است؟"

    r "یک توصیه است."

    ma "پس کار ما اینجا تمام است."

    scene 150 with dissolve

    r "..."

    r "او نه گفت."

    un "..."

    r "نه. فعلاً کاری نکن."

    r "همه یک نقطهٔ ضعف دارند."

    # -------------------------------------------------------------------------
    # EVENING — MAY RETURNS HOME
    # -------------------------------------------------------------------------

    scene black with dissolve
    pause 0.5

    scene night_city with dissolve
    pause

    scene 154 with dissolve
    pause

    scene night_kha_house with dissolve

    ma "آمدم."

    scene 155 with dissolve

    o "خیلی خسته به نظر می‌رسی."

    o "روز بدی بود؟"

    menu:
        "به [oname] بگوییم در محل کار اتفاقی افتاده؟"

        "به او بگو":
            $ may_told_oliver_about_work = True

            ma "رئیسم برای انجام یک کار غیرقانونی، پول زیادی پیشنهاد داد."

            o "چی؟"

            ma "من نه گفتم."

            o "می..."

            ma "دلم نمی‌خواهد امشب وارد جزئیاتش شوم."

            o "باشه."

            o "ولی لازم نیست این بار را تنها حمل کنی."

            ma "می‌دانم."

        "فعلاً پیش خودت نگه دار":
            $ may_told_oliver_about_work = False

            ma "فقط روز پُرکاری بود."

            o "مطمئنی؟"

            ma "مطمئنم."

            ma "(امشب نه.)"


    scene 156 with dissolve

    ma "بیا اینجا."

    scene 157 with dissolve

    o "حالت بهتر شد؟"

    ma "اندکی."

    o "خوب. شام آماده است."

    ma "تو آشپزی کردی؟"

    mi "من نظارت کردم."

    o "او انتقاد می‌کرد."

    mi "یعنی همان کار."

    ma "هر دو شما را دوست دارم."

    mi "من هم شما را دوست دارم، مامان."

    scene black with dissolve
    pause 0.5

    scene 158 with dissolve
    pause

    scene 159
    pause

    scene 160
    pause

    scene 161
    pause

    scene 162

    ma "(بالاخره.)"

    ma "(پنج دقیقه آرامش.)"

    scene 163

    ma "(پنج برابر حقوق من...)"

    ma "(او دقیقاً می‌دانست کجا ضربه بزند.)"

    scene 165 with dissolve

    ma "(اقساط وام. بهبود مِی. و بیکاری [oname].)"

    ma "(با این حال پاسخ اشتباه گرفت.)"

    scene 166 with dissolve

    ma "(آنچه به آیدن گفتم برای خودم هم صدق می‌کند.)"

    ma "(گاهی یک دورهٔ تلخ از زندگی آنقدر طول می‌کشد که دائمی به نظر می‌رسد.)"

    ma "(اما نیست.)"

    jump MiKhaPOV2_EP1


label MiKhaPOV2_EP1:

    scene black with dissolve
    pause 0.5

    scene night_kha_house
    "{i}دیدگاه می خا{/i}"

    scene 167 with dissolve
    pause

    scene 168

    mi "*زمزمه* یادت باشد. هیچ حرفی نزن."

    o "این را نزدیک به هزار بار به من گفته‌ای."

    scene 169

    ma "شما دو نفر دارید در مورد چی زمزمه می‌کنید؟"

    mi "هیچی."

    ma "خیلی قانع‌کننده بود."

    o "او بی‌گناه است."

    mi "دیدی؟ شهادت شاهد."

    ma "او هم سی ثانیه دیگر مظنون می‌شود."

    ma "پس... تمام روز چه کار کردید؟"

    scene 170

    mi "چیزی جالب نه."

    mi "درسته، [oname]؟"

    o "درست است."

    jump flashback2_EP1


label flashback2_EP1:

    scene white with dissolve
    pause 0.4

    scene 101 with dissolve

    "{i}اوایل همان روز{/i}"

    scene 197

    mi "رفته."

    mi "برای مأموریت مخفی‌مون آماده‌ای؟"

    o "یه دقیقه دیگه میام."

    mi "دیالوگ‌هات رو حفظ کردی، نه؟"

    o "دلم رو شکستی."

    mi "یعنی نه."

    scene 198

    mi "(هر وقت می‌خا تا دیروقت سر کار می‌مونه، [oname] کمکم می‌کنه تمرین کنم.)"

    mi "(از همه پنهونش کردیم، چون نمی‌خوام مامان قبل از آماده‌شدنم نگران آزمون بازیگریم بشه.)"

    scene 199 with dissolve

    mi "(سه ماه در آمریکا.)"

    mi "(خانه‌ای تازه. زندگی‌ای تازه. هر صبح چهره‌ای تازه در آینه.)"

    scene 201 with dissolve
    pause

    scene 202

    mi "(می‌خا سال‌ها پیش اولین فوت‌وفن‌های آرایش رو بهم یاد داد.)"

    scene 203 with dissolve

    mi "(آخرش توی این کار از خودش هم بهتر شدم. بهش نگو اینو گفتم.)"

    scene 204 with dissolve

    mi "(هر وقت می‌ترسیدم، یه جوری کاری می‌کرد دوباره خودم بشم.)"

    scene 205 with dissolve

    pause

    # -------------------------------------------------------------------------
    # REPLACEMENT FLASHBACK
    # -------------------------------------------------------------------------

    scene 222 with flash

    mi "وقتی بزرگ شدم می‌خوام بازیگر بشم."

    ma "بازیگر؟"

    mi "یه بازیگر معروف."

    scene 223 with dissolve

    ma "تکون نخور."

    mi "چرا؟"

    ma "چون بازیگرا رژ لب رو روی گونه‌هاشون نمی‌مالن."

    mi "من این کارو نکردم!"

    ma "اتفاقاً کردی."

    scene 224 with dissolve

    mi "مسخره به نظر میام؟"

    ma "نه."

    mi "شبیه دخترا شدم؟"

    ma "تو خودِ می هستی."

    mi "این جوابم نیست."

    ma "تنها جوابی‌یه که اهمیت داره."

    scene 225 with dissolve

    mi "فکر می‌کنی یه روز می‌تونم به قشنگی تو بشم؟"

    ma "از منم قشنگ‌تر می‌شی."

    mi "دروغ‌گو."

    ma "شیطون بلا."

    scene 226

    pause

    p "می‌خا؟" with hpunch

    p "چرا در قفله؟"

    mi "وای نه..."

    ma "*آهسته* هی. چیزی نیست."

    scene 227 with dissolve

    ma "چون دخترا حریم خصوصی می‌خوان!"

    mi "*آهسته* عصبانی می‌شه."

    ma "*آهسته* بذار از دست من عصبانی بشه."

    scene white with dissolve
    pause 0.4

    # -------------------------------------------------------------------------
    # PRESENT — ACTING REHEARSAL
    # -------------------------------------------------------------------------

    scene 206 with dissolve

    mi "(همیشه همین کارو می‌کرد.)"

    mi "(خودش سپرم می‌شد تا من بتونم نفس بکشم.)"

    scene 207 with dissolve

    mi "(بعضی زخم‌ها زودتر از بقیه خوب می‌شن.)"

    scene 208
    pause

    scene 209 with dissolve

    mi "آماده‌ام!"

    mi "تو چی؟"

    scene 210

    o "وای، موهات رو دوست دارم."

    mi "موقتیه. عادت نکن."

    scene 211

    mi "(و اینم راز بزرگ ماست.)"

    mi "صحنه جدایی. برداشت هشتم."

    o "هشتم؟"

    mi "فکر می‌کنی تقصیر کیه؟"

    o "تقصیر فیلمنامه‌ست."

    mi "بازیگر آماده‌ست؟"

    o "آماده‌ام."

    mi "شروع!"

    scene 212

    mi "خواهش می‌کنم..."

    mi "این‌طوری تنهام نذار."

    scene 213

    mi "گفتی با هم از پس هر چیزی برمیایم."

    mi "همه‌ش دروغ بود؟"

    o "بلا، متأسفم."

    o "تموم شد."

    scene 214

    mi "قول دادی که هیچ‌وقت—"

    o "من..."

    o "پف—"

    scene 215 with hpunch

    o "ببخشید!"

    mi "[oname]!"

    scene 216

    mi "قرار بود دل‌شکسته باشم!"

    o "می‌دونم."

    mi "پس این‌طوری نگام نکن انگار با چاقوی آشپزخونه تهدیدت کردم."

    o "دقیقاً همین‌طوری داری نگام می‌کنی."

    mi "دوباره."

    o "باشه، باشه. این بار جدی‌ام."

    mi "بهتره که باشی."

    scene black with dissolve
    pause 0.4

    scene 217

    mi "خواهش می‌کنم."

    scene 218 with dissolve

    mi "*هق‌هق*"

    scene 219

    mi "نمی‌دونم فردا صبح چطور از خواب بیدار بشم و وانمود کنم هیچ‌کدوم از اینا برام مهم نبوده."

    mi "اما اگه واقعاً می‌خوای بری..."

    mi "التماست نمی‌کنم جایی بمونی که نمی‌خوای باشی."

    mi "فقط امیدوارم خوشحال باشی."

    o "کات."

    scene 220

    mi "خب؟"

    o "..."

    mi "سکوت خوبه یا افتضاح؟"

    o "سکوت خوبیه."

    o "می، واقعاً خیلی خوب بود."

    scene 221

    mi "آزمون بازیگری داره نزدیک می‌شه."

    mi "مدام به خودم می‌گم آماده‌ام، بعد یادم میاد این حرفه چقدر می‌تونه سخت باشه."

    mi "به‌خصوص برای یه زن ترنس."

    o "پس نرو اونجا و ازشون نخواه باهات راه بیان."

    mi "چی؟"

    o "کاری کن که تو رو به خاطر بسپارن."

    mi "..."

    o "تو خوبی."

    o "قبل از اینکه از بقیه انتظار داشته باشی، خودت اینو باور کن."

    mi "از کی تا حالا این‌قدر عاقل شدی؟"

    o "حدود برداشت هفتم."

    mi "احمق."

    jump afterflashback2_EP1


label afterflashback2_EP1:

    scene white with dissolve
    pause 0.5

    scene 170
    "{i}اکنون{/i}"

    ma "خب... شما دوتا امروز تمام روز چی کار کردین؟"

    mi "هیچی که جالب باشه."

    o "مطلقاً هیچ‌کاری."

    ma "هردوتون دروغ‌گوهای افتضاحی هستین."

    scene 171

    ma "بوی غذای کبابی میاد؟"

    mi "شاید."

    ma "می."

    mi "باشه، آره."

    ma "حداقل بگو یه کمش رو نگه داشتین."

    scene 172

    ma "چی می‌بینیم؟"

    mi "یه فیلم ترسناک هست که همه مدام درباره‌ش حرف می‌زنن."

    ma "تو؟"

    ma "همون زنی که بعد از دیدن فیلم ترسناک حاضر نیست تنهایی تا آشپزخونه بره؟"

    mi "من دیگه بزرگ شدم."

    o "از کی؟"

    mi "کسی از تو نپرسید."

    scene 173
    pause

    scene 174 with dissolve
    pause

    scene 175 with dissolve

    mi "داره میاد."

    mi "می‌دونم داره میاد."

    scene 176

    mi "دیدی؟ می‌دونستم."

    o "فیلم‌های ترسناک آسیایی اصلاً رحم ندارن."

    menu:
        "دست [oname] رو بگیره؟"

        "دستش رو بگیر":
            $ mi_held_oliver_hand = True
            jump YesHoldOliverHand_EP1

        "نگیر":
            $ mi_held_oliver_hand = False
            jump NoHoldOliverHand_EP1


label YesHoldOliverHand_EP1:

    scene 177 with dissolve
    pause

    scene 178 with dissolve
    pause

    scene 179 with dissolve

    "هیچ‌کدوم چیزی نمی‌گن."

    "چند ثانیه در سکوت می‌گذره و می‌خا دستش رو توی دست او نگه می‌داره."

    scene 180
    pause

    scene 181 with hpunch

    mi "آه!"

    scene 182 with hpunch
    pause

    scene 183

    mi "*آهسته* رفت؟"

    scene 184 with dissolve

    o "..."

    mi "چرا می‌خندی؟"

    scene 185 with dissolve

    o "چون نزدیک بود بپری توی بغلم."

    scene 186 with dissolve

    mi "تو هم از جا پریدی!"

    scene 187 with dissolve

    ma "خوابم برد؟"

    scene 188 with hpunch

    mi "اوه..."

    mi "(دارم چی کار می‌کنم؟)"

    mi "(می‌خا ما رو دید؟)"

    o "خیلی خسته به نظر میای. می‌خوای تا طبقه بالا همراهیت کنم؟"

    ma "خوبم."

    ma "میرم بخوابم. خیلی دیر نخوابین."

    o "منم باهات میام."

    o "تو به تماشا ادامه بده، می."

    jump afterMovieChoice_EP1


label NoHoldOliverHand_EP1:

    scene 189 with dissolve

    mi "داره میاد."

    scene 180
    pause

    scene 181 with hpunch

    mi "آه!"

    scene 190 with dissolve

    mi "*آهسته* رفت؟"

    o "..."

    scene 191 with dissolve

    mi "چرا می‌خندی؟"

    scene 192 with dissolve

    o "چون حسابی ترسیدی."

    mi "تو هم از جا پریدی."

    scene 193 with hpunch

    ma "خوابم برد؟"

    mi "فقط یه دقیقه."

    o "خیلی خسته به نظر میای. می‌خوای تا طبقه بالا همراهیت کنم؟"

    ma "خوبم."

    ma "میرم بخوابم. خیلی دیر نخوابین."

    o "منم باهات میام."

    o "تو به تماشا ادامه بده، می."

    jump afterMovieChoice_EP1


label afterMovieChoice_EP1:

    scene 194 with dissolve

    mi "(عالی شد.)"

    mi "(حالا بعد از دیدن فیلم ترسناک، توی یه خونه بزرگ تنها موندم.)"

    mi "(چه برنامه‌ریزی فوق‌العاده‌ای، می‌خا.)"

    scene 195 with dissolve
    pause

    scene 196 with hpunch

    mi "مامان؟"

    mi "[oname]?"

    mi "وای خدای من..."

    mi "نه..."

    mi "نه، نه، نه..."
    
    #centered "{size=52}EPISODE 1 COMPLETE{/size}\n{size=32}SECOND CHANCES{/size}"

    jump episode2
