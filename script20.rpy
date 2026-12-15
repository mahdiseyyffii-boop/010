

# Character Definitions
define I = Character("[mcname]", color="#56a9de", who_outlines=[ (2, "#000000") ], what_color="#56a9de", what_outlines=[ (2, "#000000") ])
define E = Character("اِمی", color="#ba5cc8", who_outlines=[ (2, "#000000") ], what_color="#ba5cc8", what_outlines=[ (2, "#000000") ])
define S = Character("سالی", color="#d5bb2b", who_outlines=[ (2, "#000000") ], what_color="#d5bb2b", what_outlines=[ (2, "#000000") ])
define P = Character("مأمور پلیس", color="#de56b6", who_outlines=[ (2, "#000000") ], what_color="#de56b6", what_outlines=[ (2, "#000000") ])
define OH = Character("هیک پیر", color="#47aa94", who_outlines=[ (2, "#000000") ], what_color="#47aa94", what_outlines=[ (2, "#000000") ])
define MC = Character("مردک متل", color="#5cc88f", who_outlines=[ (2, "#000000") ], what_color="#5cc88f", what_outlines=[ (2, "#000000") ])
define TV = Character("تلویزیون", color="#FFFFFF", who_outlines=[ (2, "#000000") ], what_color="#FFFFFF", what_outlines=[ (2, "#000000") ])
define W = Character("پیشخدمت", color="#d5bb2b", who_outlines=[ (2, "#000000") ], what_color="#d5bb2b", what_outlines=[ (2, "#000000") ])


# Relationship Roles
define erole = Character("[erole]", color="#ba5cc8") # Emi's role to the mc
define emcrole = Character("[emcrole]", color="#5cb0c8") # The mcs role to Emi
define hrole = Character("[hrole]", color="#5cb0c8") # Hazels role to the mc and Emi
define mes = Character("", kind=centered, what_prefix='{cps=0}', what_suffix='{/cps}', what_size=40, what_outlines=[ (1, "#000000"), (2, "#000000", 2, 2) ])

# Music Tracking
define audio.song_one = "audio/music/song_one.mp3"
define audio.song_two = "audio/music/song_two.mp3"
define audio.song_three = "audio/music/song_three.mp3"
define audio.song_four = "audio/music/song_four.mp3"
define audio.song_five = "audio/music/song_five.mp3"
define audio.song_six = "audio/music/song_six.mp3"
define audio.song_seven = "audio/music/song_seven.mp3"
define audio.song_eight = "audio/music/song_eight.mp3"
define audio.song_nine = "audio/music/song_nine.mp3"
define audio.song_ten = "audio/music/song_ten.mp3"
define audio.song_eleven = "audio/music/song_eleven.mp3"

# Animation Video Tracking
image 044 = Movie(play="images/anims/044.webm", loop=True)
image 045 = Movie(play="images/anims/045.webm", loop=True)
image 071 = Movie(play="images/anims/071.webm", loop=True)
image 072 = Movie(play="images/anims/072.webm", loop=True)
image 075 = Movie(play="images/anims/075.webm", loop=True)
image 100 = Movie(play="images/anims/100.webm", loop=True)
image 101 = Movie(play="images/anims/101.webm", loop=True)
image 101a = Movie(play="images/anims/101a.webm", loop=True)
image 103 = Movie(play="images/anims/103.webm", loop=True)
image 104 = Movie(play="images/anims/104.webm", loop=True)
image 106 = Movie(play="images/anims/106.webm", loop=True)
image 111 = Movie(play="images/anims/111.webm", loop=True)
image 112 = Movie(play="images/anims/112.webm", loop=True)
image 134 = Movie(play="images/anims/134.webm", loop=True)
image 134a = Movie(play="images/anims/134a.webm", loop=True)
image 134b = Movie(play="images/anims/134b.webm", loop=True)
image 135 = Movie(play="images/anims/135.webm", loop=True)
image 135a = Movie(play="images/anims/135a.webm", loop=True)
image 135b = Movie(play="images/anims/135b.webm", loop=True)
image 139 = Movie(play="images/anims/139.webm", loop=True)
image 139a = Movie(play="images/anims/139a.webm", loop=True)
image 140 = Movie(play="images/anims/140.webm", loop=True)
image 140a = Movie(play="images/anims/140a.webm", loop=True)
image 200 = Movie(play="images/anims/200.webm", loop=True)
image 227 = Movie(play="images/anims/227.webm", loop=True)
image 228 = Movie(play="images/anims/228.webm", loop=True)
image 233 = Movie(play="images/anims/233.webm", loop=True)
image 234 = Movie(play="images/anims/234.webm", loop=True)
image 244 = Movie(play="images/anims/244.webm", loop=True)
image 245 = Movie(play="images/anims/245.webm", loop=True)
image 246 = Movie(play="images/anims/246.webm", loop=True)
image 247 = Movie(play="images/anims/247.webm", loop=True)


# Trackable Variables

define fitting_peek = 0
define pyjamas_one = 0
define pyjamas_two = 0
define pyjamas_three = 0
define spy_correct = 0
define store_handjob = 0
define first_anal = 0
define sleep_blowjob = 0
define waitress_li = 0
define waitress_fun = 0
define emi_no_cum = 0
define nudist = 0

# Slash Screen
image cell_intro = Movie(play="cell_intro.webm", loop=False)

label splashscreen:

    scene black
    with Pause(0.5)

    scene cell_intro with dissolve
    $ renpy.pause(9)

    scene black with dissolve
    $ renpy.pause(0.5)

    scene splash with fade
    with Pause(2.0)

    scene black with fade
    with Pause(0.5)

    return

# Game Start

label start:
    $ fitting_peek = 0
    $ pyjamas_one = 0
    $ pyjamas_two = 0
    $ pyjamas_three = 0
    $ spy_correct = 0
    $ store_handjob = 0
    $ first_anal = 0
    $ sleep_blowjob = 0
    $ waitress_li = 0
    $ waitress_fun = 0
    $ emi_no_cum = 0
    $ nudist = 0

    stop music fadeout 1.0
    scene black with dissolve
    $ renpy.pause(2)

    "یادداشت سازنده: پیش از شروع، می‌خواستم کوتاه به مشکلی که با بعضی از انیمیشن‌ها داشتم اشاره کنم."
    "یادداشت سازنده: به‌خاطر کمبود وقت مجبور شدم چندتایی را حذف کنم."
    "یادداشت سازنده: تعدادشان زیاد نیست؛ هنوز بیش از ۳۰ انیمیشن در بازی هست و فکر می‌کنم در مجموع فقط ۲ تا حذف شده."
    "یادداشت سازنده: البته نبودشان کمی به چشم می‌آید و مطمئنم متوجه‌شان می‌شوید؛ برای همین این پیام کوتاه را گذاشتم."
    "یادتان باشد وقتی بازی منتشر شد و کمی وقت اضافه پیدا کردم، قصد دارم آن انیمیشن‌ها را با به‌روزرسانی برگردانم."
    "مشکل بزرگی نیست، اما بااین‌حال می‌خواستم به آن اشاره کنم."
    "همین بود؛ حالا می‌گذارم به کار خودتان برسید. ممنون که اِمی: راهی طولانی تا خانه را دانلود کردید و بازی می‌کنید."

    $ mcname = renpy.input("دوست دارید چه صدایتان کنم؟ اگر چیزی ننویسید، جیمی!")
    $ mcname = mcname.strip()
    if mcname == "":
        $ mcname="جیمی"

    scene emi_role with dissolve # It'll now show the Emi role screen.

    $ erole = renpy.input("او چه نسبتی با شما دارد؟ اگر چیزی ننویسید، دوست دوران کودکی!")
    $ erole = erole.strip()
    if erole == "":
        $ erole="دوست دوران کودکی"

    $ emcrole = renpy.input("شما چه نسبتی با او دارید؟ اگر چیزی ننویسید، دوست دوران کودکی!")
    $ emcrole = emcrole.strip()
    if emcrole == "":
        $ emcrole="دوست دوران کودکی"

    scene hazel_name with dissolve # It'll now show the Hazel naming screen.

    $ hrole = renpy.input("او چه نسبتی با شما دارد؟ اگر چیزی ننویسید، صاحبخانه!")
    $ hrole = hrole.strip()
    if hrole == "":
        $ hrole="صاحبخانه"

    scene black with dissolve
    $ renpy.pause(2)

    $achievement.grant("welcome")
    init:
        $achievement.register("welcome")
        $achievement.sync()
    $achievement.sync()

    play music song_one
    scene 001 with dissolve # It'll now show the mc and Emi sitting at the kitchen table having breakfast, Emi looking down at her food.
    I "خوبی؟ تمام صبح ساکت بودی."
    E "آره، خوبم."
    I "مطمئنی؟ می‌دونی می‌تونی دربارهٔ هر چیزی باهام حرف بزنی، نه؟"
    E "*آه*"

    scene 002 with dissolve # Same as above but Emi is looking at the mc a little sad.
    E "نمی‌تونم به [hrole] فکر نکنم."
    E "چهارده ساعته که جواب تماس‌ها و پیام‌هام رو نمی‌ده."
    I "مطمئنم چیزی نیست، فقط به کمی وقت نیاز داره تا باهاش کنار بیاد."
    E "اما اگه نتونه باهاش کنار بیاد چی؟ اگه دیگه نخواهد باهامون حرف بزنه چی؟ نمی‌خوام [hrole]م رو از دست بدم!"
    I "از دستش نمی‌دی؛ می‌دونی [hrole] گاهی چقدر... ماجراجوئه؛ می‌فهمه چرا این کار رو کردیم."

    scene 003 with dissolve # Same as above but Emi is looking off to the side.
    E "می‌خوام برم ببینمش."
    I "چی؟ نه، فکر خیلی بدیه!"

    scene 004 with dissolve # Same as 002 but a little different
    E "اگه فقط باهاش حرف بزنم و توضیح بدم چرا این کار رو کردیم، می‌دونم درکمون می‌کنه."
    I "اگه اشکالی نداره، ترجیح می‌دم بیضه‌هام سر جاشون بمونن."
    E "اون‌قدرها هم بدجنس نیست؛ ولی اگه این‌قدر ترسویی، تنهایی می‌رم می‌بینمش."
    I "ای بابا، این دیگه نامردیه."

    scene 005 with dissolve # Same as above but she has a smile.
    E "*خنده* می‌دونی که فقط دارم سربه‌سرت می‌ذارم."
    E "بااین‌حال باهام میای؟ که هم تنها رانندگی نکنم و هم لازم نباشه تو بیای ببینیش."
    I "*آه* البته، یادم رفته بود از پرواز می‌ترسی."
    E "خب؟ باهام میای؟"
    I "حتماً، اگه نیام که [emcrole] خوبی نیستم."

    scene 006 with dissolve # Same as above but she has a bigger smile
    E "ممنون [mcname]."
    E "راستی، این یعنی دوست‌پسر خوبی هم هستی."
    I "اوه؟"
    E "هوم، و سعی می‌کنم کاری کنم این سفر تا جایی که می‌شه بهت خوش بگذره."
    I "هِه، کی راه می‌افتیم؟"

    stop music fadeout 3.0

    scene black with dissolve
    $ renpy.pause(2)

    $achievement.grant("leaving")
    init:
        $achievement.register("leaving")
        $achievement.sync()
    $achievement.sync()

    scene 007 with dissolve # It'll now show the mc and Emi loading the back back of the truck with a suitcase
    I "واقعاً به یه چمدون پُر نیاز داری؟"
    play music song_two
    E "معلومه، قرار نیست فقط چند ساعتی اونجا بمونیم و بعد برگردیم خونه، مگه نه؟"
    I "فکر کنم حق با توئه؛ بالاخره دو روز رانندگی در پیش داریم."
    I "مطمئنی می‌خوای این کار رو بکنی؟ هنوز برای عوض کردن نظرت دیر نشده."
    E "کاملاً مطمئنم. [hrole!c] مثل یه توله‌سگه."
    E "گاهی عصبانی می‌شه، ولی گازش خیلی خفیفه."
    E "می‌دونم اگه فقط ببینمش، می‌تونم باهاش حرف بزنم و راضیش کنم."
    play sound "audio/emi_relief.mp3"

    scene 008 with dissolve # It'll now show the mc looking at Emi who is smiling at him.
    I "بهش نگو منم اینجام."
    I "اگه پرسید، فقط بگو تنهایی اومدی. اصلاً نمی‌دونم چرا منو هم کشوندی اینجا؛ خودت می‌تونستی تنهایی بیای."
    E "که تنها توی متل‌های ارزون بمونم؟ معلوم نیست چه بلایی سرم بیاد یا دست چه آدمی بیفتم."
    E "جاده جای امنی برای تنها بودن یه خانم نیست."

    scene 009 with dissolve # Same as above but she looks a little cross
    E "تو [emcrole] من هم هستی؛ باید بخوای ازم محافظت کنی."
    E "یا شاید اصلاً دوستم نداری."
    I "خودت می‌دونی این‌طور نیست؛ فقط نمی‌خوام دو روز توی این گرما توی ماشین باشم!"
    E "خب، همون‌طور که قبلاً گفتم..."

    scene 010 with dissolve # It'll now show Emi close to his ear.
    E "{size=-6}کاری می‌کنم این سفر برات بیارزه!{/size}"
    I "*قورت دادن آب دهان*"
    I "بـ... بجنب، داریم روشنایی روز رو از دست می‌دیم!"
    stop music fadeout 3.0

    scene black with dissolve
    play sound "audio/car_start_drive.mp3"
    $ renpy.pause(6)

    scene 011 with dissolve # It'll now show them driving through the town, the mc looking at Emi who is looking out of the window.
    E "فکر کنم قبل از اینکه راه بیفتیم، بهتره یه توقف کوتاه داشته باشیم."
    play music song_three
    I "برای چی؟"
    E "مدت زیادی توی راهیم و باید وسایل لازم رو تهیه کنیم."
    E "خوراکی، نوشیدنی، و کی می‌دونه چی‌های دیگه؟"
    I "هوم، حرفت منطقیه."

    scene 012 with dissolve # It'll now show emi looking at the mc with a slight look of disgust
    E "احتمالاً باید توی چندتا متل ارزون بمونیم و شاید هیچ فروشگاه خوراکی‌ای هم نزدیکشون نباشه."
    E "تازه احتمالاً تخت‌هاشون هم چندش‌آوره."
    E "آهان! تا اینجاییم، بهتره یه دست رختخواب تمیز هم بخریم!"
    I "فکر خوبیه."
    E "نمی‌خوام توی یه تخت کثیف بخوابم، اه!"

    scene 013 with dissolve # Same as above but she has a look of realization.
    E "راستی، باید چندتا لباس خواب هم بخرم."
    I "برای چی؟ تو که لخت می‌خوابی."
    E "آره، توی خونهٔ خودم. قرار نیست توی یه متل عجیب کنار جاده لخت بخوابم."
    I "حرفت منطقیه."

    scene 014 with dissolve # It'll now show Emi sitting up a little as she looks forward and points out of the front window.
    E "راننده، به‌سمت فروشگاه لباس!"
    I "چشم، بانو!"

    scene black with dissolve
    $ renpy.pause(2)

    scene 015 with dissolve # It'll now show the mc and Emi entering a clothing store ( https://www.daz3d.com/hang-it-up-storefront-and-storefront-fillers )
    I "*آه* حتی توی سفر جاده‌ای هم یه‌جوری منو می‌کشونن خرید لباس."
    E "ساکت باش!"
    E "زیاد طول نمی‌کشه؛ فقط باید چند دست لباس خواب پرو کنم، بعدش می‌تونیم بریم."
    E "حداکثر دو دقیقه!"
    E "اگه پسر خوبی باشی، شاید یه پاداش کوچولو هم بهت بدم."
    I "اوه؟ اون پاداش کوچولو چی می‌تونه باشه؟"

    scene 016 with dissolve # It'll now show Emi standing in front of the mc with a smile.
    E "خودت می‌فهمی."
    E "برو اتاق‌های پرو، یه دقیقهٔ دیگه میام پیشت."
    I "منتظرت می‌مونم."

    scene black with dissolve
    $ renpy.pause(1)

    "۱۵ دقیقه بعد."

    scene 017 with dissolve # It'll now show the mc sitting on a bench outside the fitting rooms looking bored.
    I "{i}( می‌دونستم زود کارش تموم نمی‌شه. ){/i}"
    I "{i}( دو دقیقه به یه ورم! انگار ساعت‌هاست اینجا نشستم! ){/i}"

    scene 018 with dissolve # It'll now show a woman walking past holding some clothes.
    play sound "audio/high_heels.mp3"
    I "{i}( اوه... ){/i}"

    scene 019 with dissolve # It'll now show the woman looking at the mc.
    $ renpy.pause(2)

    scene 020 with dissolve # Same as above but she is now right in front of the mc and is smiling.
    $ renpy.pause(2)

    scene 021 with dissolve # Same as above but she is going into a fitting room.
    I "{i}( به‌نظر آدم خوبی میاد. ){/i}"

    scene 022 with dissolve # Same as above but she is now inside the fitting room and has left the curtain open a little.
    I "{i}( هوم، انگار پرده رو یه‌کم باز گذاشته. ){/i}"

    menu:
        "یه نگاه کوچولو بنداز.":
            $ fitting_peek += 1
            $achievement.grant("little_peek")
            init:
                $achievement.register("little_peek")
                $achievement.sync()
            $achievement.sync()
            scene 023 with dissolve # It'll now show the mc up and moved closer to the fitting room she is in.
            I "{i}( یه نگاه کوچولو که اشکالی نداره، مگه نه؟ ){/i}"
            I "{i}( تا وقتی کسی منو نبینه، مشکلی پیش نمیاد. ){/i}"

            scene 024 with dissolve # It'll now show the mc looking into her fitting room where she will be in her bra/panties with her back to the mc.
            I "{i}( لعنتی، چه باسنی! به پای اِمی نمی‌رسه، ولی بازم محشره! ){/i}"

            scene 025 with dissolve # Same as above but she has her hands behind her back like she is taking off her bra.
            I "{i}( آره، درش بیار! اون خوشگلا رو نشونم بده! ){/i}"

            scene 026 with dissolve # It'll now show a 3rd person shot of Emi behind the mc looking where he is looking.
            E "{size=-3}داری به چی نگاه می‌کنی؟{/size}"

            scene 027 with hpunch # It'll now show the mc pov looking at Emi who is still looking into the fitting room.
            I "{size=-3}لعنتی، اِمی، زهره‌ترکم کردی!{/size}"
            E "{size=-3}وای، داشتی اون زن بیچاره رو دید می‌زدی؟{/size}"
            I "{size=-3}مـ... نه!{/size}"
            E "{size=-3}بهم دروغ نگو [mcname]!{/size}"
            I "{size=-3}لعنتی، ببخشید؛ نمی‌دونم چی شد که این کار رو کردم! اومد تو، بهم لبخند زد و بعد پرده رو یه‌کم باز گذاشت. واقعاً معذرت می‌خوام.{/size}"

            scene 028 with dissolve # Same as above but she is looking at him sly
            E "{size=-3}هوم، هر زنی که بهت لبخند بزنه رو آزار جنسی می‌دی؟{/size}"
            I "{size=-3}چی؟ فکر کنم داری زیادی بزرگش می‌کنی.{/size}"
            E "{size=-3}مطمئن نیستم؛ داری با نگاهت بدنش رو مورد تعرض قرار می‌دی.{/size}"
            E "{size=-3}از همون روز اولی که برگشتم فهمیدم منحرفی؛ آلتت رو به باسن من که فکر می‌کردی خوابم مالیدی!{/size}"
            E "{size=-3}البته خواب نبودم. امیدوار بودم ادامه‌اش بدی، اما دست کشیدی.{/size}"
            E "{size=-3}هیچ‌وقت این‌قدر تحریک نشده بودم!{/size}"
            I "{size=-3}مـ... واقعاً؟{/size}"

            scene 029 with dissolve # Same as above but she has a little smile.
            E "{size=-3}*خنده* چقدر زود گولت می‌زنم.{/size}"
            E "{size=-3}حالا بیا بریم، قبل از اینکه اون دختر بیچاره داد بزنه بهش تعرض شده!{/size}"

        "منتظر اِمی بمون.":
            I "{i}( ارزش دردسرش رو نداره؛ همین‌جا منتظر اِمی می‌مونم. ){/i}"

            scene black with dissolve
            $ renpy.pause(2)

            scene 031 with dissolve # Same as 17 but Emi is in front of him smiling.
            E "آماده‌ای منو با لباس خواب ببینی؟"
            I "چرا این‌قدر طول کشید؟ دو ساعت پیش گفتی دو دقیقه دیگه!"
            E "اوه، اغراق نکن، نهایتاً پنج دقیقه شد."
            E "حالا بیا، نظرت رو دربارهٔ اینا می‌خوام!"

    scene black with dissolve
    $ renpy.pause(1)

    "اِمی به اتاق پرو می‌رود و پرده را پشت سرش می‌بندد."
    "طولی نمی‌کشد که با لباس خوابی کوتاه تا بالای ران بیرون می‌آید."

    scene 032 with dissolve # It'll now show Emi with the curtain for the fitting room open ( she is inside still )
    E "نظرت دربارهٔ این چیه؟"
    I "قشنگه."
    E "همین؟ فقط قشنگه؟"
    I "اِم، آره؟"

    scene 033 with dissolve # She'll now turn around showing her back.
    E "فکر نمی‌کنی زیادی کوتاهه؟"
    I "برای خوابیدن که نه."
    I "قرار نیست کس دیگه‌ای تو رو باهاش ببینه."
    E "درسته، فقط نمی‌خوام اگه هوا سرد شد، باد ازم رد بشه."
    E "اینجا صبر کن؛ بذار یکی دیگه رو امتحان کنم."

    scene black with dissolve
    $ renpy.pause(1)

    "پرده بسته می‌شود و صدای خش‌خش پارچه در اتاق کوچک می‌پیچد."
    "خیلی زود دوباره پرده را باز می‌کند."

    scene 034 with dissolve # Same as 32 but she is wearing the second pyjamas ( not the shoes ) and standing a little different.
    E "نظرت چیه؟"
    I "وای لعنتی، سینه‌هات توی این لباس محشر شدن!"
    E "*تسک* ممنون."
    I "البته فکر نکنم مشکل وزش باد داشته باشی."
    I "شاید سینه‌هات یه‌کم سردشون بشه، ولی من گرمشون می‌کنم."
    E "*خنده* مطمئنم که می‌کنی."

    scene 035 with dissolve #Same as 033 but a little different
    E "از پشت چطور؟ باسنم خوب به‌نظر میاد؟"
    I "هوم، عالیه عزیزم!"
    E "خوشحالم که خوشت اومده."
    I "نکنه اتفاقی شورت نپوشیدی؟"
    E "از کجا فهمیدی؟"
    I "یه حدسی زدم."
    E "یکی دیگه هم مونده امتحان کنم، ولی مطمئن نیستم دوستش داشته باشم؛ ببینیم چی می‌شه."

    scene black with dissolve
    $ renpy.pause(1)

    "پرده دوباره بسته می‌شود و صدای درآوردن و جابه‌جا کردن لباس‌ها دوباره به گوش می‌رسد."
    "مثل دفعهٔ قبل، پرده باز می‌شود و اِمی درست وسط قاب ظاهر می‌شود."

    scene 036 with dissolve # Same as 34 but she is standing a little different.
    I "وای، چرا این یکی رو دوست نداری؟"
    E "فکر نکنم شب‌ها گرمم نگه داره."
    I "هِه، من برای همین کارم."
    E "درسته، ولی نمی‌تونی همهٔ وجودم رو بغل کنی تا گرم بمونم."
    I "انگار داری منو به چالش می‌کشی."
    E "هوم، فکر کنم یه مشکل دیگه هم هست."
    I "چی؟"
    E "خب..."

    scene 037 with dissolve # Same as above but she is stretching her arms into the air and her boobs are out.
    E "این تاپ خیلی خوب سینه‌هام رو نمی‌پوشونه."
    I "وای... خدای... من!"
    I "می‌فهمم چرا ممکنه مشکل‌ساز بشه."

    scene 038 with dissolve # It'll now show the woman that the mc was or wasn't spying on walking past and looking at Emi.
    $ renpy.pause(2)

    scene 039 with dissolve # Same as above but the woman has gone and Emi is shocked looking towards where she walks.
    $ renpy.pause(2)

    scene 040 with hpunch # Same as 36 but Emi is shocked and the mc is a little closer.
    E "وای خدای من، مستقیم بهم نگاه کرد!"
    E "حتی لبخند هم زد، یکم معذب شدم."
    I "خوبی؟"
    E "آره، راستش یکم هیجان‌انگیز بود!"
    I "جدی؟"
    E "آره، قلبم تندتند می‌زنه!"
    E "بیا، خودت حس کن."

    scene 041 with dissolve # It'll now show the mc with his hand on her chest as she looks up at him.
    I "وای، واقعاً همین‌طوره."
    E "آره، حسابی هم تحریکم کرد!"
    I "*خنده کوتاه*"
    E "جدی می‌گم، اِم... شاید دلت بخواد یکم خوش بگذرونیم؟"
    I "می‌دونی که خیلی دوست دارم، ولی وقت نداریم و اینجا هم جای عمومیه."
    E "خواهش می‌کنم، فقط یه دست‌مالی کوچولو؟"
    menu:
        "قبول می‌کنم.":
            $ store_handjob += 1
            $achievement.grant("fitting_fun")
            init:
                $achievement.register("fitting_fun")
                $achievement.sync()
            $achievement.sync()
            I "فکر کنم یکم خوش‌گذرونی ضرری نداشته باشه."
            E "آخ جون! زود باش، شلوارت رو دربیار!"

            scene black with dissolve
            $ renpy.pause(1)

            scene 043 with dissolve # It'll now show Emi on her knees with the mcs dick in her hand.
            E "وای، همین الان هم سفت شدی!"
            I "کنار تو سفت نشدن کار سختیه."
            E "*خنده ریز*"

            scene 044 with dissolve # Animation - Same as above but it's an animation
            play sound "audio/sexfx/Male_BreatheHeavy.mp3" loop
            I "ممم."
            E "خوشت میاد؟ دوست داری [erole] اون آلت گنده‌ات رو نوازش کنه؟"
            I "ممم، آره لعنتی!"
            E "اوه، چه پسر شیطونی هستی."

            scene 045 with dissolve # Animation - Same as above but different angle.
            I "آه!"
            E "انگار داری نزدیک می‌شی."
            I "دیگه چیزی نمونده!"
            E "ممم، طاقت ندارم، بیا [emcrole]، روی صورت [erole] ارضا شو!"
            I "لعنتی، دیگه نمی‌تونم نگهش دارم؛ دارم میام!"
            stop sound

            scene 046 with hpunch # It'll now show the mc cumming but Emi has moved out of the way and he is cumming on the wall next to her.
            play sound "audio/sexfx/Male_groan4.mp3"
            I "آآه!"

            scene 046 with hpunch # Reuse
            play sound "audio/sexfx/Male_groan3.mp3"
            I "هِننگ!"

            scene 047 with dissolve # It'll now show Emi looking at the cum on the wall next to her.
            I "*نفس‌نفس‌زنان* چرا جاخالی دادی؟ فکر کردم می‌خوای روی صورتت ارضا بشم."
            E "هیچ‌چیزی رو بیشتر از این نمی‌خواستم، ولی یادت نره اینجا جای عمومیه و پاک کردن منی هم کار آسونی نیست."
            I "هوم، حق با توئه."
            E "آره، تصور کن با صورتی کثیف از منی توی مرکز خرید بچرخم!"
            E "..."
            E "راستش یکم هم تحریک‌کننده‌ست."
            I "خب، فکر کنم به اندازه کافی بازی کردیم؛ داری شبیه آدم‌های نمایش‌طلب می‌شی."
            E "هوم، شاید دارم یکی از همونا می‌شم..."
            E "ولی راست می‌گی، بهتره از اینجا بریم."
            E "قبل از رفتن، کدوم دست لباس خواب رو بیشتر پسندیدی؟"

            call screen pyjama_selector

        "رد می‌کنم!":
            scene 042 with dissolve # Same as above but the mc steps back a little and Emi is a little sad.
            I "فکر نمی‌کنم این کار توی یه جای عمومی ایده خوبی باشه."
            E "اَه، اصلاً اهل حال نیستی!"
            E "*آه* خب، کدوم دست لباس خواب رو بیشتر پسندیدی؟"

            call screen pyjama_selector

label pyjama_selector_one:
    if store_handjob == 1:
        scene 047 with dissolve # Same as 36 but she is smiling.
        E "فکر کنم انتخاب خوبی کردی!"
        $ pyjamas_one += 1
        jump start2
    else:
        scene 048 with dissolve # Same as 36 but she is smiling.
        E "فکر کنم انتخاب خوبی کردی!"
        $ pyjamas_one += 1
        jump start2

label pyjama_selector_two:
    if store_handjob == 1:
        scene 047 with dissolve # Same as 36 but she is smiling.
        E "فکر کنم انتخاب خوبی کردی!"
        $ pyjamas_two += 1
        jump start2
    else:
        scene 048 with dissolve # Same as 36 but she is smiling.
        E "فکر کنم انتخاب خوبی کردی!"
        $ pyjamas_two += 1
        jump start2

label pyjama_selector_three:
    if store_handjob == 1:
        scene 047 with dissolve # Same as 36 but she is smiling.
        E "فکر کنم انتخاب خوبی کردی!"
        $ pyjamas_three += 1
        jump start2
    else:
        scene 048 with dissolve # Same as 36 but she is smiling.
        E "فکر کنم انتخاب خوبی کردی!"
        $ pyjamas_three += 1
        jump start2

label start2:

    scene black with dissolve
    $ renpy.pause(1)

    "امی به اتاق پرو برمی‌گردد تا لباس‌های قبلی‌اش را بپوشد."
    "هزینه لباس خواب جدید را می‌پردازی و برای تهیه وسایل موردنیاز راهی مرکز خریدی در همان نزدیکی می‌شوی. کمی بعد دوباره راهی جاده می‌شوی."
    stop music fadeout 3.0


    mes "سه ساعت بعد، در جاده."

    scene 049 with dissolve # It'll now show the mc looking at Emi in the passanger seat and Emi will look bored.
    E "اَه، خیلی حوصله‌م سر رفته!"
    play music song_four
    I "فقط چند ساعته توی جاده‌ایم؛ هنوز دو روز رانندگی داریم."
    E "می‌دونم، ولی همین‌جا نشستن خیلی حوصله‌سربره!"
    I "می‌خوای یه آهنگ بذارم؟"
    E "*آه* حوصله موسیقی ندارم."
    I "پس دلت چی می‌خواد؟"
    E "نمی‌دونم."

    scene 050 with dissolve # She'll now be looking at the mc a little sly
    E "شاید یه چیز یکم شیطون؟"
    I "اوه، چه فکری توی سرته؟"
    E "نمی‌دونم..."
    "..."

    scene 051 with dissolve # She'll now be turned towards the mc, looking excited.
    E "فهمیدم، بیا یه بازی کنیم!"
    I "باشه، چه بازی‌ای؟"
    E "هوم... بازی حدس‌زدنی؟"
    I "حدس‌زدنی؟ که خیلی بازی شیطونی نیست."
    E "شیطونش می‌کنیم؛ هرکس درست جواب بده، باید یکی از لباس‌هاش رو دربیاره."
    I "مطمئن نیستم فکر خوبی باشه؛ توی فضای عمومی‌ایم و نمی‌تونم موقع رانندگی لباسم رو دربیارم."

    scene 052 with dissolve # Same as above but she looks a little unamused.
    E "اَه، امروز چرا این‌قدر از انجام هر کاری توی جمع واهمه داری؟"
    E "توی نیم ساعت گذشته حتی یه ماشین هم ندیدیم. می‌تونی بزنی کنار، لباست رو دربیاری و بعد به رانندگی ادامه بدی."
    I "*آه* باشه."

    scene 053 with dissolve # Same as above but she has a big smile.
    E "آخ جون!"
    E "خب، روشش اینه که من یه چیز رو توصیف می‌کنم و سه تا گزینه می‌دم؛ تو گزینه درست رو انتخاب می‌کنی و من یه تیکه از لباسم رو درمیارم."
    I "به نظر آسون میاد."
    E "عالیه!"

    scene 054 with dissolve # It'll now show her facing forward again with a pondering look.
    E "هوم، بذار ببینم..."
    E "آهان، فهمیدم! یه چیزی می‌بینم که با... «ر» شروع می‌شه!"
    I "هوم، با «ر»؟"

    scene 055 with dissolve # Same as 53 but a little different and less of a smile.
    E "آره، گزینه‌هات اینان: رودخونه، رادیو یا ریل."
    I "هوم، این یکی سخته، ولی فکر کنم انتخابم..."
    menu:
        "رودخونه.":
            I "رودخونه رو انتخاب می‌کنم."
            E "رودخونه؟ اووو، متأسفم، جواب غلطه."
            I "لعنت!"

        "رادیو.":
            I "رادیو رو انتخاب می‌کنم."
            E "رادیو؟ اووو، متأسفانه... درست گفتی!"
            I "آها!"

            scene black with dissolve
            ## Play sound of clothes rustling.
            $ renpy.pause(2)

            $ spy_correct += 1
            scene 057 with dissolve # Same as 055 but she is topless.
            $ renpy.pause(1)

        "ریل.":
            I "ریل رو انتخاب می‌کنم."
            E "ریل؟ اووو، متأسفم، جواب غلطه."
            I "لعنت!"

    scene 057 with dissolve # Same as 053 but a little different.
    E "خب، حالا نوبت توئه."
    I "هوم، باشه. یه چیزی می‌بینم که با... «پ» شروع می‌شه."
    E "«پ»... هوم، پرنده؟"
    I "اِ، چطور فهمیدی؟"
    E "هاها، اون بلوز رو دربیار آقا!"

    scene black with dissolve
    $ renpy.pause(1)

    "کنار می‌زنی، پیراهنت را درمی‌آوری و به رانندگی ادامه می‌دهی."

    scene 058 with dissolve # Reuse
    E "وای وای."
    E "خب، وقت دور دومه."
    E "بذار ببینم... یه چیزی می‌بینم که با... «آ» شروع می‌شه!"
    E "گزینه‌هات هم آسمون، آفتاب و آسفالتن."
    I "هوم، با شناختی که ازت دارم، فکر کنم باید بگم..."

    menu:
        "آسمان.":
            I "آسمون رو انتخاب می‌کنم."
            E "آسمون؟ اووو، متأسفم، جواب غلطه."
            I "لعنت!"

        "آسفالت.":
            I "آسفالت رو انتخاب می‌کنم."
            E "آسفالت؟ اووو، متأسفم، جواب غلطه."
            I "لعنت!"

        "آفتاب.":
            I "آفتاب رو انتخاب می‌کنم."
            E "آفتاب؟ اووو، متأسفانه... درست گفتی!"
            I "آها!"

            scene black with dissolve
            ## Play sound of clothes rustling.
            $ renpy.pause(2)

            $ spy_correct += 1

            scene 060 with dissolve # Same as 055 but she is topless and bottomless
            $ renpy.pause(2)

    E "خب، دوباره نوبت توئه."
    I "باشه، بذار یکم فکر کنم..."
    "..."
    I "آهان، فهمیدم! یه چیزی می‌بینم که با... «ف» شروع می‌شه!"
    I "ها، محاله این یکی رو حدس بزنی!"
    "..."
    E "هوم، این یکی سخته، ولی می‌گم فرمان."
    I "م... چطور لعنتی فهمیدی؟"
    E "ههه، زیادی قابل پیش‌بینی‌ای!"
    E "حالا زود باش، کفش‌هات رو دربیار!"

    scene black with dissolve
    $ renpy.pause(1)

    "کنار می‌زنی، کفش‌هایت را درمی‌آوری و به رانندگی ادامه می‌دهی."

    scene 060 with dissolve # Reuse
    I "می‌دونی، رانندگی بدون کفش واقعاً سخته."
    E "اگه ترجیح می‌دی شلوارت رو دربیاری، می‌تونی دوباره کفش‌هات رو بپوشی. البته دو تا لباس حساب می‌شه."
    I "که تو رو یه قدم به برد نزدیک‌تر کنه؟ نه ممنون!"
    I "تو خوش‌شانسی؛ وقتی سوار ماشین شدیم کفش‌هات رو درآوردی، پس یه لباس کمتر از من داری."
    E "این یعنی تو خوش‌شانسی، نه؟ حالا لباس کمتری دارم که دربیارم."
    I "هوم، راست می‌گی."

    scene 061 with dissolve # Same as 54.
    E "حالا ساکت، باید یه مورد دیگه پیدا کنم."
    "..."
    E "آهان، یکی پیدا کردم."

    scene 062 with dissolve # Same as 55 but a little different.
    E "یه چیزی می‌بینم که با... «م» شروع می‌شه!"
    I "هوم... م... م... بذار فکر کنم..."
    E "هنوز گزینه‌هات رو نگفتم."
    I "آهان، راست می‌گی!"
    E "خب، گزینه‌هات اینان: موتور، ماشین یا ممه!"
    E "درست انتخاب کن..."
    I "هوم، می‌دونم منحرفی، پس ممه هم می‌تونه باشه... ولی شاید هم سرکاری باشه!"
    I "انتخابم..."

    menu:
        "موتور.":
            I "موتور رو انتخاب می‌کنم."
            E "موتور؟ اووو، متأسفانه... درست گفتی!"
            I "آها!"

            scene black with dissolve
            ## Play sound of clothes rustling.
            $ renpy.pause(2)

            $ spy_correct += 1

            scene 064 with dissolve # Same as 055 but she is topless and bottomless
            $ renpy.pause(2)

        "ماشین.":
            I "ماشین رو انتخاب می‌کنم."
            E "ماشین؟ اووو، متأسفم، جواب غلطه."
            I "لعنت!"

        "ممه.":
            I "ممه رو انتخاب می‌کنم."
            E "ممه؟ اووو، باید به نصیحت خودت گوش می‌دادی؛ متأسفم، جواب غلطه."
            I "لعنت!"

    if spy_correct == 3:
        I "فقط شورتت مونده."
        E "باشه، باشه، دوباره نوبت توئه."
    else:
        E "دوباره نوبت توئه."

    I "خب، پس باید یه مورد واقعاً سخت پیدا کنم..."
    I "آهان، فهمیدم! یه چیزی می‌بینم که با... «ک» شروع می‌شه!"
    I "ههه، محاله اینو حدس بزنی...!"
    E "کیر."
    E "جوابش کیره."
    I "چی...؟"

    scene 064 with hpunch # Reuse
    I "چطور جهنمی فهمیدی؟"
    E "گفتی «سخت» و بعد مثل دختر مدرسه‌ای‌ها خندیدی."
    E "سخت نبود که دو دو تا رو چهارتا کنم."
    I "*آه*"

    scene black with dissolve
    $ renpy.pause(1)

    "کنار می‌زنی، شلوارت را درمی‌آوری و به رانندگی ادامه می‌دهی."

    scene 065 with dissolve # Same as 054 but a little different.
    E "هوم، بذار فکر کنم، بذار فکر کنم..."
    I "زود باش، اینجا یکم احساس برهنگی می‌کنم!"
    E "اوه، ساکت شو!"
    "..."
    E "آهان، فهمیدم."

    scene 064 with dissolve # Reuse
    E "یه چیزی می‌بینم که با... «م» شروع می‌شه!"
    E "گزینه‌هات... می‌دونی چیه؟ چون امروز مهربونم، دو تا گزینه بهت می‌دم."
    E "یا موبایل، یا مهبل."
    I "هوم، فکر کنم بدونم کدومه؛ باید..."

    menu:
        "موبایل!":
            I "حتماً موبایله!"
            E "موبایل؟ اووو، متأسفم، جواب غلطه."
            I "لعنت!"

        "مهبل!":
            I "چون جواب قبلیم کیر بود، جواب تو باید مهبل باشه!"
            E "مهبل؟ اووو، متأسفانه... درست گفتی!"
            I "آها!"

            scene black with dissolve
            ## Play sound of clothes rustling.
            $ renpy.pause(2)

            $ spy_correct += 1

            scene 067 with dissolve # Same as 55 but fully nude.
            $ renpy.pause(2)

    if spy_correct <=3:
        I "پس فکر کنم نوبت منه؟"
        E "می‌تونی، ولی فایده‌ای نداره."
        I "چی؟ چرا؟"

        scene 068 with dissolve # It'll now show emi sitting forward looking out of the window.
        $achievement.grant("mission_failed")
        init:
            $achievement.register("mission_failed")
            $achievement.sync()
        $achievement.sync()
        E "تو بازی رو باختی؛ نتونستی منو لخت کنی، پس جایزه‌ای هم نمی‌گیری."
        I "اما... اما این انصاف نیست."
        E "خب، باید بهتر بازی می‌کردی."
        E "اگه درست بازی کنی، شاید امشب یکم خوش بگذرونیم."

        scene black with dissolve
        $ renpy.pause(1)

        "امی لباس‌هایش را می‌پوشد و تو هم همین کار را می‌کنی و به رانندگی ادامه می‌دهید."
    else:
        scene 069 with dissolve # Same as 055 but she is looking down at his dick biting her lip and she is fully naked.
        $achievement.grant("mission_passed")
        init:
            $achievement.register("mission_passed")
            $achievement.sync()
        $achievement.sync()

        I "لعنتی، محشر به نظر میای!"
        I "پس فکر کنم نوبت منه؟"
        E "می‌تونی، یا می‌تونی اون شورت رو دربیاری تا بیام پیشت و بابت لخت کردنم بهت جایزه بدم."
        I "اوه، چه جور جایزه‌ای؟"
        E "شورتت رو دربیار تا بفهمی."

        stop music fadeout 3.0

        scene black with dissolve
        $ renpy.pause(1)

        "بدون اینکه کامیون را متوقف کنی، شورتت را درمی‌آوری و امی خودش را آماده می‌کند."

        scene 070 with dissolve # It'll now show Emi in position with the mcs dick in her hand ( she is leaning over towards him, about to such him off. )
        play music song_five

        if store_handjob == 1:
            E "لعنتی، همین الان توی فروشگاه لباس ارضا شدی و بازم سفت شدی!"
            I "فقط تویی که این‌طوری منو تحریک می‌کنی، عزیزم."
            E "*خنده ریز*"
        else:
            E "لعنتی، چقدر سفت شدی!"
            I "فقط تویی که این‌طوری منو تحریک می‌کنی، عزیزم."
            E "*خنده ریز*"

        E "حالا که من باعثش شدم، منصفانه‌ست که با تکنیک فوق‌العاده‌ مخصوصم حل‌وفصلش کنم!"
        I "اوه؟"

        scene 071 with dissolve # Animation - It'll now show Emi sucking his dick.
        play sound "audio/sexfx/blowjob.mp3" loop
        I "آه! لعنت!"
        "وقتی امی شروع به مکیدن آلتت می‌کند، شوکِ ناگهانی نزدیک است تو را از جاده منحرف کند."
        I "نزدیک بود!"
        I "ممم!"
        E "*مک* *مک*"
        I "ممم، تا حالا موقع رانندگی کسی آلت‌م رو نخورده بود؛ حسش خیلی فرق داره، خیلی هیجان‌انگیزه!"

        scene 072 with dissolve # Animation - Same as above but a different angle.
        I "وای لعنتی!"
        I "ممم!"
        E "*قلپ‌قلپ* *مکیدن*"
        I "لعنتی!"
        stop sound

        scene 073 with hpunch # It'll now show a police car behind them with it's lights on.
        stop music
        play sound "audio/police_siren.mp3"
        $ renpy.pause(2)
        I "لعنت، لعنت!"
        I "امی، باید همین‌جا دست بکشی و لباس‌هات را بپوشی!"
        "..."
        I "امی؟ امی!"
        "اسمش را فریاد می‌زنی و سعی می‌کنی او را از رویت جدا کنی، اما مکیدن شدید او را نمی‌توانی رها کنی."
        I "لعنتی، چه کار کنم؟"
        I "نمی‌توانم فرار کنم، لعنتی، پیراهنم کجاست؟"

        scene black with dissolve
        $ renpy.pause(1)

        "پیراهنت را پیدا می‌کنی، می‌پوشی و برای هر خدایی که بهش ایمان داری دعا می‌کنی!"

        scene 074 with dissolve # It'll now show a short police woman standing at the window of his car ( her eyes barely able to see over the window )
        play music song_six
        $achievement.grant("officer")
        init:
            $achievement.register("officer")
            $achievement.sync()
        $achievement.sync()
        P "آقا، می‌دانید با چه سرعتی رانندگی می‌کردید؟"
        I "من، اه، نه؟"
        P "لطفاً گواهینامه و مدارک خودرو را بدهید."
        I "اه، حتماً، اینجاست، توی جیب در خودرو."
        P "متشکرم؛ لطفاً همین‌جا منتظر بمانید تا اطلاعاتتان را بررسی کنم."

        scene 075 with dissolve # Animation - Same as 72 but it's a POV shot of the mc looking down at Emi and he has his shirt on!
        play sound "audio/sexfx/blowjob.mp3" loop
        I "امی؟ این کار لعنتی را داری انجام می‌دهی؟ اگر ببیند چیکار می‌کنی، تمام‌مان کرده‌ای!"
        I "هرگز فکر نمی‌کردم این حرف را بزنم، اما لطفاً آلت من را مکیدن نکن!"
        "با صدای مکش ملایم، امی آلت تو را از دهانش بیرون آورد."

        scene 076 with dissolve # Same as above but it is a still of her at the tip of the penis, still pov.
        stop sound
        E "نه."

        scene 075 with dissolve # Reuse
        play sound "audio/sexfx/blowjob.mp3" loop
        "با گفتن همین یک کلمه، دوباره شروع می‌کند به مکیدن آلت تو."
        I "{i}( لعنتی! اخیراً چه بلایی سرش آمده؟ ){/i}"
        I "{i}( خوب که پلیس قدش کوتاه است، وگرنه حالا هر دو گیر افتاده بودیم. ){/i}"
        I "آه!"
        I "{i}( لعنتی، فکر کردن به این همه مرا حتی خوش‌تر می‌کند! ){/i}"
        I "ممم!"
        P "آقا، حالت خوب است؟"

        scene 076a with hpunch # Same as 74 but a little different.
        I "آه!"
        P "ظاهراً زیاد ناله می‌کنید."
        I "او، اه، ح-حالم خوبه..."
        I "{i}( لعنتی، نمی‌توانم تحمل کنم؛ دارم اون کار را می‌کنم! ){/i}"
        stop sound

        scene 077 with hpunch # A still from the POV anim where Emi is at her lowest.
        play sound "audio/sexfx/Male_groan4.mp3"
        I "آآه!"

        scene 077 with hpunch # Reuse
        play sound "audio/sexfx/Male_groan3.mp3"
        I "هنگ!"

        scene 078 with dissolve # Same as 74 but the camera will now show both the police officer and the mc, who has his eyes closed and is smiling.
        I "آه، حالم خوبه."
        I "فقط، اه، عضلم کمی گرفتگی پیدا کرده بود، همین."
        P "هَم، فهمیدم."

        scene 076a with dissolve # Reuse
        P "اطلاعاتت را بررسی کردم و مشکلی پیدا نشد، پس می‌توانی بروی."
        P "فقط دفعه بعد کمی آرام‌تر و محتاط‌تر رانندگی کن."
        I "باشه، متشکرم، افسر."
        P "اشکالی ندارد، رانندگی امن داشته باشید."

        scene 079 with dissolve # It'll now show the officer walking away with a smile on her face.
        P "مواظب باشید و روز خوبی داشته باشید، فهمیدی؟"
        I "ممم، حتماً، متشکریم..."

        scene 080 with hpunch # It'll now show the mc looking at Emi who is now sitting back up in the passanger seat, whiping her lip as she looked out the rear window.
        I "«شماها»؟ گفت شماها، درسته؟ یعنی چند نفر؟"
        E "آره، کاملاً فهمیده بود چیکار می‌کنیم."
        I "واقعاً؟ این مزاحم‌تان نمی‌کند؟"
        E "نه، اصلاً؛ واقعاً هیجان‌انگیز بود."
        I "می‌دانی، خیلی تغییر کرده‌ای."

        scene 081 with dissolve # Same as 055 but they're still parked up.
        E "وای، وانمود نکن که دوست نداری."
        E "حالا بریم، دوباره راه بیفتیم!"
        E "دارم خسته می‌شوم، پس باید هر چه زودتر یک متل پیدا کنیم."
        I "آره، حتماً."
        stop music fadeout 3.0

        scene black with dissolve
        $ renpy.pause(1)

        "امی لباسش را دوباره می‌پوشد و تو هم همین کار را می‌کنی و رانندگی را ادامه می‌دهید."

    scene black with dissolve
    $ renpy.pause(1)

    mes "ساعت‌ها می‌گذرد و شب فرا می‌رسد."
    mes "چون خواب بر پلک‌هایت سنگینی می‌کند، در دوردست متلی را می‌بینی که دارد نزدیک می‌شود."

    scene 082 with dissolve # It'll now show a shot from outside the car where it'll be night and we'll see the motel in the distance ( https://www.daz3d.com/motel )
    play sound "audio/car_stop.mp3"
    I "بالاخره به اولین توقف سفر رسیدیم."
    "..."
    I "امی؟"

    scene 083 with dissolve # It'll now show the mc looking at Emi who is asleep in her seat. ( fully dressed )
    I "امی، بیدار شو، به اولین توقف رسیدیم."
    E "هَم؟"

    scene 084 with dissolve # It'll now show a close up of her face with her eyes open a little.
    E "چی گفتی؟"
    I "گفتم به یک متل رسیدیم."
    E "ساعت چند است؟"
    I "کمی از ساعت ۱۰ شب گذشته."
    E "لعنتی، چقدر طول کشید تا برسیم."

    scene 085 with dissolve # It'll now show Emi sitting up as she stretches.
    E "*خمیازه*"
    E "وای خدای من، خُب خسته‌ام."
    I "خیلی زود می‌توانی یک خواب خوب و راحت داشته باشی."

    scene black with dissolve
    $ renpy.pause(1)

    scene 086 with dissolve # It'll now show the mc and Emi standing in a crappy motel office. ( https://www.renderosity.com/marketplace/products/159225/motel-reception-for-daz-studio )
    play music song_seven
    MC "خب، حالا *فش‌فش* اینجا چه داریم؟"
    MC "شما دو عاشق دنبال اتاق می‌گردید؟"
    I "اه، بله."
    MC "خوب، جای درستی آمدید؛ تا کیلومترها دورتر متل دیگری نیست."
    MC "مدت زیادی روی جاده بودید؟"

    scene 087 with dissolve # It'll now show the creep staring at Emis chest.
    MC "هَم‌مم، بله، فهمیدم، فهمیدم."
    I "{i}( چه فهمیدی؟ من اصلاً جوابش را نداده‌ام. ){/i}"
    I "{i}( منتظر باش، دارد فقط به سینهٔ امی نگاه می‌کند؟ ){/i}"
    MC "اه، نگوی، نگوی."
    "روی صورت امی چهرهٔ ناراحتی می‌بینی، در حالی که آن آدم پیرهنوز به او چشم دوخته است."
    I "{i}( خوب، وقتش رسیده که این کار را قطع کنیم! ){/i}"
    I "هی!"

    scene 088 with hpunch # It'll now show the creep looking at the mc a little surprised.
    MC "ها؟"
    I "به اتاق نیاز داریم!"
    MC "آه، بله، بله."
    MC "بگذار ببینم."

    scene black with dissolve
    $ renpy.pause(1)

    "آن آدم پیربه دفترچه‌ای روی میز نگاه می‌کند و سپس یک دسته کلید به تو می‌دهد."

    scene 089 with dissolve # It'll now show the creep rubbing his hands together as he smiles.
    MC "آه بله، اتاق ۲۰۳ خیلی مناسب است."
    MC "مطمئنم اقامت خیلی خوشایندی در آن اتاق خواهید داشت."
    MC "*قهقهه*"
    I "بله، اه، ممنون. چقدر می‌شود؟"
    MC "هَم؟ آه، بله، بله."
    MC "برای شب، اه، ۳۰ دلار."
    I "بفرمایید، متشکرم."

    scene black with dissolve
    $ renpy.pause(1)

    "با اندکی نگرانی به مرد پول می‌دهی، به کامیون می‌روی و وسایل‌ت را می‌گیری، بعد راهی اتاق می‌شوی."

    scene 090 with dissolve # It'll now show Emi standing at the foot of the bed with fresh bedding on it.
    $achievement.grant("motel_one")
    init:
        $achievement.register("motel_one")
        $achievement.sync()
    $achievement.sync()
    E "این اتاق شاید چندان تمیز نباشد، اما حداقل روی ملحفه‌های پاک می‌خوابیم."
    "..."
    E "[mcname!c]؟"

    scene 091 with dissolve # It'll now show a shot of the mc close to a wall holding his phone up shining the phone light on the wall.
    E "اه، داری چه کار می‌کنی؟"
    I "نبود که آن آدم مزاحم پشت میز چه گفت؟"
    E "نه؟"
    "..."
    I "مسئله حرفش نبود؛ لحنش بود."
    E "و چه طور گفت؟"
    I "به شکل عجیب."

    scene 092 with dissolve # It'll now show Emi walking towards the bathroom.
    E "فهمیدم. خب، در هر کاری که می‌کنی خوش بگذره؛ من هم میروم دوش بگیرم قبل خواب."
    I "هوم."
    I "می‌دانم جایی سوراخ دید دارد؛ حتماً هست!"

    scene black with dissolve
    $ renpy.pause(1)

    "با اینکه تمام اتاق را جست‌وجو می‌کنی، هیچ سوراخ دیدی در دیوارها پیدا نمی‌کنی و تصمیم می‌گیری برای اینکه امی دوش را تمام کند، بروی رختخواب و تلویزیون تماشا کنی."

    scene 093 with dissolve # It'll now show the mc lay in bed watching TV, he is naked.
    TV "{i}خُب، خُب. پس می‌خواهی با آن چه کار کنی؟{/i}"
    TV "{i}خُب، من… من… بودجه می‌گیرم. یعنی، من… موزه…{/i}"
    TV "{i}آن‌ها هرگز حرفت را باور نمی‌کنند.{/i}"
    TV "{i}من به آن‌ها نشان می‌دهم! باعث می‌شوم باور کنند.{/i}"
    TV "{i}مثل کاری که امروز کردی؟{/i}"
    TV "{i}بله! خوب، نه. چطور تو… بگذار همان‌ها؛ باشه؟ مهم نیست! خودم آتلانتیس را پیدا می‌کنم. یعنی اگر مجبور شوم قایق اجاره کنم!{/i}"
    TV "{i}تبریک می‌گویم میلو. دقیقاً همین را می‌خواستم بشنوم. اما قایق را فراموش کن، پسرم. ما با شکوه سفر خواهیم کرد.{/i}"
    I "{i}( خدا، من این فیلم را خیلی دوست دارم! ){/i}"
    E "هیچ سوراخ دیدی پیدا کردی؟"
    I "پیدا نکردم، اما هنوز حس می‌کنم چیزی درست نیست…"
    stop music fadeout 3.0

    scene 094 with dissolve # It'll now show the mc looking at emi who is wearing just a bathrobe which is open a little.
    I "وای!"
    play music song_eight
    I "*سوت*"
    E "*خنده* دوستش داری؟ موقع خرید مخفیانه داخل لباس‌هایم گذاشتمش."
    I "دوستش دارم!"
    I "هرچند… هَم."
    E "چی؟"
    I "هَم؟ اه، چیزی نیست."

    scene 095 with dissolve # It'll now show her on the bed, crawling towards the mc.
    E "بگو، می‌خواهم بدانم!"
    I "نمی‌توانم باور کنم که روی زمین خیلی جذاب‌تر به نظر می‌رسد."
    E "*خنده* فکر می‌کنی؟"
    I "آره، قطعاً."
    E "هَم، شاید بهتر باشد امتحان کنیم؟"
    I "فکر می‌کنم مجبوریم!"

    scene 096 with dissolve # Emi will now be back standing where she was, totally naked with her hands on her hips looking down at the floor.
    E "آه، حق داری؛ روی زمین واقعاً خیلی جذاب به نظر می‌رسد."
    I "ممم، حق داری!"
    I "واقعا خیره‌کننده به نظر می‌رسد."

    scene 097 with dissolve # It'll now show Emi looking at the mc a little sad.
    I "چه شده؟"
    E "روی زمین آنقدر جذاب به نظر می‌رسد که نمی‌توانم آن را از زمین بردارم، و الان سردم است."
    I "آه، چه بد شد."
    I "چرا اینجا نمی‌آیی؟ گرم‌ات می‌کنم."

    scene 098 with dissolve # Same as 95 but Emi is naked and smiling more.
    E "این پیشنهادی است که نمی‌توانم رد کنم."

    scene 099 with dissolve # It'll now show Emi laying next to the mc with her hand wrapped around his cock while they kiss.
    E "*بوس*"
    I "ممم!"

    scene 100 with dissolve # Animation - Same as above but they've broke the kiss, still quite close to each other and she is jacking him off.
    play sound "audio/sexfx/handjob.mp3" loop
    I "ممم، مهارت دستت هیچ‌وقت مرا شگفت‌زده نمی‌کند!"
    E "ممم، دوستش داری؟"
    E "روش مرا دوست داری؟"
    I "لعنتی، واقعاً دوست دارم! کجا یاد گرفتی با انگشت شستت این کار را بکنی؟"
    E "دانشگاه خیلی تنها بود و می‌دانستم می‌خواهم برگردم و تو را اغوا کنم، بنابراین شب‌های زیادی تنها در اتاق خوابگاه بودم؛ من و یک خیار."
    E "*خنده* ماه‌ها فکر می‌کردم چه طور تو را اغوا کنم؛ نمی‌دانستم این‌قدر آسان باشد."
    I "می‌خواهی بگی من راحت‌گیرم؟"
    E "نه، می‌گویم خیلی راحت می‌توانی اغوا شوی."

    scene 101 with dissolve # Animation - Same as above but closer to the penis/hand.
    I "آهه!"
    I "لعنتی!"
    I "دستت فوق‌العاده حس می‌شود!"
    E "می‌خواهی کمی تندتر کنم؟"
    I "نه، این سرعت عالیه."
    E "ممم، لعنتی، کاملاً خیس شده‌ام!"
    E "متأسفم، نمی‌توانم خودم را کنترل کنم!"
    stop sound

    scene 102 with hpunch # It'll now show Emi on top of the mc, deep down on his dick.
    E "آخ!"
    E "ممم، تمام روز منتظر همین بوده‌ام!"
    I "خیلی خیس شدی!"
    E "ممم، می‌دانم!"
    E "حالا من را بفکن، [mcname]!"

    scene 103 with dissolve # Animation - Same as above but they're fucking.
    play sound "audio/sexfx/emi_sex1.mp3" loop
    E "ممم!"
    E "*نفس‌نفس‌زن*"
    E "لعنتی!"
    I "آه!"
    E "چقدر عمیق داخل من هستی!"
    E "اوووه!"
    E "بله! بله! بله! بله‌هه!"

    scene 104 with dissolve # Animation - Same as above but different angle.
    I "آخ لعنتی!"
    I "این‌قدر محکم من را می‌گیری!"
    E "آخ، واقعاً قاااادر!"
    E "*نفس‌نفس‌زن* نمی‌دانم چرا، اما این خیلی بهتر از اولین بار حس می‌شود!"
    I "ممم! شاید هیجان بودن در یک جای غریب باشد؟"
    I "تمام روز داری کمی بیش از حد هیجان‌زده می‌شوی."
    E "ها، آه، ممم، فکر می‌کنم حق داری."
    E "یا شاید به خاطر این باشد که [emcrole] من در یک متل ارزان دارد واژن من را به شدت می‌کوبد!"
    E "آه لعنتی، پشت من بیا؛ می‌خواهم از پشت من را بکنی!"
    stop sound

    scene 105 with dissolve # It'll now show the mc behind her with his dick lined up to her.
    I "می‌خواهی کجا؟"
    E "هَم، غافلگیرم کن!"
    menu:
        "به واژنش وارد شو!":
            I "پس واژن!"
            E "عجله کن، لازم دارم!"

            scene 106 with dissolve # Animation - It'll now show the mc fucking her in the pussy.
            play sound "audio/sexfx/emi_sex1.mp3" loop
            E "آه! لعنتی!"
            I "هنگ!"
            E "لعنتی، لعنتی، لعنتی!"
            E "به ادامه بده [mcname]، واژن کوچک [erole]ت را بکن!"
            I "آه!"
            I "ممم! لعنتی!"

        "از مقعدش وارد شو!":
            $ first_anal += 1
            scene 107 with dissolve # It'll now show the mc pushing his dick into her ass.
            E "آه، آرام، لطفاً."
            E "هنوز بهش عادت نکرده‌ام."
            I "دارم شروع می‌کنم."
            E "*نفس عمیق*"

            scene 108 with dissolve # Same as above but a little deeper.
            $ renpy.pause(2)

            scene 109 with dissolve # Same as above but half deep.
            E "آه!"
            E "لعنتی، فراموش کرده بودم این‌قدر خوب حس می‌شود!"
            E "من را بفکن، [mcname]!"

            scene 111 with dissolve # Animation - Same as 106 but he is fucking her ass.
            play sound "audio/sexfx/emi_sex1.mp3" loop
            E "آه! لعنتی!"
            I "هنگ!"
            E "لعنتی، لعنتی، لعنتی!"
            E "ادامه بده [mcname]، مقعد تنگ کوچک [erole]ت را بکن!"
            I "آه!"
            I "ممم! لعنتی!"

    scene 112 with dissolve # Animation - Same as above but we can't see the penetration ( anal or vag )
    E "هنگ! آه!"
    E "آهه! بله!"
    I "لعنتی، چقدر تنگی!"
    E "ممم، فکر نمی‌کنم تنگ باشم؛ تو فقط خیلی بزرگی!"
    E "حس می‌شود دو برابر شده!"
    E "ممم، لعنتی! خیلی خوبه!"
    I "آه!"
    E "خیلی دوستش دارم!"
    E "خیلی خوشحالم که باکرگیام را برای تو نگه داشتم؛ نمی‌خواستم این کار را با کسی جز تو انجام دهم!"
    I "قول بده، [mcname]، قول بده هرگز نخواهی دست برداری از من!"
    I "آه، لعنتی، قول می‌دم!"
    I "این فوق‌العاده است! سیر نمی‌شوم!"
    E "ممم، من هم!"
    E "تاکنون هیچ چیز این‌چنین را حس نکرده‌ام!"
    I "آخ لعنتی! داری دور آلت من منقبض می‌شوی."
    E "متأسفم، نمی‌خواستم."
    I "نکن، ادامه بده؛ حسش را دوست دارم!"
    I "لعنتی، نمی‌توانم بیشتر تحمل کنم."
    E "م-من هم!"
    E "آه، آهه، دارم اوج می‌گیرم!"
    stop sound

    scene 114 with hpunch # Same as above but the mc is at his deepest.
    play sound "audio/sexfx/emi_cum1.mp3"
    E "آهه!"

    scene 114 with hpunch # Reuse
    play sound "audio/sexfx/emi_cum2.mp3"
    E "اووه!"

    scene 112 with dissolve # Reuse
    E "لعنتی، هنوز داری ادامه می‌دهی؟"
    I "آه، نه، دارم اوج می‌گیرم!"
    menu:
        "روی پشتش اوج بگیر!":
            scene 113a with hpunch # It'll now show the mc pulled out and is shooting cum.
            play sound "audio/sexfx/Male_groan4.mp3"
            I "آآه!"

            scene 113a with hpunch # Reuse
            play sound "audio/sexfx/Male_groan3.mp3"
            I "هنگ!"

            scene 114a with dissolve # It'll now show Emi's back and it has cum on it.
            E "خدای من!"
            I "آه!"
            E "تمام شد؟ روی تمام پشت من را حس می‌کنم."
            E "این‌قدر گرم و چسبناک است!"
            I "*نفس‌نفس‌زن*"
            I "متأسفم، حسابی پوشاندت."
            E "شرمنده نباش؛ دوستش داشتم."

            scene 115 with dissolve # It'll now show a shot like 112 but she has cum on her back and mc's dick is out.
            E "هرچند قدردان هدیه‌ای هستم که به من داده‌ای، بهتر است بشویم تا بخوابیم."
            I "آه لعنتی، تازه دوش گرفته بودی؛ متأسفم."

            scene 116 with dissolve # It'll now show Emi walking into the bathroom, looking over her shoulder as she smiles.
            E "متأسف نباش؛ اگر دوش دیگر بهایش باشد، خوشحال می‌شویم پرداخت کنم."
            I "شاید بتوانم در پرداخت کمک کنم!"

            scene black with dissolve
            $ renpy.pause(1)

        "در مقعدش اوج بگیر!" if first_anal == 1:
            scene 109 with hpunch # It'll now show the mc deep in her anus.
            play sound "audio/sexfx/Male_groan3.mp3"
            I "آآه!"

            scene 109 with hpunch # Reuse
            play sound "audio/sexfx/Male_groan4.mp3"
            I "هنگ!"

            scene 118 with dissolve # It'll now show the mc looking at her ass and we'll see cum leaking out ( he has pulled out ).
            E "خدای من!"
            I "آه!"
            E "ممم، مقعدم را با اسپرم گرم‌ت پر کن!"
            I "لعنتی!"
            E "بله، تمامش را بده!"
            E "آه، دوست داشتی؟"
            I "*نفس‌نفس‌زن* واقعاً از این فوق‌العاده لذت بردم!"
            E "*خنده*"

            scene 119 with dissolve # Same as 115 but no cum on her back and can't see mc's dick.
            E "هرچند قدردان هدیه‌ای هستم که به من داده‌ای، شاید بهتر باشد آن را بشوییم تا بتوانیم به رختخواب برویم."
            I "ای لعنتی، تو هم تازه دوش گرفته‌ای؛ ببخشید."

            scene 120 with dissolve # Same as 116 but she has no cum on her back.
            E "معذرت نخواه؛ اگر هزینه‌اش یک دوش دیگر باشد، مشکلی ندارم بپردازم."
            I "شاید بتوانم در پرداختش کمک کنم!"

            scene black with dissolve
            $ renpy.pause(1)

        "داخل واژن او بکشان!" if first_anal == 0:
            scene 121 with hpunch # It'll now show the mc deep in her pussy.
            play sound "audio/sexfx/Male_groan4.mp3"
            I "آه!"

            scene 121 with hpunch # Reuse
            play sound "audio/sexfx/Male_groan3.mp3"
            I "هانگ!"

            scene 122 with dissolve # It'll now show the mc looking at her pussy and we'll see cum leaking out ( he has pulled out ).
            E "خداوند!"
            I "آه!"
            E "همم، واژن من چقدر پر است!"
            I "لعنتی!"
            E "آه، دوستش داشت؟"
            I "*هلهله‌مانند نفس‌نفس زدن* واقعاً عاشقش بودم!"
            E "*خنده*"

            scene 123 with hpunch # Same as above but she looks shocked.
            E "صبر کن، اگر باردار شوم چه؟"
            menu:
                "آیا این آنقدر بد باشد؟":
                    I "واقعاً این آنقدر بد باشد؟"
                    I "فکر می‌کنم مادر فوق‌العاده‌ای بشوی."

                    scene 124 with dissolve # Same as above but she looks content.
                    E "واقعاً؟"
                    I "البته، تو مهربان‌ترین آدمی هستی که می‌شناسم."
                    E "مـ-ممنون؛ شاید آنقدر هم بد نباشد."

                "ای لعنتی!":
                    I "لعنتی، به آن فکر نکرده بودم؛ فقط تا آن حد غرق لحظه شدم!"

                    scene 124 with dissolve # Reuse
                    E "*خنده* "
                    I "چه چیزی اینقدر خنده‌دار است؟"
                    E "قرص جلوگیری از بارداری مصرف می‌کنم، احمق!"
                    E "می‌توانی تصور کنی [hrole] چه واکنشی دارد اگر از رابطه با [emcrole] باردار شوم؟"
                    I "این‌طور نترسم بده!"

            scene 119 with dissolve # Reuse
            E "هرچند قدردان پرکردن من هستی، شاید بهتر باشد تمیزش کنم تا بتوانیم به رختخواب برویم."
            I "ای لعنتی، تو هم تازه دوش گرفته‌ای؛ ببخشید."

            scene 120 with dissolve # Reuse
            E "معذرت نخواه؛ اگر هزینه‌اش یک دوش دیگر باشد، مشکلی ندارم بپردازم."
            I "شاید بتوانم در پرداختش کمک کنم!"

            scene black with dissolve
            $ renpy.pause(1)

    stop music fadeout 3.0

    $achievement.grant("first_fun")
    init:
        $achievement.register("first_fun")
        $achievement.sync()
    $achievement.sync()

    "هر دو برای دوش گرفتن به حمام می‌روید و کمی هم همان‌جا سرگرم می‌شوید."
    "اما خیلی زود خستگی روز به هر دو شما می‌رسد و به رختخواب می‌روید."

    $ renpy.pause(2)

    mes "ساعت ۳ صبح"

    scene 126 with dissolve # It'll now show a blurred image of the mc looking at Emi in bed ( the mc is asleep on his side ).
    $ renpy.pause(2)

    scene black with dissolve
    $ renpy.pause(2)

    scene 127 with dissolve # Same as above but the image is clear.
    I "{i}( آخ، ساعت چند است؟ ){/i}"
    play music song_nine
    I "{i}( هنوز بیرون تاریک است و به نظر می‌رسد امی هنوز خواب است. ){/i}"
    I "{i}( لعنتی، واقعاً باید ادرار کنم! ){/i}"

    scene black with dissolve
    $ renpy.pause(1)

    "به حمام می‌روید تا ادرار کنید و خیلی زود دوباره در اتاق خواب هستید."

    scene 128 with dissolve # It'll now show the mc looking down at Emi who is on her back and looks sexy.
    I "{i}( او چقدر جذاب است؛ واقعاً خوش‌شانسی‌ام عجیبی است. ){/i}"
    I "{i}( امیدوارم هرگز آن را فراموش نکنم! ){/i}"
    if fitting_peek == 1:
        I "{i}( این مرا یاد حرفش در اتاق پرو می‌اندازد درباره کاری که وقتی خواب بود به او کردم. ){/i}"
        I "{i}( همم، دوباره انجامش بدهم؟ ){/i}"
    else:
        I "{i}( چقدر آرام به نظر می‌رسد؛ جالب است آیا می‌توانم... ){/i}"
        I "{i}( همم، کمی با او سرگرم شوم؟ مطمئنم اگر بیدار شود ایرادی ندارد. ){/i}"
    I "{i}( کمی اینجا تاریک است... ){/i}"

    scene 128l with dissolve # Same as above but a little lighter in the room.
    I "{i}( حالا بهتر شد! ){/i}"

    menu sleep:
        "بگذار آلتت را مک کند!":
            $ sleep_blowjob += 1
            I "{i}( باید کمی جای او را عوض کنم؛ اما مطمئنم مشکلی پیش نمی‌آید. ){/i}"

            scene black with dissolve
            $ renpy.pause(2)

            scene 129 with dissolve # It'll now show the mc with his dick just in front of her mouth.
            I "{i}( ممم، فقط حس نفسش روی سر آلت من مرا دیوانه می‌کند! ){/i}"
            I "{i}( چرا اینقدر هیجان‌انگیز است؟ تپش قلبم را در گوش‌هایم حس می‌کنم! ){/i}"
            I "{i}( امی قبلاً آلت من را مکیده، پس این چیز جدیدی نیست، اما فکر خواب بودنش این کار را خیلی هیجان‌انگیزتر کرده است. ){/i}"
            I "{i}( خب، بس است تعلل کردن؛ آرام آرامش وارد دهانش کن تا باز شود. ){/i}"

            scene 130 with dissolve # Same as above but the mc is pushing his dick into her lips.
            I "{i}( ممم، لب‌هایش چقدر نرم و مرطوب‌اند. ){/i}"

            scene 132 with dissolve # It'll now show her mouth open a little as he pushes in a little more.
            I "{i}( آفرین، بازتر، فقط کمی دیگر. ){/i}"

            scene 133 with hpunch # It'll now show the head of his dick in her mouth.
            I "{i}( آه! عالی! ){/i}"

            if pyjamas_one == 1:
                scene 134 with dissolve # Animation - Same as above but he is fucking her mouth, not too deep.
                play sound "audio/sexfx/emi_sleep_suck.mp3" loop
                I "آه!"
                I "{size=-3}همم، آفرین، آلت [emcrole] خودت را مک کن، امی!{/size}"
                I "لعنتی!"
                I "{i}( صبر کن، زبانش را دور آلت من می‌چرخاند؛ بیدار است؟ ){/i}"
                I "{size=-3}امی؟{/size}"
                "..."
                I "امی؟ بیدار شدی؟"
                "..."
                I "{i}( شاید فقط یک واکنش غریزی باشد. ){/i}"

                scene 135 with dissolve # Animation - Same as above but different angle.
                I "ممم!"
                I "{size=-3}مهارتت در این نوع آلت‌مکانی هرگز مرا شگفت‌زده نمی‌کند!{/size}"
                I "{size=-3}فکر کن، چند روز پیش اولین آلت را مک می‌زد، و حالا عملاً حرفه‌ای شده است! ){/i}"
                I "{size=-3}لعنتی، دیگر نمی‌توانم تحمل کنم؛ دارم آب می‌روم!{/size}"

            elif pyjamas_two == 1:
                scene 134a with dissolve # Animation - Same as above but he is fucking her mouth, not too deep.
                play sound "audio/sexfx/emi_sleep_suck.mp3" loop
                I "آه!"
                I "{size=-3}همم، آفرین، آلت [emcrole] خودت را مک کن، امی!{/size}"
                I "لعنتی!"
                I "{i}( صبر کن، زبانش را دور آلت من می‌چرخاند؛ بیدار است؟ ){/i}"
                I "{size=-3}امی؟{/size}"
                "..."
                I "امی؟ بیدار شدی؟"
                "..."
                I "{i}( شاید فقط یک واکنش غریزی باشد. ){/i}"

                scene 135a with dissolve # Animation - Same as above but different angle.
                I "ممم!"
                I "{size=-3}مهارتت در این نوع آلت‌مکانی هرگز مرا شگفت‌زده نمی‌کند!{/size}"
                I "{size=-3}فکر کن، چند روز پیش اولین آلت را مک می‌زد، و حالا عملاً حرفه‌ای شده است! ){/i}"
                I "{size=-3}لعنتی، دیگر نمی‌توانم تحمل کنم؛ دارم آب می‌روم!{/size}"

            elif pyjamas_three == 1:
                scene 134b with dissolve # Animation - Same as above but he is fucking her mouth, not too deep.
                play sound "audio/sexfx/emi_sleep_suck.mp3" loop
                I "آه!"
                I "{size=-3}همم، آفرین، آلت [emcrole] خودت را مک کن، امی!{/size}"
                I "لعنتی!"
                I "{i}( صبر کن، زبانش را دور آلت من می‌چرخاند؛ بیدار است؟ ){/i}"
                I "{size=-3}امی؟{/size}"
                "..."
                I "امی؟ بیدار شدی؟"
                "..."
                I "{i}( شاید فقط یک واکنش غریزی باشد. ){/i}"

                scene 135b with dissolve # Animation - Same as above but different angle.
                I "ممم!"
                I "{size=-3}مهارتت در این نوع آلت‌مکانی هرگز مرا شگفت‌زده نمی‌کند!{/size}"
                I "{size=-3}فکر کن، چند روز پیش اولین آلت را مک می‌زد، و حالا عملاً حرفه‌ای شده است! ){/i}"
                I "{size=-3}لعنتی، دیگر نمی‌توانم تحمل کنم؛ دارم آب می‌روم!{/size}"

            scene 133 with hpunch # A still from the anim where the mc is at his deepest
            stop sound
            play sound "audio/sexfx/Male_groan3.mp3"
            I "آآه!"

            scene 133 with hpunch # Reuse
            play sound "audio/sexfx/Male_groan4.mp3"
            I "هانگ!"
            E "*قورت دادن*"
            I "{size=-3}واقعاً همه را قورت داد؟{/size}"
            I "{size=-3}خیلی شدید بود، بهتر است برگردم به رختخواب.{/size}"
            I "{size=-3}شب بخیر، عشق من.{/size}"
            stop music fadeout 3.0

            scene black with dissolve
            $ renpy.pause(1)

            "خودت را تمیز می‌کنی و به رختخواب می‌روی."

        "بین سینه‌هایش بکشم!" if pyjamas_two == 1 or pyjamas_three == 1:
            I "{i}( برای مالیدن آلت روی سینه‌هایش جای مناسب دارد! فقط باید جای خودم را تنظیم کنم. ){/i}"

            scene black with dissolve
            $ renpy.pause(1)

            "لباس‌هایت را درمی‌آوری و روی او می‌آیی، و آرام جای خودت را تنظیم می‌کنی تا او را بیدار نکنی."

            scene 138 with dissolve # It'll now show the mc on top of Emi, resting his dick between her tits.
            I "{i}( سینه‌هایش برای آلت من اندازه عالی دارند! ){/i}"
            I "{i}( باید آرام پیش بروم؛ نمی‌خواهم بیدار شود! گرچه اگر بیدار شود احتمالاً خوشش می‌آید. ){/i}"
            I "{i}( اما فکر نمی‌کنم اگر به هر دلیلی بیدار باشد، باز هم اینقدر هیجان‌انگیز باشد. ){/i}"

            if pyjamas_two == 1:
                scene 139 with dissolve # Animation - Same as above but he is slowly fucking her tits.
                play sound "audio/sexfx/Male_BreatheHeavy.mp3" loop
                I "{size=-3}ممم، دوستش داری؟ دوست داری [emcrole] تو آلتش را بین سینه‌هایت بکشد؟{/size}"
                I "{size=-3}لعنتی، سینه‌هایت عالی‌اند! چقدر بزرگ‌اند!{/size}"
                I "{size=-3}به خاطر دارم چند سال پیش تقریباً سینه نداشتی، و حالا داری با [hrole] رقابت می‌کنی!{/size}"
                I "{size=-3}لعنتی، چرا همین الان [hrole] به ذهنم آمد؟{/size}"
                I "{size=-3}آه، تمرکز کن [mcname]! روی سینه‌های جلوی خودت تمرکز کن!{/size}"

                scene 140 with dissolve # Animation - Same as above but a different angle.
                I "آه!"
                I "لعنتی، داری مرا دیوانه می‌کنی!"
                E "ممم."
                I "{size=-3}لعنتی، بیدار می‌شود؟{/size}"
                I "{size=-3}امی؟{/size}"
                "..."
                I "امی؟ بیدار شدی؟"
                "..."
                I "{i}( شاید فقط یک واکنش غریزی باشد. ){/i}"
                I "{size=-3}آه لعنتی، فکر بیدار شدنش مرا به مرز می‌رساند؛ دیگر نمی‌توانم خودم را کنترل کنم!{/size}"

            if pyjamas_three == 1:
                scene 139a with dissolve # Animation - Same as above but he is slowly fucking her tits.
                play sound "audio/sexfx/Male_BreatheHeavy.mp3" loop
                I "{size=-3}ممم، دوستش داری؟ دوست داری [emcrole] تو آلتش را بین سینه‌هایت بکشد؟{/size}"
                I "{size=-3}لعنتی، سینه‌هایت عالی‌اند! چقدر بزرگ‌اند!{/size}"
                I "{size=-3}به خاطر دارم چند سال پیش تقریباً سینه نداشتی، و حالا داری با [hrole] رقابت می‌کنی!{/size}"
                I "{size=-3}لعنتی، چرا همین الان [hrole] به ذهنم آمد؟{/size}"
                I "{size=-3}آه، تمرکز کن [mcname]! روی سینه‌های جلوی خودت تمرکز کن!{/size}"

                scene 140a with dissolve # Animation - Same as above but a different angle.
                I "آه!"
                I "لعنتی، داری مرا دیوانه می‌کنی!"
                E "ممم."
                I "{size=-3}لعنتی، بیدار می‌شود؟{/size}"
                I "{size=-3}امی؟{/size}"
                "..."
                I "امی؟ بیدار شدی؟"
                "..."
                I "{i}( شاید فقط یک واکنش غریزی باشد. ){/i}"
                I "{size=-3}آه لعنتی، فکر بیدار شدنش مرا به مرز می‌رساند؛ دیگر نمی‌توانم خودم را کنترل کنم!{/size}"

            scene 141 with hpunch # It'll now show the mc deep into her boobs as he cums on her chest/neck.
            stop sound
            play sound "audio/sexfx/Male_groan4.mp3"
            I "آآه!"

            scene 141 with hpunch # Reuse
            play sound "audio/sexfx/Male_groan3.mp3"
            I "هانگ!"

            scene 142 with dissolve # It'll now show a close up shot of the cum on her neck/chest.
            I "{size=-3}لعنتی، شاید نباید روی او آب می‌بردم!{/size}"
            I "{size=-3}باید او را تمیز کنم!{/size}"

            scene black with dissolve
            $ renpy.pause(1)
            stop music fadeout 3.0

            "به دستشویی می‌روی تا دستمال برداری و منی را از روی او پاک کنی."
            "هنگامی که در حمام هستی، از این فرصت برای تمیز کردن خودت هم استفاده می‌کنی و بعد به رختخواب می‌روی."


        "برگرد بخواب!":
            I "{i}( واقعاً حوصله ندارم؛ فکر می‌کنم فقط برگردم بخوابم. ){/i}"
            stop music fadeout 3.0

            scene black with dissolve
            $ renpy.pause(1)

    $ renpy.pause(2)
    "صبح روز بعد، دوش می‌گیری و دوباره به جاده می‌روی."
    "بعد از چند ساعت رانندگی، چراغ بنزین روشن می‌شود و خوشبختانه پمپ بنزین چند کیلومتری آنجا است."

    scene 154 with dissolve # It'll now show them parked at the petrol pump, both outside the car and the mc looking at the pump.
    play music song_four
    I "این دستگاه چطور کار می‌کند؟"
    E "نمی‌دانم؛ شبیه هیچ‌کدام از پمپ‌هایی نیست که قبلاً استفاده کرده‌ام."
    E "فقط نازل را بلند می‌کنی و پمپ را روشن می‌کنی؟"
    I "مطمئن نیستم."

    scene 155 with dissolve # It'll now show an old hick fella standing looking at them with a smile.
    OH "سلام، برای کمک چیزی لازم دارید؟"
    I "او، امم، نمی‌توانم بفهمم چطور از پمپ استفاده کنم."
    OH "خب، چون باید شیر را باز کنم."
    OH "نمی‌توانم اجازه بدهم هر کسی بیاید و خودش بنزین بزند، مگر نه؟"
    I "ظاهراً نه."
    OH "نگران نباش، کار را برایت انجام می‌دهم."

    scene 156 with dissolve # It'll now show the old man standing in front of Emi as he looks at her chest.
    OH "*سوت می‌زند* الان اینجا چه داریم؟"
    OH "ای وای، چطور است کمی در اتاق عقب با اول‌بلی وقت بگذرانی؟"
    I "هی! دهنت را...!"

    scene 157 with dissolve # It'll now show Emi and the old man looking at the mc, mc is smiling and the old man is a little angry.
    E "آرام باش، [mcname]."
    E "او فقط یک پیرمرد است که کمی سرگرم می‌شود."
    I "فکر نمی‌کنم او..."
    E "به او حسادت می‌کنی؟ اوه، [mcname]، می‌دانی تنها مرد برای من فقط تو هستی."
    I "اما من-..."

    scene 158 with dissolve # It'll now show Emi walking off waving as the old man is at the pump
    E "*خنده* می‌روم دستشویی، در حالی که او بنزین می‌زند."
    E "مگر اینکه به صندلی دستشویی حسادت کنی؟"
    I "من حسادت نمی‌کنم!"
    I "{i}( خدا، دارم از این پیرمرد مزاحم محافظتش می‌کنم و این پاداش من است؟ ){/i}"
    I "{i}( *آه* شاید کمی زیاده‌روی کرده‌ام؛ می‌دانم در صورت نیاز از خودش دفاع می‌کند، و او هم فقط یک پیرمرد است؛ چه ضرری می‌تواند بزند؟ ){/i}"

    scene 159 with dissolve # It'll now show the old man looking at the mc with a smile.
    OH "فقط شوخی می‌کردم رفیق."
    OH "می‌دانم پیرمردی مثل من مقابل زنی با آن اندام خوشگل شانسی ندارد."
    OH "اما وقتی به سن من می‌رسی، باید از هر فرصتی استفاده کنی."
    I "{i}( او تازه چه نامی برایش آورد؟! ){/i}"
    I "{i}( آرام باش، [mcname]، او فقط یک پیرمرد است. ){/i}"
    OH "مرد خوش‌شانسی هستی؛ هرگز فراموشش نکن."

    scene black with dissolve
    $ renpy.pause(2)

    "پیرمرد مزاحم مخزن را پر می‌کند و بعد برای پرداخت، شما را به داخل می‌برد."

    scene 160 with dissolve # It'll now show the mc looking at the old man who is behind the counter inside an old gas station
    OH "مبلغش ۱۱۳ دلار است."
    I "اوه، حتماً؛ این هم ۱۲۰ دلار."
    OH "ممنونم، آقا."
    I "..."
    OH "..."
    OH "آقای محترم، چیز دیگری لازم دارید؟"
    I "بله، باقیمانده‌ام؟"
    OH "باقی‌مانده؟ آقا؟"

    scene 161 with dissolve # It'll now show the old man looking towards a window.
    OH "او، به نظر می‌رسد خانم رفتن به دستشویی را تمام کرده."
    I "*آه* بله."

    scene 162 with dissolve # Same as 160 but the old man is smiling
    OH "خدا نگهدار شما، رانندگی امنی داشته باشید."
    I "ممنون."

    scene black with dissolve
    stop music fadeout 3.0
    $ renpy.pause(2)


    "پمپ بنزین را با نفرت و خشم نسبت به پیرمرد مزاحم ترک می‌کنی."
    "اما بعد امی را می‌بینی که منتظر تو کنار کامیون ایستاده است و همه آن احساسات ناپدید می‌شوند."
    "دوباره سوار کامیون می‌شوی و بار دیگر راه می‌افتید."
    "بعد از چند ساعت دیگر رانندگی، گرسنگی و نیاز به کشیدن پاهایت را حس می‌کنی، پس وارد یک رستوران کوچک کنار جاده می‌شوی."

    scene 163 with dissolve # It'll now show the mc and Emi walking into a diner ( https://shadowcore.ru/environment/36009-fg-60s-diner.html )
    play music song_seven
    I "خب، اینجا ظاهراً، امم..."
    E "درسته؟ مثل یک رستوران کلاسیک دهه ۶۰ است!"
    E "عالی است!"
    I "بله، من هم همین فکر را داشتم."
    I "{i}( اینجا مثل گند است؛ هیچ‌وقت قرن بیست و یکم را شنیده‌اند؟ ){/i}"

    scene 164 with dissolve # It'll now show them at the counter where a mature waitress will be standing ( use the Lilith model but change her a bit ). ( https://shadowcore.ru/adult/25549-classic-diner-waitress-outfit-g8fg81f.html )
    W "عصر بخیر، چه کمکی می‌توانم به شما کنم؟"
    E "او نه، نمی‌دانم."

    scene 165 with dissolve # It'll now show Emi looking up at the menu in a thoughtful pose.
    E "همم، بگذار ببینم."
    E "همه‌اش خیلی خوشمزه به نظر می‌رسد!"
    E "خدای من، نمی‌دانم."
    I "لطفاً فقط یک پیتزا گوشت‌دار می‌خواهم."

    scene 166 with dissolve # Same as above but Emi is now looking at the waitress
    E "او، من هم همان را می‌خواهم!"
    E "راستش آنقدر هم زیاد نمی‌خورم، می‌توانیم یک پیتزا بزرگ سفارش بدهیم و تقسیم کنیم؟"
    I "بسیار خوب."
    E "او، او، و یک میلک‌شیک هم لطفاً."
    I "من فقط یک نوشابه می‌خواهم، لطفاً."
    W "همین الان آماده می‌شود؛ بنشینید و وقتی آماده شد برایتان می‌آورم."
    I "ممنون."
    E "سپاسگزارم."

    scene black with dissolve
    $ renpy.pause(1)

    scene 167 with dissolve # It'll now show Emi sitting in front of the mc as they sit with a smile.
    E "به نظر خانم خوبی می‌آید."
    I "بله، فکر کنم، واقعاً به آن فکر نکرده بودم."
    E "فکر می‌کنی زیباست؟"
    I "چه؟ از [hrole] هم پیرتر به نظر می‌رسد!"

    scene 168 with dissolve # Same as above but she is unamused
    E "خب؟ منظور تو این است که زن‌های مسن زشت هستند؟"
    E "منظورت این است که وقتی پیر شدم، دیگر مرا دوست نخواهی داشت؟"
    I "چی؟ نه! من، امم، فقط..."

    scene 169 with dissolve # Same as above but Emi is laughing.
    play sound "audio/emi_giggle.mp3"
    E "ههاهاها!"
    E "گاهی آدم چقدر به سادگی می‌توانی را تحریک کند."
    I "اوخ."
    E "متأسفم، نمی‌توانستم خودم را نگه دارم. دوست دارم تو را آشفته ببینم."
    I "حدس می‌زنم با وجود اینکه با هم رابطه داشتیم، هنوز هم [erole] کوچک و مزاحم من باشی!"

    scene 167 with dissolve # Reuse
    E "بله، و هیچ‌وقت فراموشش نکن!"
    E "اما کنجکاوم؛ چه چیزی در او برایت اینقدر زشت است؟ سنش؟"
    I "هرگز نگفتم زشت است!"
    E "پس مشکل چیست؟ او را جذاب می‌دانی یا نه؟"

    menu:
        "بله، فکر می‌کنم جذاب است!":
            $achievement.grant("hot_waitress")
            init:
                $achievement.register("hot_waitress")
                $achievement.sync()
            $achievement.sync()
            $ waitress_li += 1
            I "فکر کنم خودش هم خیلی جذابه."

            scene 170 with dissolve # It'll now show a shot in front of the waitress who is standing at the counter with her back to them, we see her face.
            E "{size=-6}فکر می‌کنی جذابه؟{/size}"
            E "{size=-6}من فقط پرسیدم جذاب به نظر میاد یا نه، ولی اصلاً انتظار این حرف‌ها را نداشتم!{/size}"

            scene 172 with dissolve # Same as 167 but she is a little shocked.
            I "تو پرسیدی، من هم جواب دادم."
            E "هوم، الان از نحوهٔ حرف زدنم پشیمونم."
            E "ولی فقط اون رو؟ یا همهٔ زنان بزرگ‌تر را جذاب می‌دانی؟"
            E "*پف!* فکر می‌کنی [hrole] هم جذاب است؟"
            I "وای، این چه حرف چرندییه؟"

            scene 168 with dissolve # Reuse
            E "جدی؟ [hrole] برای کسی که با [erole] رابطه دارد خیلی زیاد است؟"
            I "هوم، حدس می‌زنم حرفت منطقیه."
            E "پس؟"
            I "من جواب این را نمی‌دهم."
            E "*پف‌ف!* چقدر خوشحال‌نشدی."

        "اون یه کم برای من خیلی مسن‌تره.":
            I "بدجوری بدقیافه نیست، فکر کنم، ولی یه کم برای من مسن‌تره."
            E "پس طرفدار خانم‌های بالغ نیستی، هان؟"
            I "فکر کنم نه."

    scene black with dissolve
    $ renpy.pause(1)

    if waitress_li == 1:
        "پیشخدمت کمی بعد با غذا و نوشیدنی‌هایتان می‌آید."
        "وقتی برای رفتن برگشت، نگاهی انداخت و چشمک زد؛ کمی گیج شدی، ولی زیاد به آن فکر نکردی."
    else:
        "پیشخدمت کمی بعد با غذا و نوشیدنی‌هایتان می‌آید."

    scene 173 with dissolve # Same as 167 but they both have food in front of them ( Emi burger with just cheese and a milkshake, Mc burger and very large coke.
    E "مم، بویش عالی است!"
    I "آره، ولی ببین این نوشیدنی چقدر بزرگه!"
    E "خیلی هم بزرگه، بله."

    scene 174 with dissolve # It'll now show Emi taking a bite out of her burger
    $ renpy.pause(2)

    scene 175 with dissolve # Same as above but her mouth is full, she has pulled the burger away and is looking off to the side thinking.
    E "*چپ‌چپ* *چپ‌چپ*"
    E "*قورت*"
    "..."

    scene 176 with hpunch # Same as above but she has no food in her mouth and she is looking at the mc with a big smile.
    E "وای، چقدر خوشمزه است!"
    E "تاکنون چیزی شبیه بهش نخوردم؛ طعمش عجیبه، اما عجیبی خوشمزه."
    E "مم، یکی امتحان کن، [mcname]!"

    scene 177 with dissolve # It'll now show the mc looking down as he holds the burger
    I "عطرش چقدر خوشمزه است."
    E "طعمش را امتحان کن."

    scene 178 with dissolve #Same as above but the mc has moved the burger closer to his mouth ( still pov ).
    I "*چپ‌چپ* *چپ‌چپ*"
    I "*قورت*"
    "..."

    scene 179 with dissolve # Same as 176 but she isn't smiling as much.
    I "خدا، این چقدر خوبه."
    I "چقدر طعم دار است!"
    I "مم، لعنتی عالیه."
    E "درسته؟"

    scene 174a with dissolve # Reuse
    I "خب، فکر کردی قرار است به [hrole] چه بگویی؟"

    scene 175a with dissolve # Reuse
    E "*چپ‌چپ* *چپ‌چپ*"
    E "*قورت*"

    scene 180 with dissolve # She has now put the burger down and is taking a sip of the milkshake while looking off to the side.
    play sound "audio/straw_suck.mp3"
    E "*چُس* *چُس*"
    E "*قورت*"
    "..."
    I "امی، می‌دانم که وقت می‌کشی."

    scene 181 with dissolve # Same as above but she is looking at the mc.
    $ renpy.pause(2)

    scene 180 with dissolve # Reuse
    play sound "audio/straw_suck.mp3"
    E "*چُس* *چُس*"
    E "*قورت*"

    scene 180 with hpunch # Reuse
    I "امی!"

    scene 182 with dissolve # Same as 168 but food on the table.
    E "*آه* هنوز نمی‌دانم چه بگویم."
    E "فکر می‌کردم بهتر است همونجا حرف‌هایم را پیدا کنم."
    I "به نظر نمی‌رسد بهتر باشد چیزی آماده کنی؟"
    E "فقط می‌خواهم توضیح بدهم چه اتفاقی افتاده."
    E "همیشه می‌داند از کوچکی به تو علاقه‌مندان بودهام."
    I "شک دارم فکر می‌کرد آن دلخوشی کوچک روزی به رابطهٔ جنسی و شروع رابطهٔ عاشقانه برسد."

    scene 183 with dissolve # Same as above but slight difference.
    E "وای، می‌دانم که می‌فهمد؛ او را می‌شناسی؛ روح آزاد دارد."
    I "من خیلی مطمئن نیستم، امی؛ فکر می‌کنم آماده کردن چند حرف بهتر باشد."
    E "هوم، ببینم قبل از رسیدن بتوانم چیزهایی جمع کنم."
    E "اما الآن می‌خواهم روی این پیتزا خوشمزه تمرکز کنم!"
    I "*آه* چرا باید خودم را اذیت کنم؟"

    scene black with dissolve
    $ renpy.pause(1)

    "روی میز برای یک غذا خوشمزه با امی نشسته‌ای و کمی صحبت می‌کنید، اما حواستان بیشتر روی غذاست!"

    scene 184 with dissolve # It'll now show Emi sitting back in her seat, looking full.
    I "اوف، چقدر سیرم!"
    E "آره، من هم."
    E "یک لقمهٔ دیگر هم نمی‌توانم بخورم!"

    scene 185 with dissolve # It'll now show the mc looking at the waitress who is standing at the table holding a menu ( if possible ).
    W "از منوی دسر چیزی میل دارید، عزیزان؟"
    I "نه ممنون، ما بیش از حد س-..."

    scene 186 with hpunch # It'll now show the mc looking at Emi who is sat up, looking at the waitress happy.
    E "اووو، دسرها"
    I "*آه*"
    I "تو هرچی دوست داری بگیر؛ آن نوشابه مستقیم از توی من رد شد؛ می‌روم دستشویی پسران."
    E "هوم، پس بیایید دربارهٔ دسرها حرف بزنیم..."
    stop music fadeout 3.0

    scene black with dissolve
    $ renpy.pause(2)

    scene 187 with dissolve # It'll now show the mc standing at a sink in the bathroom, washing his hands. ( https://www.daz3d.com/high-school-toilet )
    I "{i}( این دستشویی از آنچه فکر می‌کردم بهتر است. ){/i}"
    I "{i}( برای دستشویی کنار جاده خیلی تمیزه، البته اگر به فیلم‌ها باور داشته باشی. ){/i}"
    I "{i}( فکر کنم این اولین باریه که خودم وارد یکی می‌شوم. ){/i}"
    I "{i}( آره، بهش فکر کنم، هیچ‌وقت از شهرم ندیدم. ){/i}"
    I "{i}( کمی افسرده‌کننده است؛ فکر کنم باید برای تعطیلاتم برنامه‌ریزی کنم! ){/i}"

    if waitress_li == 1:
        play sound "audio/door_open.mp3"
        $ renpy.pause(2)

        play sound "audio/high_heels2.mp3"
        $ renpy.pause(2)
        I "امی؟"

        scene 189 with hpunch # It'll now show the waitress behind the mc at the sinks.
        W "تقریباً!"
        play music song_ten
        I "وا!-"
        I "تو اینجا چه می‌کنی؟"
        W "فکر کردم یه سر بزنم ببینم، عسل، می‌خوای دستت را بگیرم؟"
        I "ببخشید، همیشه وارد دستشویی مشتری‌ها می‌شوی؟"

        scene 190 with hpunch # The mc has now turned around
        W "بیا خجالت را کنار بگذار، قندم."
        W "شنیدم وقتی بیرون به دوست‌دختر کوچکت گفتی، فکر می‌کنی من جذابم."
        W "می‌خواهی تجربهٔ بودن با یک زن واقعی را داشته باشی؟"
        I "چی-..."
        I "{i}( اوه، دارد از وقتی حرف می‌زند که امی پرسید فکر می‌کنم پیشخدمت جذاب است یا نه! ){/i}"
        I "{i}( لعنتی، چه کار کنم؟ او جذابه، شکی نیست، و معلومه خیلی مشتاق است. ){/i}"
        I "{i}( ولی امی چی؟ واقعاً می‌توانم این را به او بزنم؟ ){/i}"
        I "ببخشید، ولی دوست‌دخترم بیرون منتظر من است."
        W "نگرانش نباش؛ چند دسر رایگان برایش آوردم، مزاحم ما نمی‌شود."
        I "{i}( لعنتی، چه کار کنم؟ ){/i}"
        menu:
            "او را کنار بزن!":
                scene 191 with hpunch # It'll now show the mc pushing her away a little as she looks shocked.
                I "ببخشید، نمی‌توانم."
                I "مهم نیست چقدر جذاب باشی؛ من دو-دوست‌دخترم را دوست دارم!"

                scene 192 with dissolve # It'll now show the mc walking out of the bathroom
                W "دختر خوش‌شانسیه."
                W "اگر بینتان به هم خورد، می‌دانی کجا مرا پیدا کنی، عسل."
                I "هه، در ذهنم می‌ماند."

                scene black with dissolve
                stop music
                $ renpy.pause(2)

            "کمی خوش بگذران!":
                $ waitress_fun += 1
                $achievement.grant("bathroom_fun")
                init:
                    $achievement.register("bathroom_fun")
                    $achievement.sync()
                $achievement.sync()
                scene 190 with dissolve # Reuse
                I "فکر کنم کمی تفریح ضرر ندارد."
                W "این بهتره!"

                scene 194 with dissolve # It'll now show them kissing.
                W "*موآه*"
                I "مم!"

                scene 195 with dissolve # It'll now show her walking towards one of the toilet cupicals.
                I "کجا می‌روی؟"
                W "به دفترم، چرا همراه من نمی‌آیی؟"
                I "فقط برو و من را متوقف کن!"

                scene black with dissolve
                stop music
                $ renpy.pause(2)

                scene 196 with dissolve # It'll now show the mc standing in front of the waitress who is sitting on the toilet naked and the mc is fully clothes.
                play music song_eight
                I "لباس‌های تو کجا رفت؟"
                W "آنها را انداختم توی کابین بعدی. الان نباید مزاحم باشند، اینطور نیست عسل؟"
                W "راستی، چرا هنوز شلوارت را پوشیدی؟"

                scene black with dissolve
                $ renpy.pause(1)
                ## Play sound of zipper coming down.

                scene 197 with dissolve # It'll now show a different angle and the mc has his pants off, dick out and she has her hands on his legs.
                W "وای، واقعاً شاید از حد درشت باشیم؟"
                I "فقط کمی؟"
                W "جالب است، ولی بزرگتر هم دیده‌ام."
                I "واو، تو بهترین در بالا بردن اعتمادبه‌نفس مردی؟"
                W "آه، ببخشید، عزیزم. ناراحت شدی؟"
                W "بیا، مامان جبرانش می‌کند."
                I "{i}( مامان؟ چرا این حرف آلت من را تپید؟ ){/i}"

                scene 198 with dissolve # It'll now show her licking the tip of his dick.
                W "*لیس*"
                W "مممم!"
                I "آه، حس فوق‌العاده‌ای است!"
                W "هنوز هیچی حس نکردی!"

                scene 199 with hpunch # It'll now show her with 50% of the mcs dick in her mouth.
                I "آه!"
                W "*مچ!*"

                scene 200 with dissolve # Animation - Same as above but she is sucking his dick.
                play sound "audio/sexfx/blowjob.mp3" loop
                I "خدا! مممم!"
                W "*مک* *مچ*"
                I "{i}( معلوم است تجربهٔ بیشتری از امی دارد. ){/i}"
                I "{i}( منظورم این نیست که امی بلد نیست، اما این حس... آه! هیچ‌وقت چیزی شبیه این را تجربه نکرده‌ام! ){/i}"
                W "*سرفه*"
                I "لعنتی، داری مرا می‌کشی!"
                I "آن حرکت کوچکی که با زبانت می‌کنی، حسش فوق‌العاده است!"
                stop sound

                scene 201 with dissolve # It'll now show her pushing her tits together with the mcs dick between them.
                W "امیدوارم مانعت نباشد اگر مدتی از سینه‌هایم استفاده کنم، عسل."
                W "فکم دارد درد می‌گیرد!"
                I "شوخی می‌کنی؟ ببین اینا چقدر بزرگن؛ اصلاً مانع نیستم!"

                scene 202 with dissolve # Animation - Same as above but the mc is fucking her tits.
                W "مممم، خیلی وقته؛ باور نمی‌کنی اینجا چند نفر می‌بینم."
                W "اینجا بیشتر وقت‌ها مثل شهر ارواح است."
                W "داشتن یک اسباب‌بازی تازه اینقدر خوشگذرانه است!"
                I "آه!"
                I "اگر همیشه اینقدر خلوت است، چطور اینجا می‌تواند باز بماند؟"
                W "شکر رئیس‌م را؛ دیوانه‌وار ثروتمنده."
                I "اما اگر هیچ‌کس نمی‌آید، چطور سودآور است؟"
                W "نیست؛ سال‌هاست اینجا رو به ورشکستگی است!"
                W "اما متعلق به همسر مرحومش بوده، پس برای احترام به یاد او آن را باز نگه داشته."
                I "آه! فهمیدم."
                W "ببخشید، کمی طولانی حرف زدیم و به این آلت زیبا توجهی که لازم دارد نکردم."

                scene 204 with dissolve # It'll now show her bending over the toilet, looking over her shoulder at the mc who is standing behind her.
                W "لطفاً اجازه بده توجهی که شایسته است به او داشته باشم!"
                W "هر سوراخی دوست داری استفاده کن."
                I "واقعاً؟ هر کدام؟"
                W "هوم، همین را گفتم، عسل."
                I "خب، در این صو-..."
                play sound "audio/door_open.mp3"
                $ renpy.pause(1)
                E "[mcname!c]؟"

                scene 205 with hpunch # It'll now show the mc looking at the top of the qubical.
                I "{i}( لعنتی، امی است! ){/i}"
                E "[mcname!c]؟ تو اینجا هستی؟"
                I "اوه، آره، چی شده؟"
                E "مدت‌هاست اینجا هستی؛ حالت خوبه؟"
                I "آره، آن غذا خوب نشسته؛ می‌دانی غذای رستوران کنار جاده چه شکلی است."
                W "{size=-6}هی! غذای من اشکالی ندارد!{/size}"
                I "{size=-6}شش، فقط می‌خواهم او را بروم. {/size}"
                E "وای، حالت خوبه؟"
                I "آره، خوب می‌شوم؛ تا یک دقیقه بیرون می‌آیم."
                E "باشه، زیاد طول نده."
                I "طول نمی‌دهم."
                play sound "audio/door_close.mp3"
                $ renpy.pause(1)

                scene 206 with dissolve # It'll now show the mc looking down at his dick, resting on the womans ass crack.
                I "{i}( لعنتی، جای ضعیفی بود! ){/i}"
                I "{i}( اگر همینجا می‌آمد؟ مرا اینطور می‌دید؟ در آستانهٔ رابطه با غریبه‌ای که همین الان در رستوران دیدم؟ ){/i}"
                I "{i}( لعنتی، نمی‌توانم ریسک برگرداندن او را بکنم؛ هر چقدر هم نمی‌خواهم، باید بروم! ){/i}"

                scene 208 with dissolve # It'll now show the mc leaving the stall
                W "هی، کجا می‌روی؟"
                I "ببخشید، نمی‌توانم ریسک دیدنمان را بکنم!"
                I "کاش می‌توانستم دیوانه‌وار با تو باشم، اما اینجا خیلی پرخطر است."

                scene black with dissolve
                stop music
                $ renpy.pause(2)

                "از دستشویی بیرون می‌آیی، مقداری پول به پیشخدمت می‌دهی و دوباره راه می‌افتایی."

    else:
        scene 192 with dissolve # Reuse
        I "{i}( مطمئنم امی عاشق این می‌شود، آفتاب، دریا و آرامش برای یک هفته کامل! ){/i}"
        I "{i}( به درک، هرگز تعطیلات نرفته‌ام؛ دو هفته شود! ){/i}"

        scene black with dissolve
        $ renpy.pause(1)

        scene 209 with dissolve # It'll now show the mc sitting back down in front of Emi with some deserts in front of her.
        play music song_four
        I "چند دسر گرفتی؟"
        E "فقط چندتا؛ فکر کردم بتوانیم با هم امتحان کنیم."
        I "اوف، برای من نه؛ خیلی سیرم."
        E "آه، فکر می‌کردم کمی خوشمزهٔ بعد از غذا دوست داشته باشی."
        E "هوم، شاید یک دسر دیگر داشته باشم که بهش علاقه‌مند باشی..."

        scene 210 with hpunch # It'll now show under the table where Emi has her foot on the mcs dick/pants
        I "امی! داری چه می‌کنی؟"
        E "چی؟ دوست نداری؟"
        I "اخیرها واقعاً رفتار عجیبی داری؛ همه‌چیز خوبه؟"
        E "آره، فقط حس می‌کنم کمی سکسوالیتم را کشف کنم؛ مانع نیستی، نه؟"
        I "اوه، نه."
        E "خوب، پس؟"
        menu:
            "اجازه بده ادامه بده!":
                I "پس یک دسر بعدازغذا الان عالی به نظر می‌رسد."
                E "خوب، کمی باید مرا یاری کنی..."
                I "آه، درست!"

                scene black with dissolve
                $ renpy.pause(1)

                "فضای زیادی زیر میز نیست و برای پایین کشیدن شلوار دچار سختی می‌شوی، پس آن را از زیپ بیرون می‌آوری."

                scene 211 with dissolve # Same as above but his dick is out and she has her feet wrapped around it.
                E "همیشه می‌گویی رفتار عجیبی دارم چون سکسوالیتم را کمی آشکارتر نشان می‌دهم، اما تو وسط رستوران هستی و آلت سفتت بیرون است!"
                E "*تسک* *تسک* عزیز [emcrole]!"
                I "می‌دانی کنار تو کنترل خودم سخت است."
                E "ببینیم می‌توانی خودت را کنترل کنی وقتی این کار را می‌کنم!"

                scene 212 with hpunch # Same as above but slight change
                I "آه!"
                I "لعنتی، کف پاهایت چقدر نرم روی آلت من حس می‌شود!"
                E "فکر می‌کنم مرطوب کردن روزانه مهم است؛ همینطور صاف می‌مانند."
                I "اوف، می‌فهمم، چقدر نرم‌اند."
                E "می‌توانم حس کنم آلتت زیر پاهایم می‌جهد؛ واقعاً دوست داریش، نه؟"
                I "مممم، واقعاً دوست دارم!"
                I "آه، لعنتی!"

                scene 213 with dissolve# Same as above but different angle
                I "نمی‌توانم توصیف کنم این حس چقدر عالی است."
                E "بهتر از رابطهٔ جنسی؟"
                I "هی، اینطور نیست، اما خیلی نزدیک است."
                I "مممم!"
                I "{i}( پوست ابریشمین و صافش روی آلت من حس بهشتی دارد! ){/i}"
                I "{i}( و طوری که انگشتانش را دور سر آلت می‌پیچد—لعنتی حس فوق‌العاده‌ای است! ){/i}"
                I "دیگر نمی‌توانم تحمل کنم؛ دارم انزال می‌کنم!"

                scene 214 with hpunch # It'll now show a still from the anim but the mc is cumming.
                play sound "audio/sexfx/Male_groan3.mp3"
                I "آه!"

                scene 214 with hpunch # Reuse
                play sound "audio/sexfx/Male_groan4.mp3"
                I "هه‌ن!"

                scene 215 with dissolve # It'll now show a shot of Emi's feet with cum on them.
                I "وای، این... شدید بود!"
                E "*خند* می‌فهمم از آن کثیفی چسبناک که روی پاهایم گذاشتی."
                I "ببخشید."
                E "نه، خوبه؛ انگشتان پام را گرم می‌کند."
                I "چرا هم زشت به نظر می‌رسد، هم سکسی؟"
                E "چون تو عجیبی؟"
                I "هوم، ممکنه."
                E "*خند* چند دستمال بده."

                scene black with dissolve
                stop music fadeout 3.0
                $ renpy.pause(1)

                "چند دستمال به او می‌دهی تا اسپرم روی پاهایت را پاک کند، و کمی بعد دوباره خودت را روی جادهٔ آزاد می‌بینی."

            "من پاهارا دوست ندارم!":
                I "من خیلی طرفدار پا نیستم، امی."
                E "واقعاً؟"
                I "هوم، کمی من را می‌ترسانند."
                E "هوم، فهمیدم، یادم می‌ماند."
                scene black with dissolve
                stop music fadeout 3.0
                $ renpy.pause(1)


    scene black with dissolve



    "شب فرا می‌رسد و جای دیگری برای خوابیدن پیدا می‌کنی."

    scene 216 with dissolve # It'll now show the mc and Emi in a new motel room and they'll be in bed watching TV.
    play music song_eleven
    I "چرا خواستی شب دیگر را در موتل بمانی؟ بیست دقیقه دیگر روی جاده و می‌رسیدیم به خانهٔ [hrole]."
    E "چون نمی‌خواستم وسط شب برسیم."
    E "بعلاوه، لازم است کمی فکر کنم چه بگویم."
    I "فکر می‌کردم همه‌چیز را برنامه‌ریزی کرده‌ای؟"
    E "خب، شاید کمی."

    scene 217 with dissolve # It'll now show the mc looking at her ( POV )
    I "ناراحتی، نه؟"
    E "چی؟ البته نه!"
    E "اینقدر مسخره مباش."
    I "ها، می‌دانستم؛ تو استرس داری."
    E "خب اگر استرس دارم چه؟ چند نفر را می‌شناسی که باید به [hrole] خود توضیح دهند چرا با [emcrole] خود رابطه دارید؟"
    E "فکر می‌کنم حق دارم کمی نگران باشم."

    scene 218 with dissolve # Same as above but she is looking at the mc a little worried.
    I "موافقم؛ اگر نگران نبودی، من می‌ترسیدم."
    E "فکر می‌کنی چه بگوید؟ همیشه خیلی آرام بوده، ولی اگر این موضوع برایش زیاد باشد؟ حتی برای او."
    I "مطمئنم خوب خواهد شد؛ می‌دانی او چطور است."
    E "پس چرا خودت همراه من نمی‌آیی؟"
    I "چون نمی‌دانم فکر می‌کند از تو سوءاستفاده کردم یا نه، و اگر اینطور فکر کند، من مرد مرده‌ایم."
    I "به همین دلیل باید تنها بروی و کمی وضعیت را بررسی کنی."
    E "هوم."
    E "*آه*"
    E "فکر کنم یکی باید کمی آرومم کنه."

    scene 219 with dissolve # It'll now show her turned towards her as she runs her finger down his chest.
    E "فکر می‌کنی بتونی کمکم کنی؟"
    I "مطمئنم یه چیزی دارم که آرومت می‌کنه."
    E "اوه؟ اون دیگه چیه؟"
    I "دستت رو یه کم پایین‌تر ببر، زود پیداش می‌کنی."

    scene 220 with dissolve # It'll now show her moved her hand down to his belly.
    E "اینجاست؟"
    I "یه‌کم پایین‌تر."

    scene 221 with dissolve # Same as above but she is a little lower, at the base of the dick but we don't see the dick
    E "اینجا؟"
    I "تقریباً رسیدی."
    E "اوه..."

    scene 222 with hpunch # It'll now show her hand wrapped around his cock.
    E "منظورت حتماً همینه!"
    E "هوم... وقتی استرس دارم، این واقعاً آرومم می‌کنه؛ انگار یه توپ ضد استرسِ درازه."
    I "هه، آره، فقط خیلی محکم فشارش نده."
    E "*خنده‌ی ریز*"

    scene 223 with dissolve # Animation - Same as above but it's an animation.
    I "ممم!"
    E "خوشت میاد؟ حس خوبی داره؟"
    I "فوق‌العاده‌ست! حس می‌کنم تمام روز داشتی سر به سرم می‌ذاشتی."
    I "بالاخره دارم یه نفسی می‌کشم!"
    E "چی؟ من که سر به سرت نذاشتم."
    I "بی‌خیال، تمام روز یه‌جوری رفتار کردی؛ حتی می‌شه گفت یکم هرزه‌وار؟"
    E "شاید یه‌ذره."
    E "ناراحتت کرد؟ اینکه توی جمع یکم، اِم، بی‌خیال‌تر بودم؟"
    I "به نظرم خیلی بیشتر از بی‌خیالی بود."
    I "آه!"
    E "اوه؟ پس چه‌جوری توصیفش می‌کنی؟"
    I "نمی‌دونم؛ انگار از انجام دادن کارها جلوی بقیه کیف می‌کردی."
    I "تقریباً انگار از برهنه بودن جلوی مردم خوشت می‌اومد، انگار می‌خواستی خودت رو به بقیه نشون بدی یا همچین چیزی."
    E "این ناراحتت می‌کنه؟"
    I "شاید یه‌کم؟ نمی‌دونم؛ می‌دونی که برهنه‌گرا بودن [hrole] چیز تازه‌ای برام نیست، ولی بازم..."
    E "هنوز جواب سوالم رو ندادی؛ اگه بخوام جلوی مردم برهنه باشم، ناراحت می‌شی؟"

    menu:
        "فکر کنم نه.":
            $ nudist += 1
            E "واقعاً؟ خوبه که می‌دونم."
            I "چرا؟ چه نقشه‌ای داری؟"
            E "*خنده‌ی ریز* خودت می‌فهمی."

        "آره، ناراحتم می‌کنه!":
            E "حدس می‌زدم، ولی اشکالی نداره؛ فقط می‌خواستم یه چیز تازه رو امتحان کنم."
            I "ببخشید، ولی واقعاً معذبم می‌کنه."
            E "اشکالی نداره؛ در هر صورت ترجیح می‌دم فقط برای تو خودنمایی کنم."

    scene black with dissolve
    ## Play sound of clothes rustling
    $ renpy.pause(1)

    scene 225 with dissolve # It'll now show Emi on all fours as she looks over her shoulder
    E "بسه دیگه؛ می‌خوام سوارم بشی [emcrole]!"
    I "چشم خانم!"

    scene 226 with dissolve # It'll now show Emi on her side and the mc with his dick resting on her pussy
    I "فکر نکنم هیچ‌وقت از دیدنت توی این حالت خسته بشم."
    E "آره؟ خوشت میاد [erole]ت رو این‌قدر آسیب‌پذیر ببینی؟"
    I "دروغ نمی‌گم، امی، فوق‌العاده‌ای!"
    E "پس منتظر چی هستی؟ زود باش بکنم!"

    scene 227 with dissolve # Animation - Same as above but he is fucking her pussy.
    play sound "audio/sexfx/emi_sex1.mp3" loop
    E "*ناله‌های آرام*"
    I "آه!"
    E "لعنتی! وایسا... وایسا نکن!"
    I "چطور هنوز این‌قدر تنگی؟!"
    E "ممم، نمی‌دونم؛ با این آلت گنده که مدام توی من فرو می‌ره، آدم فکر می‌کنه باید حسابی گشاد شده باشم."
    I "گشاد مثل... آره."
    E "دیگه نمی‌تونم خیلی ادامه بدم!"

    scene 228 with dissolve # Animation - Same as above but a different angle and slower.
    E "چی؟ چرا سرعتت رو کم کردی؟"
    I "چون تازه شروع کردیم؛ نمی‌خوام زود ارضا بشی."
    E "این‌جوری که نمی‌شه [mcname]! می‌تونم ارضا بشم و باز هم ادامه بدیم!"
    E "خواهش می‌کنم محکم‌تر بکنم و بذار ارضا بشم!"
    menu:
        "بذار ارضا بشه!":
            scene 228 with dissolve # Same as 227 but faster than 227.
            I "می‌خوای ارضا بشی؟ باشه، بذار ارضا بشی!"
            E "آخخخ لعنتی!"
            E "آره! وایسا نکن!"
            E "همین‌طور اون کسِ کوچولوی تنگِ [erole]ت رو بکن!"
            E "محکم بزن، کاری کن روی آلتت به خودم بپیچم [emcrole]!"

            scene 229 with hpunch # Same as above but the mc is deep inside her as she cums.
            stop sound
            play sound "audio/sexfx/emi_cum1.mp3"
            E "آآه!"

            scene 229 with hpunch # Reuse
            play sound "audio/sexfx/emi_cum2.mp3"
            E "اوووه!"

            scene 230 with dissolve # It'll now show Emi collapsed on the bed, face down.
            E "*نفس‌نفس‌زدن*"
            E "این... *نفس‌نفس*... خیلی محشر بود!"
            I "هی، فکر نکن کارمون تموم شده؛ برگرد!"
            E "فقط... *نفس‌نفس* یه... *نفس‌نفس* دقیقه..."
            I "چرا همین حالا این‌قدر خسته‌ای؟ تازه شروع کرده بودیم!"
            E "نمی‌دونم، فکر کنم این چند روز خیلی هیجان‌انگیز بوده."

            scene black with dissolve
            ## Play sound of rustling on bed
            $ renpy.pause(1)

            scene 231 with dissolve # It'll now show Emi on her back, legs spread in the air as she looks at the mc with a smile.
            E "*فوو* خب، برای دور دوم آماده‌ام!"

        "با هم ارضا می‌شیم!":
            $ emi_no_cum += 1
            scene 232 with dissolve # Same as 228 but is has pulled his dick out and has stopped fucking her
            stop sound
            I "نه، هنوز نوبت ارضا شدنت نیست؛ با هم ارضا می‌شیم!"
            E "چی؟ نه، خواهش می‌کنم! این خیلی بی‌انصافیه!"
            I "بی‌انصافی؟ می‌خوای از بی‌انصافی حرف بزنی؟ چه‌جوری منصفانه‌ست که تو هر چند بار دلت بخواد ارضا می‌شی، ولی من با یه بار ارضا شدن دیگه از پا می‌افتم؟"
            E "*ناله‌ی غمگین* تقصیر من که نیست، خواهش می‌کنم [mcname]!"
            I "ببخشید، ولی باید با هم ارضا بشیم!"
            E "*آه* باشه."

            scene black with dissolve
            $ renpy.pause(1)

            scene 231 with dissolve # Reuse
            E "*فوو* خب، برای دور دوم آماده‌ام!"
            I "و هنوز نمی‌خوای ارضا بشی؟"
            E "نه، قرار نیست ارضا بشم؛ حالا ساکت شو و بکنم!"

    scene 233 with dissolve # Animation - Same as 231 but it's an animation and shows insertion.
    play sound "audio/sexfx/emi_sex1.mp3" loop
    E "ممم!"
    E "*ناله‌ی آرام* لعنتی!"
    I "آه!"
    E "لعنتی، وایسا نکن!"
    if emi_no_cum == 1:
        E "خیلی نزدیکم!"
        I "ممم، منم همین‌طور!"
    else:
        E "دوباره خیلی نزدیکم!"
        I "لعنتی، منم همین‌طور!"

    scene 234 with dissolve # Animation - Same as above but different angle.
    E "فقط یه‌کم دیگه، خواهش می‌کنم!"
    I "*غرش* دیگه نمی‌تونم خیلی نگه دارم."
    E "خواهش می‌کنم، هنوز نه!"
    E "ممم!"
    I "آه!"
    E "لعنتی، خیلی نزدیکم؛ فقط یه دقیقه‌ی دیگه!"
    I "یه دقیقه‌ی کامل؟"
    E "*نفس‌نفس* می‌تونی، قهرمان!"
    I "آه، قهرمان؟"
    E "ممم، حس کردم الان وقتشه قهرمان‌بازی دربیاری..."
    E "لعنتی، خب، دارم ارضا می‌شم!"
    I "منم همین‌طور!"

    scene 235 with hpunch # Same as above but the mc is deep inside her
    stop sound
    play sound "audio/sexfx/emi_cum1.mp3"
    E "آآه!"

    scene 235 with hpunch # Reuse
    play sound "audio/sexfx/Male_groan4.mp3"
    I "آآه!"

    scene 236 with dissolve # It'll now show them lay next to each other in bed.
    E "*نفس‌نفس‌زدن*"
    I "*نفس‌نفس‌زدن*"
    if emi_no_cum == 1:
        E "ممنون که *نفس‌نفس* گذاشتی ارضا بشم!"
    E "محشر بود!"
    I "*نفس‌نفس* آره، واقعاً بود."
    I "فقط امیدوارم کسی ما رو دید نزده باشه."
    E "بی‌خیال این حرف‌ها می‌شی؟ دیوارها که سوراخ دیدزنی ندارن."
    I "نمی‌دونم، اون مرد پذیرش رو دیدی؛ به اندازه‌ی مرد مسافرخونه‌ی قبلی چندش‌آور بود."
    E "*خمیازه* خب، امیدوارم از تماشا لذت برده باشه."
    I "امی! اصلاً نگرانت نمی‌کنه؟"
    E "ذره‌ای هم نه؛ حالا هیس، می‌خوام بخوابم."
    I "*آه* باشه، شب بخیر."
    E "شب بخیر عزیزم!"

    scene black with dissolve
    $ renpy.pause(3)

    if waitress_fun == 1:
        play sound "audio/door_knock.mp3"
        $ renpy.pause(2)

        scene 237 with dissolve # It'll show the mc's eyes open a little ( room is dark and blury ) - ( mc pov )
        $ renpy.pause(2)

        scene black with dissolve
        $ renpy.pause(2)
        play sound "audio/door_knock.mp3"
        $ renpy.pause(2)

        scene 238 with dissolve # Same as 237 but he seens the room clearly
        I "ها؟ این چی بود؟"
        play sound "audio/door_knock.mp3"
        $ renpy.pause(1)

        scene 239 with dissolve # It'll now show the mc looking at the hotel room door.
        I "یکی داره در می‌زنه؛ ساعت چنده؟"

        scene 240 with dissolve # It'll now show the mc with the door open and the waitress from the diner will be standing there in lingerie.
        W "سلام خوشگله!"
        I "چی... اینجا چی کار می‌کنی؟ دنبالمون اومدی؟"
        I "{i}( چرا اینجا بیرونه و لخته؟ ){/i}"
        W "*تس* خودت رو دست‌بالا نگیر عزیزم؛ رئیسم صاحب این مسافرخونه هم هست و اجازه داده مجانی اینجا زندگی کنم."
        W "ماشینت رو توی پارکینگ دیدم و فکر کردم شاید بخوای کاری رو که شروع کردیم تموم کنیم."
        I "شوخی می‌کنی؟ دوست‌دخترم، اِم، همین‌جاست."
        W "به‌نظر من که خوابِ خوابه، اتاق منم همین پایین راهروئه. نظرت چیه؟"

        menu:
            "یه‌کم دیگه خوش بگذرون!":
                $achievement.grant("more_fun")
                init:
                    $achievement.register("more_fun")
                    $achievement.sync()
                $achievement.sync()
                I "سخته که همچین پیشنهادی رو رد کنم."
                W "پس چرا پنج دقیقه‌ی دیگه نمیای اتاقم؟ اتاق ۶۶ هستم."
                I "میام."
                W "منتظرم نذار."

                scene black with dissolve
                $ renpy.pause(1)

                "در رو می‌بندی و سریع می‌ری دستشویی تا سر و وضعت رو مرتب کنی."
                "بعدش راهی اتاق پیشخدمت می‌شی."

                $ renpy.pause(2)

                scene 241 with dissolve # It'll now show the mc in the waitress' bedroom which is a nice room and she'll be laying on the bed.
                I "وای، اتاقت خیلی از اتاق ما بهتره."
                W "خب، عزیزم، من اینجا زندگی می‌کنم."
                W "وقتی اجاره نمی‌دم، می‌تونم یه‌کم خرج اتاقم کنم تا قشنگ بشه."
                I "منطقیه، ولی چرا این‌قدر از اتاق ما بزرگ‌تره؟"
                W "این اطراف مشتری زیادی برای صاحبش نمیاد، برای همین اجازه داد دیوار اتاق کناری رو بردارم."
                W "خب، می‌خوای درباره‌ی دکوراسیون حرف بزنیم یا میای منو بکنی؟"
                I "اِم، دومی!"
                W "خوبه!"

                scene 242 with dissolve # It'll now show the waitress bending over the side of the bed.
                W "اوه، مستقیم می‌ری سراغ اصل مطلب، عزیزم؟ خبری از پیش‌نوازی نیست؟"
                I "معمولاً پیش‌نوازی می‌کنم، ولی نمی‌خوام امی بیدار بشه و ببینه نیستم."
                W "هوم، عاقلانه‌ست."
                W "پس باید مستقیم بریم سراغ سکس!"
                W "ولی عجله نکن، می‌خوام ازش لذت ببرم."
                I "نگران نباش، مطمئنم بهت خوش می‌گذره."

                scene 243 with dissolve # It'll now show the mc with his dick lined up with her pussy
                W "زود باش عزیزم، منتظرم نذار."
                W "از وقتی توی دستشویی با هم بازی کردیم، کسَم خیسه."
                I "می‌دونی، تازه متوجه شدم اسمت رو نمی‌دونم."
                W "وای، چه بی‌ادبم من؛ اسمم سالیه، از آشناییت خوشوقتم عزیزم."
                I "هه، منم از آشناییت خوشوقتم، من [mcname] هستم."
                S "خب [mcname]، می‌خوای به حرف زدن ادامه بدی یا مغزم رو از کار بندازی؟"
                I "باشه!"

                scene 244 with dissolve # Animation - Same as above but it's an animation.
                play sound "audio/sexfx/waitress_sex.mp3" loop
                S "اووووه لعنتی! دقیقاً همون‌جاست!"
                I "آه!"
                S "یا خدا، این لذت وصف‌نشدنیه!"
                S "مممم! آه!"
                S "دقیقاً به جای درست می‌زنی!"
                S "یادم نمیاد این‌قدر بزرگ بودی!"
                I "{i}( عادت ندارم همچین کسی رو بکنم؛ به امی عادت کردم که تنگ و ظریفه، ولی این... فرق داره! ){/i}"
                I "{i}( تنگ نیست، ولی نمی‌شه گفت خیلی هم استفاده‌شده‌ست؛ توضیحش سخته، اما کردنش فوق‌العاده‌ست! ){/i}"

                scene 245 with dissolve # Animation - Same as above but a different angle.
                S "ممم، منو بکن!"
                S "آره، آره، آره!"
                S "یا خدا!"
                S "عجب چیزی هستی، عزیزم!"
                I "آه!"
                I "{i}( موقع سکس حسابی حرف می‌زنه! ){/i}"
                I "بیا اینجا!"
                S "داری چی کار می‌کنی؟"

                scene 246 with dissolve # Animation - It'll now show an animation of them fucking but they are standing up.
                S "آخ لعنتی!"
                S "مممم!"
                I "آه، لعنتی، این بهتره!"
                I "*نفس‌نفس*"
                S "ممممم، بکنم!"
                S "*ناله‌ی بلند*"

                scene 247 with dissolve # Animation - Same as above but different angle.
                I "*غرش*"
                S "ممم!"
                I "لعنتی، باید ارضا بشم!"
                S "آه! منم همین‌طور!"
                S "می‌خوام توی من ارضا بشی، [mcname]!"
                S "رحمم رو با مایعت پر کن!"
                menu:
                    "داخلش ارضا شو!":
                        scene 248 with hpunch # It'll now show the mc deep inside her.
                        stop sound
                        play sound "audio/sexfx/emi_cum2.mp3"
                        S "آخ لعنتی!"

                        scene 248 with hpunch # Reuse
                        play sound "audio/sexfx/Male_groan3.mp3"
                        I "هِننگ!"

                        scene 249 with vpunch # It'll now show the waitress laying on her back on the bed, looking tired.
                        S "*نفس‌نفس* ممنون... *نفس‌نفس* باورنکردنی... *نفس‌نفس* بود!"
                        I "آره، واقعاً بود."
                        I "اِم، امیدوارم فکر نکنی فقط اومدم بکنمت و فرار کنم، ولی واقعاً باید برگردم پیش امی."
                        S "اوه، البته عزیزم."
                        S "برو، یه‌کم پول روی میز کنار در برات گذاشتم."
                        I "برای من؟ بابت چی؟"
                        S "برای اینکه این‌قدر بهم خوش گذروندی."
                        I "اوه، اِم، باشه؟ ممنون."

                        scene black with dissolve
                        $ renpy.pause(1)
                        "..."
                        "..."
                        I "{i}( من روسپی‌ام؟ ){/i}"
                        "..."
                        I "{i}( خب، سکس کردم و به پول مفت هم نه نمی‌گم. ){/i}"

                    "داخلش ارضا نشو!":
                        scene 250 with hpunch # It'll now show her on the bed as the mc cums on her stomach
                        stop sound
                        play sound "audio/sexfx/emi_cum2.mp3"
                        S "آخ لعنتی!"

                        scene 250 with hpunch # Reuse
                        play sound "audio/sexfx/Male_groan3.mp3"
                        I "هِننگ!"

                        scene 249 with dissolve # Reuse
                        S "*نفس‌نفس* *نفس‌نفس*"
                        S "*آه* چرا بیرون کشیدی؟"
                        I "نخواستم ریسک کنم."
                        S "*نفس‌نفس* می‌فهمم."
                        I "اِم، امیدوارم فکر نکنی فقط اومدم بکنمت و فرار کنم، ولی واقعاً باید برگردم پیش امی."
                        S "اوه، البته عزیزم."
                        S "برو، یه‌کم پول روی میز کنار در برات گذاشتم."
                        I "برای من؟ بابت چی؟"
                        S "برای اینکه این‌قدر بهم خوش گذروندی."
                        I "اوه، اِم، باشه؟ ممنون."

                        scene black with dissolve
                        $ renpy.pause(1)
                        "..."
                        "..."
                        I "{i}( من روسپی‌ام؟ ){/i}"
                        "..."
                        I "{i}( خب، سکس کردم و به پول مفت هم نه نمی‌گم. ){/i}"

            "خیلی خطرناکه.":
                I "ببخشید، ولی نمی‌تونم؛ امی همین‌جاست."
                W "*آه* می‌فهمم، ولی اگه نظرت عوض شد، من اتاق ۲۰۳ هستم."
                W "هر وقت خواستی سر بزن عزیزم."
                I "باشه، یادم می‌مونه."

                scene black with dissolve
                $ renpy.pause(1)

                "پیشخدمت می‌ره و تو به تخت برمی‌گردی."

    $ renpy.pause(1)
    stop music fadeout 3.0

    "بعد از یک شب استراحت کامل دیگر، از مسافرخانه بیرون می‌زنی و آخرین بخش مسیر تا کلبه را طی می‌کنی."

    scene 252 with dissolve # It'll now show the mc and Emi driving into the city where the cabin is set.
    play music song_one
    I "خب، بالاخره رسیدیم."
    I "مطمئنی نمی‌خوای یه‌کم نزدیک‌تر به کلبه پیاده‌ات کنم؟"
    E "نه، اگه قرار نیست باهام بیای، دیگه فایده‌ای نداره."
    E "می‌خوام برگردی مسافرخونه و همون‌جا بمونی؛ سعی می‌کنم هرچه زودتر پیشت بیام."
    E "البته امیدوارم خیلی زود نباشه؛ فقط امیدوارم [hrole] منو نبینه و همون‌جا بیرونم نکنه."
    I "بعید می‌دونم این کار رو بکنه؛ [hrole] رو که می‌شناسی."
    E "*آه* آره، امیدوارم."
    E "همین‌جا، کنار اون کتابخونه پیاده‌ام کن."
    "جلوی کتابخانه توقف می‌کنی و پیاده می‌شوی تا با امی خداحافظی کنی."

    scene 253 with dissolve # It'll now show them both out on the sidewalk ( mc pov looking at Emi who is smiling ).
    I "مطمئنی تنهایی می‌تونی خودت رو به کلبه برسونی؟"
    E "آره، خوبم؛ از اینجا خیلی دور نیست."
    I "دلم برات تنگ می‌شه."
    E "دلم برات تنگ می‌شه، ولی سعی می‌کنم هرچه زودتر بیام مسافرخونه."
    I "حتماً این کار رو بکن."

    scene 254 with dissolve # It'll now show them kissing.
    E "*بوس*"

    scene 255 with dissolve # Same as 253 but they're a little closer together and emi looks a little seductive
    I "دوستت دارم."
    E "منم دوستت دارم؛ خیلی زود می‌بینمت، باشه؟"
    I "باشه، مراقب خودت باش."
    E "حتماً."

    scene black with dissolve
    $ renpy.pause(3)

    scene 256 with dissolve # it'll now show Emi standing on the driveaway of the cabin ( near the exit, make sure we see the cars and CCTV ).
    E "{i}( خب، همین‌جاست؛ دیگه راه برگشتی نیست. ){/i}"
    E "*آه* {i}( چرا این‌قدر مضطربم؟ ){/i}"
    E "{i}( آروم باش امی، از پسش برمیای! ){/i}"

    scene black with dissolve
    $ renpy.pause(1)

    "از اینکه امی - جاده‌ی طولانی تا خانه را بازی کردید، ممنونیم."
    "امی در کلبه - قسمت هفتم بازمی‌گردد."

    scene black with dissolve
    $ renpy.pause(2)


    return
