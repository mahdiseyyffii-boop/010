# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define l = Character("Luna", color="#0674f1")
define c = Character("Carissa", color="#A878C1")
define a = Character("Aida", color="#FFFF00")
define e = Character("Emma", color="#03e079")
define s = Character("Secretary", color="#f39f04")
define ar = Character("Arianna", color="#524c4dd0")
define b = Character("Bobby", color="#929292")
define y = Character("Yua", color="#c9d42d")
define dav = Character("David Harper", color="#f39f04")
define j = Character("Jade", color="#af1b9b")
define bar = Character("Baran", color="#bb2323")
define ash = Character("Ashley", color="#f125f8")
define prw = Character("Pr. Williams", color="#25f848")
define coach = Character("Coach Alex", color="#0fca18")
define m = Character("Max", color="#FFFF00")
define lis = Character("Lisa Foxxx", color="#FFFF00")
define sav = Character("Savannah", color="#af1b9b")
define gab = Character("Gabriel", color="#e7eaf0")
define cas = Character("Casey Sinclair", color="#e7eaf0")
define ish = Character("Ishani", color="#e7eaf0")
define ta = Character("Taylor", color="#af1b9b")
define vic = Character("Victoria", color="#af1b9b")
define li = Character("Li Na", color="#af1b9b")
define ner = Character("Nerfutani", color="#FFFF00")
define mar = Character("Marko", color="#f39f04")
define bea = Character("Beatrice", color="#c9d42d")
define n = Character("Nomi", color="#f39f04")
define sar = Character("Sarah", color="#af1b9b")
define viv = Character("Viviane Rouge", color="#f125f8")
define rom = Character("Romanda", color="#bb2323")
define lel = Character("Lelaine", color="#e7eaf0")
define alt = Character("Althea", color="#0674f1")
define tia = Character("Tian Zi", color="#bb2323")
define mat = Character("Matthias", color="#e7eaf0")
define min = Character("Ming", color="#0674f1")
define r = Character("Ray", color="#0fca18")
define la = Character("Layal", color="#e7eaf0")
define dar = Character("Darya", color="#FFFF00")
define am = Character("Amber", color="#0674f1")
define fut = Character("Futa Merchant", color="#FFFF00")
define ph = Character("Pharmacist", color="#f39f04")
define ann = Character("Annabella", color="#e7eaf0")
define gre = Character("Greta", color="#e7eaf0")
define bot = Character("Z-ARIA", color="#0fca18")
define uk = Character("???", color="#f39f04")
define pip = Character("Piper Snake", color="#f125f8")
define can = Character("Candi Suxxx", color="#0fca18")
define ela = Character("Elara", color="#0674f1")
define pho = Character("Phoebe", color="#e7eaf0")


# NVL characters are used for the phone texting
define n_nvl = Character("Victoria", kind=nvl, image="Nighten, callback=Phone_SendSound")
define e_nvl = Character("Luna", kind=nvl, callback=Phone_ReceiveSound)

define config.adv_nvl_transition = None
define config.nvl_adv_transition = Dissolve(0.3)


define fadehold = Fade(0.5, 2.0, 0.5)
define slowdissolve = Dissolve(1.0)

init:
    $ renpy.music.register_channel("channel1", loop=True)

# The game starts here.

label splashscreen:

    $ renpy.movie_cutscene('renpysplash.ogv')
    play sound "intro.mp3"
    

    return

label start:

    stop music
    scene 001
    play sound "audio/rapid-wind-sound-effect-2-108400.mp3"
    with dissolve
    $ renpy.pause(delay=1000, hard=False)
    
    scene warning1
    play sound "audio/rapid-wind-sound-effect-2-108400.mp3"
    $ renpy.pause(delay=1000, hard=False)

    scene sound
    with dissolve
    $ renpy.pause(delay=1000, hard=False)

    scene citation
    with dissolve
    play sound "audio/suspense-001-102557.mp3"
    $ renpy.pause(delay=1000, hard=False)

    scene avertissement
    with vpunch

    play music "music/office-ambience-24734.mp3"


    "Officer" "Hey, you! "
                             

    "Officer" "Are you sure you're at least 18?"

    menu:


        "Yes, continue.":
            jump choice1_yes

        "No, exit.":
            jump choice1_no

    label choice1_yes:

        $ menu_flag = True

        scene avertissement2
        with dissolve
        "Officer" "You can go on then."
        "Officer" "But be careful, next time I won't be as forgiving..."

        stop music fadeout 1

        jump choice1_done


    label choice1_no:

        $ menu_flag = False

        $ renpy.quit()

        jump choice1_done

    label choice1_done:

# Beta
    scene black
    stop music fadeout 1
    with fadehold
    play sound "audio/suspens/fx-cinematic-ringing-saw-blade-riser-effect-246590.mp3" volume 3
    $ renpy.pause(delay=2, hard=False)

    scene chapter1
    play sound "audio/suspens/braam-01-d-brvhrtz-226162.mp3" volume 0.3
    $ renpy.pause(delay=5, hard=False)

    play music "music/lunch-break.mp3" fadein 1
    scene gs1
    with fadehold
    $ renpy.pause(delay=1000, hard=False)
    
    scene gs2
    with dissolve
    $ renpy.pause(delay=1000, hard=False)

    scene gs3
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    play audio "audio/short-chick-sound.mp3"
    scene gs4
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene gs5
    with dissolve
    $ renpy.pause(delay=1000, hard=False)

    scene gs6
    with dissolve
    l "Huh?"

    scene gs7
    with dissolve
    l "...Beauty and misfortune side by side."  

    scene gs8 
    with dissolve
    l "The duality of the world in a single scene."
    l "It could be a good painting, maybe a little dark."
    
    scene gs9
    with hpunch
    play sound "audio/record_scratch.mp3"
    "Old man" "{i}*clears throat*{/i} Excuse me, miss. Would you mind putting out your cigarette?"
    
    scene gs10
    with dissolve
    "Old man" "Smoking is not recommended here. And it's not good for you."

    scene gs2
    with dissolve
    "Old man" "*smirks*...It would be a shame to waste such beautiful lungs."

    scene gs10
    with dissolve
    "Old man" "(Aah...If only I could bang a girl like this instead of my old hag of a wife...)"  

    scene gs11 
    with dissolve
    l "(God what a perv...)"

    scene gs12
    with dissolve
    l "(But maybe I could play along and tease him a little? That could be fun.)"

    label choix1:
                             
    menu:

        "Yes, tease him":
            $ choix1 = 1
            jump choice2_yes

        "Tell him to fuck off.":
            $ choix1 = 2
            jump choice2_no

    label choice2_yes:

        $ menu_flag = True

        scene gsc1-3
        with dissolve
        $ renpy.notify ("🦋🦋🦋")
        l "Yes sir you're right I'm sorry oh...And..."

        scene gsc1-5
        with hpunch
        l "I can assure you that my {i}lungs{/i} are top-notch."

        scene gsc1-7
        "Old man" "{b}Whaaaaaaaaaat!{/b}"

        scene gsc1-4
        with dissolve
        "Old man" "You dirty litt..."

        scene gsc2-4
        with vpunch
        "Old lady" "{b}DAVE LET'S GO{/b}{p=0.5}I don't want to be late!"
        "Old lady" "And let this poor girl alone."

        scene gsc2-5
        "Dave" "Y-y-yes honey i'm coming."

        scene gsc1-8
        with dissolve
        "Dave" "I'm sure we’ll cross paths again..."

        scene gsc1-9
        with dissolve
        l "*Chuckle* Maybe...Who knows. (I certainly hope not.) "

        scene gs13
        with dissolve
        l "(I'm completely crazy!)"

        $ slowdissolve = Dissolve(2.5)
        stop music fadeout 1
        play audio "audio/cash-register-80144.mp3"
        scene shop1 with slowdissolve
        $ renpy.pause(delay=5, hard=False)

        scene shop2
        with dissolve
        play sound "audio/tv-news-opener-ident-logo-154236.mp3"
        $ renpy.pause(delay=5, hard=False)

        play music"music/broadcast-news.mp3"
        scene shop3
        with dissolve
        "Reporter 1" "Welcome back on FBS News!"
        "Reporter 1" "In a landmark decision today, the Senate has passed the Futanari Rights Equality Act."

        scene shop4
        with dissolve
        "Reporter 1" "A sweeping piece of legislation aimed at ensuring equal rights and protections for futanari individuals across the nation."
        
        scene shop5
        with dissolve
        "Reporter 2" "This bill represents a significant step forward in the fight for equality and acceptance."
        "Reporter 2" "Futanari individuals have long been marginalized and discriminated against."

        scene shop6
        with dissolve
        "Reporter 2" "But today, we are one step closer to a more inclusive society."
        "Reporter 2" "I think Amelia has company, so let's join them."

        stop music fadeout 2.0
        scene shop7
        with dissolve
        "Amelia" "I'm here with Sarah, a Futanari activist, to discuss the recent passing of the Historic Futanari Rights Bill in the Senate."

        scene shop8
        with dissolve
        "Amelia" "Sarah, what do you think? It must be an amazing day for you, right?"

        scene shop9
        with dissolve
        play music"music/tense_strings.wav"
        "Sarah" "I'll tell you what I think. It's about damn time! We've been fighting tooth and nail for basic recognition."
        "Sarah" "And now they act like they're doing us a favor by passing this bill. It's infuriating!"

        scene shop10
        with hpunch
        "Sarah" "This bill is a watered-down version of what we truly deserve, which is a lot MORE!"
        "Sarah" "This is just the beginning, and with Senator Crawford running for the White House, the future is ours!"
        "Amelia" "Hey, get off it!"

        scene shop11
        with vpunch
        "Sarah" "OURS!!!"
        "Amelia" "RYAN CUT IT OUT!"

        stop music fadeout 2.0
        scene shop12
        with dissolve
        "???" "Can you believe this crap!?"

        scene shop13
        with dissolve
        "???" "Trying to shove their agenda down our throats."

        scene shop14
        with hpunch
        "???" "I'm telling you, if we let them continue like this, one day there won't be any men like me left on this planet!"

        play audio "audio/cash-register-80144.mp3"
        scene shop15
        with dissolve
        "???" "...Only Futa, women and sissies!"
        c "You're completely paranoid, sir."

        scene shop16
        with dissolve
        c "We just want to be treated with respect, that's all."

        scene shop17
        with dissolve
        "Cashier" "Please calm down..."
        "???" "Respect? You think you deserve respect? You're nothing but a freak."

        scene shop18
        with dissolve
        c "I may be different, but that doesn't make me any less human."

        scene shop19
        with dissolve
        "???" "You're not human. You're a monster."
        c "I'm sure your wife loves us."
        c "(What a fucking dickhead!)"

        play music "music/lunch-break.mp3" fadein 1
        $ slowdissolve = Dissolve(2.5)
        scene gs14 with slowdissolve
        with hpunch
        l "(Huh?)"

        scene gs15
        with dissolve
        l "(Fuck she's back, I need to hide this.)"

        scene gs16
        with dissolve
        c "I saw you chatting with someone. Are you already making new friends?"

        scene gs17
        with dissolve
        l "Naaaah more like a new sugar daddy- or grandpa."

        scene gs18
        with dissolve
        c "Please spare me, I've already had a confrontation with some jerk, I'm done."
        c "I want to leave this burning hole fast."

        
        
        jump choice2_done


    label choice2_no:

        $ menu_flag = False

        scene gsc2-1
        with vpunch 
        $ renpy.notify ("🦋🦋🦋")
        l "I ain't asking you shit."

        scene gsc2-2
        "Old man" "{b}WHAAAAAAAAAAAAT!{/b}"

        scene gsc2-3
        with dissolve
        "Old man" "Tsk...Kids these days are a bunch of impolite brats."

        scene gsc2-4
        with hpunch
        "Old lady" "{b}DAVE LET'S GO{/b} {p=0.5}I don't want to be late!"
        "Old lady" "And let this poor girl alone."

        scene gsc2-5
        "Dave" "Y-y-yes honey i'm coming."

        scene gsc2-6
        with dissolve
        "Dave" "You better hope I never see you again."
        l "*chuckle* You wish...Creep."

        scene gs13
        with dissolve
        l "(For a second, I thought he was going to give me a good spanking as punishment.)"

        $ slowdissolve = Dissolve(2.5)
        stop music fadeout 1
        play audio "audio/cash-register-80144.mp3"
        scene shop1 with slowdissolve
        $ renpy.pause(delay=5, hard=False)

        scene shop2
        with dissolve
        play sound "audio/tv-news-opener-ident-logo-154236.mp3"
        $ renpy.pause(delay=5, hard=False)

        play music"music/broadcast-news.mp3"
        scene shop3
        with dissolve
        "Reporter 1" "Welcome back on FBS News!"
        "Reporter 1" "In a landmark decision today, the Senate has passed the Futanari Rights Equality Act."

        scene shop4
        with dissolve
        "Reporter 1" "A sweeping piece of legislation aimed at ensuring equal rights and protections for futanari individuals across the nation."
        
        scene shop5
        with dissolve
        "Reporter 2" "This bill represents a significant step forward in the fight for equality and acceptance."
        "Reporter 2" "Futanari individuals have long been marginalized and discriminated against."

        scene shop6
        with dissolve
        "Reporter 2" "But today, we are one step closer to a more inclusive society."
        "Reporter 2" "I think Amelia has company, so let's join them."

        stop music fadeout 2.0
        scene shop7
        with dissolve
        "Amelia" "I'm here with Sarah, a Futanari activist, to discuss the recent passing of the Historic Futanari Rights Bill in the Senate."

        scene shop8
        with dissolve
        "Amelia" "Sarah what do you think about it?"

        scene shop9
        with dissolve
        play music"music/tense_strings.wav"
        "Sarah" "I'll tell you what I think. It's about damn time! We've been fighting tooth and nail for basic recognition."
        "Sarah" "And now they act like they're doing us a favor by passing this bill. It's infuriating!"

        scene shop10
        with dissolve
        "Sarah" "This bill is a watered-down version of what we truly deserve, which is a lot MORE!"
        "Sarah" "This is just the beginning, and with Senator Crawford running for the White House, the future is ours!"
        "Amelia" "Hey, get off it!"

        scene shop11
        with vpunch
        "Sarah" "OURS!!!"
        "Amelia" "RYAN CUT IT OUT!"

        stop music fadeout 2.0
        scene shop12
        with dissolve
        "???" "Can you believe this crap!?"

        scene shop13
        with dissolve
        "???" "Trying to shove their agenda down our throats."

        scene shop14
        with hpunch
        "???" "I'm telling you! One day there won't be any men like me left on this planet!"

        play audio "audio/cash-register-80144.mp3"
        scene shop15
        with dissolve
        "???" "...Only Futa, women and sissies!"
        c "You're completely paranoid, sir."

        scene shop16
        with dissolve
        c "We just want to be treated with respect, that's all."

        scene shop17
        with dissolve
        "Cashier" "Please calm down..."
        "???" "Respect? You think you deserve respect? You're nothing but a freak."

        scene shop18
        with dissolve
        c "I may be different, but that doesn't make me any less human."

        scene shop19
        with dissolve
        "???" "You're not human. You're a monster."
        c "I'm sure your wife loves us."
        c "(What a fucking dickhead!)"

        play music "music/lunch-break.mp3" fadein 1
        $ slowdissolve = Dissolve(2.5)
        scene gs14 with slowdissolve
        l "(Huh?)"

        scene gs15
        with dissolve
        l "(Fuck she's back, I need to hide this.)"

        scene gs16
        with dissolve
        c "I see you're already making new friends."

        scene gs17
        with dissolve
        l "No, more like a new mortal enemy."

        scene gs18
        with dissolve
        c "Oh? ANOTHER one?" 
        c "Come on get in the car, let's leave this burning hole."
        
        jump choice2_done

        label choice2_done:


        scene gs19
        with dissolve
        l "(Let's get rid of the evidence.)"

        scene gs20
        with dissolve
        c "*sniff sniff* wait don't you think it smells like cigarettes?"

        scene gs21
        with hpunch
        l "*gasp*"
        l "W-w-what? No i smell nothing, who the fuck would smoke near a gas station?"

        scene gs22
        with dissolve
        c "hmmmmm yeah whatever, fasten your seatbelt."

        scene gs23
        with dissolve
        $ renpy.pause(delay=1000, hard=False)

        scene gs24
        play audio "audio/chipmunks-hehehei-113723.mp3"
        $ renpy.pause(delay=2, hard=False)


        stop music fadeout 1
        play music "music/lets-fly-away.mp3" fadein 1.0    

    # scene voiture

        $ slowdissolve = Dissolve(2.5)
        scene v1 with slowdissolve
        c "(Damn...)"
        c "(I know I shouldn't, but...)"

        scene v2
        with dissolve
        c "(I can't believe how sexy she's become...)"

        scene v3
        with dissolve
        c "(How can a 18 year old girl have tits like that?)"
        c "(This litte slut doesn’t even wear a bra...)"

        scene v4
        with vpunch
        c "(What the fuck am I thinking!)"

        scene v5
        with dissolve
        c "(It’s your god damn stepdaughter for heaven's sake!)"
        c "(She used to sit on my lap when she was a little girl.)"

        scene v6
        with dissolve
        c "(Those futa hormones I swear...)"
        c "(Sometimes it makes me go crazy, I can barely control myself!)"

        scene v7
        with hpunch
        l "{b}CAREFUL !{/b}"

        scene v8
        c "{b}HOLY SHIT!{/b}"

        play sound "audio/car-horn.mp3"
        scene v9
        with dissolve
        $ renpy.pause(delay=1.5, hard=False)

        scene v10
        with dissolve
        $ renpy.pause(delay=1.5, hard=False)

        scene v11
        with dissolve
        l "WHAT IS WRONG WITH YOU!"
        l "You could have killed us!"
        c "I’m so sorry sweety, I’ve been distracted by…"

        scene v12
        with dissolve
        c "...Something."

        scene v13
        with dissolve
        l "Hum...It's okay."

        scene v14
        with dissolve
        l "Hey, could you drop me off at my new school when we arrive?"
        l "The principal wants to see me in person for some reason, and I want to sort it out quickly."

        scene v15
        with dissolve
        c "Fine sweetie."
        
        stop music fadeout 1

        # scene devant le lycee

        play music "music/One Cool minute.mp3" fadein 1.0
        scene dl1 with fadehold
        $ renpy.pause(delay=1, hard=False)

        play sound "car-engine-turn-off.mp3"
        scene dl2
        with dissolve
        $ renpy.pause(delay=1, hard=False)
        
        scene dl3
        with dissolve
        c "There it is, Carter High school. I’ll wait for you."
        l "No, that's okay, you can go to the apartment; I'll take the subway."
        
        scene dl4
        with dissolve
        c "Wait, before you go..."

        scene dl5
        with dissolve
        c "Let me give you a hug."


    label choix2 :

        scene dl6
        with dissolve

    menu:
        

        "Accept":
            jump choice1_ok

        "Refuse":
            jump choice1_refuse

    label choice1_ok:

        $ menu_flag = True

        scene dlc1-1
        with dissolve
        l "This will totally ruin my non-existent reputation, but who even cares, right?"
        c "Awww, you're just too adorable!"

        scene dlc1-2
        with hpunch
        play sound "audio/clap.mp3"
        c "You make me very {i}very{/i} happy."

        scene dlc1-3
        with dissolve
        c "(Fuck I’m losing control again.)"
        l "Ok that’s enough now."

        scene dlc1-4
        with dissolve
        c "Oh and Luna..."


        scene 

        jump choice2highschool_done


    label choice1_refuse:

        $ menu_flag = False

        scene dlc2-1
        with vpunch
        l "Please...Stop, I’m not a kid anymore…"

        scene dlc2-2
        with dissolve
        c "Well... Maybe you're grown enough now to do your own laundry."
        l "hum...Touché."
        c "Oh and Luna..."

        jump choice2highschool_done

    label choice2highschool_done:

        scene dl7
        with dissolve
        c "Smoke again and I will kill you.{p=1}Bye Sweetie!"

        scene dl8
        with dissolve
        l "(Fuuuuuuuuuck)"

        play sound "car-engine-starting-43705.mp3"
        scene dl9
        with fadehold
        l "(So this is my new school.)"
        l "(For now at least...Well it looks good.)"
        "???" "Mom's..."
        
        scene dl10
        with vpunch
        l "Huh ?"
        "???" "All the same...Right?"

        scene dl11
        with dissolve
        $ renpy.pause(delay=2, hard=False)

        scene dl12
        with dissolve
        l "Actually she’s my stepmom but yeah, all the same."

        scene dl13
        with dissolve
        a "I'm Aida, and you?"
        l "Luna, nice to meet you."

        scene dl14
        with dissolve
        a "Never seen you before, you must be new in town right?"

        scene dl15
        with dissolve
        l "Yes, we just moved here."
        l "By the way, Could you please help me find the principal's office? Only if you don't mind."

        scene dl16
        with dissolve
        a "Of course, Follow me."

        # scene couloir
        
        stop music fadeout 1.0
        play music"music/scotch-and-soda.mp3" fadein 1.0
        $ slowdissolve = Dissolve(2.5)
        $ slowpushright = PushMove(2.5, "pushright")
        $ dissolveright = ComposeTransition(slowdissolve, slowpushright)
        scene sc1 with dissolveright
        l "Thank you so much, Aida. I really appreciate your help."
        a "No problem at all. Anytime you need help, just ask! "
        
        scene sc2
        with dissolve
        l "Can I ask where your accent comes from?"
        l "If you don't mind, of course. It sounds beautiful."
        
        scene sc3
        with dissolve
        a "Oh thank you that's very kind! I'm from Iran."

        scene sc4
        with dissolve
        a "My family left the country a few years ago because of the Futanari legislation."
        a "They are treated like second-class citizens there."

        scene sc5
        with dissolve
        l "Yeah I heard, it's terrible..."

        scene sc6
        with dissolve
        l "Soooooooo...Are you ?.."

        scene sc7
        with dissolve
        a "Hum?.."
        
        scene sc8
        with dissolve
        a "Oh a Futa?"

        scene sc9
        with dissolve
        a "Nooooo not me, but my mother is."

        scene sc10
        with dissolve
        a "And she'd like you; you're exactly her type."

        scene sc11
        with dissolve
        l "Oh, come on, they're not that big!"
        a "You're right, they're not big."

        scene sc12
        with hpunch
        a "...They're MASSIVE!"
        l "Oh my god! Stop!"
        
        scene sc13
        with fade
        "?" "(Oh my...)"
        "?" "(...What do we have here?)"

        scene sc14
        with dissolve
        e "Hello Miss Monir, who is your friend?"
        e "I don't remember her being a student here."

        scene sc15
        with dissolve
        a "This is Luna, she is brand new."

        scene sc16
        with dissolve
        e "Well it's a real {i}pleasure{/i} to meet you Luna."

        scene sc17
        with dissolve
        e "I'm Professor Emma Williams, I'm teaching history."
        l "(And you're also a Futa...)"

        scene sc18
        with dissolve
        l "(Considering this monster you're hiding under your dress.)"
        e "Luna?"

        scene sc19
        with dissolve
        l "(God it must be huge.)"

        scene sc20
        with hpunch
        e "Luna are you listening to me!?"
        l "Y-y-yes Professor!"

        scene sc21
        with dissolve
        e "I was saying that it must be exciting for you to start over in a new city and school."

        scene sc22
        with dissolve
        l " Oh yes, I’m definitly excited about it."
        e "(This look...What a dirty little vixen.)"
        e "I'm glad to hear that."

        scene sc23
        with vpunch
        a "But now Luna has to meet the Principal, sorry teach."
        e "I won't keep you any longer then."
        e "See you tomorrow girls."

        scene sc24
        with dissolve
        a "{size=-10}*Chuckle* You were looking at her cock admit it!{/size}"
        l "{size=-10}N-n-no not at all!{/size}"

        scene sc25
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene sc26
        with dissolve
        e "Fuck!"

        scene sc27
        with dissolve
        e "Now I need to go to the bathroom to unload some tension."

        $ slowdissolve = Dissolve(2.5)
        scene sc28 with slowdissolve
        a "Okay, here we are. This is the door."
        a "Talk to her secretary first...And good luck."
        l "Thanks Aida."

        # scene secretaire
        stop music fadeout 0.5
        scene assistante1
        play music "music/On My Way.mp3" fadein 0.5
        with fadehold
        l "Hmm is anyone there?"
        "Secretary" "Yes just a sec."

        scene background
        with dissolve
        show silhouette1 with moveinleft
        "Secretary" "How can i help you?"
        l "Oh hello, is it possible to see the principal?"
        "Secretary" "What's it about?"
        l "It's a personal matter."

        scene background
        show silhouette2
        with dissolve
        "Secretary" "Personal matter? Do you have an appointment?"
        l "No, I don't, but it's urgent."
        "Secretary" "Urgent, huh? Well, the principal's busy. You can't just waltz in whenever you feel like it."

        scene assistante2
        with dissolve
        "Secretary" "(Tsk...look at what she’s wearing.)"
        "Secretary" "(So young and already a whore.)"

        scene assistante3
        with dissolve
        l "(She's about as friendly as a prison door.)"

        scene assistante4
        with dissolve
        l "I understand, but she wants to see me. Can you please check if the principal can spare a few minutes?"
        "Secretary" "*Sigh* The principal's schedule is packed"
        
        scene background
        show silhouette3
        with dissolve
        "Secretary" "But since you {i}insist{/i }, I'll check to see if she's available to meet with you."
        "Secretary" "Name ?"
        l "Luna Scott"
        
        scene background
        show silhouette4
        with dissolve
        "Secretary" "You wait here."

        scene background
        with dissolve
        l "(Does she think I'm a dog or something?)"

        scene assistante5
        with fadehold
        s "(I always feel like a knight entering a dragon's cave...)"

        scene assistante6
        with dissolve
        s "(Wait, I won't make the same mistake twice.)"

        scene assistante7
        with dissolve
        s "(Let's take a look first.)"
        stop music fadeout 1.0

        play music"music/amazonium.mp3" fadein 0.5
        scene assistante8
        with vpunch
        "Prin.Rodriguez" "Hmmm yeah..."

        scene assistante9
        with dissolve
        "Prin.Rodriguez" "Aaaaah yes, pound that puta hard..."

        scene assistante11
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene assistante12
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene assistante11
        with dissolve
        "Prin.Rodriguez" "Dios mío hmmmmmmmm...fuck"

        scene assistante12
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene assistante11
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene assistante12
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)
        
        scene assistante13
        with dissolve
        "Prin.Rodriguez" "Just a little more..."
        stop music fadeout 1
        play music "music/On My Way.mp3" fadein 1

        scene assistante14
        with dissolve
        s "(I knew it, she is masturbating again.)"
        s "(She does it frequently these days.)"

        scene assistante15
        with dissolve
        s "(It must be Futa love season or something.)"

        scene assistante16
        with dissolve
        s "(Ok let’s go.)"

        scene assistante17
        with hpunch
        play sound "audio/knocking.mp3"
        "{i}*Knocking on the door*{/i}"
        s "Mrs. Rodriguez, sorry to bother you."
        s "A certain Luna Scott is here to see you."

        scene assistante18
        with dissolve
        "Prin.Rodriguez" "(FUCK not now!)"

        scene assistante19
        with dissolve
        "Prin.Rodriguez" "Fine give me a minute and send her."
        s "Yes ma'am."

        $ slowdissolve = Dissolve(2)
        scene assistante20 with slowdissolve
        s "Go ahead, first door on the left."

        scene assistante21
        with dissolve
        l "Thank you {i}a lot{/i} for your help."
        l "(Bitch.)"
        s "Don't let the door hit you on the way out."
        s "(Slut.)"

        # scene rencontre principal

        scene principal1
        with fade
        l "(I hope she's not like the other cunt.)"

        scene black
        with dissolve
        play sound "audio/knocking.mp3"
        "{i}*Knocking on the door*{/i}"

        play sound "audio/opendoors.mp3"
        stop music fadeout 1
        scene principal2
        with fadehold
        play music "music/Rest.mp3" fadein 1.0
        "Prin.Rodriguez" "Pleased to meet you Luna."
        l "Likewise, ma'am."

        scene principal3
        with dissolve
        "Prin.Rodriguez" "Come in, and please call me Arianna."
        ar "(She's even better than I imagined.)"

        play sound "audio/opendoors.mp3"
        scene principal4
        with dissolve
        l "I love the decoration in your office; it's beautiful!"
        ar "Oh, thank you!"

        scene principal4bis
        with dissolve
        ar "Yes, it's quite lovely."
        ar "Please, take a seat."

        scene principal5
        with dissolve
        ar "These are some of the things I've brought back from different countries."

        scene principal6
        with dissolve
        ar "I've traveled a lot during my time as vice-president of the FRI."
        l "(The infamous {b}Futanari Rights Initiative{/b}...)"

        scene principal6bis
        with dissolve
        l "(I heard they were quite a radical group.)"
        l "It's an important position! That's impressive!"

        scene principal7
        with dissolve
        ar "Oh, that was a few years ago!"

        scene principal8
        with dissolve
        l "And what about you, are you a supporter of the {i}cause{/i}?"

    label choix3 :

    menu:
       
        "Yes":
            $ choix3 = 1
            jump choice3_yes
            
 
        "No":
            $ choix3 = 2
            jump choice3_no

    label choice3_yes:

        $ cause = True

        scene pc1-1
        with dissolve
        $ renpy.pause(delay=0.6, hard=False)

        scene pc1-2
        with dissolve
        $ renpy.pause(delay=0.6, hard=False)

        scene pc1-3
        with dissolve
        l "Absolutely, I think they deserve the same rights as everyone else, My stepmom is a Futa, and she is the most lovely person in the world."
        

        scene pc1-4
        with dissolve
        l "That's why I admire your commitment to defending your rights."
        l "And in my opinion, Futanari have a lot to {i}offer{/i} to the world."

        scene pc1-5
        with dissolve
        ar "(Look at her.)"
        ar "(I'm sure she would love to take what I have to offer.)"

        scene principal8
        with dissolve
        $ renpy.notify ("Arianna will remember")
        ar "Well said."
        ar "Thanks. It's reassuring to know we're on the same page."
        ar "So, how are you finding the school? Enjoying it?"
        
        jump choice3_done


    label choice3_no:

        $ cause = False

        scene pc2-1
        with dissolve
        $ renpy.pause(delay=0.6, hard=False)

        scene pc2-2
        with dissolve
        $ renpy.pause(delay=0.6, hard=False)

        scene pc2-3
        with dissolve
        $ renpy.pause(delay=0.6, hard=False)

        scene pc2-5
        with dissolve
        l "Hmm, I wouldn't go that far...."
        l "You can't ignore the fact that they constitute 85 percent of all sex offenders."
        l "I'm not saying that they should have a target on their back."
        l "But given their intense sexual impulses, I believe it's crucial to establish clear boundaries."

        scene pc2-6
        with dissolve
        $ renpy.notify ("Arianna will remember")
        ar "An impressive demonstration, Miss Scott."
        ar "I'm afraid I have to strongly disagree with you, of course."

        scene principal8
        with dissolve
        ar "But I have to admit, with {i}balls{/i} like that, you could be a Futa yourself."
        ar "I appreciate your honesty."
        ar "So, how are you finding the school? Enjoying it?"

        jump choice3_done

    label choice3_done:

    scene principal9
    with dissolve
    l "Well, I haven't seen much yet."
    l "Only a few corridors, and I met a student named Aida."
    l "She helped me find my way; she seems very nice."

    scene principal10
    with dissolve
    ar "Aida you say?"
    ar "I see you've already encountered the school's hothead."

    scene principal11
    with dissolve
    ar "But she's still a cute kid in her own way; she's been through a lot."

    scene principal12
    with dissolve
    ar "But let's not dwell on that."

    scene principal13
    with dissolve
    ar "I can see you've moved around a lot in recent years."
    ar "You're a good student overall, but I have noticed some recurring disciplinary problems."

    scene principal14
    with dissolve
    l "It's just my stepmom's job that keeps us moving around; nothing more."
    l "And as for the disciplinary problems, they were mainly due to misinterpreted jokes."

    scene principal15
    with dissolve
    ar "(Great... Looks like we've found another troublemaker, in addition to Aida. God help us if these two become friends...)"

    scene principal16
    with dissolve
    ar "(Let's play a little.)"

    scene principal17
    play sound "audio/pendrop.mp3"
    with hpunch
    ar "Oops, I dropped my pen."

    scene principal17bis
    with dissolve
    ar "Could you please pick it up?"
    l "Hmm, yes, of course."

    scene principal18
    with fadehold
    l "(I'm sure she did it on purpose.)"

    scene principal19
    with dissolve
    l "(I will give her what she wants...)"

    scene principal20
    with fade
    $ renpy.pause(delay=3, hard=False)

    scene principal21
    with fade
    $ renpy.pause(delay=3, hard=False)

    scene principal22
    with fade
    $ renpy.pause(delay=4, hard=False)

    scene principal23
    with vpunch
    ar "({b}HOLY SHIT{/b})"
    ar "(SHE'S NOT WEARING PANTIES)"

    scene principal24
    with dissolve
    ar "(Fuck! I'm hard.{p=1.5} I wonder if...)"

    scene principal25
    with fade
    l "(Ok, the show is ov...)"

    scene principal26
    with hpunch
    l "(Wow! Looks like I've made an impression.)"
    l "(Alright, this is clearly an invitation...)"
    l "(Hmm, what should I do?)"

    menu:
       
        "Go for it.":
            $ choix4 = 1
            jump choice4_yes

        "No, i can't do that!":
            $ choix4 = 2
            jump choice4_no

    label choice4_yes:

        $ menu_flag = True

        stop music fadeout 2.0
        play music"music/lost-world.mp3" fadein 2.0
        scene pc4-1
        with dissolve
        l "Here it is, ma'am, but if I may... you seem..."
        
        scene pc4-2
        with dissolve
        l "...Very tense."

        scene pc4-3
        with dissolve
        l "Let me give you a massage to relax your muscles."

        scene pc4-4
        with vpunch
        ar "*Loud Gasp*"
        ar "Oooooh, yes, I would love that."

        scene pc4-5
        with dissolve
        ar "I'll let you work your magic."

        scene black
        with dissolve
        play sound "audio/clothesdrop.mp3"
        l "Just relax and let me take care of…"

        scene pc4-6
        with hpunch
        l "What the hell!"

        scene pc4-7
        with dissolve
        ar "*Chuckle* what’s going on? You can’t take it? Well that's a sha…"

        scene pc4-8
        play sound "audio/clap.mp3"
        with vpunch
        ar "Oooohhh...¡Dios mío!"

        scene pc4-9
        with dissolve
        ar "I really appreciate your enthusiasm, Miss Scott."

        scene pc4-10
        with dissolve
        ar "Wait! I don’t remember, you’re 18 right?"
        l "Since last month."
        l "You can relax and enjoy..."

        scene pc4-11
        with dissolve
        ar "Well, then…"

        scene pc4-12
        with hpunch
        ar "Get back to work."
        ar "I haven't told you yet, but there's one more test you'll have to pass..."
        
        scene pc4-13
        with dissolve
        ar "You must take my cock down your throat."
        l "{b}Hmfffffzhat?!{/b}"
        ar "Don't worry, I'm sure a little slut like you can make it."
        ar "I will help you."

        scene pc4-14
        with dissolve
        ar "Slowly, my cock is fucking your throat, just accept it."
        
        scene pc4-15
        with dissolve
        ar "You're almost there, just one last effort to go."
        play audio "audio/cough-cough-103526.mp3"
        l "{b}Hmmff{/b}"

        scene pc4-16
        with hpunch
        play audio "audio/coughgag.mp3"
        ar "To the base, congratulations, you've passed!"
        

        scene pc4-17
        play audio "audio/gasp.mp3"
        with fadehold
        ar "See, it wasn’t that {i}hard{/i}."
        l "I felt like I was going to suffocate."
       
        scene pc4-18
        with dissolve
        l "Hmmmmmm"
        ar "Oh yeah nurse that meat."

        scene pc4-19
        with dissolve
        l "You haven't seen anything yet."
        ar "Oh? What are you gonna do..."

        scene pc4-20
        with hpunch
        ar "Ooooh yeah, lick the back just like this!"

        scene pc4-21
        with dissolve
        ar "Playing with the balls at the same time...You could be a pro Luna…"

        stop music fadeout 2.0
        scene pc4-22
        with hpunch
        ar "Fffuckk...I’m going crazy!"

        scene pc4-23
        with fadehold
        "Secretary" "SHIT SHIT SHIT"

        scene pc4-24
        with dissolve
        "Secretary" "I'm screwed if I don't get those papers to her before I leave."

        scene black
        play sound "audio/opendoors.mp3"
        with fadehold
        play audio "audio/sound-effect-thriller.mp3"
        "Secretary" "Mrs Rodriguez???"
        $ renpy.pause(delay=1.5, hard=False)

        scene pc4-26
        with dissolve
        play music "music/lost-world.mp3" fadein 1.0
        ar "FOR GOD SAKE'S, JESSICA! YOU NEVER LEARNED TO KNOCK?"
        

        scene pc4-25
        with dissolve
        "Secretary" "I'm sorry, ma'am!"
        "Secretary" "I've brought the urgent documents you've requested..."
        scene pc4-26
        with dissolve
        "Secretary" "What are you doing?"

        scene pc4-27
        with dissolve
        ar "{size=-15}Did I tell you to stop ?{/size} I’m {size=-15}oh shit…{/size} meditating, to calm my mood."

        scene pc4-26
        with dissolve
        ar "And you’re disturbing me!"
        "Secretary" "Meditating?{p=1}...you?"

        scene pc4-27
        with dissolve
        ar "Yes! Me!{p=1} It’s a very {size=-15}fuck...{/size} beneficial {size=-15}yes just like that puta...{/size}Discipline."
        ar "I can already feel {size=-15}squeeze it harder...{/size} all my anger {size=-15}oooh...{/size} being sucked out of me..."
        "Secretary" "(Wait, where is the oth…)"
        ar "You'll give it to me tomorrow."

        scene pc4-26
        with vpunch
        ar "{b}NOW GET OUT{/b}"
        "Secretary" "Yes sorry maam!"
        "Secretary" "(God she’s crazy…)"

        scene black
        with dissolve
        play sound "audio/opendoors.mp3"
        $ renpy.pause(delay=2.0, hard=False)

        scene pc4-28
        with dissolve
        l "Holy fuck that was close!"
        ar "Don't worry, this isn't the first time she's walked in on me."
        
        scene pc4-29
        with dissolve
        ar "...But let's get back to business."
 
        play channel1("music/JustSuckingSounds.mp3")
        scene pc4-30
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene pc4-29
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene pc4-30
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene pc4-29
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        stop channel1 fadeout 1

        scene pc4-32
        with dissolve
        ar "Ahhh!! I’m really glad to welcome such a good girl to our school..."

        play channel1("music/JustSuckingSounds.mp3")
        scene pc4-30
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene pc4-29
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene pc4-30
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene pc4-29
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        stop channel1 fadeout 1

        ar "I believe you have what it takes to reach your full potential here."

        play channel1("music/JustSuckingSounds.mp3")
        scene pc4-29
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene pc4-30
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene pc4-29
        with dissolve
        ar "I'm going to cum in..."

        scene pc4-30
        with dissolve
        ar "...Your high school girl mouth."
 
        stop channel1 fadeout 1
        scene pc4-31
        with dissolve
        ar "Ohhh, ohh fuck I'm coming!!"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene pc4-33 with flashbulb
        ar "*Moan loudly* YES...AAAAAAAAAAAAAAAAAAAAAAH!!!"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene pc4-34 with flashbulb
        ar "Oh Fuck! Suck everything out!"

        scene pc4-35
        with dissolve
        ar "Good, keep it there, don’t spit it."
        ar "Now, show me."

        scene pc4-36
        with dissolve
        ar "Holy sh....This is so hot."
        ar "Chew it a few times and be sure to taste it well."

        scene pc4-38
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene pc4-37
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene pc4-38
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene pc4-37
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene pc4-39
        with dissolve
        l "(Fuck,it tastes awful.)"
        l "(I feel like I'm going to puke.)"
        ar "Swallow."

        scene pc4-40
        with dissolve
        play audio "audio/gulp.mp3"
        "{b}*Gulp*{/b}"

        scene pc4-41
        with dissolve
        l "*Aaaaaaaaaaaaaaah*"
        ar "Good slut."

        if choix3 == 1:
            ar "Despite everything you’ve said about supporting the Futanari cause..."
            ar "I had no idea you would be so devoted."
        
        else:
            ar "And I thought you weren't a Futa sympathizer..."
            ar "...But you sure seem to enjoy our sperm though."

        scene pc4-42
        with dissolve
        ar "Oh? And you're even cleaning me... How kind of you."

        scene pc4-43
        with dissolve
        ar "Showing initiative is a great quality. Another good point for you, Miss Scott."

        scene pc4-44
        with dissolve
        ar "Wait, I have an idea."

        scene pc4-45
        with dissolve
        l "Hmm? What are you doing?"

        scene pc4-46
        with dissolve
        ar "Now be a good girl and don't move."

        scene pc4-47
        with dissolve
        ar "Perfect, what a magnificent piece of art."

        scene pc4-48
        with dissolve
        ar "Welcome to our school, Luna."

        scene pc4-49
        with dissolve
        ar "Now, please excuse me, I have an important meeting in a few minutes."
        l "Yes, ma'am."
   
    jump choice4_done


    label choice4_no:

        scene pc3-1
        with dissolve
        l "Here's your pen."
        ar "Um...Thank you."

        scene pc3-2
        with dissolve
        ar "(*Sigh* That's disappointing. I was convinced she'd pick up on the hint.)"

        scene pc3-3
        with dissolve
        ar "We will send you a form for your legal representative to sign."
        ar "Please return it to my secretary once it's completed."
        l "Thank you, ma'am."

        scene pc3-4
        with dissolve
        ar "And be careful in this city."
        ar "With you around, many Futa would struggle to control their impulses."
        l "I, uh... Have a nice day."

        scene black
        with dissolve
        play audio "audio/opendoors.mp3"
        $ renpy.pause(delay=0.1, hard=False)

        scene assistante8
        with dissolve
        play music "music/amazonium.mp3"
        ar "Now, Let's start again."

        jump choice4_done

    label choice4_done:
    
    #scene station

        if choix4 == 1:
            stop music fadeout 1
            scene m-1
            with fadehold
            play music "music/outdoor-ambience-day-48774.mp3"
            l "(Good thing she didn't use a permanent marker.)"
            l "(...But it still took me about 10 minutes to get rid of.)"
            
            play sound "audio/metal-gear-solid-alarm.mp3"
            scene m-2
            with vpunch
            a "{b}BOO HOO!{/b}"
            l "FUCK!"

            scene m-3bis
            with dissolve
            l "You scared the shit out of me!"
            a "Sorry but it was too tempting."

            scene m-4bis
            with dissolve
            l "What are you still doing here Aida?"
            a "I was waiting for you, so how did it go?"

            scene m-5bis
            with dissolve
            l "Good, I think I was very convincing, and she seemed {i}satisfied{/i} with the meeting."

            scene m-6bis
            with dissolve
            a "Wait...You didn’t…"

            scene m-7bis
            with dissolve
            l "..."

            scene m-8bis
            with vpunch
            a "{b}Oh my god{/b}, you have to tell me EVERYTHING!"
        
        else:
            stop music fadeout 1
            scene m-1bis
            with fadehold
            play music "music/outdoor-ambience-day-48774.mp3"
            l "(I can't believe I just got hit on by my Futa milf principal!)"
            l "(I wonder what could have happened in there...)"

            scene m-2
            with vpunch
            play sound "audio/record_scratch.mp3"
            a "{b}BOO HOO!{/b}"
            l "FUCK!"

            scene m-3bis
            with dissolve
            l "You scared the shit out of me!"
            a "Sorry but it was too tempting"

            scene m-4bis
            with dissolve
            l "What are you still doing here Aida?"
            a "I was waiting for you, so how did it go?"

            scene m-5bis
            with dissolve
            l "Pretty good if you take away the fact that she tried to get me to suck her cock."

            scene m-6bis
            with vpunch
            a "Whaaaaaat!"

            scene m-8bis
            with dissolve
            a "Tell me exactly what happened!"
            

        stop music fadeout 1
        scene m-3
        with slideleft
        play music "music/subway-station-ambient-sound-effect.mp3" fadein 1
        $ renpy.pause(delay=1000, hard=False)

        scene m-4
        with dissolve
        l "(What the fuck.)"

        scene m-5
        with dissolve
        l "(This girl is HUGE.)"

        scene m-6
        with dissolve
        l "(That's quite an odd couple...)"

        scene m-7
        with hpunch
        play sound "audio/slap.mp3"
        "Unknown Futa" "*Wink*"

        scene m-8
        with dissolve
        l "(Damn. It seems the guy is actually the girlfriend...)"
        l "(What place have I fallen into?)"

        scene m-9
        with dissolve
        l "You know...I can't help but notice that there's a LOT of futa here."

        scene m-10
        with dissolve
        a "Yes, welcome to Flagstaff - we call it 'Futopia' for good reason."

        scene m-10bis
        with dissolve
        a "That's a big part of why my family moved here. It's well known as a very Futa-friendly city."
        a "So you're likely to see a lot of them around here."

        scene m-11
        with dissolve
        a "Starting with our beloved Chief of Police, as you can see."

        #scene metro
        stop music fadeout 1.0
        play music"music/subwaysound.mp3" fadein 1
        scene metro1
        with fadehold
        "???" "(Look at dat ass!)"

        scene metro2
        with dissolve
        "???" "(Young girls these days are build differently.)"
        "???" "(I'd like a piece of this cake...)"

        scene metro3
        with dissolve
        play sound "audio/tv-news-opener-ident-logo-154236.mp3"
        $ renpy.pause(delay=1000, hard=False)

        scene metro4
        with dissolve
        play music "music/broadcast-news.mp3" fadeout 0.5
        $ renpy.pause(delay=2, hard=False)

        scene metro5
        with dissolve
        "Reporter 1" "Welcome back to FBS News!"

        scene metro6
        with dissolve
        "Reporter 1" "As part of her presidential campaign, Senator Crawford intends to visit Flagstaff in 2 weeks."

        scene metro7
        with dissolve
        "Reporter 1" "The support of the powerful FUTA lobby played a major role in the success of the senator's campaign, according to political analysts."
        "Reporter 1" "She could make history by becoming the first Futanari President of the United States of America."

        scene metro8
        with dissolve
        "Reporter 2" "Even before a woman, can you imagine?"

        scene metro9
        with dissolve
        "Reporter 1" "According to law, futanari are basically treated as women."
        "Reporter 1" "So wouldn't that be kind of the same thing?"

        scene metro10
        with dissolve
        "Reporter 2" "Absolutely not, don't get me started."

        scene metro11
        with dissolve
        "Reporter 1" "Hum- Ok Nancy let’s move on."

        scene metro12
        with dissolve
        "Reporter 1" "The {b}FRI{/b} strongly condemns the attack that occurred in Philadelphia a week ago and extends its condolences to the families of the victims."
        "Reporter 1" "This terrorist attack targeted an anti-Futanari demonstration and killed 6 people."

        scene metro13
        with dissolve
        "Reporter 2" "Thank you Ryan."
        "Reporter 2" "And now a topic on the falling birth rate in…"

        stop music fadeout 1
        play music"music/subwaysound.mp3" fadein 1.0
        scene metro14
        with dissolve
        a "A Futa president..."

        scene metro15
        with dissolve
        a "Do you think that would be a good thing?"

    label choice5 :        
    menu:


        "Yes":
            jump choice5_yes

        "No":
            jump choice5_no

    label choice5_yes:

        $ menu_flag = True

        scene metro16
        with dissolve
        l "I think so."
        l "Wouldn't a little change be nice?"
        a "Maybe, i thin..."
        

        jump choice5_done


    label choice5_no:

        $ menu_flag = False

        scene metro16
        with dissolve
        l "I’m really not sure...Country's divided enough."
        l "It would only add fuel to the fire."
        a "Yeah you’re maybe right, but…"
        

        jump choice5_done

    label choice5_done:

    scene metro17
    play sound "audio/phone_ringing.mp3"
    with hpunch
    "{b}*Tel ringing*{/b}"
    a "Give me a minute."
    a "It’s just my mom checking on me - AGAIN."

    scene metro18
    with dissolve
    a "*Chuckle* All the same."
    l "Of course don't worry."
    
    # scene gropping
    scene metro19
    with fadehold
    "???" "(Okay, she's alone, it's now or never.)"

    scene metro20
    with dissolve
    l "(Weird, I have a strange feeling...)"
    "???" "(She’s got such a nice pair too.)"

    scene metro21
    with vpunch
    play sound "audio/clap.mp3"
    "???" "Ooops sorry, there's a lot of shaking here."

    scene metro22
    with dissolve
    "???" "I need to hold onto something big."
    "???" "Would you mind if I use your breasts as handles?"

    scene metro23
    with dissolve
    l "Get your filthy hands off me now."
    "???" "What’s your name?"
    l "Why do you care?"
    "???" "Don’t be like that, I’m Bobby and you?"
    l "...Luna"

    scene metro24
    with dissolve
    b "Luna...Sounds like a stripper's name *chuckle*"

    scene metro25
    with dissolve
    b "Hmmmm this young ass…"
    b " I love girls like you, Luna."

    scene metro26
    with dissolve
    b "Girls with bodies made for breeding."
    b "Humm...You smells like a bitch in heat."
    l "(Fuck she's so close...I can feel her cock.)"
    b "You're excited by the situation, aren't you?"
    l "You...You're wrong..."
    l "(She’s right, I'm getting fucking horny, I must end this fast.)"

    scene metro27
    with dissolve
    l "Stop it, now."
    b "Or? What you gonna do, tickle me?"

    label choice6:        
    menu:


        "Let it go.":
            $ choix6 = 1
            jump choice6_yes

        "Defend yourself.":
            $ choix6 = 2
            jump choice6_no

    label choice6_yes:

        $ menu_flag = True

        scene mc2-1
        with dissolve
        $ renpy.notify ("Bobby will remember")
        l "(I don’t want to make a scandal over a little bit of touching.)"
        b "Yeah, that's what I thought."

        scene mc2-2
        with vpunch
        play audio "audio/clap.mp3"
        b "You could feed an entire army with these beauties."
        b "Oooooh!-You’re not wearing a bra either..."
        l "Y-you're too rough."
        b "Is that how you normally dress? You must be quite a slut, Luna."

        scene mc2-3
        play audio "audio/zipper.mp3"
        with fadehold
        b "Look at what you did to me."
        if choix4 == 1:
            l "(She is even bigger than Arianna)"
        b "You have to take responsability."
        b "Come on, touch it."

        scene mc2-7
        with dissolve
        l "(I can feel it pulsating.)"
        l "(It's so hot.)"
        b "First time you see a big black Futa cock?"
        b "Start moving."

        scene mc2-5
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene mc2-6
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene mc2-5
        with dissolve
        b "Just like that...You’re pretty good at this!"

        scene mc2-6
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene mc2-5
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene mc2-6
        with dissolve
        l "(I can barely hold it.)"

        scene mc2-4
        with dissolve
        b "You have no idea how hard it is for me to not bend you over right here and fuck your brains out!"

        scene mc2-8
        with dissolve
        b "Just keep doin’ that hmmm...Fuck!"

        scene mc2-11
        with dissolve
        l "Shhhh! People will hear us if you’re too loud you know!"

        scene mc2-4
        with dissolve
        b "Well be a good girl and stroke me faster then…"

        scene mc2-9
        with dissolve
        b "Hmmm white chocolate tastes the best."
        l "(she puts drool all over me, it's disgusting)"

        scene mc2-4
        with dissolve
        b "Are you a good girl Luna?"
        l "..."
        b "Come on, say it."

    label choice7:

    menu:
       
        "Obey":
            $ choix7 = 1
            jump choice7_yes

        "Refuse":
            $ choix7 = 2
            jump choice7_no

    label choice7_yes:

        $ menu_flag = True

        scene mc2-15
        with dissolve
        $ renpy.notify ("Bobby will remember")
        l "I-I’m a good girl…"
        
        scene mc2-13
        with dissolve
        b "Oh yes, yes you fucking are."
        b "And who's good girl are you?"

        scene mc2-14
        with dissolve
        l "(God, it’s so humiliating but also...)"
        l "(...So fucking exciting.)"
        l "Y-yours, I’m your good girl."

        scene mc2-10
        with hpunch
        b "Exactly, your MINE."
        b "Now serve your purpose and make me cum."

        jump choice7_done


    label choice7_no:

        $ menu_flag = False

        scene mc2-10
        with vpunch
        $ renpy.notify ("Bobby will remember")
        b "Oh, you’re cheeky!"
        b "I'll teach you how to behave properly another time..."
        b "Now serve your purpose and make me cum."

        

        jump choice7_done

        label choice7_done:
        
        scene mc2-5
        with dissolve
        $ renpy.pause(delay=0.3, hard=False)

        scene mc2-6
        with dissolve
        $ renpy.pause(delay=0.3, hard=False)

        scene mc2-5
        with dissolve
        $ renpy.pause(delay=0.3, hard=False)

        scene mc2-6
        with dissolve
        $ renpy.pause(delay=0.3, hard=False)

        scene mc2-12
        with dissolve
        b "Shit I'm going to explode!"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene mc2-17 with flashbulb
        $ renpy.pause(delay=2, hard=False)

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene mc2-18 with flashbulb
        l "(She comes like a fountain!)"

        scene mc2-19
        with dissolve
        b "Aaaaaah! That was a good fucking nut..."

        scene mc2-20
        with dissolve
        b "The meal is ready, open your mouth."

        scene mc2-21
        with dissolve
        if choix4 == 1:
            l "(Not again...)"
        
        else:
            l "Oh fuck..."

        scene mc2-22
        with dissolve
        if choix4 == 1:
            l "(I have already a full belly of Arianna's cum...)"
            l "(But...I'm kind of getting a taste for it.)"
        
        else:
            l "(That's disgusting...But also kind of a turn-on.)"

        b "Good Girl."

        scene mc2-23
        with dissolve
        play sound "audio/gulp.mp3"
        "{b}*Gulp*{/b}"
        b "The deal is sealed."

        scene mc2-24
        with hpunch
        b "Next time this tight white ass will be mine…"
        b "You can be sure of that."
        b "I won't let a pretty, curvy schoolgirl like you go..."
        l "(Fuck, I might have made a big mistake.)"

        scene mc2-25
        with dissolve
        a "Yes mom of course, I love you too...Bye"
        l "{b}Shit!{/b}"
        l "{size=-15}Go away now!{/size}"

        scene mc2-26
        with dissolve
        play sound "audio/zipper.mp3"
        a "My mom can be clingy sometimes..."
        l "I-it's because she loves you very much, I think that's sweet."

        scene mc2-27
        with dissolve
        a "Huh? You don't look so good, are you okay?"
        
        scene mc2-28
        with dissolve
        a  "I've got a chocolate bar if you want something to eat."
        l  "O-oh no thank you I'm fine, I'm just tired that's all."

        scene mc2-29
        with dissolve
        l "And I've already eaten a lot today..."
        b "(Ah! Naughty girl...)"
        b "(I like her already.)"

        play music "music/subway-station-ambient-sound-effect.mp3" fadein 0.5
        $ slowdissolve = Dissolve(2.5)
        scene mc2-30 with slowdissolve
        l "Bye Aida! And thanks again for today!"
        a "See you tomorrow my friend!"

        scene mc2-31
        with dissolve
        l "..."

        scene mc2-32
        with dissolve
        b "{size=-15}*Whispering* Your ass...{/size}"

        scene mc2-33
        b "{size=-15}...is MINE!{/size}"

        scene mc2-34
        with dissolve
        $ renpy.pause(delay=100, hard=False)

        scene mc2-35
        with dissolve
        l "(She's certainly not done with me…)"


        jump choice6_done


    label choice6_no:

        $ menu_flag = False

        scene mc1-1
        with hpunch
        $ renpy.notify ("Bobby will remember")
        play audio"audio/punch-7.mp3"
        l "{b}LEAVE ME ALONE YOU FUCKING CREEP!!!{/b}"
        b "{b}OUCH!{/b}"

        scene mc1-2
        with dissolve
        a "Huh?"

        scene mc1-3
        with dissolve
        a "{b}MOVE LUNA!{/b}"

        scene mc1-4
        with hpunch
        play sound"audio/punch-6-166699.mp3"
        a "{b}Kiaaaaaaaaaaai!{/b}"

        scene mc1-5
        with dissolve
        a "Don't you ever touch my friend again, you bastard."

        scene mc1-6
        with dissolve
        a "Are you ok!?"
        l "Y-yes thank you."
        a "There are a lot of Futa gropers around here, I should have warned you, sorry."
        l "It's okay, you took good care of it."
        b "{size=-15}Arg fuck...I'll find you again...{/size}"

        scene mc1-7
        with dissolve
        l "That was amazing!"
        l "Where did you learn to fight like Bruce lee?"

        scene mc1-8
        with dissolve
        a "My mother believes in justice... But she thinks fists are more reliable."
        a "So she enrolled my brother and me in Karate classes."
        l "I'm grateful she did. She's wise."

        scene mc1-9
        with dissolve
        a "When we reach the next station, I'll report her to the police."
        l "O-ok"

        play music "music/subway-station-ambient-sound-effect.mp3" fadein 0.5
        scene mc1-10
        with fadehold
        b "LET ME GO!"
        b "It was consentual I SWEAR!"
        "Officer 2" "Don't make things worse for yourself and shut the fuck up!"

        scene mc1-11
        with dissolve
        "Officer 1" "Thank you for reporting this person."
        "Officer 1" "This is already the 7th incident on this line today..."

        scene mc1-12
        with dissolve
        "Officer 1" "Be careful on your way home, girls."
        a "Thanks!"
        l "Have a good day Officer!"

        scene mc1-13
        with fade
        l "Well it’s the terminus for me."
        l "Thank you for saving me Aida."

        scene mc1-14
        with dissolve
        a "It was my pleasure. It's nice to have opportunities to train my kick."
        a "See you tomorrow my friend."


        
        

        jump choice6_done

    label choice6_done:

    scene metro28
    with fade
    l "(well, it was quite an adventure…)"

    scene metro29
    with dissolve
    if choix4 == 1:
        l "(First I sucked the cock of my future principal...)"
        
    else:
        l "(First I'm getting hit on by my future principal...)"

    if choix6 == 1:
        l "(And then I did an handjob to a random Futa gropper.)"
        
    else:
        l "(And then my new friend kicked a gropper right in the face !)"
        l "(I feel kind of bad for her...)"

    scene metro30
    with dissolve
    l "(I wonder what else the future has in store for me.)"

# update 1

    stop music fadeout 1.0
    scene app1
    with slideleft
    l "(Dear sweet mother of god.)"

    scene app2
    with dissolve
    l "(Am I in Eastern Europe?)"

    scene app3
    with slowdissolve
    l "It's been an exhausting day."

    scene app4
    with dissolve
    play sound "audio/yawn-42499.mp3"
    l "*yawn* I can't wait to go to bed."

    scene app5
    with hpunch
    play audio "audio/close1.mp3"
    "???" "Please wait!"

    scene app6
    with dissolve
    "???" "Thank you, young lady!"
    l "No problem, Which floor?"
    "???" "8th."
    l "Perfect, me too."

    play audio "audio/20131106_elevator-door-closing_zoomh6xy-87444.mp3"
    play music "music/elevator-music-so-chill.mp3"
    scene app7
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene app8
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene app9
    with dissolve
    "???" "(She’s sooo pretty...)"
    "???" "(Maybe she's one of those internet models I've heard about…)"

    scene app10
    with dissolve
    "???" "The weather was quite nice today isn’t it?"

    scene app11
    with vpunch
    l "Hum ?..Y-yes it was fine I guess."

    scene app12
    with dissolve
    "???" "(The weather seriously...That was all you could do to engage with her?)"
    "???" "(I haven’t flirted since a long time, and she's probably the same age as my daughter.)"

    scene app13
    with dissolve
    "???" "(But this girl is sculpted like a goddess... And I’ve been single for so long.)"

    scene app14
    with dissolve
    play audio "audio/elevator-ding-at-arenco-tower-dubai-38520.mp3"
    $ renpy.pause(delay=2, hard=False)

    scene app15
    with dissolve
    stop music fadeout 3.0
    play audio "audio/20131106_elevator-door-closing_zoomh6xy-87444.mp3"
    l "(She seems a little sad.)"
    l "(Should I speak to her?)"

    label choix8:
    menu:
       
        "Yes":
            $ choix8 = 1
            jump choice8_yes

        "No":
            $ choix8 = 2
            jump choice8_no

    label choice8_yes:

        $ menu_flag = True

        play music "music/star-shopping.mp3" fadein 2
        scene appc-1
        with dissolve
        l "I love your purse and your outfit, it’s very classy."
        l  "My name’s Luna by the way."

        scene appc-2
        with dissolve
        $ renpy.notify ("Yua will remember")
        y "Thank you! I’m Yua."

        scene appc-3
        with dissolve
        y "I’m a 47 years old single Futa, I need to be at my best you know…"

        scene appc-4
        with dissolve
        l "Don't put yourself down like that, I think you're beautiful."

        scene appc-5
        with dissolve
        y "Oh, you're so sweet. Thank you, that means a lot to me!"
        y "(She didn't added 'for your age'...It’s a good sign.)"

        scene appc-6
        with dissolve
        l "Ok, that’s my door."
        y "Oh! So we're neighbors! I live right next door in apartment 203." 
        y "If you need anything, don't hesitate to ask!"
        l "Sure! It was nice talking with you. Have a good evening!"

        jump choice8_done


    label choice8_no:

        $ menu_flag = False

        play music "music/star-shopping.mp3" fadein 2
        scene appc2-1
        with dissolve
        l "(Nah, I'm too tired to talk right now.)"

        scene appc2-2
        with dissolve
        y "Oh! We’re neighbors! I live right next door in apartment 203."
        y "If you need anything, don’t hesitate to ask. I’m Yua."
        l "Oh, thank you! I’m Luna, by the way. Have a good evening!"


        jump choice8_done

    label choice8_done:

    scene app16
    with dissolve
    y "(I should invite her for a cup of tea sometime.)"

    scene app17
    with dissolve
    play audio "audio/door-knock.mp3"
    l "(That's at least one neighbor who isn't a crackhead, so that's something.)"

    scene app18
    with hpunch
    c "Come on in, Luna. The door's unlocked!"

    scene appart1
    with dissolve
    play audio "audio/wood-door-slam.mp3"
    l "How did you know it was me? Leaving the door open is risky, Carissa."

    scene appart2
    with dissolve
    c "You talk about danger when you stroll in at this hour?"

    scene appart3
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene appart4
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene appart5
    with dissolve
    c "By the way, how did your meeting with the principal go?"

    scene appart6
    with dissolve
    if choix4 == 1:
        l "G-g-good...It was just a formality...I think I sold myself pretty well.. "
        
    else:
        l "Not bad not bad, it was just a formality, they'll send you some papers i think."

    scene appart7
    with dissolve
    l "Oh! And I bumped into one of our neighbors, a very lovely woman."
    l "Perhaps you two could become friends?"
    c "That's good to know. I'll make sure to introduce myself tomorrow."

    scene appart8
    with dissolve
    c "Are you going to help me with the boxes?"

    scene appart9
    with dissolve
    l "Nah, sorry. I'm going to jump in the shower. I've been dreaming about it all day."
    c "Asshole."

    #scene bureau oval

    scene black
    with dissolve
    play music "music/Building_Patriotism.mp3" fadein 1.0
    $ renpy.pause(delay=2, hard=False)

    scene oo1
    with fadehold
    $ renpy.pause(delay=4, hard=False)

    scene oo2
    with dissolve
    $ renpy.pause(delay=4, hard=False)

    scene oo3
    with dissolve
    $ renpy.pause(delay=4, hard=False)

    scene oo4
    with dissolve
    $ renpy.pause(delay=4, hard=False)

    scene oo5
    with dissolve
    stop music fadeout 5.0
    "???" "Lawrence, we need to talk strategy. This...Futanari candidate..."

    scene oo6
    with vpunch
    "???" "They're gaining traction faster than we anticipated. We can't afford to underestimate them. We need to do something NOW!"

    scene yak1
    with dissolve
    play audio "audio/Yakuza Sound Effect.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene oo7
    with dissolve
    "???" "With all due respect, Mr. President, we've been working tirelessly on our strategy." 
    "???" "We can't control every twist and turn in this campaign."

    scene yak2
    with dissolve
    play audio "audio/Yakuza Sound Effect.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene oo8
    with dissolve
    play music "music/crescent2.mp3" fadein 3
    "David Harper" "Well, we need to start controlling something! We can't afford to lose to them. Their policies will set this country on a path to dictatorship!"

    scene oo9
    with dissolve
    "Josh Lawrence" "We need to shift the narrative, sir. Focus on our strengths, our achievements." 
    "Josh Lawrence" "Highlight your leadership, your vision for the cou-"

    scene oo10
    with hpunch
    dav "-I’m gonna ask you a simple question."

    scene oo11
    with dissolve
    dav "If I were to disembowel you right now, would any guts fall out or not? Because I suspect there are none within you."

    scene oo12
    with dissolve
    "Josh Lawrence" "What? It's..."

    scene oo13
    with vpunch
    dav "Then spare me this political crap, Lawrence!"

    scene oo14
    with dissolve
    dav "I was serious when I said we couldn't afford to lose at any cost... Do you know what I mean?"
    "Josh Lawrence" "Wait, you want to pull a JFK on her?"

    scene oo15
    with hpunch
    dav "DON’T BE STUPID, LAWRENCE!"

    scene oo16
    with dissolve
    "Josh Lawrence" "*sigh of relief* phew I re-"

    scene oo17
    dav "JFK was a large-scale operation, with three shooting teams strategically positioned around Dealey Plaza, amidst hundreds of people."
    dav "While it was effective, its visibility proved to be a significant drawback."

    scene oo18
    with dissolve
    dav "I'm talking about a more limited operation. Preferably one-man, maybe a veteran, convinced he's acting for his cause, yet manipulated by us."
    dav "It shouldn't be difficult to find one among all these anti-Futanari groups. I'm sure the CIA could do it."

    scene oo19
    "..."

    scene oo20
    with dissolve
    dav "And I want you to handle this operation personally and with the utmost discretion."

    scene oo21
    with dissolve
    "Josh Lawrence" "...So that if it were to be revealed, you could disavow any involvement and shift the blame onto me."

    scene oo22
    with dissolve
    dav "Well, you know the game, Lawrence."

    scene oo23
    with dissolve
    "Josh Lawrence" "Oh yes, I know that game."

    scene oo24
    with dissolve
    "Josh Lawrence" "This would be your last presidential term."
    "Josh Lawrence" "You could officially support my candidacy for the next one and let me benefit from your network. Who knows?"

    scene oo25
    with dissolve
    dav "(No guts... but there's some ambition. I can work with that.)"

    scene oo26
    with dissolve
    dav "I suppose it would be possible…"

    stop music fadeout 3.0
    scene black
    with fadehold

    # scene douche

    scene douche1
    with dissolve
    play music"music/shower-in-bathroom2.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene douche2
    with dissolve
    l "Nothing beats the feeling of hot water on your skin."
    l "Except maybe a good hard dicking."

    scene douche3
    with dissolve
    l "...And preferably by a Futa *chuckle*"

    stop music
    scene douche4
    with dissolve
    c "(This airhead doesn't have a towel.)"

    scene douche5
    with dissolve
    play music"music/shower-in-bathroom2.mp3"
    c "Luna you…"

    scene douche6
    with vpunch
    c "(I can't believe my eyes!)"

    scene douche7
    with dissolve
    c "(I knew that a goddess was hiding under these clothes.)"

    scene douche8
    with dissolve
    c "(Mmmmh...She's grown so much.)"

    scene douche9
    with dissolve
    c "(This is so fucked up)"
    c "(But i’m SO horny right now!)"

    scene douche10
    with dissolve
    c "(just once, if she doesn't know…)"

    scene douche11
    with dissolve
    l "(Like when I lost my virginity to Mrs.Andrews, my English teacher, a sex-hungry Futa beast.)"
    l "(she fucked me so hard despite the fact that it was my first time, I had trouble walking for 2 days. I loved it.)"

    scene douche12
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene douche13
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene douche12
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene douche13
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene douche14
    with pixellate
    play sound "audio/harp-flourish-6251.mp3"
    c "(Fuck it!)"
    c "(I can't resist anymore, it's stronger than me!)"

    scene douche15-2
    with dissolve
    stop music
    play sound"audio/shower-turning-off.mp3"
    l "Carissa! What are you doing!"

    scene douche16
    with dissolve
    play music"music/my-head-is-empty-i-was-only-temporary.mp3" fadein 1
    l "And your c-c-cock is..!"
    c "I’m so sorry honey..."

    scene douche17
    with vpunch
    play sound"audio/clap.mp3"
    l "AAAAAAAAAH!"
    c "But mommy really needs to {b}FUCK{/b} you."

    scene douche18
    with dissolve
    c "This magnificient ass…"
    c "Even if hundreds of engineers worked day and night for years, they would never be able to create a breeding machine this good."

    scene douche19
    with dissolve
    l "What the hell are you saying?!"

    scene douche20
    with dissolve
    c "And I'm dying to get inside…"

    scene douche21
    with dissolve
    l "Listen, this is wrong, you’re my stepmom!"

    scene douche22
    with dissolve
    c "Exactly honey."

    scene douche23
    with dissolve
    c "I’m your {i}step{/i}-mom."
    l "Huh?!?"

    scene douche22
    with dissolve
    c "God you’re so tight..."

    scene douche24
    with dissolve
    c "You keep pushing me out. But I'm not one to throw in the towel at the first sign of trouble *chuckle*"
    play sound "audio/moan01.ogg" volume 0.2
    l "*gasp* Fuck y-y-you're stretching me!"
    c "We're halfway there, Luna. I'll bring the rest in at once; It'll be easier for you."
    l "{b}What the hell ?! NO!{/b}"

    scene douche26
    with vpunch
    play sound"audio/slap-46792.mp3"
    l "{b}FUUUUUUUUUCK!!!{/b}"

    scene douche27
    with dissolve
    c "{b}*moan* OoOoh This is it.{/b}"
    c "Mmmh! I feel like my dick just walked through the gates of heaven."
    c "You have no idea how long I have dreamed about this."

    scene douche28
    with dissolve
    c "...And now i’m balls deep inside you."
    c "My own stepdaughter."

    scene douche29
    with dissolve
    l "(I should put a stop to this but... I can’t move…)"
    l "(It’s like my body was desperatly begging for her fat cock!)"

    scene douche30
    with dissolve
    $ renpy.pause(delay=1, hard=False)
    play sound"audio/slap-46792.mp3"

    scene douche29
    with hpunch
    $ renpy.pause(delay=1, hard=False)

    scene douche30
    with dissolve
    $ renpy.pause(delay=1, hard=False)
    play sound"audio/slap-46792.mp3"

    scene douche29
    with hpunch
    play sound"audio/moan01.ogg" volume 0.2
    c "*moan* Ah! You are such a good little fuckhole for mommy!"
    l "(And the way she grabs my hair…)"

    scene douche30
    with dissolve
    l "(like I'm a cheap whore, I fucking love it!)"

    scene douche29
    with hpunch
    play sound"audio/slap-46792.mp3"
    $ renpy.pause(delay=1, hard=False)
    

    scene douche31
    with dissolve
    c "Hmmf...I’m sorry but my instinct tells me..."

    scene douche32
    with vpunch
    play audio"audio/moan02.ogg" volume 0.2
    c "TO BREED YOUR FERTILE YOUNG BODY!!"
    l "*moan* D-D-Don’t!..{size=-10}Ah this is so good!{/size}... I can’t be pregnant!"

    scene douche33
    with dissolve
    c "Don't worry my dear..."
    l "You scare me Carissa!"
    c "I’m sure you will be a good mother."

    scene douche34
    with dissolve
    c "*moan* Hmmmmmm O-Oh fuck!"
    l "Don't bite my ear it'll drive me... "

    scene douche35
    with dissolve
    play sound"audio/moan01.ogg" volume 0.2
    l "{b}CRAAAAZY!!!{/b}"
    c "I can tell your pussy is starting to squeeze my cock!"

    scene douche36
    with dissolve
    l " I can't stand on my legs anymore, she’s pounding me so hard!)"
    c "Hey where are you going? Stay like that!!"

    scene douche36bis
    with dissolve
    c "Oh Fuck that’s it i’m coming!"
    c "Let me inpregnate you sweetheart!!!!!"

    scene douche37
    with pixellate
    c "*moan* Oooh God!"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene douche38
    with flashbulb
    play audio"audio/grunt01.ogg" volume 0.2
    $ renpy.pause(delay=3, hard=False)

    scene douche39
    with dissolve
    play sound"audio/shower-turning-off.mp3"
    l "(Hmm? I thought I heard something.)"

    scene douche41
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene douche40
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene douche41
    with dissolve
    l "(Fuck there's no towel here)"

    scene douche42
    with hpunch
    l "{b}Carissa please bring me a towel!{/b}"

    scene douche43
    with dissolve
    stop music fadeout 3
    c "(Shit that was close)"
    c "I'll find you one, just wait a second!"
    c "(first I have to clean all this mess on the floor...)"

    #scene presentation
    
    scene pre1
    with fadehold
    play sound"audio/open-window-and-birds-singing.mp3"
    $ renpy.pause(delay=2, hard=False)

    scene pre2
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene pres3
    with dissolve
    play music"music/ok-go-turn-up-the-radio.mp3"
    l "*yawn*"

    scene pres4
    with dissolve
    l "(Here we are, first day of school, I'm a little nervous.)"

    scene pres5
    with dissolve
    l "(It's no wonder Futa are going crazy around me. I've got a great body, not to brag.)"

    scene pres6
    with dissolve
    l "(But to keep it that way, I can't slack off. I saw a gym nearby on the way home. I'll have to check it out sometime.)"

    scene pres7
    with dissolve
    l "(So, what outfit should I choose? Nothing too vulgar, of course. *chuckle*)"

    scene pres8
    with dissolve
    l "(Perfect, lots of exposed skin but the lace makes up for it.)"

    scene pres9
    with slideleft
    $ renpy.pause(delay=100, hard=False)

    scene pres10
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene pres11
    with dissolve
    "???" "I missed you so much last night…"
    j "Yeah I missed you too bab-"

    scene pres12
    with dissolve
    j "Huh?"

    scene pres13
    with dissolve
    j "({b}Holy. Fucking. Shit.{/b} Who is this bombshell?)"

    scene pres14
    with dissolve
    j "(Every cell in my body is screaming at me to fuck this girl.)"
    j "(And those tits... my girlfriend can't compete with that.)"

    scene pres15
    with dissolve
    "???" "Are you really looking at another girl right now? Are you kidding me?"
    
    scene pres16
    with dissolve
    j "What? No! You know you're the only one who matters to me!"
    j "I'll prove it tonight...I'll pound your slutty pussy like never before."

    scene pres17
    with dissolve
    "???" "I love when you treat me dirty like that..."

    scene pres18
    with dissolve
    j "(Yeah yeah i'll fuck you bitch...)"

    scene pres19
    with dissolve
    j "(But I've got something else in mind... Something with bigger tits and ass...)"

    scene pres20
    with dissolve
    j "(And just thinking about it makes me hard as a rock.)"

    $ slowdissolve = Dissolve(2.5)
    stop music fadeout 1
    scene pres21 with slowdissolve
    play music "music/crowd_talking.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene pres22
    with dissolve
    a "Hey, Luna! Good to see you!"
    l "Hey Aida, what's up?"
    a "Not much, just trying to wake up before classes start."

    scene pres23
    with dissolve
    if choix6 == 2:
        a "How are you? Have you recovered from what happened in the subway?"
        l "Yes, everything's fine."

        scene pres24
        with dissolve
        l "I can still feel her dirty hands on me...But thanks to you it didn't go any further…"

        scene pres25
        with dissolve
        l "(What she could have done to me... I'm ashamed, but imagining it turns me on.)"
        a "Ok that’s a relief, I was worried."

        jump choice9_done
        
    else:
        scene pres23
        with dissolve
        l "How are you? You looked frightened on the metro yesterday. Did something happen?"

    label choix9:
        
    menu:

        "Tell her what really happened.":
            $ choix9 = 1
            jump choice9_yes

        "Don’t.":
            $ choix9 = 2
            jump choice9_no

    label choice9_yes:

        $ menu_flag = True

        scene pres25bis
        with dissolve
        l "W-w-well actually...There was this Futanari...And she started groping me…"

        scene presc1
        with hpunch
        a "I fucking knew it!!"
        a "I knew this Futa was suspicious...And the way she looked at you…"

        scene presc2
        with dissolve
        a "You should have told me! I do competitive martial arts and I would have slaughtered her!"
        a "Promise to tell me next time Luna!"

        scene presc3
        with dissolve
        l "I promise, I should have told you I’m sorry…"
        $ renpy.notify ("Aida liked your honesty")
        l "Well, the important thing is that you're okay now."

        stop music fadeout 1

        jump choice9_done


    label choice9_no:

        $ menu_flag = False

        scene pres25bis
        with dissolve
        l "Don't worry about me, it's probably something I ate that made me sick... I'm much better now."

        scene pres25bis
        with dissolve
        a "Ok that’s a relief."

        jump choice9_done

    label choice9_done:

    play music "music/crowd_talking.mp3" 
    scene pres26
    with dissolve
    a "And about the other thing?"

    scene pres27
    with dissolve
    l "Hum? What are you talking about?"
    if choix4 ==1:
        a "You know, the principal who got to experience your…"
    
    else:
        a "You know, the principal who almost got to experience your…"

    scene pres28
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene pres29
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene pres28
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene pres29
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene pres28
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene pres29
    with dissolve
    a "...Talent."

    scene pres30
    with vpunch
    l "Shh, be quiet! They might hear you!"
    stop music fadeout 1

    scene pres31
    with dissolve
    play music"music/bukhgalter.mp3"
    $ renpy.pause(delay=3, hard=False)

    scene pres32
    with dissolve
    $ renpy.pause(delay=4, hard=False)

    scene pres33
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene pres34
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene pres35
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene pres36
    with dissolve
    l "Who’s this?"

    scene pres37
    with dissolve
    a "..My brother."

    scene pres38
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene pres39
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene pres40
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene pres41
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene pres42
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene pres41
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene pres42
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene pres43
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    stop music fadeout 1
    scene pres44
    with dissolve
    play music "music/crowd_talking.mp3"
    a "Such a Casanova..."
    bar "Hey sis! Who’s your friend? Would you introduce us?"
    a "Baran this is Luna."

    scene pres45
    with dissolve
    bar "Enchantée."
    l "*chuckle* Wow ok, me too."

    scene pres46
    with dissolve
    l "Love the hair, is this natural?"

    scene pres47
    with dissolve
    bar "Well…Yes! one hundred percent natu-"

    scene pres48
    with dissolve
    a "He dyes them, he loves to doll himself up."

    scene pres49
    with vpunch
    bar "{b}Sis what the fuck?!{/b}"

    play channel1 "audio/naruto.mp3"
    scene pres50
    with dissolve
    bar "You’re always like this..."

    scene pres51
    with dissolve
    bar "Humiliating me in public, as if I wasn't even there."

    stop channel1
    scene pres52
    play audio "audio/punch-7.mp3"
    with vpunch
    a "Oh will you shut up."
    bar "{b}OUCH!!{/b}"

    scene pres53
    with dissolve
    play channel1"music/øneheart-this-feeling.ogg" volume 0.3
    ash "Hey Aida I got a joke for you!"
    ash "Why don't Arab women need Insurance?"

    scene pres54
    with dissolve
    ash "Because they are already covered."

    scene pres55
    with dissolve
    a "Ha-ha not bad Ashley! It would be funnier if I was Arabic."
    a "But I’m Persian you moron."
    ash "Yeah yeah same thing."

    scene pres56
    with dissolve
    "..."
    l "Are you going to say something? It's your sister."
    bar "As long as they don't throw themselves at each other, there's nothing I can do."
    bar "And that's what worries me... Aida could easily dismember her."

    scene pres57
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene pres58
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene pres57
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene pres58
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene pres59
    with dissolve
    bar "Hey I got one too! Did you hear about the claustrophobic astronaut?"

    scene pres60
    with dissolve
    bar "He needed space!"

    scene pres61
    with dissolve
    "..."

    scene pres62
    with dissolve
    bar "HA HA HA HA HA KILL ME EVERYTIME!"

    scene pres63
    with dissolve
    ash "I guess Futa's offspring don't know anything about humor…"

    scene pres64
    with dissolve
    l "(That's enough. Should I intervene?)"

    label choix10:

    menu:

        "Yes.":
            $ choix10 = 1
            jump choice10_yes

        "Don’t, she's not worth it.":
            $ choix10 = 2
            jump choice10_no

    label choice10_yes:

        $ menu_flag = True

        scene pres65
        with dissolve
        $ renpy.notify ("🦋🦋🦋")
        l "Why do you talk to them like that? Do you like being a bitch that much?"

        scene pres66
        with dissolve
        ash "Huh? Who the fuck are you?"

        scene pres67
        with dissolve
        ash "..."

        scene pres68
        with dissolve
        ash "It looks like your outfit was chosen by a group of perverted nerds who voted for the most depraved option."

        scene pres69
        with dissolve
        ash "Bye losers."
        l "What the fuck did that bitch just say to me?"
        $ renpy.notify ("Aida appreciated")
        a "Calm down, Luna. She'll regret it, I assure you. And thank you for stepping in."

        stop music fadeout 1

        jump choice10_done


    label choice10_no:

        $ menu_flag = False

        scene pres69bis
        with dissolve
        ash "Bye losers."
        a "{b}I'm going to give that bitch an arm-wrenching.{/b}"
        a "You'd end up suspended, calm down sis."

        jump choice10_done

    label choice10_done:

    scene pres70
    play sound"audio/school-bell.mp3" volume 0.5
    stop channel1 fadeout 1
    with dissolve
    bar "To change the subject, what class do we have right now?"
    a "History with Professor Williams. You know, one day you’ll have to check your own schedule."
    bar "*Laughs* Why would I? You're my personal schedule!"

    #scene salle de classe
    
    scene classe1
    with fadehold
    play music "music/inner-light-inertia.mp3" volume 0.5 fadein 2
    l "(She never stops talking to me, a real chatterbox.)"

    scene classe2
    with dissolve
    prw "-And if you need anything to help with your integration at school, just let me know."
    prw "I'll be happy to help..."

    scene classe3
    with dissolve
    l "(She won't leave me alone...I feel like prey in front of a Tiger.)"
    l "(And I've got her cock right in front of my face, I can practically see it through her dress.)" 
    l "(I'm sure she does it on purpose...)"

    scene classe4
    with dissolve
    ash "Professor, can you stop flir...greet Luna, and start the course?"
    a "{size=-10}Don't be a smart-ass, bitch.{/size}"
    prw "Ahem...Yes of course."

    scene classe5
    with dissolve
    prw "Today, we're going to study communism. Who can explain its concept to me?"

    scene classe6
    with dissolve
    prw "Anyone? Baran, maybe?"

    scene classe7
    with dissolve
    prw "Baran?"
    bar "{size=-10}Hmmm yes baby you’re beautiful…{/size}"

    scene classe8
    with hpunch
    play sound"audio/record_scratch.mp3"
    prw "BARAN !!!!"
    bar "Yes? I'm listening."

    scene classe9
    with dissolve
    bar "Um... It's something they do in church, I think."

    scene classe10
    with dissolve
    prw "In church...? {w}Wait, do you mean... {w}Communion?{w=0.5}"

    scene classe11
    bar "..."

    scene classe10
    prw "..."

    scene classe12
    with dissolve
    prw "Anyway..."

    scene classe13
    with dissolve
    prw "Communism is a form of government most closely associated with the ideas of Karl Marx, outlined in The Communist Manifesto."
    prw "Communism aims to eliminate socioecon..."

    scene classe14
    with dissolve
    l "(She ogles me every chance she gets...)"

    scene classe15
    with dissolve
    l "(I have a very bad idea...)"

    scene classe16
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene classe17
    with vpunch
    prw "(What the hell!)"
    prw "(Such a pervy teenage slut.)"

    scene classe18
    with dissolve
    l "(Haha something tells me I'm going to get good grades.)"
    l "(I fucking love teasing Futas.)"

    scene classe19
    with dissolve
    a "Hey, we're going to a club tomorrow night. Want to come?"

    scene classe20
    with dissolve
    l "Of course, I'm always up for a good time!"

    scene classe21
    with dissolve
    a "Great! Give me your number."

    scene classe22
    with dissolve
    prw "Many believed that the USSR would not be able to overcome the crisis of the early '90s."
    prw "However, it managed to reform and survive, and now it plays an important role in the Asian alliance."

    scene classe23
    with dissolve
    stop music fadeout 1
    prw "Does anyone have a question about this?"

    scene classe24
    with dissolve
    play sound"audio/soft-suspense-music-28126.mp3" volume 0.7
    a "Not on this subject, Professor, but on something that surprises me and piques my curiosity."
    prw "Mmmh, yes, Aida?"

    scene classe25
    with dissolve
    a "I know you're not a physics teacher and the question I'm about to ask would be tough even for a scientist, but..."

    scene classe26
    with dissolve
    a "...How does Ashley's chair support her weight?"

    scene classe27
    with vpunch
    play sound"audio/record_scratch.mp3"
    ash "I'M GONNA KILL YOU, YOU FUCKING BITCH!"

    scene classe28
    with dissolve
    prw "(God help me…)"

    scene classe29
    play sound"audio/school-bell.mp3" volume 0.5
    with fadehold
    prw "Luna, could you stay for a second?"
    a "We're waiting for you in the cafeteria!"
    l "Hmm ok!"

    scene classe30
    with dissolve
    bar "Good luck Luna, don't get bitten!"
    l "Thanks Baran."

    scene classe31
    play sound"audio/door-close.mp3"
    with dissolve
    l "Why did you make me stay, Professor?"
    prw "(She looks like a cute, scared little deer.)"
    prw "You know exactly why Miss Scott."

    scene classe32
    with dissolve
    play music"music/Once more with you.mp3" fadein 2
    prw "Turning on your teacher like that…"
    prw "You have no idea how hard I had to work not to get a hard-on in front of the whole class."

    scene classe33
    with dissolve
    l "Sorry... I shouldn't have, I got caught up in the moment…"
    prw "(She's embarrassed, this could be an opportunity to play a little game with her.)"

    scene classe34
    with dissolve
    prw "Don't try to get out of it by playing innocent."
    l "(Shit! What went through my head! Now it's going to fall on me!)"

    scene classe35
    with dissolve
    l "(I can't imagine what will happen to me if she decides to send me to the principal's office after what happened yesterday...)"

    scene classe36
    with dissolve
    prw "(There's no way the principal's going to get her hands on her before I do.)"
    prw "(I need to find a way to get her for myself.)"

    scene classe37
    play sound "audio/walking-in-heels-95578.mp3"
    with dissolve
    prw "Don't think for a second that you have any power over me, in this classroom I'm the only master."
    prw "{b}Do you understand?{/b}"
    l "Y-y-yes!"

    scene classe38
    with dissolve
    l "(I can feel her cock pressing against my ass...)"

    scene classe37
    with vpunch
    prw "{b}Yes what?{/b}"

    label choix11:

    menu:
       
        "Answer":
            $ choix11 = 1
            jump choice11_yes

        "Challenge her":
            $ choix11 = 2
            jump choice11_no

    label choice11_yes:

        $ menu_flag = True

        scene classe39
        with dissolve
        l "Yes Master."
        prw "Perfect."

        scene classe40
        with dissolve
        prw "*whispering* You see, being a good girl isn't so hard, is it?"

        scene classe41
        with dissolve
        l "(What the actual fuck.)"

        scene classe42
        with hpunch
        l "(She's totally got her hand on my boob!)"

        scene classe44
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene classe45
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene classe44
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene classe45
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene classe43
        with dissolve
        prw "Oh, I'm so sorry!"
        prw "*chuckle* Just a careless mistake, don't worry."
        l "(A careless mistake? Her hand was squeezing my breast like a stress ball in the hands of an overworked accountant.)"

        jump choice11_done


    label choice11_no:

        $ menu_flag = False

        scene classec1
        with dissolve
        l "Yes, {b}Professor.{/b}"

        scene classec2
        with dissolve
        prw "So I'm dealing with a bad girl, huh?"
        prw "*whispering* Good, they're the most fun to break."

        scene classec3
        with dissolve
        prw "And like every bad girl you deserve..."

        scene classec4
        with vpunch
        play sound"audio/slap.mp3"
        prw "…a good spanking!"
        l "Oh!"

        scene classec3
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene classec4
        with vpunch
        play sound"audio/slap.mp3"
        l "Ah! Fuck!"

        scene classec2
        with dissolve
        prw "And now? Are you still a cheeky little brat?"

    label choix12:

    menu:
       
        "Yes":
            $ choix12 = 1
            jump choice12_yes

        "No...":
            $ choix12 = 2
            jump choice12_no

    label choice12_yes:

        $ menu_flag = True

        scene classechoix5
        with dissolve
        l "And you, are you sure you're a Futa?"
        l "Because I feel like I've been spanked by a little girl!"
        prw "..."

        scene classec6
        with dissolve
        prw "(Oh. My. God. This girl is…)"

        scene classec7
        with dissolve
        prw "(Every Futa's dream, a natural slut!)"

        scene classec3
        with dissolve
        prw "You insolent little bitch!"

        scene classec4
        with hpunch
        play sound"audio/slap.mp3"
        l "Ouch!..More!"

        scene classec3
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene classec4
        with hpunch
        play sound"audio/slap.mp3"
        l "If you want to hurt me you'll have to use something harder than your hand..."

        jump choice12_done

    label choice12_no:

        $ menu_flag = False

        scene classecc1
        with dissolve
        l "N-n-no I am a good girl, I promise!"
        prw "Didn't you forget something?"
        l "I’m a good girl...{w}Master."
        prw "Good."

    jump choice12_done

    label choice12_done:


        jump choice11_done

    label choice11_done:

    scene classec2
    with dissolve
    prw "Oh the things I'm going to teach you…"

    scene classe46
    with vpunch
    stop music
    prw "But that's for another time… Your friends must be waiting for you."
    prw "(I'll take my time with you, Luna…)"
    l "Yes professor."

    if choix11 == 2:
            l "(What a fucking tease...)"
            

    #scene cafeteria

    scene cafeteria1
    with slideawayleft
    play music"music/school-cafeteria-ambience.mp3" fadein 1
    play channel1 "music/lets-fly-away.mp3" volume 0.1 fadein 1
    $ renpy.pause(delay=100, hard=False)

    scene cafeteria2
    with vpunch
    a "I cantff stand thiff fucking bitchf anymore!"

    scene cafeteria3
    with dissolve
    bar "Don’ff talk wiff your mouff full sis thatf diffgusting!"

    scene cafeteria4
    with dissolve
    l "(These two make one hell of a duo.)"

    scene cafeteria5
    with dissolve
    l "You really put her back in her place. It was awesome to see her freak out like that."

    scene cafeteria6
    with dissolve
    a "I'm a bit sad for Professor Williams. I ruined her class... "

    scene cafeteria7
    with dissolve
    a "But she really pissed me off."

    scene cafeteria8
    with dissolve
    a "I'll have to think of a way to get her off my back. A girl told me she’s afraid of clowns, I think..."

    scene cafeteria9
    with dissolve
    bar "Don't worry, sister, I'll take care of it."

    scene cafeteria10
    with dissolve
    l "What are you doing ?"

    scene cafeteria11
    with hpunch
    bar "{b}Tada!{/b}"

    scene cafeteria12
    with dissolve
    stop channel1 fadeout 1
    l "What the fuck is going on?"

    scene cafeteria13
    with dissolve
    play channel1"audio/death-note-suite.mp3" volume 0.5
    bar "Tsk... Ashley Ashley Ashley… I'm sorry it had to come to this... "

    scene cafeteria14
    with dissolve
    bar "Trust me, sister. Once I've written her name in this book, she'll disappear as if by accident."

    scene cafeteria15
    with dissolve
    a "Is this coming from your stupid cartoons?"
    bar "It's actually called a mang-"

    stop channel1
    scene cafeteria16
    with vpunch
    play sound "punch-7.mp3"
    a "{b}Stop fucking around for once, dammit!{/b}"
    a "I already have an idea bro, and you're going to play the lead."

    scene cafeteria17
    with dissolve
    a "Listen. We'll do it tomorrow, Baran, you'll..."

    scene cafeteria18 
    with fadehold
    a "Luna you coming?"
    l "I'll join you, I have to go to the bathroom first."

    scene cafeteria19
    with dissolve
    j "(Hey, that's the gorgeous ass from earlier!)"
    j "(What my girlfriend doesn't know can't hurt her, right?)"
    stop music

    #scene gloryhole
    
    scene gh1
    with fadehold
    $ renpy.pause(delay=2.5, hard=False)

    scene gh2
    with dissolve
    $ renpy.pause(delay=2.5, hard=False)

    scene gh3
    with dissolve
    l "(Don’t tell me this is what I think it is…)"
    l "(I have such a dirty mind, that cant be it.)"

    scene gh4
    with dissolve
    play sound "audio/door-close.mp3"
    j "(Where are you little kitty?)"

    scene gh5
    with dissolve
    j "(The big bad wolf is here.)"

    scene gh6
    with dissolve
    j "(And I'm starving...)"

    scene gh1
    with dissolve
    $ renpy.pause(delay=2.5, hard=False)

    scene gh7
    with dissolve
    play sound "audio/zipper.mp3"
    $ renpy.pause(delay=2.5, hard=False)

    scene gh8
    with vpunch
    play sound "audio/metal-gear-solid-alarm.mp3"
    l "{b}What the fuck!{/b}"

    scene gh9
    with dissolve
    j "Hey you in there! I need a little favor."
    j "Since I saw you this morning my dick refuses to obey me, it's starting to hurt. I'm Jade by the way."

    scene gh10
    with dissolve
    l "(Who does she think she is? And more importantly, who does she think I am? A slut ready to accept anything?)"

    scene gh11
    with dissolve
    l "(Hmm...But on the other hand...It's a nice Futa cock…)"
    j "So...What are you thinking? Could you..."

    scene gh12
    with dissolve
    l "(Is it really worth humiliating myself like this?)"

    label choix13:

    menu:
       
        "The answer is YES!":
            $ choix13 = 1
            jump choice13_yes

        "No!":
            $ choix13 = 2
            jump choice13_no

    label choice13_yes:

        $ menu_flag = True
        scene gh13
        with dissolve
        play music "music/lost-world.mp3" fadein 1
        $ renpy.notify ("🦋🦋🦋")
        l "Hell yeah!"

        scene gh14
        with dissolve
        l "(Let’s start with some licking.)"

        scene gh15
        with hpunch
        j "Oh Fuck...It’s starting."

        scene gh16
        with dissolve
        play sound"audio/lewd/cunnilingus01.ogg"
        $ renpy.pause(delay=0.5, hard=False)

        scene gh17
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh18
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh17
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh16
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh17
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh18
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh20
        with dissolve
        stop sound fadeout 2
        j "Damn girl! This is some serious skills that you got here."

        scene gh19
        with dissolve
        l "Hmmm you have a nice dick Mrs.Stranger..."

        scene gh21
        with dissolve
        l "You’re leaking so much precum already..."
        l "It tastes good."

        scene gh22
        with dissolve
        j "Jeez, girl! You look starved! I thought you just ate."
        l "I think I still have room for dessert."

        scene gh23
        with dissolve
        j "Dessert is for later; focus on the meat now."

        scene gh24
        with dissolve
        j "Oh yes, make that little tongue wiggle, I love it."

        scene gh25
        with dissolve
        l "({b}Fuck!{/b} I'm going to dislocate my jaw on this dick!)"

        scene gh26
        with dissolve
        play channel1"music/JustSuckingSounds.mp3"
        $ renpy.pause(delay=1, hard=False)

        scene gh27
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene gh27bis
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene gh27
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene gh27bis
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene gh25
        with dissolve
        j "*moan* Hmm , this mouth is the best place my cock has ever been."

        scene gh26
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh27
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh27bis
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh27
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh27bis
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh27
        with dissolve
        j "You should teach my girlfriend how to give a blow job."

        scene gh26
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh27
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh27bis
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh27
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh26
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh27
        with dissolve
        j "I need more...And what I want…"

        scene gh26
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh27
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh27bis
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh27
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh26
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh27
        with dissolve
        stop channel1 fadeout 2
        j "Is to fuck your throat like it was a pussy."

        scene gh28
        with dissolve
        play sound"audio/cough-cough-103526.mp3"
        l "*moan* Aaaaaaah"
        j "You're nothing more but an ass and a mouth on legs."

        scene gh29
        with dissolve
        j "With the sole aim of satisfying my needs, a true Futa whore."
        j "Because that’s what you are, and I want you to admit it."

    label choix14:
    menu:
        "Obey without question.":
            $ choix14 = 1
            jump choice14_yes

        "Time to dominate!":
            $ choix14 = 2
            jump choice14_no

    label choice14_yes:

        $ menu_flag = True
        scene ghc2-1
        with dissolve
        l "(That bossy tone... It woke something in me... The desire to satisfy her at whatever cost…)"
        l "I’m a dirty Futa whore."
        j "You bet you are, and a big one."

        scene gh24
        with dissolve
        play channel1 "music/JustSuckingSounds.mp3"
        $ renpy.pause(delay=1, hard=False)

        scene gh39
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene gh40
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene gh39
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene gh39
        with hpunch
        j "Ah yes! that's what your tongue is best used for!"

        scene gh40
        with dissolve
        $ renpy.pause(delay=0.7, hard=False)

        scene gh39
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh40
        with dissolve
        $ renpy.pause(delay=0.7, hard=False)

        scene gh39
        with dissolve
        j "Not to talk unnecessarily...But to make me feel good."
        j "Come on, lick." 
        j "Show me that from now on your favorite ice cream flavor is my dick."

        scene gh40
        with dissolve
        $ renpy.pause(delay=0.7, hard=False)

        scene gh39
        with dissolve
        $ renpy.pause(delay=0.7, hard=False)

        scene gh40
        with dissolve
        stop channel1 fadeout 2
        $ renpy.pause(delay=0.7, hard=False)

        scene gh38
        with dissolve
        l "(Where does she get these lines from...I feel like I'm just a toy to her…)"
        l "(I love it!)"

        scene ghc2-3
        with dissolve
        j "Lean closer to the wall, I want to force my cock down your throat."

        scene ghc2-5
        with dissolve
        $ renpy.pause(delay=2, hard=False)

        scene ghc2-6
        with dissolve
        play sound "audio/coughgag.mp3"
        j "Perfect. Whatever happens, don't move if you don't want me to get angry."

        scene ghc2-4
        with dissolve
        j "And good luck - you're going to need it."

        scene ghc2-6
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ghc2-7
        with dissolve
        play sound"audio/lewd/gag01.ogg"
        $ renpy.pause(delay=1, hard=False)

        scene ghc2-6
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ghc2-7
        with dissolve
        l "(She's pounding my throat like it was a pussy...)"

        scene ghc2-6
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ghc2-7
        with dissolve
        play sound"audio/lewd/gag01.ogg"
        $ renpy.pause(delay=0.5, hard=False)

        scene ghc2-6
        with dissolve
        $ renpy.pause(delay=0.7, hard=False)

        scene ghc2-7
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ghc2-6
        with dissolve
        $ renpy.pause(delay=0.8, hard=False)

        scene ghc2-7
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ghc2-8
        with dissolve
        l "(I feel her cock hitting the back of my throat with each thrust.)"

        scene ghc2-9
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ghc2-8
        with dissolve
        $ renpy.pause(delay=0.7, hard=False)

        scene ghc2-9
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ghc2-8
        with dissolve
        l "(It forces its way in, stretching my throat painfully.)"

        scene ghc2-9
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ghc2-8
        with dissolve
        play sound "audio/coughgag.mp3"
        $ renpy.pause(delay=0.7, hard=False)

        scene ghc2-9
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ghc2-8
        with dissolve
        $ renpy.pause(delay=0.6, hard=False)

        scene ghc2-10
        with dissolve
        l "I need to catch my breath!"
        j "You only stop when I ask you to stop."

        scene ghc2-11
        with dissolve
        l "(My mouth and throat are full of precum…)"
        j "Come back to the wall and let me continue to use your throat, I'm almost there."

        scene ghc2-5
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ghc2-6
        with dissolve
        play sound "audio/coughgag.mp3"
        j "Here we go again."

        scene ghc2-7
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ghc2-6
        with dissolve
        $ renpy.pause(delay=0.7, hard=False)

        scene ghc2-7
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ghc2-6
        with dissolve
        $ renpy.pause(delay=0.6, hard=False)

        scene ghc2-7
        with dissolve
        j "*moan* Fuck I think it's coming…Just stay like that."

        scene ghc2-6
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ghc2-7
        with dissolve
        $ renpy.pause(delay=0.7, hard=False)

        scene ghc2-6
        with dissolve
        play sound"audio/lewd/gag01.ogg"
        $ renpy.pause(delay=0.5, hard=False)

        scene ghc2-7
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ghc2-6
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh32
        with dissolve
        j "Yep, yes it fucking is! Get ready to take my load slut!"

        label choix15:

        menu:
            "Facial ejaculation":
                jump choice15_yes

            "I want my dessert, I'm still hungry!":
                jump choice15_no
        
        label choice15_yes:
            $ menu_flag = True
            scene ghc2-12
            with dissolve
            l "(I'm a simple girl, no need to shower me with gifts.)"
            l "(Being showered with Futa sperm is enough to make me happy.)"

            scene ghc2-14
            with dissolve
            j "I can't hold it! Be ready!!!"

            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            scene ghc2-13 with flashbulb
            play sound "audio/grunt01.ogg"
            j "*moan*AAAAAAAAAAAAAAH Y-Y-YEAH !!!"
            l "(And I have a feeling I'm going to be very happy in a few seconds!!!!)"

            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            scene ghc2-15 with flashbulb
            l "(Shit she ejaculates rope after rope!)"
            l "(It's starting to drip in my mouth. I can feel the bitter and salty taste, and I love it!)"

            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            scene ghc2-15 with flashbulb
            j "I’LL GIVE *moan* A-AH EVERYTHING I GOT IN MY BALLS FOR YOU SLUT!!!"

            scene ghc2-16
            with dissolve
            j "You seem to have liked it more than you should…"
            j "Of all the futa whores, I think you're the final boss."

            scene ghc2-17
            with dissolve
            j "Aaaah phew! I gave you a great load of top quality Futa sperm, you should be grateful."

            scene ghc2-17
            with dissolve
            l "(Having my face covered with the sperm of a Futa treating me so badly feels…)"
            l "{b}So. Fucking. Good.{/b}"
            j "I'm off, see you next time..."

            jump choice15_done

        label choice15_no:
            $ menu_flag = False
            scene gh45
            with dissolve
            l "(Come on give me this creamy salty futa load!)"
            j "Be ready slut it’s coming for you!"

            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            scene ghc2-14 with flashbulb
            play sound "audio/grunt01.ogg"
            j "AAAAAAAAAAAAAAH Y-Y-YEAH !!!"

            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            scene gh46 with flashbulb
            j "I’LL GIVE *moan* A-AH EVERYTHING I GOT IN MY BALLS FOR YOU SLUT!!!"

            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            scene gh46 with flashbulb
            play sound "audio/grunt01.ogg"
            l "(Fuck she is ejaculating load after load, it start to drip out of my mouth!)"

            scene gh47
            with dissolve
            l "(She must have been really pent up considering the amount of cum I have in my mouth right now...But I'm not complaining.)"

            scene gh48
            with dissolve
            play sound "audio/gulp.mp3"
            l "(Her load is so fucking thick, I just can't get it down!)"
            j "Wait...Are you swallowing that? *chuckle* Yes you fucking are haha!"

            scene gh49
            with dissolve
            l "(One more gulp and I'll have swallowed it all.)"
            play sound "audio/gulp.mp3"

            scene gh50
            with dissolve
            l "(Aaaaaah Done!)"
            j "Phew! I gave you a great load of top quality sperm, you should be grateful."
            l "(Who cares about dessert. Futa's sperm is becoming my new favorite dish.)"

            scene ghc2-16
            with dissolve
            j "Good girl. That makes me VERY happy…"

            scene gh53
            with dissolve
            l "(When I think I've swallowed all the semen of that Futa who treated me as if I were nothing more than a sextoy…)"
            l "(That makes me feel…)"
            l "({b}SO. FUCKING. HORNY.{/b})"

            scene ghc2-4
            with dissolve
            j "You seem to have liked it more than you should…"
            j "Of all the futa whores, I think you're the final boss."

            scene gh53
            with dissolve
            j "I'm off, see you next time...Slut."


            jump choice15_done
            label choice15_done:


        jump choice14_done

    label choice14_no:

        $ menu_flag = False
        scene gh30
        with dissolve
        stop music fadeout 1
        l "(It's just too much, I'm going to teach her a lesson.)"

        scene gh31
        with hpunch
        play music "music/tense_strings.wav"
        play sound "audio/punch-7.mp3"
        j "{b}Ouch!!! What the fuc-{/b}"
        l "Naughty Futa... Did you think you could stick your dick in any hole and talk to me like that without consequences?"

        scene gh32
        with dissolve
        j "Arg! No please Stop! You’re hurting me!"

        scene gh33
        with dissolve
        l "If you don't want me to break your dick in half, beg."

        scene gh34
        with hpunch
        j "I beg you please release my cock!"
        l "First tell me you're a dirty, perverted Futa. And call me mistress."

        scene gh35
        with dissolve
        j "I’m just a dirty and...P-p-perverted Futa...Mistress."
        stop music fadeout 1
        l "(Haha I love it, this is so hot. I may have a dominant soul after all.)"

        scene gh36
        with dissolve
        play music "music/lost-world.mp3" fadein 1
        play sound "audio/lewd/kissing.mp3"
        l "*smack* Good Futa."
        l "You see, I can also be gentle."
        l "You've earned a reward for being so obedient."

        scene gh37
        with dissolve
        l "I'm going to suck your soul out of you."
        l "You thought I was a gazelle and you were a lion, but there's only one meat-eater here, and that's me."

        scene gh38
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene gh39
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene gh40
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene gh39
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene gh40
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene gh44
        with dissolve
        j "{b}OooOoOH!{/b} Thank you mistressssss!"
        j "*moan* Your tongue feels so good on my cock!"

        scene gh41
        with dissolve
        play sound "audio/lewd/solo_suck01.ogg"
        $ renpy.pause(delay=0.5, hard=False)

        scene gh42
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh43
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh42
        with dissolve
        $ renpy.pause(delay=0.7, hard=False)

        scene gh41
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh42
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh43
        with dissolve
        $ renpy.pause(delay=0.7, hard=False)

        scene gh42
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh41
        with dissolve
        stop sound
        $ renpy.pause(delay=0.7, hard=False)

        scene gh42
        with dissolve
        play sound "audio/lewd/13-ah-01.ogg"
        j "AaaH This is so good!"

        scene gh41
        with dissolve
        play sound "audio/lewd/solo_suck01.ogg"
        $ renpy.pause(delay=0.5, hard=False)

        scene gh42
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh43
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh42
        with dissolve
        $ renpy.pause(delay=0.7, hard=False)

        scene gh41
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh42
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh43
        with dissolve
        $ renpy.pause(delay=0.7, hard=False)

        scene gh42
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene gh41
        with dissolve
        $ renpy.pause(delay=0.7, hard=False)

        scene gh44
        with dissolve
        stop sound
        j "Mistress I want to cum!"
        l "So soon ? You disappoint me...You’re just a worthless Futa."
        j "I-I’m so sorry mistress but I cant hold any longer!"
        l "Fine, then cum…."

        menu:
            "I want my dessert, i'm still hungry!":
                jump choice16_yes
            
            "On my face":
                jump choice16_no
        
        label choice16_yes:
            $ menu_flag = True
            scene gh45
            with dissolve
            l "(Come on give me this creamy salty futa load!)"
            
            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            scene ghc2-14 with flashbulb
            play sound "audio/grunt01.ogg"
            j "*moan*AAAAAAAAAAAAAAH Y-Y-YEAH !!!"

            scene gh46
            with dissolve
            l "(Fuck she is ejaculating load after load, it start to drip out of my mouth!)"

            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            scene gh46 with flashbulb
            play sound "audio/grunt01.ogg"
            j "I’LL GIVE *moan* A-AH EVERYTHING I GOT IN MY BALLS FOR YOU MISTRESS !!!"

            scene gh47
            with dissolve
            l "( She must have been really pent up considering the amount of cum I have in my mouth right now...But I'm not complaining.)"

            scene gh48
            with dissolve
            play sound "audio/gulp.mp3"
            l "(Her load is so fucking thick, I just can't get it down!)"

            scene gh49
            with dissolve
            l "(One more gulp and I'll have swallowed it all.)"
            play sound "audio/gulp.mp3"

            scene gh50
            with dissolve
            l "(Aaaaaah Done!)"
            l "(Who cares about dessert. Futa's sperm is becoming my new favorite dish.)"

            scene gh51
            with dissolve
            j "Wait, have you swallowed it m-m-mistress? {size=-10}Fuck it’s so hot, this slut is amazing.{/size}"
            l "{b}What did you just say?{/b}"

            scene gh52
            with dissolve
            j "N-Nothing! I was thanking you mistress."
            l "Good, you've been an obedient Futa."

            scene gh53
            with dissolve
            l "Eat more fruit, next time I want your sperm to be creamy and sweet."
            l "Now get out of here, I have to clean up all this mess you've made."
            j "At your service mistress!"

        jump choice16_done

        label choice16_no:
            $ menu_flag = False
            scene ghc2-12
            with dissolve
            l "(I'm a simple girl, no need to shower me with gifts.)"
            l "(Being showered with Futas sperm is enough to make me happy.)"

            scene ghc2-14
            with dissolve
            j "{b}I can't hold it! Be ready Mistress!!!{/b}"

            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            scene ghc2-13 with flashbulb
            play sound "audio/grunt01.ogg"
            j "*moan* AAAAAAAAAAAAAAH Y-Y-YEAH!!!"
            l "(And I have a feeling I'm going to be very happy in a few seconds!!!!)"

            scene ghc2-15
            with dissolve
            l "(Shit she ejaculates rope after rope!)"
            
            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            scene ghc2-15 with flashbulb
            play sound "audio/grunt01.ogg"
            j "I’LL GIVE *moan* A-AH EVERYTHING I GOT IN MY BALLS FOR YOU MISTRESS !!!"
            l "(It's starting to drip in my mouth. I can feel the bitter and salty taste, and I love it!)"

            scene ghc2-16
            with dissolve
            j "Oh shit, I've never ejaculated so much in my life!"
            j "I hope you enjoyed the quality of my offering!"

            scene ghc2-17
            with dissolve
            l "It wasn't so bad, but you're still a long way from satisfying me."
            l "Now get out of here, I have to clean up all this mess you've made."
            j "At your service mistress!"

        
        jump choice16_done

        label choice16_done:

    

        jump choice14_done
    
        label choice14_done:


        jump choice13_done

    label choice13_no:

        $ menu_flag = False
        scene ghc1-1
        with dissolve
        play music "music/tense_strings.wav"
        l "Get your dirty Futa cock out of here!"

        scene ghc1-2
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)
        play sound "audio/punch-7.mp3"

        scene ghc1-3
        with vpunch
        j "OUCH FUCK!"

        scene ghc1-4
        with dissolve
        $ renpy.notify ("Jade HATED that")
        j "Did you really just flick my dick?!"
        l "Be glad I didn't bite it."

        scene ghc1-5
        with dissolve
        j "{b}Hey what was that?!{/b}"
        l "You shouldn't stick your dick in just any hole, what do you expect?"

        jump choice13_done
    
    label choice13_done:

    
    stop music fadeout 1

    #scene gym

    scene gym1
    with fadehold
    play music "music/scotch-and-soda.mp3" volume 0.5
    l "This is the gym I noticed yesterday, let's go."
    
    scene gym2 
    with slideleft
    $ renpy.pause(delay=10, hard=False)

    scene gym3
    with dissolve
    coach "(Wow, this girl's got curves...)"

    scene gym4
    with dissolve
    coach "(Please tell me she's a new customer.)"

    scene gym5
    "???" "{size=-10}Please, Coach...{/size}"

    scene gym6
    with dissolve
    $ renpy.pause(delay=1.5, hard=False)

    scene gym7
    with dissolve
    coach "Huh? What?"

    scene gym8
    with hpunch
    "???" "{size=-10}Help me...{/size}"
    coach "Damn! Sorry, Mr. Jones!"

    scene gym9
    with dissolve
    coach "I told you that was too much weight for you!"
    coach "I'm going to step away for a moment; I've spotted something that needs my {i}full{/i} attention." 
    coach "Go for a run on the mat for a few minutes; I'll be right back."

    scene gym
    with dissolve
    "Receptionist" "Hello! How can I help you today?"
    l "Hi, I'm interested in signing up for a gym membership."

    scene gym10
    with dissolve
    "Receptionist" "Of course! We have several membership options. Are you looking for a short-term pass or something more long-term?"
    l "I was thinking of starting with a monthly plan to see how it goes."

    scene gym11
    with dissolve
    coach "(Those legs are a work of art, sculpted to perfection.)"

    scene gym12
    with dissolve
    coach "Hey there, welcome to our gym. I'm Alex, one of the coaches here." 
    coach "If you need any help or guidance, feel free to ask."
    l "Nice to meet you, Alex. I'm Luna. I'm new to all this, so I might take you up on that offer."

    scene gym13
    with dissolve
    coach "(These nipples! This girl must be really naughty!)"
    coach "(Must be an incredible source of vitamins...)"

    scene gym14
    with dissolve
    coach "(I'm going to suck on them at some point, I can assure you.)"
    coach "We all start somewhere. Just let me know if you need a tour or have any questions about the equipment or classes."

    scene gym15
    with dissolve
    "Receptionist" "If you could fill this out, we can get you started with the membership."
    "Receptionist" "Do you have any specific fitness goals in mind?"
    
    scene gym16
    with dissolve
    l "I want to tone up and get stronger. Maybe try some of the classes, too."
    coach "You already have a well-sculpted body. With a little extra {i}effort{/i}, you can make it perfect."

    scene gym17
    with dissolve
    coach "We have a great variety of classes, from yoga to high-intensity interval training."
    coach "I'm sure you'll find something you love."
    "Receptionist" "All set! You're officially a member. Welcome aboard, Luna!"

    scene gym18
    with dissolve
    l "That sounds perfect. I'm really looking forward to it."
    coach "Looking forward to seeing you around, Luna. Let's make those fitness goals a reality."

    scene gym19
    with dissolve
    l "Thank you! I can’t wait to get started!"
    coach "Bye, Luna!"
    coach "(I'm going to make you sweat a lot.)"
    stop music fadeout 1


    #scene JT

    scene jt24
    with fadehold
    play sound "audio/door-close.mp3"
    l "Home sweet home! Hey Cari!"
    c "Hello sweety! How was you first day?"

    scene jt25
    with dissolve
    play sound "audio/running-6358.mp3"
    $ renpy.pause(delay=2.5, hard=False)

    scene jt26
    with dissolve
    $ renpy.pause(delay=2.5, hard=False)

    scene jt27
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene jt28
    with vpunch
    play sound "audio/land2-43790.mp3"
    $ renpy.pause(delay=2, hard=False)

    scene jt29
    with dissolve
    c "As tiring as that? I'm sure your spirit animal is a sloth, Luna."

    scene jt30
    with dissolve
    c "Ah I met the neighbor, a lovely woman as you said."
    c "She insisted that you come to her house for tea next week, I told her you were going to do it."

    scene jt33
    with dissolve
    l "Ok ok fine I'll go. (Now let's see if the world is still as rotten as ever.)"

    scene jt35
    with dissolve
    $ renpy.pause(delay=1.5, hard=False)

    scene jt1
    with dissolve
    play music "music/Trails.ogg" volume 0.5 fadein 2
    "Jack" "Welcome back on FBS News."
    "Jack" "We've just received important news regarding the Philadelphia bomb attack."
    "Jack" "Which as you know, targeted a peaceful demonstration, resulting in the tragic deaths of six innocent people."

    scene jt2
    with dissolve
    "Nancy" "The FBI has established a link between the attack and the 'Futanari Sovereignty Movement', an organization led by activist Sarah Chambers."

    scene jt3
    with dissolve
    "Nancy" "You may recall seeing her {b}assault{/b} one of our special reporters during a live broadcast, which speaks volumes about her and her kind."

    scene jt3bis
    with vpunch
    l "What the hell! {w}Lisa Foxxx in the new Tanrantino’s movie? That’s dope as fuck!"

    scene jt31
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene jt32
    with dissolve
    c "..."

    scene jt4
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene jt5
    with dissolve
    "Technician 1" "Nancy seems to have a grudge against the Futas..."

    scene jt6
    with dissolve
    "Technician 2" "Her father is said to have had links with the Holy Brotherhood. You don't get much more anti-Futa than that."

    scene jt7
    with vpunch
    "Technician 1" "What the fuck?! How did she get this job then?"

    scene jt8
    with dissolve
    "Technician 2" "Rumor has it that the President's network put her there. But it's best not to talk about it now."

    scene jt9
    with dissolve
    "Technician 1" "Damn..."
    "Technician 2" "Yep."

    $ slowdissolve = Dissolve(2.5)
    scene jt10 with slowdissolve
    "Jack" "*interrupts abruptly* -Ahem! The SWAT team stormed the organization's headquarters an hour ago and arrested a significant number of members."

    scene jt11
    with dissolve
    "Jack" "However, there's no sign of Chambers."
    "Jack" "One hypothesis is that she may have fled and sought refuge in one of the Futanari strongholds across the country."
    "Jack" "Several pro-Futanari states have declared that they will refuse to transfer Chambers to the federal government if she is found to be on their soil."

    scene jt12
    with dissolve
    "Jack" "which greatly increases the tension with other, more repressive states like Colorado or Arizona, which declare such comments to be unpatriotic."
    "Jack" "But unfortunately, this is not the only worrying piece of information…"
    "Jack" "Blood calling to blood, the most vivid Anti-Futanari movement, 'The Holy Brotherhood', has announced that it will retaliate." 
    "Jack" "Let's listen to this statement."

    stop music
    scene jt13
    with dissolve
    play sound "audio/jingleholybrotherhood.mp3"
    $ renpy.pause(delay=3.6, hard=False)

    scene jt14
    play music"music/stage3-torrent.ogg"
    $ renpy.pause(delay=3, hard=False)

    scene jt15
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene jt16
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene jt17
    with dissolve
    "Speaker" "Martyrs will be avenged. We stand at the dawn of a war against the Futanari plague."

    scene jt18
    with dissolve
    "Speaker" "This war demands unprecedented cruelty, for we are mandated by God."
    "Speaker" "Show them no mercy, for they would show none to us."

    scene jt19
    with dissolve
    "Speaker" "Our response will strike them at their core: we will sever the head of this foul beast."

    scene jt20
    with dissolve
    "Speaker" "Be prepared."

    stop music
    scene jt21
    play sound "audio/tv-white-noise-152056.mp3"
    $ renpy.pause(delay=3, hard=False)

    scene jt22
    stop audio
    play sound "audio/tv-white-noise-152056.mp3" volume 0.1
    play music "music/suspens.mp3"
    "Nancy" "After hearing this chilling statement, there's a question every american should be asking themselves today."

    scene jt23
    "Nancy" "Are we on the verge of a new Civil War?"

    scene jt36
    with dissolve
    stop sound
    stop music fadeout 2
    "Jack" "Come on, Nancy, don't exaggerate."

    scene jt34
    with dissolve
    l "(It's getting worse every day.)"
    l "(I need to clear my head.)"

    #scene futalifa
    
    scene futalifa1
    with fadehold
    l "(And for that, there is nothing better than Lisa Foxxx's new porn movie.)"
    
    scene futalifa2
    with dissolve
    l "(Porn made her a millionaire at 25 but she keeps going because 'that's what she was born to do.')"
    
    scene futalifa3
    with dissolve
    l "(And she said she wouldn't be satisfied until she'd fucked ALL the female performers of the industry. Wild.)"
    l "(She's my idol, I really hope to meet her one day.)"

    scene futalifa4
    with dissolve
    play music "music/Seductive Serenade - Sensual R&B.ogg" fadein 2
    $ renpy.pause(delay=100, hard=False)

    scene futalifa5
    with dissolve
    "Angela" "*nervously* I... I can't believe I'm doing this to my husband."

    scene futalifa6
    with dissolve
    "Lisa Foxxx" "*smirking* Don't worry, Angie. You deserve to feel alive. And tonight, I'm going to make sure you do."

    scene futalifa7
    with dissolve
    "Lisa Foxxx" "I’m gonna fuck you the way your husband will never be able to."
    "Angela" "Oh Lisa..."
    "Angela" "*whispering* But what if he finds out?"

    scene futalifa8
    with dissolve
    "Lisa Foxxx" "*leaning closer* Then he'll just have to learn how to satisfy you like I can."
    "Lisa Foxxx" "Now, let's not waste any more time worrying about him." 
    "Lisa Foxxx" "Tonight is about you and me."

    scene futalifa9
    with dissolve
    "Lisa Foxxx" "...And your two beautiful friends right here."

    scene futalifa10
    with dissolve
    l "Ok it's an NTR story then, not my favorite but still hot."

    $ slowdissolve = Dissolve(2.5)
    scene futalifa11 with slowdissolve
    "Angela" "*shivering* You're right. I need this... I need you."

    scene futalifa12
    with dissolve
    "Lisa Foxxx" "That's the spirit. Now, let's see how much you can handle."

    scene futalifa13
    with dissolve
    "Angela" " *gasping* Oh, Lisa... you're so strong, so commanding..."

    scene futalifa14
    with dissolve
    "Lisa Foxxx" "And you're so beautiful, Angie. Let yourself go. Show me how much you want this."
    "Angela" "*moaning softly* I want you... I've never felt this way before."

    scene futalifa15
    with dissolve
    "Angela" "And my pussy too...I'm already so fucking wet…"

    scene futalifa16
    with dissolve
    "Angela" "Oh fuck! You suck my nipple like a pro, this tongue massage is making me crazy!"

    scene futalifa17
    with dissolve
    "Lisa Foxxx" "*chuckling* Good. Now, just relax and let me take control. You're mine tonight."
    "Angela" "*sighing* Yes... I'm yours…"

    scene futalifa18
    with dissolve
    $ renpy.pause(delay=1.5, hard=False)
    
    scene futalifa19
    with dissolve
    $ renpy.pause(delay=1.5, hard=False)
    
    scene futalifa18
    with dissolve
    $ renpy.pause(delay=1.5, hard=False)

    scene futalifa19
    with dissolve
    $ renpy.pause(delay=1.5, hard=False)

    scene futalifa20
    with vpunch
    "Angela" "Oh come on Lisa, stop teasing me for God's sake!"
    "Angela" "I'm not some teenage slut you're used to!"

    scene futalifa21
    with dissolve
    "Lisa Foxxx" "You sound like one though!"
    "Lisa Foxxx" "Look at you! Mrs. White begging for my dick like a dirty slut!"
    "Lisa Foxxx" "How does mine compare to your husband's? Bigger?"

    scene futalifa20
    with dissolve
    "Angela" "Yes, and by far, his pathetic little cock is incapable of satisfying me!" 
    "Angela" "I haven't had an orgasm in years!"

    scene futalifa22
    with dissolve
    l "This sexual tension is unbearable...Come on Lisa! Fuck her!"
    
    $ slowdissolve = Dissolve(2.5)
    scene futalifa21 with slowdissolve
    $ renpy.pause(delay=100, hard=False)

    scene futalifa23
    with hpunch
    play sound "audio/phone_ringing.mp3"
    "Angela" "Oh?"
    "Lisa Foxxx" "Is this your husband?"

    scene futalifa24
    with dissolve
    "Angela" "Y-y-yes he's on a business trip, he checks up on me every night."

    scene futalifa25
    with dissolve
    play sound "audio/phone_ringing.mp3"
    "Lisa Foxxx" "*firmly* If your husband isn't around to fuck this fat ass..."

    scene futalifa25bis
    with dissolve
    "Lisa Foxxx" "I'm more than happy to instead."

    scene futalifa32
    with vpunch
    play sound "audio/clap.mp3"
    $ renpy.pause(delay=0.4, hard=False)

    scene futalifa26
    with vpunch
    play audio "audio/lewd/01-single-moan-v3.ogg" volume 0.5
    "Angela" "{b}aaaaaaaaah Finally!{/b}"
    play sound "audio/phone_ringing.mp3"
    "Lisa Foxxx" "He's getting annoying..."

    scene futalifa27
    with dissolve
    "Lisa Foxxx" "{b}Silence husband!{/b}" 
    "Lisa Foxxx" "Don't worry I'll take good care of your wife for you!"
    "Angela" "OoOoOoOh YES honey she's taking REALLY good care of meeeee!"
    
    scene futalifa28
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene futalifa29
    with dissolve
    play sound "audio/lewd/orgasm07.ogg" volume 0.5
    $ renpy.pause(delay=1, hard=False)

    scene futalifa28
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene futalifa29
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene futalifa28
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene futalifa29
    with dissolve
    stop sound fadeout 1
    "Lisa Foxxx" "A top-notch woman like you deserves to be properly pounded, Angie."

    scene futalifa28
    with dissolve
    $ renpy.pause(delay=1, hard=False)
    play sound "audio/slap.mp3"

    scene futalifa29
    with vpunch
    play sound"audio/moan01.ogg"
    "Angela" "*moan* AaAaah FUCK! My husband never reached this far!"
    "Lisa Foxxx" "Just enjoy it baby."
    "Lisa Foxxx" "Now hang on, because this is going to be brutal."
    "Angela" "W-w-what?"

    scene futalifa28
    with dissolve
    play sound "audio/lewd/sex_rough02.ogg" volume 0.5
    $ renpy.pause(delay=0.3, hard=False)

    scene futalifa29
    with vpunch
    $ renpy.pause(delay=0.3, hard=False)

    scene futalifa28
    with dissolve
    $ renpy.pause(delay=0.3, hard=False)

    scene futalifa29
    with hpunch
    $ renpy.pause(delay=0.3, hard=False)

    scene futalifa28
    with dissolve
    $ renpy.pause(delay=0.3, hard=False)

    scene futalifa29
    with vpunch
    $ renpy.pause(delay=0.3, hard=False)

    scene futalifa28
    with dissolve
    $ renpy.pause(delay=0.3, hard=False)

    scene futalifa29
    with hpunch
    $ renpy.pause(delay=0.3, hard=False)

    scene futalifa28
    with dissolve
    $ renpy.pause(delay=0.3, hard=False)

    scene futalifa30bis
    with dissolve
    stop sound
    "Angela" "Ah it's killing me!!! You make me feel like I'm 20 again!"

    scene futalifa30
    with dissolve
    "Lisa Foxxx" "You are one of the best girls I've ever fucked. And I fucked a LOT of girls."

    scene futalifa31
    with dissolve
    "Angela" "Oh, come on. You're my daughter's best friend, don't say that."
    "Angela" "And I know you've screwed every housewife in town..."

    scene futalifa30
    with dissolve
    "Lisa Foxxx" "Yes, maybe it's true, but they're no match for you."
    play sound "audio/phone_ringing.mp3"

    scene futalifa27
    with dissolve
    "Lisa Foxxx" "Ah! he's persistent, he must be worried about you."
    "Lisa Foxxx" "*chuckles* Too late husband, she's mine now."

    scene futalifa32
    with dissolve
    "Lisa Foxxx" "And seeing how tight your wife is, I'd say you've done a pretty poor job so far."
    "Lisa Foxxx" "I'll have to fix that..."

    scene futalifa33
    with dissolve
    "Angela" "*breathless* Please... don't stop..."
    play sound "audio/phone_ringing.mp3"
    "Lisa Foxxx" "*grinning* Oh, I'm just getting started, my dear."

    scene futalifa34
    with dissolve
    l "(Poor husband...all alone in his dingy motel room while Lisa Foxxx enjoys his wife's pussy.)"
    l "..."

    scene futalifa35
    with dissolve
    l "(haha just kidding, breed this bitch Lisa!)"

    $ slowdissolve = Dissolve(2.5)
    scene futalifa36 with slowdissolve
    $ renpy.pause(delay=100, hard=False)

    scene futalifa37
    with dissolve
    "Lisa Foxxx" "I've got the best seat in the house right now."
    "Lisa Foxxx" "Take a look at this view."

    scene futalifa38
    with dissolve
    "Lisa Foxxx" "I can't believe you're so hot at 40."

    scene futalifa38
    with vpunch
    "Angela" "{b}39!!{/b}"

    scene futalifa39
    with dissolve
    "Lisa Foxxx" "Don't be so fierce..."
    "Lisa Foxxx" "I’m fucking you in the bed where you sleep with your husband every night, cheating slut."

    scene futalifa40
    with dissolve
    "Lisa Foxxx" "You know, Angela, your daughter is a real beauty too...Do you fancy becoming a Grandmother?"
    "Angela" "What?! No!"

    scene futalifa41
    with dissolve
    "Lisa Foxxx" "Tsss... I guess I'll have to fuck some good sense into you Angela."
    "Angela" "Slow down, you're too rough!"

    scene futalifa42
    with dissolve
    "Angela" "*moan* OoOOoOh Yes!!!"
    "Lisa Foxxx" "And now…"

    scene futalifa44
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene futalifa43
    with hpunch
    play sound "audio/slap.mp3"
    "Lisa Foxxx" "Can I…"

    scene futalifa44
    with dissolve
    play sound"audio/moan01.ogg"
    $ renpy.pause(delay=100, hard=False)
     
    scene futalifa43
    with hpunch
    play sound "audio/slap.mp3"
    "Lisa Foxxx" "Fuck…"

    scene futalifa45
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene futalifa46
    with hpunch
    play sound "audio/slap.mp3"
    "Lisa Foxxx" "Your…"

    scene futalifa45
    with dissolve
    play sound"audio/lewd/01-single-moan-v3.ogg"
    $ renpy.pause(delay=100, hard=False)

    scene futalifa46
    with hpunch
    play sound "audio/slap.mp3"
    "Lisa Foxxx" "Daughter!?"

    scene futalifa47
    with vpunch
    "Angela" "Y-Y-YES YOU CAN! BUT ONLY IF YOU CONTINUE TO FUCK ME TOO!"

    scene futalifa48
    with dissolve
    "Lisa Foxxx" "You're exactly my type, Angie."

    scene futalifa49
    with dissolve
    "Lisa Foxxx" "A woman who puts her pleasure at being ravaged by futa ahead of her own family."
    "Angela" "It's completely... wrong... I'm not like that!"
    "Lisa Foxxx" "Now shut the fuck up."

    scene futalifa50
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene futalifa51
    with hpunch
    play sound "audio/slap.mp3"
    "Angela" "Ah!"
    "Lisa Foxxx" "It's breeding time."

    scene futalifa44
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene futalifa43
    with hpunch
    play sound "audio/slap.mp3"
    $ renpy.pause(delay=1, hard=False)

    scene futalifa44
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene futalifa43
    with hpunch
    play sound "audio/slap.mp3"
    $ renpy.pause(delay=1, hard=False)
    "Lisa Foxxx" "I’m gonna blow a torrent of my seed inside of you!!"
    "Angela" "OH FUCK YESSS DO IT BABY!!!"
    
    scene futalifa44
    with dissolve
    play sound"audio/moan01.ogg"
    $ renpy.pause(delay=1, hard=False)

    scene futalifa43
    with hpunch
    play sound "audio/slap.mp3"
    $ renpy.pause(delay=1, hard=False)

    scene futalifa52
    with dissolve
    "Lisa Foxxx" "FUCK FUCK FUCK HERE WE GO!!!"
    "Angela" "GIVE IT TO ME!!"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene futalifa53 with flashbulb
    with vpunch
    play sound"audio/lewd/orgasm05.ogg" volume 0.2
    "Lisa Foxxx" "*moan* AAAAAAAAAAAAAAAAAAAAH!!!"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene futalifa54 with flashbulb
    with vpunch
    "Lisa Foxxx" "TAKE IT SLUT!"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene futalifa54 with flashbulb 
    with vpunch
    play sound "audio/lewd/01-single-moan-v3.ogg" volume 0.3
    "Angela" "Oh fuck, I can feel it filling my womb..."

    scene futalifa55
    with dissolve
    "Lisa Foxxx" "Now THIS, is a well fucked pussy."
    "Lisa Foxxx" "You won't be able to feel your husband's cock for a while, that’s for sure..."

    scene futalifa56
    with dissolve
    "Lisa Foxxx" "If you get pregnant tell him it's his, and take good care of my child."
    "Angela" "Yes we will, I… I swear!"

    scene futalifa57
    with fadehold
    "Lisa Foxxx" "It was a great fuck Angie, can't wait to-"

    scene futalifa58
    with hpunch
    play sound "audio/phone_ringing.mp3"
    $ renpy.pause(delay=3, hard=False)

    scene futalifa59
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene futalifa60
    with dissolve
    play sound "audio/phone_ringing.mp3"
    $ renpy.pause(delay=2, hard=False)

    scene futalifa61
    "Lisa Foxxx" "Hello Mr White."
    "Lisa Foxxx" "What am I doing in your house this late?"

    scene futalifa62
    with dissolve
    "Lisa Foxxx" "I brought a gift, but since you weren't there, I gave it to your wife."
    "Lisa Foxxx" "No, no, she can't talk to you, she's asleep. It's been a really {i}exhausting{/i} day for her."

    scene futalifa63
    with dissolve
    "Lisa Foxxx" "Oh and I wanted to congratulate you by the way."
    stop music fadeout 1
    "Lisa Foxxx" "You’ll see..."

    scene futalifa64
    with vpunch
    play sound"audio/record_scratch.mp3"
    l "OH MY GOD!"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene futalifa65 with flashbulb
    play sound "audio/moan02.ogg"
    l "*moan* OoOoOoOh yeeees!!!!!"

    scene futalifa66
    with hpunch
    l "SHIT NO NO NO NO-"

    scene futalifa67
    with vpunch
    play sound"audio/falling-143024.mp3"
    $ renpy.pause(delay=2, hard=False)

    scene futalifa68
    with dissolve
    play sound "audio/door-knock.mp3"
    c "Oh my god, is everything okay in there?"
    c "I heard a loud noise!"
    l "{size=-10}Ouch...Y-yeah!{/size}"

    scene futalifa69
    with dissolve
    l "I just dropped something."
    l "DON'T COME IN, I'M FINE!"

    scene futalifa70
    with dissolve
    l "Fuck..."

    


    #scene dinner

    play music"music/the-return.mp3" fadein 1
    scene diner1
    with fadehold
    $ renpy.pause(delay=100, hard=False)

    scene diner2
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene diner3
    with dissolve
    "Kid" "Look mom i’m so fast!"
    "Mom" "Yes I can see that Emily!"

    scene diner4
    with dissolve
    "Kid" "You’ll never catch me!"

    scene diner5
    with dissolve
    "???" "Kids are a gift from God, you know."

    scene diner6
    with dissolve
    "Mom" "O-oh, thank you. Yes, I think so too."
    "???" "They remind us of what's important in life."

    scene diner7
    with dissolve
    "???" "Cherish every moment."
    "Mom" "I will. Thank you."

    scene diner8
    with dissolve
    "Emily" "Mom, who was that?"
    "Mom" "*whispering* Just someone who knows how special you are."

    scene diner9
    with dissolve
    play sound"audio/door-open-close-with-bell-96884.mp3"
    $ renpy.pause(delay=5, hard=False)

    scene diner10
    with dissolve
    "Man" "Oh, I'm going to hold the door for you."
    "Mom" "Say thank you sweetie."
    "Emily" "Thank you, Mister!"
    "Man" "You're welcome, princess."

    scene diner11
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene diner12
    with dissolve
    "Man" "Are you Gabriel?"

    scene diner13
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene diner12
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene diner14
    with dissolve
    "Man" "You don't talk much, do you? I respect that."
    m "I’m your contact, you can call me Max."

    scene diner15
    with dissolve
    m "I know that look."
    m "What unit were you in? I was in the 91st Cavalry Regiment, Afghanistan."
    m "I resigned when they created those Futanari regiments..."
    "Gabriel" "I was in the Special Forces, and that's the only thing you'll know about me. What do you got for me?"

    scene diner16
    with dissolve
    play sound"audio/papercrackle1-94430.mp3"
    m "All the details are inside, including her schedule and an ID card to get you close."
    m "No weapon, though—you'll have to manage that on your own, but that shouldn't be a problem for you."

    scene diner17
    with dissolve
    "Gabriel" "I still have contacts from the army."
    m "Good. On that note, I'm taking off."

    scene diner18
    with dissolve
    m "We're fighting a holy war."
    "Gabriel" "Brotherhood is our greatest strength."

    scene diner19
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene diner20
    with dissolve
    play sound"audio/door-open-close-with-bell-96884.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene diner21
    with dissolve
    play sound"audio/papercrackle1-94430.mp3"
    $ renpy.pause(delay=3, hard=False)

    scene diner22
    with dissolve
    play sound"audio/door-open-close-with-bell-96884.mp3"
    $ renpy.pause(delay=5, hard=False)
    stop music fadeout 1

    scene black
    with fadehold
    play music "music/Milk & Bone - Natalie.mp3" volume 0.5 fadein 3
    $ renpy.pause(delay=4, hard=False)

    $ slowdissolve = Dissolve(3)
    scene diap1 with slowdissolve
    $ renpy.pause(delay=6, hard=False)

    $ slowdissolve = Dissolve(3)
    scene diap2 with slowdissolve
    $ renpy.pause(delay=6, hard=False)

    $ slowdissolve = Dissolve(3)
    scene diap3 with slowdissolve
    $ renpy.pause(delay=6, hard=False)

    $ slowdissolve = Dissolve(3)
    scene diap4 with slowdissolve
    $ renpy.pause(delay=6, hard=False)

    $ slowdissolve = Dissolve(3)
    scene diap5 with slowdissolve
    $ renpy.pause(delay=6, hard=False)

    $ slowdissolve = Dissolve(3)
    scene diap6 with slowdissolve
    $ renpy.pause(delay=6, hard=False)

    $ slowdissolve = Dissolve(3)
    scene diap8 with slowdissolve
    $ renpy.pause(delay=6, hard=False)

    $ slowdissolve = Dissolve(3)
    scene diap7 with slowdissolve
    $ renpy.pause(delay=6, hard=False)


# update 2
    scene black
    stop music fadeout 1
    with fadehold
    play sound "audio/suspens/fx-cinematic-ringing-saw-blade-riser-effect-246590.mp3" volume 3
    $ renpy.pause(delay=2, hard=False)

    scene a0
    play sound "audio/suspens/braam-01-d-brvhrtz-226162.mp3" volume 0.3
    $ renpy.pause(delay=5, hard=False)

    scene a1
    with dissolve
    play music "audio/lewd/sex_rough02.ogg" volume 0.3
    $ renpy.pause(delay=3, hard=False)

    scene a2
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene a3
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene a3bis
    with dissolve
    ar "You like my cock bitch!? Say it!"
    "???" "I love your futa dick Ariaaaaanna!"
    "???" "*moan* Y-You're fucking me oh... So good!"

    scene a4
    with vpunch
    stop music fadeout 2 
    ar "Hey, I've got an idea... Why don't you call me “Mrs. Principal” while I fuck you?"
    "???" "What!?"

    scene a5
    with dissolve
    "???" "B-b-but I’m 26 years old!"
    ar "Oh come on! Just play the role bitch would you?"

    scene a6
    with dissolve
    play music "audio/lewd/sex_rough02.ogg" volume 0.3
    "???" "*moan* A-AAAAH YES FUCK ME MRS.PRINCIPAL!!!"
    ar "More."

    scene a7
    with hpunch
    "???" "I'VE BEEN A VERY BAD GIRL, PUNISH ME!!!"
    ar "Perfect."

    scene a8
    with dissolve
    stop music fadeout 8
    ar "You're going to have to squeeze that pussy tighter if you want this A+!!!"

    scene a9
    with dissolve
    play music "music/happy-tune-29317.mp3" volume 0.5 fadeout 1
    $ renpy.pause(delay=5, hard=False)

    scene a10
    with dissolve
    "Do you feel that traditional churches uphold outdated values?"

    scene a11
    with dissolve
    "Are you a Futanari seeking a more inclusive and welcoming place to practice your faith?"
    "Look no further—the Futanari Faith Church is the place for you."

    scene a12
    with dissolve
    "Nun" "There’s no question of sin here; on the contrary, we believe that certain impulses can be beneficial to the elevation of the soul."

    scene a13
    with dissolve
    "Nun" "We focus exclusively on Futanari and women."
    "Nun" "because we believe that women, especially young women, are ideal spiritual candidates to {i}receive{/i} our faith and find spiritual fulfillment."

    scene a14
    with dissolve
    "Nun" "Don't hesitate any longer." 
    "Nun" "Begin your spiritual journey by joining the Futanari Faith Church."
    stop music fadeout 5
    "Nun" "We look forward to welcoming you."

    scene a15
    with dissolve
    play audio "audio/tv-news-opener-ident-logo-154236.mp3"
    $ renpy.pause(delay=5, hard=False)

    scene a16
    with dissolve
    play music "music/broadcast-news.mp3"
    "Nancy" "Authorities are ramping up their search for prominent Futanari activist Sarah Chambers, who mysteriously went missing yesterday."
    "Nancy" "Chambers, widely recognized for her bold advocacy and influential community leadership, vanished amidst ongoing legal proceedings against her."

    scene a17
    with dissolve
    "Nancy" "Supporters have rallied behind her, defending the #1 suspect in the Philadelphia attack,"
    "Nancy" "while law enforcement is urging anyone with information to come forward."

    scene a18
    with dissolve
    "Nancy" "This is something we can only {i}strongly{/i} encourage."

    scene a19
    with dissolve
    "Jack" "Meanwhile, following the Holy Brotherhood's latest declaration, the national alert level has been raised to 'Imminent Threat'."

    scene a20
    with dissolve
    "Jack" "This extremist group remains highly resilient, despite continuous efforts by authorities to dismantle it."
    "Jack" "bolstered by its strict discipline and near-military-level organization."
    "Jack" "The recently enacted Futa legislation seems to have triggered a surge in recruits to these anti-Futanari groups."

    scene a21
    with dissolve
    "Jack" "(You have to wonder… Was that the intention all along?)"

    scene a22
    with dissolve
    "Nancy" "And the bigger question remains—who is the mysterious leader of the Holy Brotherhood?" 
    "Nancy" "The one who goes by the name 'Legion'."
    stop music fadeout 2

    scene a23
    with dissolve
    play sound "lewd/sex_rough02_deep_voice.ogg" volume 0.3
    "Nancy" "Is it a high-ranking official, as some speculate...?"

    scene a24
    with dissolve
    ar "Ahhhhh I'm going to inject some discipline into your pussy, you naughty student!"
    "???" "Yes! Give it to me, every last drop!!!"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene a25 with flashbulb 
    with hpunch
    play sound "lewd/sex_orgasm01.ogg" volume 0.1
    ar "Oh...Oh! Oh Fuck!"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene a25 with flashbulb 
    with hpunch
    ar "Let’s fill you up with more than just knowledge!!"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene a26 with flashbulb
    with vpunch
    "???" "S-Shit!... *moan* A-ah!"

    scene a27
    with fadehold
    stop sound fadeout 2
    play music "music/On My Way.mp3" fadein 2
    ar "Yeah, well fucked and well filled..."
    ar "Hey, squeeze your pussy, little bitch! You’re getting it all over my couch!"
    ar "Phew... I can easily imagine making this my evening routine..."
    ar "Seriously that was great. Thank you, Ali...ce?"
    with hpunch
    "Alison" "Alison!"

    scene a28
    with vpunch
    play sound "audio/slap-46792.mp3"
    "Alison" "{b}Oh!{/b}"
    ar "Now get out of here."
    "Alison" "W-What?! You're throwing me out like this right after you fuck me!?"

    scene a30
    with dissolve
    ar "I chose you because you somewhat resemble a student at the school where I work."
    ar "(Not looking too closely, and from the back.)"
    ar "It's not my fault you got the wrong idea."

    scene a31
    with vpunch
    "Alison" "AH!! FUCK YOU !"
    ar "You, Fuck you!"

    scene a32
    with dissolve
    ar "Oh... {w}I just did."

    scene a33
    with hpunch
    "Alison" "AAAAAAAAAAAAAAAARG!"

    scene a34
    with dissolve
    ar "And don’t forget the pill."
    ar "I don’t want a little Futa baby running around the world without my knowledge, hehe."
    "Alison" "Futa scum."

    scene a35
    with fade
    play sound "audio/wood-door-slam.mp3"
    ar "*sigh* This one is fiery... {w}She reminds me of myself at her age."

    scene a36
    with fadehold
    ar "*chuckle* No matter what that little bitch says, she’ll come back..."
    play sound "audio/glass-knock-9-189104.mp3"
    ar "Because once you’ve tasted futa cock, there’s no going back."

    scene a37
    with dissolve
    play sound "audio/glass-knock-9-189104.mp3"
    stop music fadeout 1
    ar "Huh!? What the...?"

    scene a38
    with hpunch
    play sound "audio/suspens/cinamatic-impact-210686.mp3"
    ar "*scream* AHHHHHHHHH!!!"
    "Sarah Chambers" "Arianna! I need your help!"
    play sound "audio/suspens/cinamatic-impact-210686.mp3"
    ar "Sarah, what the hell are you doing here!"

    scene a39
    with dissolve
    play sound "audio/sliding-door-open-2-quad-45850.mp3" volume 4.0
    ar "You've got the whole FBI on your tail! And you still barge into my backyard?!"
    play sound "audio/suspens/cinamatic-impact-210686.mp3"
    "Sarah Chambers" "I’m so sorry! I had nowhere else to go—I almost got arrested ten times before I got here!"

    scene a40
    with dissolve
    play music "music/fx-hells-horns-sound-effect-163365.mp3" volume 0.6
    ar "I should call the police after everything you and your friends have done."
    with hpunch
    ar "{b}You've killed people, Sarah!{/b}"

    scene a41
    with dissolve
    "Sarah Chambers" "Arianna, we joined the FRI together! We’ve known each other for fifteen years!"

    scene a42
    with dissolve
    "Sarah Chambers" "Do you really think I’d do something like that? Plan a fucking terrorist attack?!"
    "Sarah Chambers" "We’re pacifists, not freaks like the Holy Brotherhood!"
    ar "Then why is everyone accusing you?"

    scene a43
    with dissolve
    "Sarah Chambers" "One day, a man walked into the organization’s building."
    "Sarah Chambers" "He made small talk, claimed to be a sympathizer of our cause, and left after ten minutes."

    scene a44
    with dissolve
    "Sarah Chambers" "And now they're saying he's the one who planted the bomb!"
    ar "Oh my God..."
    "Sarah Chambers" "They’re claiming he was part of our organization, but it’s not true!"

    scene a45
    with dissolve
    "Sarah Chambers" "That brief encounter is the only contact we’ve ever had with him—he didn’t even give us his name, for God’s sake!"
    "Sarah Chambers" "And by the worst luck imaginable, he was photographed leaving our building that day!"

    scene a46
    with dissolve
    "Sarah Chambers" "We’ve been played, Arianna!"
    ar "FUCK, FUCK, FUCK! This is bad. This is so fucking bad!"

    scene a47
    with dissolve
    "Sarah Chambers" "I don't want to die! I have nowhere to go!"

    scene a48
    with dissolve
    ar "We’ll figure it out. You’ll stay here."
    "Sarah Chambers" "T-thank you so much!"
    stop music fadeout 2



# scene metro 2
    scene petition1
    with fadehold
    play music "music/subway-station-ambient-sound-effect.mp3"
    "{i}The next day...{/i}"

    scene petition2
    with dissolve
    $ renpy.pause(delay=10, hard=False)

    scene petition3
    with dissolve
    "???" "Hey, excuse me!"

    scene petition4
    with dissolve
    l "What’s up?"
    "???" "I’m gathering signatures for a petition against the new Futanari Law."
    "???" "You know, the one giving them more rights?"
    "???" "I just think this is going too far. If you agree, I’d really appreciate your support."
    l "Wait... You’re against it? Seriously, why?"

    scene petition5
    with dissolve
    "???" "They’re getting all these special protections and privileges. It’s not fair, right?"
    "???" "Why should they get preferential treatment just because they’re... Different?"
    l "So, you’re saying you’re against them having equal rights?"

    scene petition6
    with dissolve
    "???" "No, no, it’s not about {i}equal{/i} rights—it’s about {i}extra{/i} rights."
    "???" "Like, why should they get better opportunities just because—"

    label choix19:
        menu:
            "Sign the petition.":
                $ choix19 = 1
                jump choice19_yes
            
            "Do not sign.":
                $ choix19 = 2
                jump choice19_no
    
    label choice19_yes:
        scene petition1-1
        with hpunch
        $ renpy.notify ("🦋🦋🦋")
        l "Yeah, okay. I guess I can see where you’re coming from. {w}Give it to me."
        "???" "Great!"

        scene petition1-2
        with dissolve
        play audio "audio/writing-263642.mp3" volume 5
        l "Done!"
        "???" "Thanks! Every signature helps."
        "???" "By the way...{w}You got a number?"

        scene petition1-3
        with dissolve
        l "Don't tire yourself out cutie, you're not my type."

        jump choice19_done

    label choice19_no:
        scene petition2-1
        with hpunch
        $ renpy.notify ("🦋🦋🦋")
        l "I’m gonna stop you right there, {i}she cut in, her voice firm{/i}. Everyone deserves the same rights, no matter who they are."
        l "This law isn’t about giving them special treatment. It’s about leveling the playing field."

        scene petition2-2
        with dissolve
        l "I’m not signing something that tries to take rights away from people. That’s not okay."
        "???" "Do you really think they’ll stop there? Don’t be naive!"
        "???" "(But what a piece of ass though...)"
        
        jump choice19_done
    label choice19_done:


    scene d1
    with fadehold
    play music "music/amenocut.mp3" volume 0.5
    $ renpy.pause(delay=3, hard=False)

    scene d2
    with dissolve
    "{i}In a corner of the crowded metro stands Mother Althea.{/i}"

    scene d3
    with dissolve
    "{i}Clad in the traditional habit, yet exuding an aura of something far more extraordinary, Althea is the Reverend Mother of the Futanari Faith Church.{/i}"

    scene d4
    with dissolve
    "{i}Althea's mission is clear: to spread the teachings of the Futanari Church and welcome all women seeking a {b}deeper{/b} understanding of their true selves.{/i}"

    scene d5
    with dissolve
    "{i}Her words, smooth as silk, have the power to sway even the most skeptical hearts.{/i}"

    scene d6
    with dissolve
    stop music fadeout 2
    "{i}And right now Luna has caught her eye, and she's enjoying every moment of it.{/i}"
    
    scene d7
    with dissolve
    play music "music/subwaysound.mp3" fadein 1
    "Althea" "(Hum...)"

    scene d8
    with dissolve
    "Althea" "(We should show this perfection to all who are losing faith...)"

    scene d9
    with dissolve
    "{i}The sister gently approaches Luna, who seems lost in passionate thought.{/i}"
    l "(Maybe dogs bring home sticks because that was bred into them over millennia of humans needing wood for fires…)"

    scene d10
    with dissolve
    "{i}Once close to Luna, the nun placed a hand on her waist before leaning in and whispering softly in her ear.{/i}"

    scene d11
    with dissolve
    "Althea" "The monotonous noise of the metro is perfect for reflection, isn’t it?"
    with hpunch
    l "*startled* Ah!"

    scene d12
    with dissolve
    l "Oh, uh… I didn’t see you there."
    "Althea" "I'm sorry, my child. I didn't mean to scare you."

    scene d13
    with dissolve
    "Althea" "A beautiful girl like you shouldn’t be riding the metro all alone."
    "Althea" "Aren’t you afraid someone might sweep you off your feet?"

    scene d14
    with dissolve
    l "Oh, my friends goes up a few stations further."
    "Althea" "I'm Sister Althea by the way. Do you mind if I talk to you?"
    l "*nodding* Not at all please do. I’m Luna. "
    "Althea" "Luna, what a lovely name."

    scene d15
    with dissolve
    "Althea" "It’s funny how we can be surrounded by people all day, yet feel so alone sometimes, isn’t it?"

    scene d16
    with dissolve
    l "Yes, I think I know what you mean, I feel like that sometimes."
    "Althea" "I understand. Life can be exhausting, can’t it?"

    scene d17
    with dissolve
    "Althea" "But even in the midst of all that, you still manage to shine."
    "{i}Luna can’t help but feel a thrill of excitement and curiosity about the enigmatic nun who flirted with her so openly, and starts to blush.{/i}"

    scene d18
    with dissolve
    "{i}The futa are usually direct with her, but the nun's aura and subtlety destabilize her a little.{/i}"
    l "Oh! Thank you."

    scene d19
    with dissolve
    "{i}Despite a warm smile, the nun's gaze lingered on Luna's body.{/i}"
    "Althea" "Tell me, Luna, have you ever thought about finding a place where you can truly be yourself?"
    "Althea" "A place where you’re celebrated, not just for your beauty, but for everything you are?"

    scene d20
    with dissolve
    l "You're talking about the Futanari Faith Church, aren't you? I saw your clip on TV, it seems rather...unconventional."
    "Althea" "We believe in exploring the duality within us all, the balance of different energies… and sometimes, that exploration can be quite…"

    scene d21
    with dissolve
    "Althea" "{i}...enlightening.{/i}"
    "Althea" "Tell me Luna, are you believing in god?"

    label choix18:
        menu:
            "Yes":
                $ choix18 = 1
                jump choice18_yes
            
            "No":
                $ choix18 = 2
                jump choice18_no
            
            "Agnostic":
                $ choix18 = 3
                jump choice18_Agnostic
    
    label choice18_yes:
        scene d1-1
        with dissolve
        l "*nodding* Yes I have faith, even though I have no proof."

        scene d1-2
        with dissolve
        l "It would be like asking the detective of a novel to prove the existence of the author who wrote it, impossible. Yet, this is indeed the case."

        scene d1-3
        with dissolve
        $ renpy.notify ("sister althea likes it")
        "Althea" "I can't believe it... A teenage girl is really quoting Frederick Buechner to me!"
        l "Oh I'm not stupid I can read."

        scene d1-4
        with dissolve
        l "I'm a big brain wrapped up in a nice package."
        "{i}To emphasize her words, Luna places both hands on her waist and strikes a glamorous pose, showing off her generous curves to the sister.{/i}"

        scene d1-5
        with dissolve
        "{i}A flash of excitement shines in the nun's widening eyes as she falls silent, completely captivated by the spectacle. {/i}"
        "{i}Her mind focused on a single thought... {w}To inject all her faith and cum inside this girl under the very eyes of the goddess Futanari.{/i}"

        jump choice18_done

        scene d1-6
        with dissolve
        "Althea" "Indeed..."

    label choice18_no:
        scene d2-1
        with dissolve
        $ renpy.notify ("🦋🦋🦋")
        l "No sorry, I guess my soul is impenetrable!"

        scene d2-2
        with dissolve
        "Althea" "Contrary to the Lord's law, there is no such thing as an 'impenetrable' soul."
        "{i}In an instant, the nun is transformed into a block of ice, exuding authority from every pore.{/i}"

        scene d2-3
        with dissolve
        "Althea" "It all depends on how hard you pound; faith always manages to get in. You can trust me."
        "{i}Her determined gaze alone commands respect and attention. Faith is a serious matter for Sister Althea…{/i}"
        
        scene d2-2
        with dissolve
        "{i}But just as quickly, the sister softens and regains her warm smile.{/i}"

        jump choice18_done

    label choice18_Agnostic:
        scene d2-1
        with dissolve
        $ renpy.notify ("🦋🦋🦋")
        l "I'm agnostic, maybe God exists, but you can't prove it."

        scene d3-1
        with dissolve
        "Althea" "It's true that I would be unable to show you any physical evidence."
        "Althea" "But tell me, Luna, isn't a building clear proof that there was a builder?"

        scene d3-2
        with dissolve
        l "Ah! You have an interesting way of defending your ideas, Sister."

        jump choice18_done

        label choice18_done:

    scene d22
    with dissolve
    "{i}Suddenly, the nun stepped closer and gently grasped Luna's chin between her fingers, lifting her head slightly and compelling her to meet her gaze.{/i}"
    "Althea" "Oh yes, I can see it very clearly now."

    scene d23
    with dissolve
    "{i}In that moment, time and space seem to freeze for Luna, and the nun's touch feels like an electric current, filling her with calm and serenity.{/i}"
    "{i}Overwhelmed by the cascade of emotions, she’s so shaken that she can barely manage to articulate a response.{/i}"
    l "S-s-see what?"

    scene d24
    with dissolve
    "Althea" "The light that shines within you."
    "Althea" "You are... the perfect vessel for our faith, Luna."

    scene d25
    with dissolve
    l "I’ve never met anyone like you before, Sister Althea."

    scene d26
    with dissolve
    "Althea" "*teasingly* Perhaps it’s fate, then."
    "Althea" "Maybe you were meant to meet me today, to hear about a different path you could take."
    "Althea" "And who knows? Maybe I could be the one to help guide you on that path."

    scene d27
    with dissolve
    l "Maybe… I’m not sure, but I’m {i}definitely{/i} curious."

    scene d28
    with dissolve
    "{i}The nun reach out and gently tucking a stray hair behind Luna’s ear, her touch lingering just a moment too long.{/i}"
    "Althea" "Curiosity is the first step, Luna."
    "Althea" "And if you ever want to take the next one, I’d be more than happy to show you the way. Here…"

    scene d29
    with dissolve
    "{i}As soon as the physical contact is broken, Luna's awareness of her surroundings snaps back.{/i}"
    "{i}But a strange sense of emptiness settled over her, as if she would now forever crave the nun's touch.{/i}"
    "Althea" "…Just in case you decide you want to explore further."

    scene d30
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene d31
    with dissolve
    stop music fadeout 1
    "{i}As the train begins to slow for the next station, Sister Althea give Luna one last, lingering look.{/i}"

    scene d32
    with dissolve
    play music "music/subway-station-ambient-sound-effect.mp3"
    "Althea" "Until we meet again, Luna."
    "Althea" "Don’t forget… {w}Life is too short not to explore every possibility."

    $ slowdissolve = Dissolve(2.5)
    scene d33 with slowdissolve
    "{i}As she left the metro, the nun knew in her heart that she had just struck a chord with the young girl.{/i}"

    scene d34
    with dissolve
    "{i}Because Sister Althea is more than just a nun; she is a beacon of light in a world searching for meaning, a voice of reason in a sea of doubt.{/i}"
    "{i}And one thing is certain: those who meet her are forever changed.{/i}"

    scene d35
    with dissolve
    l "What the hell just happened..."

    scene d36
    with dissolve
    stop music fadeout 1
    a "{b}Shit, that was close!{/b}"

    scene d37
    with dissolve
    play music "music/subwaysound.mp3"
    a "You're so hot Lulu, if I were a Futa I'd eat you alive."
    l "Lulu? Is that my new name?"
    a "Yeah, and you're gonna have to face it."

    scene d38
    with dissolve
    l "Isn't your brother with you?"
    a "No, he left a little early to get ready for the plan."
    
    scene d39
    with dissolve
    a "Ah! And don't forget, tonight's party night! We'll pick you up at 10 and head to the nightclub."
    a "It wasn't easy convincing our mom to let us go out, but she finally gave in."
    l "Same here! I gave her the puppy dog eyes and told her it wasn’t easy being the new kid, and that this would help me fit in and make some friends."

    scene d40
    with dissolve
    a "Speaking of mothers! Mine absolutely wants to invite you to dinner at our place."
    a "She reacted with a lot of enthusiasm when I mentioned you, and she's eager to meet you."

    scene d41
    with dissolve
    l "Tell her it would be a pleasure!"
    a "Great! I'll send you a message to arrange everything!"

    scene d42
    with dissolve
    a "By the way, your outfit looks amazing, but I’m not sure the school will feel the same way!"
    l "Nah, you think? I can't help it if I'm always hot! *laugh*"


#scene stand de tir
    
    scene b1 
    with fadehold
    play music "music/far away.mp3" volume 0.7 fadein 1.0
    "{i}Flagstaff Police Station.{/i}"

    scene b2
    with dissolve
    "Officer Riley" "let's focus."

    scene b3
    with dissolve
    play sound "audio/gun sound/single-gunshot-54-40780.mp3"
    $ renpy.pause(delay=3, hard=False)

    scene b4
    with dissolve
    play sound "audio/gun sound/single-gunshot-54-40780.mp3"
    sav "(The new recruit is still here...)"
    sav "(I'm pretty sure she's the only Futa who likes guns more than sex.)"

    scene b5
    with dissolve
    "{i}Savannah Walker and Officer Riley forged a real bond.{/i}"
    play sound "audio/gun sound/single-gunshot-54-40780.mp3"
    "{i}With the chief quickly taking the new recruit under her wing and treating her like a little sister.{/i}"

    scene b6
    with dissolve
    play audio "audio/Yakuza Sound Effect.mp3"
    $ renpy.pause(delay=30, hard=False)

    scene b7
    with dissolve
    "Officer Riley" "Hey Chief, didn’t expect to see you down here at the range."
    "Officer Riley" "Paperwork mountain finally got the better of you?"

    scene b8
    with dissolve
    sav "*Sighs* You have no idea. I needed a break from those reports. Thought some target practice might clear my head."
    sav "It's been a while since I hit the range, but let’s see if I’ve still got it."
    sav "How’s your shooting coming along?"
    "Officer Riley" "I'm getting better—working on speed and accuracy. One step at a time."
    sav "Good combination—speed and accuracy. You need both, especially with the kind of chaos we’re dealing with these days."

    scene b9
    with dissolve
    "Officer Riley" "Nothing beats the smell of gunpowder to shake off those office blues. Honestly, I’m hooked."

    scene b11
    with dissolve
    sav "You seem to have made a lot of progress..."

    scene b10
    with dissolve
    sav "Alright, let's see what you've got. The one that puts the most shots in the head."

    scene b12
    with dissolve
    "Officer Riley" "Wait, You're going to use 2 guns?"
    sav "It makes it harder, I have to give you a chance."

    scene b14
    with dissolve
    sav "Here we go, not too nervous, rookie?"
    "Officer Riley" "I'm gonna crush you, old lady."

    scene b15
    with dissolve
    sav "(What do I do? Let her win? Or show her who's boss.)"

    label choix17:
        menu:
            "Savannah Walker never loses.":
                $ choix17 = 1
                jump choice17_yes
            
            "Let the rookie win.":
                $ choix17 = 2
                jump choice17_no
    
    label choice17_yes:
        $ menu_flag = True
        scene b16
        with dissolve
        $ renpy.pause(delay=3, hard=False)

        scene b17
        with dissolve
        $ renpy.pause(delay=3, hard=False)

        scene b18
        with dissolve
        $ renpy.pause(delay=3, hard=False)

        scene b20
        with dissolve
        "Officer Riley" "Phew..."

        scene b19
        with dissolve
        "Officer Riley" "Not bad, right?"

        scene b21
        with dissolve
        "Officer Riley" "Let’s see how you did—"

        scene b22
        with vpunch
        "Officer Riley" "No way. This can’t be real! How is that even possible?!"

        scene b23
        with dissolve
        sav "Years of experience, kiddo."
        sav "But you've got a solid grouping there."
        sav "Keep at it, and you'll be a top marksman before you know it."

        jump choice17_done
    
    label choice17_no:
        $ menu_flag = False
        scene b16
        with dissolve
        $ renpy.pause(delay=3, hard=False)

        scene b17
        with dissolve
        $ renpy.pause(delay=3, hard=False)

        scene b18
        with dissolve
        $ renpy.pause(delay=3, hard=False)

        scene b20
        with dissolve
        "Officer Riley" "Phew..."

        scene b19
        with dissolve
        "Officer Riley" "Not bad, right?"

        scene b21
        with dissolve
        "Officer Riley" "Let’s see how you did—"

        scene b1-1
        with dissolve
        "Officer Riley" "Oh my god I-I …"

        scene b1-2
        with hpunch
        "Officer Riley" "I WON HAHAHAHA!!!"
        "Officer Riley" "May this day be blessed, the day I FINALLY made the great Savannah Walker bite the dust!!!"

        scene b1-3
        with dissolve
        sav "Well done, rookie, you got me!"
        sav "(Totally worth it to see her this happy.)"

        jump choice17_done

        label choice17_done:

    scene b24
    with dissolve
    "Officer Riley" "Thanks, Chief. So, what’s been keeping you buried in paperwork?"

    scene b8
    with dissolve
    sav "Oh, the usual grind—budget reports, incident reviews, and an endless pile of complaints."
    sav "Sometimes it feels like I’m running a paper factory instead of a police department."
    sav "On top of that, Senator Crawford’s upcoming visit is shaping up to be a logistical nightmare..."

    scene b25
    with dissolve
    "Officer Riley" "Sounds rough."
    "Officer Riley" "At least you’ve got target practice to blow off some steam."
    "Officer Riley" "Got any weekend plans to unwind?"
    sav "No big weekend plans for me."
    sav "What about you? Got any exciting plans—or someone special in your life?"

    scene b26
    with dissolve
    "Officer Riley:" "*Laughs* No special someone for me yet."
    "Officer Riley" "But I’ve got my eye on the new accounting girl. I think I’m making progress."
    "Officer Riley" "And you, Sav? What’s your type?"
    "Officer Riley" "I bet all the bitches around here want a piece of the police chief's dick."

    scene b27
    with dissolve
    sav "I'm a traditional Futa, I want them hot, younger than me, and curvy."

    scene b28
    with dissolve
    sav "Honestly, curves are non-negotiable. That’s the dealbreaker."

    scene b29
    with dissolve
    "Officer Riley" "Ah, so Savannah Walker’s a cougar with a taste for fresh meat!"

    scene b30
    with dissolve
    sav "Guilty as charged!"

    scene b31
    with dissolve
    sav "But I haven't found the perfect match yet. Maybe one day..."
    "Officer Riley" "Don’t worry, Chief. When you least expect it, the right one will come along."

    scene b32
    with dissolve
    sav "I'm taking your patrol tonight."
    sav "I need to get back in the field for a while—these damn papers are suffocating me!"
    "Officer Riley" "Well, I'm not going to say no to that offer!"

    scene b33
    with dissolve
    if choix17 == 2:
        sav "Anyway, enough about that."
        sav "Let’s get back to shooting—I want my revenge."
        "Officer Riley" "You're on, Sav."
    
    else:
        sav "Anyway, enough about that."
        sav "Let's get back to shooting - unless you're afraid I'll crush you again?"
        "Officer Riley" "You're on, Sav."

    stop music fadeout 1


#scene clown
    scene g3
    with fadehold
    play music "music/crowd_talking.mp3"
    a "...And you just have to push a little harder to break your attacker's arm."
    a "You've got it?"
    l "Y-y-yes!"

    scene g1
    with dissolve
    a "You can also throw your opponent off balance before putting him in a headlock to knock him unconscious.{w} Got it?"
    l "Yes, yes, I got it!"
    a "But a woman doesn't stand much of a chance in hand-to-hand combat against a man or a futa."
    a "Don't believe the unrealistic portrayals in movies—unless she's trained in something like UFC-level combat."

    scene g2
    with fade
    a "The easiest way is to aim for vulnerable spots like the ears, groin, balls, or go for an eye gouge like this."
    a "Got it?"
    l "Yep!"

    scene g4
    with dissolve
    l "Thanks for the lesson! I’m sure it’ll help me handle tricky situations down the road."
    a "I'm going to make you a killer, so no one will dare take you on, trust me."

    scene g5
    with dissolve
    stop music fadeout 5
    a "Every girl should know some basic self-defense, especially in your situation, and—oh no, here she comes! I need to call Baran!"

    scene g6
    with fadehold
    play music "music/horror-stress-tension-2-73687.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene g7
    with fade
    $ renpy.pause(delay=100, hard=False)

    scene g8
    with fade
    stop music fadeout 3
    $ renpy.pause(delay=3, hard=False)

    scene g9
    with swing
    play music "music/crowd_talking.mp3"
    a "*Whispering urgently* Baran she's here! Where the fuck are you?!"
    bar "I needed a little time to get into character, you know, to create a believable backst—"
    with hpunch
    a "Who cares? You think you're auditioning for a role in Hollywood or something?"
    a "Just like we practiced. Act scary and, uh... clownish. {i}*bip*{/i}"

    scene g10
    with dissolve
    l "Are you sure this will work?"
    l "What if he just make her laugh instead of, you know, the other thing?"
    a "*smirking* Trust me, Ashley isn’t the ‘laugh at clowns’ type."
    a "She’s the ‘run-screaming-down-the-hallway’ type."
    a "Wait, look, here he comes!"

    scene g11
    with dissolve
    "{i}Baran suddenly appears in the corridor. You may think he's a buffoon, but he's a perfectionist.{/i}"
    "{i}To prepare, he watched the film ‘It’ three times and ‘Joker’ twice, along with an interview where Joaquin Phoenix discussed his preparation for the role.{/i}"
    "{i}He also watched the film ‘Joker: Folie à Deux’, but this time to learn what not to do.{/i}"

    scene g12
    with dissolve
    bar "(This girl is terrified—good. Now, just imagine Ashley's face.)"

    scene g13
    with fade
    l "Holy shit, he's really terrifying!"
    a "Even I’d be afraid of clowns after that—he’s really outdone himself this time."

    scene g14
    with dissolve
    "Ashley" "The poor Aida seems to have finally found a friend with the new girl who dresses like a slut *chuckle*"
    "Samantha" "{size=20}What the hell.{/size}"

    scene g15
    with dissolve
    "Ashley" "Bitch, are you listening to—"
    with vpunch
    bar "{size=50}{color=#00ff00}{font=font/HORROR SPRAY DEMO Regular.otf}Hey Ashley!{/font}{/color}{/size}"

    scene g16
    with dissolve
    "{i}Ashley stopped mid-stride and turned around slowly.{/i}"
    "Ashley" "What the—?"
    "{i}At first, she didn't register what she was looking at.{/i}"
    "{i}Her brows furrowed in confusion, her lips parting slightly as she squinted at the strange figure in front of her. Then, her eyes widened in shock.{/i}"
    bar "{size=50}{color=#00ff00}{font=font/HORROR SPRAY DEMO Regular.otf}I'm here for you, Ashley!{/font}{/color}{/size}"

    scene g17
    with dissolve
    "{i}Baran took a few menacing steps toward her, his floppy shoes slapping against the floor in an awkward, unsettling rhythm.{/i}"
    "{i}He brandished a balloon like a weapon, waving it menacingly in her direction.{/i}"
    stop music fadeout 2
    bar "{size=50}{color=#00ff00}{font=font/HORROR SPRAY DEMO Regular.otf}A nice girl like you deserves a balloon.{/font}{/color}{/size}"

    scene g18
    with dissolve
    play music "music/tense_strings.wav"
    "{i}Ashley's clown trauma dates back to her 7th birthday party. {/i}"
    "{i}Instead of the fun and laughter she had envisioned, the day turned into a circus of horror.{/i}"
    "{i}A shabby clown in an ill-fitting suit arrived, smelling like he had partied harder than the kids.{/i}"
    "{i}The 'highlight' of the performance was when he attempted to pull a rabbit out of his hat but opted for his pet snake instead, claiming it would add an 'original twist.{/i}"
    "{i}Chaos erupted, kids scattered like confetti, and Ashley watched in horror as her overpriced birthday cake face-planted onto the floor.{/i}"
    "{i}The snake even took advantage of the chaos to swallow her beloved guinea pig.{/i}"
    stop music fadeout 2
    "{i}That was the day Ashley swore she’d never go near another clown—or a snake—again.{/i}"

    scene g19
    with dissolve
    play music "music/crowd_talking.mp3"
    bar "{size=30}{color=#00ff00}{font=font/HORROR SPRAY DEMO Regular.otf}Take it.{/font}{/color}{/size}"

    scene g20
    with hpunch
    play sound "audio/girl-scream-83987.mp3"
    "Ashley" "AAAAAAHHHHHHHHH!!!"

    scene g21
    with dissolve
    bar "{size=50}{color=#00ff00}{font=font/HORROR SPRAY DEMO Regular.otf}Wait! I've got another present for you!{/font}{/color}{/size}"

    scene g22
    with dissolve
    "{i}Baran, determined to keep up the act, tried to chase her. But his clown shoes, far too big and clumsy, betrayed him.{/i}"
    
    scene g23
    with dissolve
    "{i}His foot caught the edge of his other shoe, and in an instant, he went sprawling backward.{/i}"
    bar "{size=30}{color=#00ff00}{font=font/HORROR SPRAY DEMO Regular.otf}Fucking shoes!!{/font}{/color}{/size}"

    scene g24
    with vpunch
    play sound "audio/falling-143024.mp3"
    bar "Oof!"

    scene g25
    with dissolve
    play music "music/Once more with you.mp3" volume 0.5 fadein 2
    play sound "audio/girl-scream-83987.mp3"
    "{i}Ashley, still screaming, passes by Luna and Aida without even noticing them; you've got to admit she's got some lungs.{/i}"

    scene g26
    with dissolve
    bar "Ah shit that hurts..."

    scene g27
    with dissolve
    bar "?"
    "Samantha" "Hey, are you all right?"

    scene g28
    with dissolve
    "Samantha" "I'd never laughed so much in my life dude, you were so cool, not as cool as Heath Ledger but close."

    scene g29
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene g30
    with dissolve
    a "Haha it was even better than I expected, a fucking masterpiece!"
    l "She won't piss you off again after—"

    scene g31
    with hpunch
    "???" "After what?"

    scene g32
    with dissolve
    ar "What the hell's going on here?"
    a "Well—uh— "
    l "Oh, Principal Rodriguez... Ahem…"

    scene g33
    with dissolve
    "{i}Arianna really chose the worst moment to appear, an aura of authority and bad temper emanating from her.{/i}"
    l "(She must have gotten up on the wrong side of the bed, she looks pissed as fuck.)"

    scene g34
    with dissolve
    "{i}Suddenly, a look of interest appeared on her face as she moved toward Luna, without giving Aida a single glance.{/i}"
    ar "Maybe I should have been a little less lenient with you, Miss Scott, because I can see you haven't read the school rules—especially the section on dress code."

    scene g35
    with dissolve
    ar "The... style of your outfit might be distracting to other students, and even some teachers..."

    scene g36
    with dissolve
    ar "(¡Dios mío!)"
    ar "(when I look at this fucking body I forget all my problems.)"

    if choix4 == 1:
        scene g37
        with dissolve
        l "I'm afraid I forgot to take a look, but if I may... Are you okay? "
        l "I hope I didn’t exhaust too much of your energy during our discussion yesterday."
        ar "(Arrogant little bitch. Wait till we're alone again...)"

        scene g38
        with dissolve
        ar "Oh, I'm doing great, and I dare you to try and drain me completely of my strength."

        scene g39
        with dissolve
        ar "I can keep going for hours before I even start to feel tired, {i}niña.{/i}" 
        
    else:
        scene g37
        with dissolve
        l "I'm afraid I forgot to look at it, you were so {i}demanding{/i} during our interview that it slipped my mind."
        ar "(What en arrogant little bitch!)"

        scene g40
        with dissolve
        ar "(So this little rascal knew what I wanted... She must love playing hard to get.)"
        ar "I apologize if I've been a bit brusque, but I expect you to put all your energy into your education, and it's my role to ensure that happens."

        scene g39
        with dissolve
        ar "And when I want something, I always get it."
    
    scene g42
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene g41
    with dissolve
    a "({w=1}Oh. {w=1}My. {w=1}God. {w=1}The sexual tension is intense between these two.)"
    a "(So hot.)"

    scene g43
    with dissolve
    ar "Hmmm..."

    scene g44
    with dissolve
    ar "I have to say, very interesting choice."

    scene g45
    with dissolve
    ar "A bold outfit, with just the right amount of fabric to spark anyone’s curiosity and...{w} desire to explore what's underneath."

    scene g46
    with hpunch
    l "H-Hey! S-Stop it!"
    "{i}Arianna suddenly let go of the elastic band, snapping it sharply against poor Luna's ample breasts.{/i}"

    scene g47
    with vpunch
    play sound "audio/elastic_band_fire_flick_shoot_008_31436.mp3"
    l "Ouch!"
    l "What was that for?!"
    ar "Just making sure you're paying attention."

    scene g48
    with fade
    "{i}Leaning closer so that Aida couldn't hear, Arianna began whispering in Luna's ear with a sultry voice.{/i}"
    ar "{size=22}I fucking love it, I'm going to make a dress exemption just for you…{/size}"
    ar "{size=22}I was having a bad day and you brightened it up.{/size}"
    ar "{size=22}In my school, you can wear the most depraved and sexy outfits you want.{/size}"
    ar "{size=22}In fact, I'm not giving you a choice, I'm ordering you.{/size}"
    ar "{size=22}I want the pleasure of admiring your slutty body in all its glory.{/size}"

    scene g49
    with dissolve
    ar "Do you agree with all the terms of the deal miss scott?"

    scene g50
    with dissolve
    l "Yes, I got the message loud and clear."

    scene g49
    with dissolve
    ar "Fantastic."
    ar "I'd hate to have to call you into my office for a punishment session."
    "{i}Despite her words, the excitement in the futanari's voice is hard to contain, you can tell she wouldn't mind the idea...{/i}"

    scene g51
    with dissolve
    ar "Aida, if you have any problems, come to me before acting on your own."

    scene g52
    with dissolve
    ar "You wouldn’t want me to give your dear mother a call, would you?"
    a "No! Please don’t!"
    ar "Good girl."

    scene g53
    with dissolve
    l "Well, it was intense."
    a "Hey, what did she tell you?"
    l "You really want to know, don't you?"

    scene g54
    with dissolve
    a "Come on tell me! I’m sure it was dirty."
    stop music fadeout 1
    l "Not much, just some fashion tips."


# scene fusillade
    scene f1
    with fadehold
    play music "music/Controlloop1.mp3" fadein 1 volume 2
    "{i}Summit City, Kansas – afternoon{/i}"
    "{i}The towering skyscrapers glittered in the golden light, a testament to the city's vibrancy and ambition.{/i}"

    scene f2
    with dissolve
    "{i}An imposing, mysterious car drives down one of the city's main streets.{/i}"

    scene f3
    with dissolve
    "{i}In the front seats, two security guards sat with unwavering focus, their eyes scanning the streets for any sign of danger.{/i}"

    scene f4
    with dissolve
    "{i}In the back of the car, the atmosphere was charged with quiet intensity.{/i}"
    "{i}The leader of the Futanari Rights Initiative (FRI) sat in the company of her two most loyal allies.{/i}"

    scene f5
    with dissolve
    "???" "Emily, we have to go, sweetie!"

    scene f6
    with dissolve
    "Emily" "Just a little bit longer, mom!"
    "???" "Okay, but just 5 minutes, no more."

    scene f7
    with dissolve
    "Josh" "I really don't like it... Moving with zero escort like that..."

    scene f8
    with dissolve
    "Marvin" "The ride is short, and it would only attract attention."

    scene f9
    with dissolve
    "{i}Suddenly a voice is heard from the back of the car.{/i}"
    with hpunch
    cas "Marvin! I'll need you later."

    scene f10
    with dissolve
    cas "I have...*ahem*... a {i}special{/i} load to deliver, and I want you to take care of it."
    "Marvin" "Y-y-yes of course maam, it's always a pleasure..."

    scene f11
    with dissolve
    "Josh" "Are you two fucking?"

    scene f12
    with dissolve
    "Marvin" "What can I do? I like them bossy."
    "Josh" "Oh my god... I don't want to know."

    scene f13
    with dissolve
    "Sandra" "Surprising, you’re into boypussy now ?"
    cas "A little diversity now and then doesn't hurt."

    scene f14
    with dissolve
    cas "He was a little hesitant at first, but I quickly opened his mind... And stretched his ass…"
    "Sandra" "*chuckle* You're really something else, you are really the best when it comes to {i}spreading{/i} our ideas."

    scene f15
    with dissolve
    play sound "audio/Yakuza Sound Effect.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene f16
    with dissolve
    "Mia" "Ladies, when you've finished behaving like some perverse Futanari teenagers, can we get back to the discussion?"
    "Mia" "So, now that we've got the Senate to pass the Equal Rights Law, it's time to discuss our next move."
    "Mia" "We can’t let this momentum slip."

    scene f17
    with dissolve
    cas "Absolutely."
    cas "The law was a good start, but it’s only a piece of the puzzle."
    cas "I've been thinking about leveraging the media more strategically."

    scene f18
    with dissolve
    "Sandra" "Yes the media’s important, but we need something more direct, something that can't be ignored."
    "Sandra" "You and Crawford are running for the big prize: The white house."
    "Sandra" "But what if we start pushing for futanari candidates in local elections?"
    "Sandra" "Imagine the power we’d have with our own people in political offices."

    scene f19
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene f20
    with dissolve
    play music "music/Controlloop2.mp3" volume 0.5
    $ renpy.pause(delay=3, hard=False)

    scene f21
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene f22
    with dissolve
    "Mia" "And we’ll need funding. Big money."
    "Mia" "That law was just the first battle. If we want to win the war, we need allies with deep pockets."
    "Mia" "Corporations, influential backers... People who understand that supporting us will be beneficial to them in the long run."

    scene f23
    with dissolve
    cas "I’ve been talking to some potential donors. Discreetly, of course."
    cas "They're interested, but they’ll need assurances that their support won’t be in vain."
    cas "They want influence, and we can give it to them."
    cas "In return, we get the resources to push our agenda forward."

    scene f16
    with dissolve
    "Mia" "We also need to think about contingencies. Not everyone is going to be happy with our progress."
    "Mia" "There will be backlash, maybe even more organized opposition."
    "Mia" "We should start building a network of informants and allies within those groups."

    scene f22
    with dissolve
    "Mia" "If we know their moves before they make them, we can stay ahead."

    scene f24
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene f25
    with dissolve
    play sound "audio/gun sound/gun-load.mp3"
    "???" "Check your weapons, boys. It’s time."

    scene f28
    with dissolve
    play audio "audio/Car Drive By   sound effect.mp3"
    "{i}With a deafening roar, the van suddenly accelerates, swerving out and overtaking the car at full speed.{/i}"

    scene f29
    with dissolve
    "???" "What if we went to the amusement park tomorrow for your birthday?"
    "Emily" "Yes!"

    scene f30
    with vpunch
    "{i}The van screeches to a halt across the road, blocking the limousine’s path entirely.{/i}"
    "Josh" "What is this idiot doing? Is he drunk or something?"

    scene f31
    with dissolve
    cas "Hey, I think my soul just flew straight into the windshield!"
    cas "Are you driving, or are you auditioning to be a roller coaster operator?"
    "Josh" "Sorry, ma'am, it’s just—"

    scene f32
    with dissolve
    "Josh" "WHAT THE—"
    with hpunch
    "Marvin" "Josh, reverse! Back up! NOW!"

    scene f33
    with dissolve
    "{i}At that moment, a truck appears behind them, sealing off any chance of escape. The occupants of the limousine are now completely trapped.{/i}"

    scene f34
    with dissolve
    play sound "audio/gun sound/gun-shots-from-a-distance-10-39819.mp3" volume 0.5
    "Josh" "{b}Marvin, get down!{/b}"

    scene f35
    with dissolve
    play sound "audio/gun sound/zapsplat_warfare_gun_bullets_whizz_hit_glass_break_several_fast_003_92860.mp3"
    "{i}Josh shoves Marvin to the side, but he can’t dodge the assault rifle’s burst.{/i}"
    "{i}Bullets pierce his vest with ease, striking him square in the chest.{/i}"
    "{i}The assailants’ armor-piercing rounds slice through like a hot knife through butter.{/i}"

    scene f36
    with dissolve
    play sound "audio/gun sound/gun-shots-from-a-distance-8-39860.mp3"
    "Emily" "What’s happening, Mom!?"
    "???" "Stay close to me! Everything’s going to be fine!"

    scene f37
    with dissolve
    stop music fadeout 3
    "Marvin" "Josh! Are you still with me?!"

    scene f38
    with dissolve
    play music "music/The Sacred And The Profane.ogg" fadein 1 volume 0.5
    "Marvin" "Damn it!"
    "Marvin" "You bastards gonna pay for this!"

    scene f39
    with dissolve
    "Sandra" "We have to get out of here! They’ll kill us all!"
    cas "Sandra, no! Wait!"

    scene f40
    with dissolve
    play audio "audio/gun sound/9mm-pistol-shoot-short-reverb-7152.mp3"
    $ renpy.pause(delay=2, hard=False)

    scene f41
    with dissolve
    "{i}Marvin fights back, managing to hit one of the assailants. The attacker collapses heavily to the ground.{/i}"
    "{i}But the difference in firepower is overwhelming...{/i}"

    scene f42
    with dissolve
    play sound "audio/gun sound/zapsplat_warfare_gun_bullets_whizz_hit_glass_break_several_fast_003_92860.mp3"
    "{i}Soon, Marvin is struck as well... The last defender falls, leaving the limousine’s occupants completely vulnerable.{/i}"

    scene f43
    with dissolve
    play audio "audio/Gun-Fight-_Shoot-Out_-Sound-Effect-_-ezmp3.cc-_.ogg" volume 0.4 fadeout 1
    "{i}The ambush had barely lasted 30 seconds before bodies were already littering the street—a carnage in progress.{/i}"

    scene f44
    with dissolve
    "{i}Sandra, in a blind panic, runs out of the vehicle... {w}But it’s too late.{/i}"
    "{i}The truck driver has already joined his comrades, cutting off all avenues of escape.{/i}"

    scene f45
    with dissolve
    "{i}He watches her with an unsettling smile beneath his mask, savoring her helplessness.{/i}"

    scene f46
    with dissolve
    "{i}Without hesitation, he fires, riddling the Futanari dignitary with bullets before she can even react.{/i}"
    "{i}She’s dead before she hits the ground.{/i}"

    scene f47
    with dissolve
    "{i}Calmly, he walks toward the limousine, as serene as the Angel of Death.{/i}"

    scene f48
    with dissolve
    "Mia" "No...! Please... Please don’t do this..."
    "???" "No mercy for your kind."
    "???" "You’re a disease, and I’m the cure."
    
    scene f49
    with dissolve
    play sound "audio/gun sound/gun-shots-from-a-distance-10-39819.mp3" volume 0.5
    $ renpy.pause(delay=4, hard=False)

    scene f50
    with dissolve
    "{i}Sinclair flees the vehicle, covered in the blood of one of her closest friends.{/i}"

    scene f51
    with dissolve
    play sound "audio/gun sound/single-gunshot-54-40780.mp3"
    $ renpy.pause(delay=2, hard=False)

    scene f52
    with dissolve
    cas "Not like this!.. NOT fucking like this..."

    scene f53
    with dissolve
    "{i}Casey Sinclair is a fighter.{/i}"
    "{i}Having battled her way to the top, there's no way she'll turn away in the face of death.{/i}"

    scene f54
    with dissolve
    cas "You don't understand that it will never be enough..."
    cas "Don't miss me this time, or I'll fuck you to death."

    scene f55
    with dissolve
    "???" "We'll see."

    scene f56
    with vpunch
    "Cop" "DROP YOUR FUCKING GUN NOW!" 
    "{i}The policewoman must have been on patrol nearby to intervene so quickly.{/i}"   
    
    scene f57
    with dissolve
    "{i}Recognizing an opportunity when she sees one, Sinclair takes advantage of the distraction to slip away.{/i}"
    "{i}She's always been lucky... you'd think the goddess Futanari was personally watching over her!{/i}"

    scene f58
    with dissolve
    "Cop" "LAST SUMMONS BEFORE I—"

    scene f59
    with hpunch
    "{i}The cop never finishes her sentence—she's mowed down by something, collapsing like a rag doll.{/i}"

    scene f60
    with dissolve
    play sound "audio/gun sound/gun-shots-from-a-distance-14-39759.mp3" volume 2.0
    $ renpy.pause(delay=3, hard=False)

    scene f61
    with dissolve
    "???" "{size=20}What the...{/size}"
    "{i}The noise, followed by the delayed sound of the detonation, made him realize with horror the kind of threat that had just emerged.{/i}"
    "{i}This woman was hit by something far away...{/i}"

    scene f62
    with vpunch
    "???" "THERE!!!"

    $ slowdissolve = Dissolve(2.5)
    scene f63 with slowdissolve
    "Spotter" "Good shot."
    "Spotter" "Woman in black leggings, standing about 150 meters away, on the left-hand side of the street."
    
    scene f64
    with dissolve
    "Spotter" "Don't aim too perfectly."
    mar "I know."
    "{i}His answer escapes his mouth mechanically, delivered in a rough voice and thick Serbian accent.{/i}"

    scene f66
    with dissolve
    "Woman" "Please let me make it... Just keep going, don’t stop!"

    scene f65
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene f67
    with dissolve
    play sound "audio/gun sound/gun-shots-from-a-distance-14-39759.mp3" volume 2.0
    "{i}The bullet struck her in the back, just below the right shoulder blade.{/i}"
    "{i}It was a decent shot, but he could have done much better.{/i}"

    scene f68
    with dissolve
    "{i}But after all, the goal of the maneuver was to make himself look like an average shooter—not the world-class sniper he truly was.{/i}"
    "Spotter" "The man in the white pants, who's running by the truck."

    scene f69
    with vpunch
    play sound "audio/gun sound/gun-shots-from-a-distance-14-39759.mp3" volume 2.0
    $ renpy.pause(delay=3, hard=False)

    scene f70
    with dissolve
    play audio "audio/gun sound/Distant Sirens.mp3" fadein 1
    "Mom" "Keep your head down, I'll get us out of this, I promise."

    scene f71
    with dissolve
    "{i}Driven by an instinctive, primal impulse to escape danger, the mother scoops her daughter into her arms and begins to run...{/i}"

    scene f73
    with dissolve
    "???" "Get in! We're running out of time!"

    scene f74
    with dissolve
    "???" "We can't let her get away like this, damn it!"

    scene f75
    with dissolve
    "???" "Follow my orders, soldier!!"
    "???" "She's already far away! The cops will be here in 30 seconds!"

    scene f64
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene f72
    with dissolve
    "{i}Suddenly, the mother and child emerge in the sniper's sights.{/i}"

    scene f64
    with dissolve
    "{i}For him, a target is a target, whether it’s a rabbit or a human being.{/i}"
    "{i}When he was only 18, he participated in the siege of Sarajevo in the ’90s, earning particular notoriety on the grimly named “Snipers' Alley.”{/i}"

    scene f76
    with dissolve
    "{i}His finger instinctively slides to the trigger.{/i}"

    scene f72
    with dissolve
    "{i}An important decision is about to be made, one that could significantly impact the course of this war.{/i}"

    label choix20:
    menu:
        "Shoot.":
            $ choix20 = 1
            jump choice20_yes
        
        "Don't.":
            $ choix20 = 2
            jump choice20_no
    
    label choice20_yes:

        $ menu_flag = True
        scene f68
        with dissolve
        $ renpy.notify ("🦋🦋🦋")
        "{i}He gazes at them pensively, a slight smile forming at the corner of his lips as he savors the power he holds over them in this moment.{/i}"

        scene f76
        with dissolve
        "{i}He seems to have made his choice.{/i}"

        scene black
        with fadehold
        play sound "audio/gun sound/single-gunshot-54-40780.mp3"
        $ renpy.pause(delay=2, hard=False)

        scene black
        with dissolve
        play sound "audio/gun sound/weapon_gun_savage_10_.300_blackout_T_9.mp3"
        $ renpy.pause(delay=1, hard=False)

        scene black
        with dissolve
        play sound "audio/gun sound/single-gunshot-54-40780.mp3"
        $ renpy.pause(delay=2, hard=False)

        $ slowdissolve = Dissolve(2.5)
        scene f77 with slowdissolve
        "Spotter" "..."

        scene f78
        with dissolve
        "Spotter" "Was that necessary?"
        mar "It will have more impact than if I had killed 50 of them."
        stop music fadeout 1
        mar "Now let's get out of here."
        
        jump choice20_done
    
    label choice20_no:

        $ menu_flag = False
        scene f68
        with dissolve
        $ renpy.notify ("🦋🦋🦋")
        "{i}He gazes at them pensively, a slight smile forming at the corner of his lips as he savors the power he holds over them in this moment.{/i}"

        scene f76
        with dissolve
        "{i}After a few seconds hesitation, he releases his finger from the trigger.{/i}"

        scene f78
        with dissolve
        "Spotter" "Good call."
        stop music fadeout 3
        mar "It was already enough, and the wind was terrible."
        
        label choice20_done:
    
   
    $ slowdissolve = Dissolve(2.5)
    play music "music/fx-hells-horns-sound-effect-163365.mp3" volume 1.0
    scene f79 with slowdissolve
    "Attacker 1" "What the fuck was that!?"
    "Attacker 1" "Max didn't tell us about a second team!"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play sound "Camera flash sound effect.mp3"
    scene f80 with flashbulb
    m "I’m your contact, you can call me Max."

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play sound "Camera flash sound effect.mp3"
    scene f79 with flashbulb
    "Attacker 2" "Who was that?!! Cops?!"
    stop music fadeout 2
    "Driver" "They were shooting at civilians!"

    $ slowdissolve = Dissolve(2.0)
    play music "music/emotional-sad-piano-for-an-intro-or-a-documentary-suspense-90-bpm-121528.mp3" fadein 2
    scene f81 with slowdissolve
    $ renpy.pause(delay=4, hard=False)

    $ slowdissolve = Dissolve(2.0)
    scene f82 with slowdissolve
    $ renpy.pause(delay=4, hard=False)

    $ slowdissolve = Dissolve(1.8)
    scene f83 with slowdissolve
    $ renpy.pause(delay=4, hard=False)

    $ slowdissolve = Dissolve(2.0)
    scene f84 with slowdissolve
    stop music fadeout 4
    $ renpy.pause(delay=4, hard=False)

#scene photoshoot

    scene ly5
    play music "music/Energising-Fashion-Travel-Music_-All-Again-_-e.ogg" volume 0.5
    with fadehold
    "{i}A photoshoot for 'Futamag' magazine is about to begin.{/i}"
    "Photographer" "Li Na, can you take off your glasses, please?"
    li "Nah, I had a party yesterday. I don’t give a shit; I’m not taking them off."
    y "Li Na, don’t talk to people like that—I’ve already told you!"
    y "And you have to stop partying every night..."

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play sound "Camera flash sound effect.mp3"
    scene ly2 with flashbulb
    "Photographer" "Such elegance!"
    y "Hmm... I think this is a Korean traditional outfit, not Chinese..."
    "Photographer" "Doesn’t matter—none of the losers reading our magazine will notice anyway."

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play sound "Camera flash sound effect.mp3"
    scene ly1 with flashbulb
    "Photographer" "And now, a mother-daughter pose—just like that. Perfect!"
    "Photographer" "You’re sexy as hell, Yua!"
    y "Oh, thank you!"
    li "Humph..."

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play sound "Camera flash sound effect.mp3"
    scene ly3 with flashbulb
    "Photographer" "Now, show some legs and feet!"
    y "Do you really think people care about an old futa’s legs like mine?"
    "Photographer" "Oh, trust me, they’ll love it!"
    "Photographer" "Sexy mature futas are all the rage these days."

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play sound "Camera flash sound effect.mp3"
    scene ly8 with flashbulb
    "Photographer" "Can you turn around for me please?"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play sound "Camera flash sound effect.mp3"
    scene ly9 with flashbulb
    y "Like that?"
    "Photographer" "Yes!"
    "Photographer" "You're a natural!"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play sound "Camera flash sound effect.mp3"
    scene ly10 with flashbulb
    "Photographer" "OH YES, ARCH YOUR BACK LIKE THIS!"
    "Photographer" "Okay, let’s change your outfit, Yua, and be a bit more daring!"
    y "Hmm... Why not?"
    
    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play sound "Camera flash sound effect.mp3"
    scene ly4 with flashbulb
    "Photographer" "Oh my god!! This is breathtaking!"
    y "Haha, this is actually fun! It reminds me of my youth in Beijing."
    li "Mom, WTF?!!!"

    scene ly6
    with dissolve
    stop music fadeout 4
    "Photographer" "Alright, girls, let's take a short break before we continue."
    "Photographer" "Your mother is incredible, Li Na!"
    li "What the hell has gotten into you?!"
    li "I don’t want people seeing my mom like that and thinking she’s a slut!"

    scene ly7
    with dissolve
    y "Don’t talk to me like that, young lady!"
    y "You’re the one who came to me, begging because your magazine wanted a mother-daughter photo series."
    y "So you can't blame me for having a bit of fun doing it."

    scene ly11
    with dissolve
    li "What's going on with you?"
    li "You've been acting strange lately."
    li "As if you want to become... Young again or something."

    scene ly12
    with dissolve
    y "W-W-What? No I'm not..."

    scene ly13
    with vpunch
    li "Oh my God!"
    li "You’ve met someone! Who is it?!"
    "photographer" "Okay, we’re back! Get in position, girls!"
    li "It's someone younger than you?!"
    li "That would explain this mid-life crisis!"

    scene ly14
    with dissolve
    y "I won’t discuss this with you; my sentimental life is not your business."

    scene ly15
    with dissolve
    li "..."
    play music "music/Energising-Fashion-Travel-Music_-All-Again-_-e.ogg" volume 0.5
    "photographer" "Let's start the nude series, drop the clothes girls!"
    y "Wonderful idea!"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play sound "Camera flash sound effect.mp3"
    scene ly16 with flashbulb
    y "Loosen up a bit, sweetie!"
    li "Aaaah, screw it. This is gonna be a hit."
    "photographer" "(I love my fucking job...)"



# scene conf
    
    stop music fadeout 2
    scene cp2
    with fadehold
    play sound "audio/tv-white-noise-152056.mp3"
    "{i}A few hours later.{/i}"

    scene cp1
    stop sound
    play music "music/The Unimaginable .mp3"
    queue music "music/The World Stands Still.mp3"
    "TV" "The Soviet flag has flown over the Arctic since its annexation by the USSR, along with the natural resources buried beneath it."
    "TV" "Canada declared that a confrontation was now 'inevitable.'"
    "TV" "If NATO is aligning with Canada and the Asian Alliance with the USSR..."
    "TV" "This potential future war could become global."

    scene cp2
    play sound "audio/tv-white-noise-152056.mp3"
    $ renpy.pause(delay=1, hard=False)

    scene cp3
    stop sound
    "TV" "Middle East Struggles with Cultural Shifts as Futanari Rights Movements Grow."
    "TV" "Activists push for the inclusion of Futanari citizens in Middle Eastern politics,"
    "TV" "leading to heated discussions about religious doctrine, gender roles, and civil rights."

    scene cp2
    play sound "audio/tv-white-noise-152056.mp3"
    $ renpy.pause(delay=1, hard=False)

    scene cp4
    stop sound
    $ renpy.pause(delay=3, hard=False)

    scene cp2
    play sound "audio/tv-white-noise-152056.mp3"
    $ renpy.pause(delay=1, hard=False)

    scene cp5
    stop sound
    "TV" "There are insistent rumors that Alaska intends to secede from the United States."
    "TV" "The announcement of the creation of the new Republic of Alaska could come this week, followed by two other unknown states."

    scene cp6
    with dissolve
    "???" "These governors are fucking traitors, I'd execute them all."
    m "Well said."

    scene cp7
    with dissolve
    m "But please put FBS back on."
    "???" "As you wish."

    scene cp2
    with dissolve
    play sound "audio/tv-white-noise-152056.mp3"
    $ renpy.pause(delay=2, hard=False)

    scene cp4
    stop sound
    $ renpy.pause(delay=3, hard=False)

    $ slowdissolve = Dissolve(2.5)
    scene cp9 with slowdissolve
    $ renpy.pause(delay=3, hard=False)

    scene cp10
    with dissolve
    dav "I would like to begin by extending my deepest condolences and support to the Futanari community across the country."
    dav "Today, key members of the FRI were ambushed in Summit City by a heavily armed commando from the Holy Brotherhood."

    scene cp11
    with dissolve
    dav "The assailants wreaked havoc not only on their intended target but also on innocent civilians."

    if choix20 == 1:
        dav "Eight people lost their lives in this attack, with some executed without mercy."
        $ renpy.notify ("Public opinion: 🤬🤬🤬")
        dav "Among the victims were a mother and her young daughter, who perished in each other’s arms."
          
    else:
        dav "Six people lost their lives in this attack, with some executed without mercy."

    dav "Miraculously, FRI Chief Casey Sinclair survived the attack but remains in serious condition."
    dav "We wish her a speedy recovery..."

    scene cp12
    with dissolve
    dav "But I don't stand before you empty-handed."
    dav "In my hands are the heads of those who dared to attack us."
    dav "In this tragic moment, I also have good news to share."

    $ slowdissolve = Dissolve(2.5)
    scene cp13 with slowdissolve
    dav "An hour ago, we traced the terrorists using the city’s surveillance network, and thanks to an anonymous call... Successfully located their seedy hideout."

    $ slowdissolve = Dissolve(2.5)
    scene cp14 with slowdissolve
    dav "A SWAT team has been dispatched to the scene."

    $ slowdissolve = Dissolve(2.5)
    scene cp15 with slowdissolve
    dav "Despite repeated summons, they opened fire and refused to surrender."

    $ slowdissolve = Dissolve(2.5)
    scene cp16 with slowdissolve
    dav "After an intense shootout the terrorists were neutralized."

    $ slowdissolve = Dissolve(3)
    scene cp17 with slowdissolve
    dav "No matter our differences, today we are all Americans, united in grief and sorrow."
    dav "The degree of organization and the extent of information in the operation..."
    dav "Are proof that the Holy Brotherhood has benefited from significant complicity with the Kansas authorities."
    dav "However, the exact level of this complicity is yet to be determined."

    scene cp18
    with dissolve
    dav "To implement the necessary measures to extinguish the social fire raging in our country and threatening to consume us."
    dav "I hereby declare martial law effective nationwide."

    scene cp19
    with dissolve
    dav "...as well as the arrest of senators from Alaska, Colorado, and Kansas, all of whom are guilty of blatant attempts at sedition."
    dav "Whether pro-Futanari or ultra-nationalist."
    dav "Since these three states are strongholds of factions working to destabilize our great nation."
    dav "I decided to invoke the Insurrection Act to bring these rebellious states under direct federal control."

    scene cp20
    with dissolve
    dav "As part of this global anti-terrorism plan, I have ordered the construction of temporary infrastructure."
    dav "This will enable authorities to manage large groups of people and identify the enemies of our democracy."
    dav "These terrorists, whether they are members of the Holy Brotherhood or pro-Futanari sympathizers like Sarah Chambers,"
    dav "Must understand that this great nation will prevail."

    scene cp21
    with dissolve
    dav "A few years ago, you elected me."
    dav "A few years ago, you placed your trust in me."
    dav "Now, it's time for me to repay that trust and prove that I am up to the task."
    dav "I will be the one to restore peace and order."

    scene cp22
    with dissolve
    dav "I wish my dear fellow citizens a happy Independence Day, and to our enemies, assured destruction."
    dav "God bless America."
    "{i}President Harper's speech ended to a torrent of applause from the audience.{/i}"

    $ slowdissolve = Dissolve(2.5)
    scene cp23 with slowdissolve
    "???" "That's our fucking leader! Balls of steel!"
    "???" "He got my vote in november."

    scene cp24
    with dissolve
    m "{size=20}And that marks the end of democracy.{/size}"
    play audio "audio/phone_ringing.mp3"
    m "{size=20}... And the beginning of my fortune.{/size}"

    scene cp25
    with dissolve
    m "..."
    m "I just saw that, a very good speech."
    m "..."
    m "Yes, it’s very unfortunate... but the overall goal has been achieved."
    m "..."
    m "It doesn’t matter, as long as the other operation succeeds."

    scene cp26
    with dissolve
    m "With the kind of dog I set loose after her, she won’t be a problem for much longer..."
    stop music fadeout 1


    
# scene nightclub

    scene rs1
    with fadehold
    play sound "audio/west_wolf_City_Ambience_With_Garbage_Truck.mp3"
    play music "music/bass_annoying_dance_music_drums_bass_99466.mp3"
    "{i}Rising Sun Nightclub{/i}"

    scene rs2
    with dissolve
    play music "music/bass_annoying_dance_music_drums_bass_99466.mp3" volume 3.0
    a "I didn’t realize that, for you, 'changing' meant taking off some clothes."
    l "When the sun goes down, I take over."
    l "I’m never cold—I've already told you!"
    a "You should have been named Solana, not Luna."
    a "*sigh* I guess I’ll have to watch over you to keep you out of trouble."

    scene rs3
    with dissolve
    a "And how on earth do you even walk with those things?"
    a "It's totally impractical if you ever need to fight."
    l "Good thing you're with me then—I love heels; they're the only shoes I ever wear!"

    scene rs4
    with dissolve
    "???" "{size=21}Heard about the attack this afternoon?{/size}"

    if choix20 == 1:
        "???" "{size=21}Yes... the city center became a battlefield in broad daylight.{/size}"
          
    else:
        $ renpy.notify ("🦋🦋🦋")
        "???" "{size=21}Yeah! Incredible stuff, and to do it in the middle of the day, it took a lot of balls.{/size}"

    scene rs5
    with dissolve
    if choix20 == 1:
        $ renpy.notify ("🦋🦋🦋")
        "???" "{size=21}Poor kid...{/size}"
        "???" "{size=21}Yes, the Holy Brotherhood are complete monsters. I was pretty much on their side before this..."
          
    else:
        "???" "{size=21}That'll teach those fucking Futas a lesson.{/size}"
        "???" "{size=21}Well said! Let’s raise a glass in honor of the Holy Brotherhood!{/size}"

    scene rs6
    with dissolve
    l "(Wait, what are they talking about?)"

    scene rs7
    with dissolve
    a "Luna! Hurry up!"
    stop music fadeout 2
    stop sound fadeout 2
    l "I'm coming, let's fucking party!"

    scene rs8
    stop sound
    play music "music/nightclub/Hardwell, Maddix & 4 Strings - Take Me Away 2023 (Extended Mix)cut.mp3" volume 0.3 fadein 1
    queue music "music/nightclub/Supermode - Tell Me Why (Maddix Remix) _ Techno.mp3" volume 0.4 fadein 1
    with swing
    "{i}As the three friends stepped into the nightclub, their jaws dropped in unison.{i}"
    "{i}The place was unlike anything they had imagined.{i}"

    scene rs9
    with dissolve
    "{i}The dance floor was packed, a sea of people moving to the rhythm.{/i}"
    "{i}The bass thumped so deep they could feel it in their chests.{/i}"

    scene rs10
    with dissolve
    l "Way cooler than I expected."
    a "Whoa... this is next level."
    bar "Indeed."
    a "By the way, Baran, what's with the glasses?"
    a "You got 10 out of 10 vision in each eye, dude."
    bar "Yeah, and I'm 10 out of 10 in style with them, too."
    bar "Let's grab a table and have some fun!"

    scene rs11
    with dissolve
    "{i}As Luna made her way through the nightclub, her outfit didn’t go unnoticed, turning several heads along the way.{/i}"

    scene rs12
    with dissolve
    "{i}Two mature women seem particularly interested...{/i}"
    "{i}The Indian-looking woman gazed at her calmly, a gleam of excitement in her eyes, like an art dealer admiring a particularly captivating piece.{/i}"
    "{i}Meanwhile, the blonde is much more demonstrative, brazenly running her tongue over her lips and clearly pointing Luna out to her friend.{/i}"
    l "(Well, it looks like I’m making an impression—even if it’s on women old enough to be my mother...)"

    scene rs13
    with dissolve
    "{i}Meeting Luna's eyes, one of them even winks at her, playfully mimicking a paw closing with her hand, making her look like a cougar eyeing appetizing prey.{/i}"

    scene rs14
    with dissolve
    play audio "audio/Yakuza Sound Effect.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene rs13
    with dissolve
    l "(Haha, oh boy, I don’t really know if I should feel flattered or offended.)"
    
    scene rs15
    with dissolve
    "{i}Once Luna was out of earshot, the two futas began whispering to each other.{/i}"
    ish "A nightclub is hell on earth for a futanari—temptation is everywhere."
    ish "Especially when the futa in question hasn’t had sex in a week..."
    ta "Isha, you could have fucked an entire harem and still be in awe of such beauty!"

    scene rs16
    with dissolve
    ta "This goddess-like body feels like a promised land."

    scene rs17
    with dissolve
    ta "And I’m ready to conquer and ravage it."

    scene rs18
    with dissolve
    play audio "audio/Yakuza Sound Effect.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene rs17
    with dissolve
    stop music fadeout 7
    ish "Oh no, I know that look—she should be worried..."
    

    scene rs19
    play music "music/nightclub/Hardwell & Maddix feat. Luciana - ACID (Official Visualizer) [ ezmp3.cc ].mp3" volume 0.3 fadein 2
    queue music "music/nightclub/ascendant vierge - À L’Infini.mp3" volume 0.4 fadein 1
    with fadehold
    $ renpy.pause(delay=2, hard=False)

    scene rs20
    with dissolve
    bar "A toast to Luna, the new girl in town and our new friend!"
    l "I'm the lucky one to have met you guys!"
    a "Baran, you shouldn’t drink; you’re the one who drove us back..."

    scene rs21
    with dissolve
    bar "Oh, come on, sis! We're not in Iran anymore—relax a little!"
    l "Your sister is right. I don’t want to end up in a ditch—or worse."
    bar "Don’t worry, it’ll be the one and only drink of the night."

    scene rs22
    with dissolve
    a "Mom would tear your eyes out if she saw you."
    a "You know how she feels about alcohol since Dad... And you're not even 21."

    scene rs23
    with dissolve
    bar "It's absolutely not the same."
    bar "It was just one beer to relax and get in a good mood, I promise."
    bar "But you know what, I'm not even going to drink it."

    scene rs24
    with dissolve
    l "(Sensitive topic... I’d better change the subject before things get out of hand...)"

    scene rs25
    with dissolve
    l "So, have you figured out what you’re doing after high school?"
    l "I can’t believe this is our last year!"
    bar "Yeah, I know! It feels so strange, isn’t it?"

    scene rs26
    with dissolve
    bar "Well, this is going to sound silly, but..."
    bar "Well... My dream is to become a mangaka."
    l "Wow this is really cool!"
    bar "I'm saving up to go to Japan and train there."

    scene rs27
    with dissolve
    a "He’s been learning Japanese for years, which is honestly impressive. But I'm going to miss that idiot..."
    bar "You and Luna can visit me anytime."
    l "Oh we will, and when I finish law school I'll take you to the best clubs in Tokyo."

    scene rs28
    with dissolve
    a "Law school?"
    l "Yeah, I've been thinking a lot about it and I want to become a lawyer."
    a "What made you decide?"
    l "*smiles softly* Honestly, it’s because of my stepmom."
    l "She's a lawyer, and growing up, I saw how she fought for people who couldn’t fight for themselves."
    l "It’s not just about winning cases for her—it’s about helping others, and that really stuck with me."

    scene rs29
    with dissolve
    bar "So it’s like, you're following in her footsteps?"
    bar "Like a Sensei-Senpai relationship, I love it!"
    l "Haha yes sort of, but it’s more than that."
    
    scene rs28
    with dissolve
    l "I want to stand up for people who need someone in their corner."
    l "Watching her go through difficult cases and still have so much compassion… it made me realize I want to do the same."
    a "Wow, Luna, that's really deep."
    a "Who knew there was such a tender heart beneath all that slutiness?"
    l "*laugh* Shut up!"
    l "And you, Aida? Wait, let me guess... Stuntwoman, right?"

    scene rs30
    with dissolve
    a "Ah, good thinking!"   
    a "But no, I actually want to make a career in the UFC."
    if choix6 == 2:
            l "I should have guessed that, especially after seeing the beating you gave that groper!"
            bar "Wait... What groper?"
            l "Nothing!"
                
    else:
            l "I should have guessed that..."
        
    a "When I was little, you might not believe it, but...{w} I was a bit of a tomboy."
    l "Wow, yeah, you're right. It's... uh... hard to believe."
    a "I know right?"
    a "I used to fight with the boys and didn't watch Disney films; instead, I watched kung-fu movies."
    a "I loved Jackie Chan and Master Li Wei—the one who was always accompanied by his funny little sidekick!"
    a "Ugh, I can't remember his name!"

    scene rs31
    with vpunch
    l "Michi Nagi!"
    a "Haha yes that's it!"
    l "The scene where he confronts the two Arab and Black Futanari kung-fu masters—what an epic fight!"
    a "Haha, that little guy was hilarious!"
    a "What happened to that actor, anyway?"

    scene rs32
    with dissolve
    l "He organized a giant orgy with Futanari from every ethnic group and lots of cocaine, but his heart gave out after seven hours."
    a "Holy shit!"
    l "Poor guy, but what a way to go!"

    scene rs33
    with dissolve
    a "Enough talk, get off your butt and come dance!"
    l "You're right! It's time to turn up the heat in this way-too-quiet club!"
    a "Baran, are you coming with us?"

    scene rs34
    with dissolve
    bar "Sorry, but you'll have to start without me."
    bar "I forgot to tell you, but I invited someone..."

    scene rs35
    with dissolve
    a "Oh, okay... I see *chuckles*."
    l "Not bad my friend, not bad at all..."
    stop music fadeout 5
    a "Okay, have fun! And you, Luna, come with me!"
    
    scene rs36
    play music"music/nightclub/Better Off Alone .mp3" fadein 1 volume 0.5
    queue music "music/nightclub/MANDARINKI-Двигай-попой-wOw-2015.ogg" volume 0.5
    with hpunch
    l "It's my favorite song!"
    a "Show me what you've got!!"
    "{i}The two girls made a sensational entrance onto the dance floor, drawing every gaze like a storm impossible to ignore.{/i}"

    scene rs37
    with dissolve
    "{i}The two young girls sway with such enthusiasm and energy that the crowd instinctively parts, giving them space to move freely.{/i}"

    scene rs38
    with dissolve
    l "Haha, are you sure you're dancing? It looks more like you're fighting a ghost!"
    a "Fighting and dancing are the same thing; it's all about the fluidity of movement."

    scene rs39
    with dissolve
    l "Speaking of fluidity of movement, how about this?"
    a "Hey, that's not fair! I don't have your curves!"

    scene rs40
    with dissolve
    "{i}A man passing by the edge of the dance floor, his girlfriend on his arm, took one look at Luna and dropped his glass, which shattered on the floor with a loud crash.{/i}"
    "{i}...as loud as the monumental slap he received from his girlfriend when she realized where her man's distraction was coming from.{/i}"

    $ slowdissolve = Dissolve(2.5)
    scene rs41 with slowdissolve
    $ renpy.pause(delay=3, hard=False)

    $ slowdissolve = Dissolve(2.5)
    scene rs42 with slowdissolve
    $ renpy.pause(delay=3, hard=False)

    $ slowdissolve = Dissolve(2.5)
    scene rs43 with slowdissolve
    $ renpy.pause(delay=3, hard=False)

    $ slowdissolve = Dissolve(2.5)
    scene rs44 with slowdissolve
    a "Phew, moving like that makes me hungry."
    a "I'm heading to the bar for a snack. Do you want anything?"
    l "No thanks, I'm fine, I'll keep dancing!"
    a "Ok!"

    scene rs45
    with dissolve
    "{i}Luna swaying on the dance floor like a young goddess is as irresistible as a trail of blood in shark-infested waters.{/i}"
    "{i}I'll leave it to you to imagine who the hungry sharks are and who represents the appetizing blood...{/i}"

    scene rs46
    with dissolve
    ish "Taylor, do you remember that insurgent sniper who took refuge in the forest and was completely untraceable?"
    ta "Yeah, you requested air support, and they sprayed the whole area with white phosphorus."
    ish "It was a breathtaking sight."
    ta "Yes it was beautiful."

    scene rs47
    with dissolve
    ish "Well, I think THIS is even better... A solid 9 out of 10 on the Taj Mahal scale."
    ta "Yes, she was clearly made in America."
    ta "We do make the most beautiful pieces of ass here."

    scene rs48
    with dissolve
    ta "I'll engage the target first; join me a little later for a pincer attack."
    ish "Roger that."
    
    scene rs49
    with fade
    $ renpy.pause(delay=3, hard=False)

    scene rs50
    with dissolve
    l "(Huh ? What the fuck is poking me?)"
    ta "(Oh yes, baby, bend over for me.)"

    scene rs51
    with dissolve
    ta "Hey, you... I have to say, you look incredible!"
    l "Oh... um, thanks."
    l "(It’s one of the women from earlier...)"
    ta "Gotta love seeing youthful energy in action."
    ta "You really look like you're having a blast."

    scene rs52
    with dissolve
    ta "Do you mind if I f..Dance with you?"
    "{i}With those words, the futa began to gently brush her fingertips against Luna's ass.{/i}"
    ta "(My goodness, this fruit is ripe and juicy! I love it! )"
    ta "I really like girls with a HUGE amount of enthusiasm—like you."
    l "No problem. I'll make sure not to lose you, ma'am. "

    scene rs53
    with dissolve
    ta "Ma'am?! Seriously, I'm not that old."
    l "If you say so..."
    ta "Cheeky girl, how old do you think I am?"

    scene rs54
    with dissolve
    l "Hmm… Forty-five?"
    ta "FORTY-F-- WHAT THE FUCK!"
    "{i}But she doesn’t have time to continue her lament as her accomplice suddenly emerges.{/i}"

    scene rs55
    with vpunch
    l "Oh!"
    ish "GOTCHA!"
    ish "Hey Taylor, you gonna keep her all to yourself?"
    ta "Don't worry, it's just my friend, Ishani, she's cool."
    l "O-ok"

    scene rs56
    with dissolve
    "{i}As they begin to dance, the two futa literally sandwich Luna, practically trapping her and preventing her from leaving.{/i}"
    "{i}You can tell their dancing style is rather... tactile, to say the least.{/i}"
    "{i}Ishani places her hand on Luna's buttock, even allowing herself to give it a squeeze without the slightest embarrassment.{/i}"
    "{i}...While Taylor firmly grips Luna's hips with her hands.{/i}"

    scene rs57
    with dissolve
    l "(Shit, I feel like a slice of ham in a sandwich... )"
    l "(...With two sausages inside, it seems. I can feel them pressing against me.)"

    scene rs58
    with dissolve
    "{i}But Taylor wants more—she's never been the kind of futa who's good at controlling her impulses.{/i}"
    "{i}And it has to be said that dancing with your dick pressed against Luna's fantastic ass doesn’t exactly help with self-control.{/i}"
    ta "(Oh shit, this kid's got incredible tits, I want to feel them.)"

    scene rs59
    with dissolve
    l "Hey!"
    ish "Taylor get your filthy hands off the girl!"
    ish "You're making her uncomfortable."

    scene rs60
    with dissolve
    ta "Okay, okay, fine I'm sorry."
    ish "That’s why some people have a bad opinion about us."

    if choix19 == 2:
        l "Oh, I assure you, that's not the case with me."
        ish "Thank you! I knew you were open-minded."
        ish "And once again, excuse her rudeness—she doesn’t know how to behave."
    
    else:
        l "You futa are all the same... Thinking you can take whatever you want."

    scene rs61
    with dissolve
    ta "I was just checking out the goods! You can’t blame me, I mean... look at her!"
    "{i}Taylor's mischievous wink to her accomplice shows that 'good cop, bad cop' is a technique the duo are well-practiced at using to get... Their way.{/i}"

    scene rs62
    with dissolve
    if choix19 == 2:
        ish "We have a VIP lounge. Would you like to continue the party there?"
        ish "It's to make up for Taylor's wandering hands."
        l "Um I don't know if..."

    else:
        ish "Let me prove you wrong."
        ish "I’ll invite you to a VIP box to continue the party, as a way to make up for Taylor’s behavior."
        l "Um I don't know if..."

    scene rs63
    with dissolve
    ta "Come on! It's going to be fun!"
    ta "(Say yes, or I'm gonna have to fuck you on that dance floor.)"

    scene rs64
    with dissolve
    l "(I'm tempted, but being alone with two mature futa might not be the best idea...)"

    label choix21:
        menu:
            "Accept the offer.":
                $ choix21 = 1
                jump choice21_yes

            "Decline.":
                $ choix21 = 2
                jump choice21_no

    label choice21_yes:
        scene rs65
        with dissolve
        l "(This Ishani seems nice, I don't think I'm risking much with her.)"
        l "Okay, why not? It could be fun."
        ta "You'll really like it, you'll see."
        ta "( And I definitely will too.)"
        ish "Great! Come with us, and we'll show you... the way."
        stop music fadeout 3
        "{i}The two futa exchanged mischievous glances, pleased that their plan had worked.{/i}"
        jump choix21_done
    
    label choice21_no:
        scene rs1-1
        with dissolve
        l "It’s been a pleasure, ladies, but I’m off to join friends my own age."
        ish "Wait! Are you sure?"
        ta "Is it because of me? I was just messing around."

        scene rs1-2
        with dissolve
        ish "Jeez, Taylor, did you have to be so unsubtle?"
        stop music fadeout 2
        ta "Hey don't blame me! We'll find another one don't worry."
        ish "Not one like her..."
         

        

    label choix21_done:







#scene vente arme

    scene e1
    with fadehold
    play music "music/Music-for-an-Unexpected-Villain-The-Hero-Returns.ogg" fadein 1 volume 0.7
    "{i}A man leans casually against his car, appearing to wait for someone or something.{/i}"

    scene e2
    with dissolve
    "{i}A glimmer of regret and sadness flickers in his eyes, reflecting a life tested by hardship.{/i}"

    scene e3
    with dissolve
    "{i}He seems lost in thought, recalling the choices he has made throughout his life leading up to this very moment.{/i}"

    scene e4
    with dissolve
    "???" "Oh?"

    scene e5
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene e5
    with dissolve
    "???" "hey there, buddy."
    "???" "You waiting for someone too?"

    scene e6
    with dissolve
    "???" "I have nothing to offer you but a cigarette."

    scene e5
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene e7
    with dissolve
    "???" "You're on your own?"

    scene e8
    with dissolve
    "{i}Suddenly, the rat runs off, as if sensing a disaster that humans can't see yet.{/i}"

    scene e9
    with dissolve
    "???" "He must have been afraid of something..."
    gab "We're all on our own."

    scene e10
    with hpunch
    "???" "*startled* Holy shit!"
    gab "You're easy to surprise now."
    gab "You're getting old."

    scene e11
    with dissolve
    "{i}Upon hearing that familiar rough voice, years of reflexes take over, and the man instantly snaps to attention.{/i}"
    "???" "Sergeant!"
    gab "At ease, Jack."
    gab "It's been a long time."
    gab "You brought what I need?"
    "{i}Jack relaxes and pops open the trunk of his car.{/i}"

    scene e12
    with dissolve
    "Jack" "I don't know the details so I took a bit of everything."

    scene e13
    with dissolve
    "Jack" "Got sniper rifles, handguns for close combat, ARs and grenades for chaos, pick your choice."
    "{i}Gabriel immediately spotted the SIG Sauer M17 and began handling it with expert precision.{/i}"
    
    scene e14
    with dissolve
    "Jack" "I have glocks if you prefer."
    gab "No, no 9mm, I don't want to risk it bouncing off her skull."
    gab "I once saw a bullet ricochet off a car windscreen."
    gab "No, this one is better for the job."
    gab "How much?"

    scene e15
    with dissolve
    "Jack" "Consider it a favor. We’ve been through too much together."
    gab "{i}Gabriel hesitated for a moment, then nodded.{/i} Appreciate it."

    scene e16
    with dissolve
    "Jack" "Listen, you're the person I respect most in the world."
    "Jack" "You saved my life a dozen times when we were in that hellhole."
    "Jack" "But I don't want to be part of that world anymore."
    "Jack" "The Holy Brotherhood is over for me."

    scene e17
    with dissolve
    "{i}For a moment Jack fears the reaction of his former sergeant.{/i}" 
    "{i}And the possibility that he could be shot in the head with the same weapon he's just given him crosses his mind.{/i}"
    gab "I understand, Jack... {w}More than you know."
    gab "{i}*He slipped the gun into his coat*{/i} I didn’t come here to drag you back in."
    gab "I just needed a favor from someone I could trust."

    scene e18
    with dissolve
    "{i}Jack's shoulders relaxed a little, but his eyes were still filled with worry.{/i}"
    "Jack" "Just... be careful, Gabriel."
    "Jack" "Whoever she is, make sure it’s worth it."
    "Jack" "I don’t want to see your name on a gravestone."
    "{i}Gabriel’s expression softened briefly, a flicker of the bond they once shared showing through.{/i}"
    
    scene e19
    with dissolve
    gab "Watch your back, Jack."
    gab "The world’s not as simple as it used to be."
    "Jack" "It never was."

    scene e20
    with dissolve
    $ renpy.pause(delay=1000, hard=False)

    scene e21
    with dissolve
    $ renpy.pause(delay=1000, hard=False)

    scene e22
    with dissolve
    "Jack" "You can feel the storm coming too, right?"
    stop music fadeout 2
    "Rat" "(???)"


#scene lounge
if choix21 == 1:
    scene lounge1
    with fadehold
    play music "music/nightclub/you're in a bathroom at a summer night party.ogg"
    $ renpy.pause(delay=3, hard=False)

    scene lounge2
    with dissolve
    l "It's a very nice VIP box... It can't be cheap…"
    ish "Oh, we'll put it on the expense account, it's one of the perks of the job."
    l "And what do you both do for a living? {w}If you don't mind my asking?"

    scene lounge3
    with dissolve
    ta "We're Senator Crawford's personal bodyguards."
    l "Holy shit, this is so cool!"
    l "And who's guarding her body while you're here?"

    scene lounge4
    with dissolve
    ish "Oh, don’t worry about that. She’s in Washington, surrounded by an army as we speak."
    ish "We’re here to oversee security for the meeting she’ll be holding in this city."
    ish "There’s nothing to worry about when it comes to the senator."

    scene lounge5
    with dissolve
    ta "{i}Taylor adds mischievously,{/i} We can focus entirely on taking care of your body, Luna."

    scene lounge6
    with dissolve
    l "Ahem..."
    ta "Haha, look at this, Ishani—it’s so sweet how she blushes."
    ish "I love it when they’re shy like that."

    scene lounge7
    with dissolve
    ta "You look tense—relax a little!"
    ta "Want some champagne to help you unwind?"
    l "Hmm… I don’t know if that’s a good idea… I’m not 21 yet, so..."
    ish "We won’t tell your parents, we promise. *chuckles*"
    l "Ok then."

    scene lounge8
    with dissolve
    ta "(Not even 21 yet... and already a breathtaking beauty.)"
    ta "(If her parents could see what I imagine doing to their daughter, they'd have a heart attack…)"
    ta "(I want to fuck her so hard that the experience stays with her every time she's with someone else.)"

    scene lounge9
    with dissolve
    ish "(Wow, that’s the first time I’ve ever seen Taylor like that.)"
    ish "(I can't blame her, did you see the girl?)"
    ish "(I’m better at hiding it, but after a week of abstinence, I have only one desire... )"

    scene lounge10
    with dissolve
    ish "(...To Fill her to the brim and plant Futa babies inside her.)"

    scene lounge11
    with dissolve
    ta "Here, take it from my glass."
    l "Are you sure you don't mind?"
    ta "Not in the least."

    scene lounge12
    with dissolve
    ta "Good stuff, eh?"
    ta "No wonder each sip costs $100—paid for by the U.S. government."

    scene lounge13
    with dissolve
    ta "It's an indirect kiss, you're mine now, you have to take responsibility."

    scene lounge14
    with vpunch
    l "Excuse me?!"
    l "What the hell is that?"
    ish "*laugh* Don't mind her, she's messing with you."
    ish "It’s a manga thing—Taylor loves that stuff. "
    ish "She discovered it when we got back from our tour in Afghanistan."
    l "(She’d get along well with baran...)"

    scene lounge16
    with dissolve
    l "I love your tattoos."
    ta "Thanks!"

    scene lounge17
    with dissolve
    ta "I got this one in Japan."
    ta "I love the contrast between the sweetness of the cherry blossoms and the traditional warrior."
    l "Beautiful!"

    scene lounge18
    with dissolve
    l "And this one?"
    ta "It was in the army."
    ta "A futanari mechanic from Kentucky named Claire did it for me—the worst pain of my life."
    l "I've always wanted to get a tattoo, but my stepmom has always said no."
    ta "I know a great place if you're interested—they don’t ask any questions."
    ta "Want the address?"
    l "Yes, of course! That would be amazing!"
    ta "Just tell them you’re coming on my recommendation—they’ll give you {i}special{/i} treatment."
    l "Cool!"

    scene lounge15
    with fade
    l "Don’t you miss the army?"
    l "The excitement of combat, the camaraderie... The whole experience?"
    ish "Oh yes, terribly... But there are other, equally effective ways to make up for it."
    "{i}Ishani’s tone is low and sultry, carrying a teasing, flirtatious edge.{/i}"
    ta "The great thing about the army is that it teaches you to share everything."

    scene lounge12
    with dissolve
    ta "Can I ask you an indiscreet question, Luna? {w}It’s a very important one."
    l "Of course."
    l "(Hmm, I’m feeling hotter and hotter... And I don’t think it’s just the alcohol.)"

    scene lounge19
    with hpunch
    ta "{b}Have you ever been taken by two futa at the same time?{/b}"

    scene lounge20
    with vpunch
    play sound "audio/man-drinking-coffee-then-spits-it-back.mp3"
    l "Pffft— Cough, cough!"
    ish "Stop torturing her, come on!"

    scene lounge21
    with dissolve
    ish "Look at her—so cute and innocent..."
    "{i}Her expression shifts slightly, a hint of cunning malice revealing the expertise of a futa who knows exactly how to get what she wants.{/i}"
    "{i}Ishani leans in, locking eyes with her partner, silently urging her to play along.{/i}"

    scene lounge22
    with dissolve
    "{i}Their chemistry is flawless, and Taylor picks up on the cue instantly.{/i}"
    ta "You’re right—it’s my fault. I might shock the poor thing."
    ta "She probably had her first kiss not too long ago."

    scene lounge23
    with dissolve
    "{i}The girl’s cheeks flushed crimson, and her lips pressed into a tight pout.{/i}"
    l "Excuse me?! I’ll have you know I’m {i}not{/i} some naïve little girl!"
    "{i}She straightened her posture, clearly flustered by a mix of anger and alcohol, but trying to regain her composure.{/i}"

    scene lounge24
    with dissolve
    "{i}Ishani smirked, leaning back with a playful glint in her eyes.{/i}"
    ish "Oh, really? Then maybe you should show us just how ‘grown-up’ you are..."

    scene lounge25
    with dissolve
    ta "Careful, Ishani. We wouldn’t want to scare her off."

    scene lounge26
    with dissolve
    "{i}Luna clenches her fists at her sides. Her eyes locked onto Ishani, filled with determination and a reckless spark.{/i}"
    l "You’ll see."
    l "I’m not afraid of you two."

    scene lounge27
    with hpunch
    "{i}Ishani barely had time to react before the girl swung a leg over, straddling her lap with surprising boldness.{/i}"
    ish "What the—!!"
    l "You think I’m some innocent little thing? Let me prove you wrong."

    scene lounge28
    with dissolve
    "{i}The room seemed to freeze as her hands pressed against Ishani’s shoulders, and she leaned in, capturing Ishani’s lips in a heated, unyielding kiss.{/i}"

    scene lounge29
    with dissolve
    "{i}Ishani’s hands hovered for a moment, caught between amusement and surprise.{/i}"
    "{i}She eventually settled them lightly on the girl’s hips and ass, letting her take the lead while smirking into the kiss.{/i}"

    scene lounge30
    with dissolve
    "{i}All this unfolded in front of Taylor, who was dumbfounded by the young girl’s ardor, her mouth hanging open in astonishment.{/i}"

    scene lounge28
    with dissolve
    "{i}It was clumsy, driven by emotion and inexperience, but it was also raw and passionate.{/i}"

    scene lounge31
    with dissolve
    "{i}A quiet gasp escaped as their tongues brushed, teasing and exploring.{/i}"
    "{i}Ishani’s hands slid up the girl’s back, pulling her closer as if to anchor her in the moment.{/i}"

    scene lounge28
    with dissolve
    "{i}Time felt suspended, each second stretching into eternity as they lingered, savoring every sensation, every flicker of connection.{/i}"

    $ slowdissolve = Dissolve(2.5)
    scene lounge32 with slowdissolve
    "{i}When the kiss finally broke, the air between them was heavy, their gazes locked, electricity crackling in the space they left behind.{/i}"
    "{i}Ishani’s eyes gleamed with mischief.{/i}"
    ish "Well, well... You’ve certainly got spirit, I’ll give you that."

    scene lounge33
    with fade
    ish "Phew, that really got me hot!"
    ta "*clap* Didn’t see that coming. I think she’s trying to prove a point, Ishani."
    l "Are you impressed yet?"
    ta "Oh, very. But you might’ve bitten off more than you can chew with this one, sweetheart."
    l "How far do I have to go? Confront you with my bare hands?"

    scene lounge34
    with dissolve
    ta "Oh!"
    ta "That's actually a good idea!"
    l "Haem—What?"

    scene lounge35
    with dissolve
    ish "Oh boy... Taylor's rocket is taking off."
    ta "Get that gorgeous behind of yours up and follow me."
    l "O-Okay."

    scene lounge36
    with dissolve
    l "And now?"
    with vpunch
    ta "I want you to hit me as hard as you can."
    l "What?"
    
    scene lounge37
    ta "Hit me as hard as you can."
    l "Why? I've never been in a fight... {w}and that's a good thing."
    ta "No, it is not. How much can you know about yourself if you've never been in a fight?"

    scene lounge36
    with dissolve
    ta "So, come on. Hit me before I lose my nerve."
    l "This is so stupid."

    scene lounge38
    with dissolve
    l "Okay, don’t complain if I hurt you."
    ta "I’m the one who’s gonna hurt you. Come on!"

    scene lounge39
    l "AAAAAAAAAAAAAAAAH!!!"

    scene lounge40
    with vpunch
    play audio "audio/simple-33.mp3"
    l "Oh..."
    ta "I love your determination, it's cute."
    ta "But you're so fucking slow."

    scene lounge41
    with hpunch
    ta "Gotcha!"
    ta "See? Speed is key."
    l "Holy shit! Stop!"
    ta "I'll stop if you surrender."
    label choix23:
        menu:
            "Surrender":
                $ choix23 = 1
                jump choice23_yes
            
            "Fight! Fight! Fight!":
                $ choix23 = 2
                jump choice23_no
    
    label choice23_yes:
        $ menu_flag = True
        scene lounge42
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene lounge43
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene lounge42
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene lounge43
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene lounge44
        with dissolve
        ta "Yeah, good girl..."
        ta "I like it when they know how to be docile when they need to be."

        scene lounge45
        with dissolve
        ish "Come on, Taylor..."
        ish "Don’t let her fall asleep; It would be a shame for her to miss what's coming..."
        ta "Okay, okay!"

        scene lounge46
        with fade
        ta "It was disappointing... I hope you have other {i}talents{/i}..."
        ta "Come back and sit."
        ish "Don't listen to her, you put up a good fight."

        scene lounge47
        with dissolve
        l "(This futa is fucking crazy...)"

        jump choice23_done
    
    label choice23_no:
        $ lenu_flag = False
        scene lounge41
        with dissolve
        l "Okay, okay, I'll give you my surrender!"
        ta "Good girl."

        scene loungec1
        with dissolve
        l "Here she is."
        l "You can even stick it up your ass and use it as a dildo."

        scene loungec2
        with dissolve
        ta "I’ve met bad girls like you in the army—arrogant recruits at first."
        ta "But I loved taming them."
        ta "In the end, not one flinched when I gave them an order."

        scene loungec3
        with dissolve
        l "(Think like Aida.)"
        l "(What would she do in a situation like this?)"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play sound "audio/suspens/dramatic-camera-zoom-6393.mp3" volume 2
        scene loungec4 with flashbulb
        a "...And you just have to push a little harder to break your attacker's arm."

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play sound "audio/suspens/dramatic-camera-zoom-6393.mp3" volume 2
        scene loungec5 with flashbulb
        l "(Yes, that’s it!)"
        l "(All I have to do is place my hand here and then… {w}one… {w}two…)"

        scene loungec6
        with vpunch
        l "THREE!"
        ta "Ah, f—k!… Ugh… How did she...?"
        l "Beg me, and I’ll let you go."
        ta "Ugh... I... beg...! No... nobody!"

        scene loungec7
        with dissolve
        ish "Haha! Are you okay, Taylor? Want me to call some backup?"
        ta "Ugh… f—k… you—ugh… Ishani!"
        ish "Damn, this kitten got some claw..."
        ish "Come on, Luna! Show her who's boss!"

        scene loungec8
        with vpunch
        l "Beg me, or I’ll break your arm!"
        ta "Okay, okay! Stop—ugh... please! I... beg you... let go of my arm!"
        l "Very good."

        scene loungec9
        with fade
        ta "Ugh… f—k… that hurt…"
        ish "Yes yes I can imagine...{w}Do you want to talk about it ? *laugh*"
        ta "Fuck you! Don't tell anyone about this!"

        scene loungec10
        with dissolve
        l "(I'll have to thank Aida for the lesson, she'd be proud of me.)"

        jump choice23_done
    
    label choice23_done:
    
    scene lounge48
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene lounge49
    with dissolve
    l "(It brings back memories.)"
    l "(Carissa nagged me endlessly about picking a physical activity, so I joined a pole dancing club just to piss her off.)"
    l "(Funny thing is, she didn’t even get mad.)"
    l "(Surprisingly, she loved it—she even insisted on coming to watch me at a few sessions.)"
    l "(What started as rebellion turned into something else. Somewhere between the spins and climbs, I found freedom.)"

    scene lounge50
    with dissolve
    ta "Does the pole catch your eye?"
    ta "Hey, I’ve got an idea! Why not give us a demonstration?"
    l "Um, I’m not sure..."
    ta "Come on! There’s an outfit right over there, behind the curtains..."

    scene lounge51
    with dissolve
    l "Oh, no need. I can just…"
    ta "I insist! Trust me, you’ll be much more comfortable."
    l "Ahem… okay."
    
    scene lounge52
    with dissolve
    ish "What do you have in mind?"

    scene lounge53
    with dissolve
    ta "I was going to hire a private dancer for the evening."
    ta "But since she’s here, I might as well have a little fun. Haha."

    scene lounge54
    with dissolve
    ish "Sometimes, you’re a real genius, Taylor. It’s always about sex with you—but I guess it works."
    ta "Thanks!"

    scene lounge55
    with dissolve
    ta "And with that outfit she’s got on, we’ll see soon enough if she’s as wild as I think."

    scene lounge56
    with swing
    l "She's got to be kidding me, I hope."

    scene lounge57
    with dissolve
    l "It’s even worse when I wear it. I know it’s meant for a stripper, but..."

    scene lounge58
    with dissolve
    l "I feel more like an escort than anything else."

    scene lounge59
    with dissolve
    l "But... I kind of like latex. I’d like to keep it, if I could."
    ta "Is everything okay in there?!"
    ta "You need a little help getting in? *chuckles*"

    scene lounge60
    with dissolve
    l "I'M COMING!"
    ta "Me too soon I hope hehe!"
    stop music fadeout 2
    ish "Shut up, don't go too far."

    scene lounge61
    with dissolve
    play music "music/nightclub/Money-Can_t-Buy-It.ogg" volume 0.2
    "{i}Luna suddenly appears, in all her glory and beauty.{/i}"

    scene lounge62
    with dissolve
    "{i}Like a black hole, time seems to freeze around her, and the neon lights blur and melt into the darkness of her latex garment.{/i}"

    scene lounge63
    with dissolve
    $ renpy.pause(delay=4, hard=False)

    scene lounge64
    with dissolve
    l "So... how do I look?"
    ish "Absolutely fantastic sweetheart!"
    ta "Shit, they should put a picture of you in the dictionary under 'sexy'—no words needed."

    scene lounge65
    with dissolve
    ta "{size=20}Isha I'll break... I want to fuck her right now!{/size}"
    ish "{size=20}be quiet.{/size}"
    ish "{size=20}You think this isn’t torture for me? My balls feel like they’re filling up by the second.{/size}"
    "{i}The music swelled, and Luna began to move.{/i}"

    scene lounge66
    with dissolve
    "{i}She grasped the pole with one hand, her body gliding effortlessly into a slow spin.{/i}"

    scene lounge67
    with dissolve
    "{i}Her movements were fluid, each twist and turn deliberate, as if she was crafting a story with her body.{/i}"

    scene lounge68
    with dissolve
    "{i}little by little, the poses get hotter and hotter...{/i}"

    scene lounge69
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene lounge70
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene lounge71
    with dissolve
    "{i}Luna takes it to the next level, effortlessly showcasing her wide range of pole dance techniques with a blend of power and elegance.{/i}"

    scene lounge72
    with dissolve
    ish "Damn... she’s good."
    ta "How the fuck is she that flexible?!"

    scene lounge73
    with dissolve
    "{i}She follows up with a series of poses, leaving no doubt about her mastery.{/i}"

    scene lounge74
    with dissolve
    "{i}Much to the delight of our two futa friends, who blink only when absolutely necessary...{/i}"
    "{i}... Afraid to miss even a second of the grandiose spectacle unfolding before them.{/i}"

    scene lounge75
    with dissolve
    l "Enjoying the show, ladies?"

    scene lounge76
    with dissolve
    ta "Oh, very much."
    "{i}She smirked, raising an eyebrow, her voice dripping with amusement and something darker.{/i}"

    scene lounge77
    with dissolve
    "{i}Luna rose to her feet, her final move a slow, deliberate twirl around the pole.{/i}"

    scene lounge78
    with dissolve
    stop music fadeout 4
    "{i}Ending with a pose that left her silhouette etched against the glow of the lights.{/i}"
    "{i}The room was silent for a beat, the tension electric.{/i}"

    scene lounge79
    with dissolve
    play music "music/nightclub/you_re-in-a-bathroom-at-a-2016-summer-party.ogg" fadein 2
    "{i}Until both futa rise to their feet simultaneously, giving Luna the standing ovation she undeniably deserves.{/i}"
    with hpunch
    ish "Luna, that was absolutely breathtaking!"
    ta "I don’t know whether to applaud or beg for an encore. Hell, maybe both!"
    ish "Seriously, I’ve never seen anything like that, not even in the best clubs in Dubai."
    ish "You’ve got talent!"

    scene lounge80
    with dissolve
    l "Thank you, ladies. I’m glad you enjoyed the show."
    ta "Whoa, whoa, whoa. Hold up—where do you think you’re going?"

    scene lounge81
    with dissolve
    l "Um… to change back into my own clothes?"
    ta "No need. You look fantastic in that."
    ta "{i}Glancing at Ishani with a smirk.{/i} What about you, Ishani? Does it bother you?"
    ish "Not at all."
    ta "See? Come on, sit back down with us."
    l "O-O-Ok."

    scene lounge82
    with dissolve
    ta "You were so hot."
    l "I know."
    ish "You know, darling; Taylor can be a bit rough around the edges, whereas I’m more of a soft touch."
    ish "We’re perfect opposites, which is probably why we get along so well."
    ish "You’ve got to take us both to fully enjoy the experience, so to speak. {i}as she said this last sentence, Ishani looked at Luna with a predatory smile.{/i}"

    scene lounge83
    with dissolve
    ta "Oh yes, when the two of us are in the same place at the same time, interesting things always seem to happen..."

    scene lounge84
    l "(My ass.)"
    l "(I'm sure they're talking about my ass.)"

    scene lounge85
    with dissolve
    ish "Say, Luna, how would you like to experience a pleasure that no girl your age would even dare to imagine?"
    l "Ahem... What kind of pleasure?"
    ish "Your body filled with both our cocks, your mind so clouded with pleasure that you'd forget even your own name."

    scene lounge86
    with dissolve
    ta "For an 18-year-old girl, a threesome with 2 experienced futa would be a more enriching experience than any sex education course..."
    ta "The two of us, taking turns to fuck you like the good little bitch you’ve shown us you are."

    scene lounge85
    with dissolve
    ish "But of course, only with your consent..."
    ish "There’s just one word you need to say. And that word... Is yes."

    scene lounge86
    with dissolve
    ta "So, Luna? Give us your answer quickly—you’ve kept us waiting long enough, you magnificent bitch."
    l "...{w}Yes."

    scene lounge85
    with dissolve
    ish "Good."
    "{i}Ishani places her hand on Luna’s chest, slowly guiding her to lean back.{/i}"
    "{i}With fluid grace, she slips off the sofa onto all fours, her eyes locked onto Luna’s.{/i}"

    scene lounge87
    with fade
    "{i}Moving with deliberate care, she gently spreads Luna’s legs, a teasing smile playing on her lips.{/i}"
    l "Oh!"
    ta "Lucky little girl... She doesn't do that for everyone, you know."
    ish "Like I said, I’m the good one."
    ish "I take good care of my toys."

    scene lounge88
    with dissolve
    ish "Let’s see what’s hiding underneath—I love unwrapping surprises like this..."

    scene lounge89
    with fade
    ish "Oh, all shaved and cute! What a beautiful pussy you have!"
    ish "You and I are going to get along just fine, my cock is already twitching with anticipation!"

    scene lounge90
    with dissolve
    ta "Bon appétit Ishani. {i}Itadakimasu!{/i}"

    scene lounge91
    with dissolve
    play sound "audio/lewd/solo_suck01.ogg" volume 0.5
    "{i}She eagerly embraces Luna's forbidden fruit.{/i}"
    "{i}Skillfully teasing the clitoris with the tip of her expert tongue.{/i}"

    scene lounge92
    with hpunch
    l "OoOoOoH YES!"
    "{i}An electric shock surges from Ishani's tongue to Luna's brain, coursing through her entire body in an instant.{/i}"

    scene lounge93
    with dissolve
    ish "Hmmm..."
    "{i}Ishani lifts her eyes to observe the girl's reactions, attentively noting which tongue movements elicit the most intense responses—the mark of a true lover.{/i}"

    scene lounge94
    with dissolve
    play sound "audio/lewd/fingering01.ogg" volume 0.5
    "{i}Unlike many others futa, Ishani’s attentiveness set her apart.{/i}"

    scene lounge95
    with dissolve
    "{i}In a world where futanari were often known for indulging in their own desires, she defied expectations.{/i}"

    scene lounge96
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge97
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge96
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge98
    with dissolve
    "{i}Her focus was unwavering, seeking not just her satisfaction but Luna’s every tremble and sigh.{/i}"

    scene lounge99
    with dissolve
    l "I-It's so good!"
    l "So fucking good! It's the first time someone’s gone down on me!!!"
    ta "Poor little thing."

    scene lounge100
    with dissolve
    ta "Hurry up and finish eating, Ishani! I can't take it anymore!"

    scene lounge101
    with dissolve
    "{i}She immediately complied, plunging her tongue into Luna's soaking wet pussy, skillfully curving it to stimulate her and reach her most sensitive sweet spot.{/i}"

    scene lounge102
    with vpunch
    play sound "audio/lewd/sample.ogg" volume 0.5
    l "*moan* A-AH YES! PUT YOUR TONGUE IN THERE! R-RIGHT THERE!"
    "{i}Luna loses control, overcome by pleasure, and grabs Ishani's head with both hands.{/i}"
    "{i}She forces the futa's tongue deeper into her pussy, unleashing a cascading wave of tremors that surge through her body, leaving her utterly breathless.{/i}"

    scene lounge103
    with dissolve
    ta "Damn, that was a powerful orgasm."
    ta "And all that with just a tongue—this is definitely promising..."

    scene lounge104
    with dissolve
    l "Phew... T-That was... absolutely spectacular..."
    ish "Yes, I do have that effect on people."

    scene lounge105
    with dissolve
    "{i}After finishing, Ishani's mouth is coated with Luna's juices—a clear mark of a job well done.{/i}"

    scene lounge106
    with dissolve
    ish "Ahhhh, so good! There's nothing better than the sweet nectar of exalted youth!"
    ish "You taste really good."
    ish "Now get on that table, will you?"

    scene lounge107
    with fadehold
    "{i}Luna obeys and kneels on the coffee table, looking like a sweet little mouse caught in a trap.{/i}"
    "{i}A mouse trapped in the bowl of two ravenous cats, ready to pounce at the slightest signal and devour the alluring little prey whole…{/i}"

    scene lounge108
    with dissolve
    ta "Hmm, perfect. You're just as obedient as you should be...{w} Such an impatient little rascal."
    ish "Do you want to see how we’re going to reward your good behavior? Go on, say it."
    l "I-I want to see..."
    ta "Good girl. Oh, you’re going to see it up close and personal—don’t you worry!"
    ish "Close your eyes and wait until we tell you to open them again."

    scene lounge109
    with dissolve
    "{i}Luna obeys instantly. She hears the sound of clothes hitting the floor—she knows exactly what that means.{/i}"
    "{i}A surge of anticipation and excitement ignites deep within her.{/i}"
    ish "You can open them now. Slowly."

    scene lounge110
    with fade
    $ renpy.pause(delay=100, hard=False)

    scene lounge111
    with fade
    "{i}First, she noticed their well-defined muscles and perfectly sculpted bodies—a reflection of their disciplined military backgrounds—radiating strength and dominance.{/i}"
    "{i}And then she saw—{/i}"

    scene lounge112
    with vpunch
    play audio "audio/clothesdrop.mp3" volume 3
    l "HOLY SHIT!"
    "{i}Yes Luna... I know.{/i}"
    "{i}She saw the cocks of the two magnificent futanari MILFs standind proudly just in front of her face.{/i}"
    ish "*Chuckle* I never get tired of that reaction."
    ta "These are the two sticks we use to punish naughty girls."
    l "It’s true... I’ve been a very naughty girl these past few days..."
    l "I need to be put back in line."

    scene lounge113
    with dissolve
    ish "Buddhism teaches that being honest with yourself is essential, as self-awareness is the first step toward enlightenment."
    ish "That’s good, Luna, but you won’t escape your... Punishment."
    l "Of course, ma’am. I’m ready to receive a very {i}thorough{/i} correction."
    ish "It’s also important for young people to be mindful of others... And to appreciate different cultures."

    scene lounge114
    with dissolve
    "{i}Ishani takes two deliberate steps forward, positioning her cock just inches from Luna's parted lips.{/i}"
    "{i}So close that the smell of that beautiful cock penetrates her nostrils and goes straight to her brain, causing her pussy to flood again.{/i}"
    "{i}It's a raw scent of... Sex.{/i}"
    ish "And what better way to start than with food?"
    ish "Tell me, Luna, do you like Indian cuisine?"
    l "Well... not really. I think it’s too spicy."
    ish "Lucky for you, my sauce is delicately sweet... But you’ll have to earn a taste first."
    ish "And since my tanks are {i}so{/i} full, it won’t take long—you lucky girl..."

    scene lounge115
    with dissolve
    ta "Hey! Why are you going first?"
    ta "You’ve already had your time with her, and I haven’t!"
    ta "My tanks are as full as yours! I want to go first!"

    scene lounge116
    with dissolve
    ish "I outrank you. Learn to respect your superiors and the hierarchy, Taylor."
    ta "Oh shit, you always do this to me."
    ta "{size=20}I'll get her ass for the DP.{/size}"
    ish "Now, Lun—"

    scene lounge117
    with hpunch
    ish "OH!"
    l "Mmm, so good..."
    l "I'm a cultured girl, Madam Ishani."
    l "For example, I'm particularly good with tongues..."

    scene lounge118
    with dissolve
    ish "Oh yes I see that..."
    ish "Put more saliva on that cock sweetheart, I love it when it shines."

    scene lounge119
    with dissolve
    ish "*moan* Yes, very good."
    ish "Lick all along the shaft with your little tongue."
    ish "It’s still not shiny enough... Keep going."

    scene lounge120
    with dissolve
    ish "Now that's a view I like..."
    ish "It's so cute, like a little girl excited to play with her favorite toy..."

    scene lounge121
    with dissolve
    l "Is it to your liking? "
    ish "Well, you forgot something."

    scene lounge122
    with dissolve
    ish "You have to take care of the two orbs too!"
    l "Oh!"
    l "Of course, forgive my clumsiness."

    scene lounge123
    with dissolve
    ish "Yes, good girl..."
    l "Gosh, your balls are so big..."
    ish "Because I have a lot little friends inside of it who can't wait to come out and say hello."

    scene lounge124
    with dissolve
    ish "And move... {w}Deep down...{w} In your..."
    ish "Little Throat!"

    scene lounge125
    with fade
    ish "You’ve done a great job, my good little pup."
    ish "When it slides right down your throat, you’ll be glad you prepared for it."

    scene lounge126
    with dissolve
    ish "Ah! So eager for my cock!"
    l "Hmmfmmloveit..."

    scene lounge127
    with dissolve
    play sound "audio/lewd/solo_suck01.ogg" volume 0.5
    $ renpy.pause(delay=1, hard=False)

    scene lounge128
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene lounge129
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene lounge128
    with dissolve
    ish "Oh, that’s definitely not the mouth of an inexperienced girl!"

    scene lounge129
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene lounge128
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene lounge127
    with dissolve
    ish "You have no idea how good it feels, Taylor."

    scene lounge130
    with dissolve
    ish "Oh!"
    ta "Stop {i}fucking{/i} taunting me!"

    scene lounge131
    with dissolve
    ish "Haha, you started all by yourself?"
    ta "Fuck you."
    ish "You’re intense—like a rutting bull impatiently waiting for its turn to breed the poor little cow. {i}*laugh*{/i}"

    scene lounge127
    with dissolve
    play sound "audio/lewd/solo_suck01.ogg" volume 0.5
    $ renpy.pause(delay=1, hard=False)

    scene lounge128
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene lounge129
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene lounge128
    with dissolve
    ish "Oh fuck! That's a real cocksucker right here!"

    scene lounge127
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene lounge128
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene lounge127
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene lounge128
    with hpunch
    ish "*moan* Oh shit I'm so close!"

    scene lounge132
    with dissolve
    "{i}Ishani’s need consumes her, her grip tightening as she takes the girl's head firmly.{/i}"

    scene lounge133
    with hpunch
    play sound "audio/coughgag.mp3"
    "{i}And begin to forcefully impale it onto her cock, again...{/i}"

    scene lounge132
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene lounge133
    with vpunch
    "{i}and again...{/i}"

    scene lounge132
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene lounge133
    with hpunch
    play sound "audio/coughgag.mp3"
    "{i}and again...{/i}"

    scene lounge134
    with dissolve
    "{i}Until...{/i}"
    ish "Ah!.. F-fuck... I'm gonna..."
    "{i}With a loud, primal grunt, her body tensing as she begins to unload.{/i}"
    
    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene lounge135 with flashbulb
    play audio "audio/lewd/orgasm05.ogg" volume 0.2
    "{i}the pressure of Ishani's ejaculation in Luna's little mouth is so overwhelming that even if you thought it impossible, semen is literally coming out of her nose.{/i}"
    "{i}She tries to moan, but her voice is muffled around the thickness pressing deep into her throat.{/i}"
    "{i}The sound comes out as a strained, desperate whimper, trembling with need and surrender.{/i}"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene lounge136 with flashbulb
    ish "S-shit!.. So FUCKING much!"

    scene lounge137
    with dissolve
    ta "Look at her! She love's it!.. What a good cumslut she is."

    scene lounge138
    with fade
    ish "Ah... Phew... Poor thing... I gave you quite a lot, didn’t I?"
    l "{i}*nods softly*{/i} Hmm hmmm..."
    ish "That’s what happens when I stay pent up for an entire week without release..."
    ish "I’m already... Quite generous under normal circumstances, but now?"
    ish "Your sweet mouth must be overflowing."
    ish "That’s a piece of my heritage you’re tasting... Something uniquely me."
    "{i}Her voice is low and teasing, laced with anticipation.{/i}"
    "{i}It’s clear she’s expecting something.{/i}"
    ish "Will you accept it?"
    ish "Take it in... Let your body savor every drop... Absorb it... So a part of me stays with you... Forever."

    scene lounge137
    with dissolve
    ta "Gosh Ishani this is so… Dirty."

    scene lounge138
    with dissolve
    "{i}As if Luna would turn down a good load of Futa's proteins... NEVER.{/i}"

    scene lounge139
    with dissolve
    "{i}But not just yet... First, she swirls her tongue slowly, savoring the impressive quantity of sperm, letting its warmth linger in her mouth.{/i}"

    scene lounge140
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene lounge139
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene lounge140
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene lounge139
    with dissolve
    l "(She was right... It’s not bitter at all. On the contrary, it’s creamy and sweet.)"

    scene lounge140
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene lounge139
    with dissolve
    "{i}Luna nearly spits it out, stifling a giggle as a ridiculous thought crosses her mind—imagine spreading this delicious mixture on her pancakes every morning.{/i}"

    scene lounge141
    with hpunch
    play sound "audio/gulp.mp3"
    "{i}She finally swallows.{/i}"
    "{i}Letting Ishani’s load glide down her throat with surprising ease, leaving a lingering, deliciously sweet trail that warms her from the inside.{/i}"

    scene lounge142
    with dissolve
    l "Ah!"
    l "I swallow every time, like every fucking woman should."
    ish "Amen to that. Damn Luna... That was great!"

    scene lounge143
    with dissolve
    ish "Didn’t I tell you my sauce was good?"
    ish "And the way you took your time to savor it... That really satisfied me."

    scene lounge144
    with dissolve
    "{i}Ishani leans over Luna, her expression softening even more.{/i}"
    "{i}With surprising tenderness, she wipes Luna's face, her touch gentle and affectionate—almost like a loving mother.{/i}"
    ish "Well, I made quite a mess of it, didn’t I?"
    "{i}Ishani chuckles softly, her fingers tracing Luna’s cheek with a mix of fondness and lingering desire.{/i}"

    scene lounge145
    with dissolve
    ish "Let me wipe my cum from your pretty face..."
    ish "Voilà! All beautiful again!"

    scene lounge146
    with vpunch
    play sound "audio/punch-7.mp3"
    ish "Hey!!"
    ta "Yeah, yeah... Very touching display of affection... But I need to fuck."

    scene lounge147
    with hpunch
    play sound "audio/punch-7.mp3"
    "{i}She places her imposing cock firmly against the girl's face, the sheer weight and size making its presence undeniable.{/i}"
    "{i}It’s even bigger than Ishani’s, it's a fat, girthy cock with bulging veins.{/i}"
    ta "See what you did?"
    ta "I’m not going to be gentle like her. Now open up. {i}she commands in a firm, no-nonsense tone.{/i}"
    
    scene lounge148
    with dissolve
    "{i}No sooner had Luna opened her mouth than the futa rammed her cock deep inside, gripping her head with both hands to hold her in place.{/i}"
    ta "Ah! Get ready, because from now on, you're nothing but an automatic lubricator for my cock!"

    scene lounge149
    with dissolve
    "{i}Every space in her throat is occupied by that massive dick, making every breath incredibly difficult.{/i}"
    "{i}Luna drums both of her clenched fists against the futa's muscular legs, but it’s no use.{/i}"

    scene lounge150
    with vpunch
    play sound "audio/clap.mp3"
    ta "I love that so fucking much..."

    scene lounge149
    with dissolve
    ta "to use the mouth and throat of a good obedient girl like you......"

    scene lounge150
    with hpunch
    play sound "audio/clap.mp3"
    l "Hmmpffff!!!"
    play sound "audio/grunt01.ogg"
    ta "*moan* S-stop resisting oh!.. Don't act like you don't like it, you little whore!"

    scene lounge149
    with dissolve
    ta "To receive it in your throat like a cheap fleshlight."

    scene lounge150
    with vpunch
    play sound "audio/clap.mp3"
    ta "Oh fuck I can feel your throat clench on my cock it feels so good!!!"
    play sound "audio/cough-cough-103526.mp3"
    ish "Yes, that's because she's suffocating!"

    scene lounge151
    with dissolve
    ish "Damn it, Taylor, take it easy! Don’t kill her! Look at her face..."
    ish "It's not Kabul here! We won’t be able to cover up any more of your little 'accidents'!"

    scene lounge152
    with dissolve
    "{i}It’s an understatement to say that Luna looks... Thoroughly tried and tested after this session.{/i}"
    "{i}Her eyes glisten with tears and saliva dripping uncontrollably from the corners of her mouth.{/i}"
    ta "Oh... ahem... come on, she seems... fine."
    l "Hmmfmlovit—"

    scene lounge153
    with dissolve
    ta "Can’t you see? She’s as good as new!"
    ta "She’s not made of sugar—she can handle it."
    ta "Isn’t that right, Luna? {i}A teasing smirk plays across her lips as she locks eyes with Luna, daring her to respond.{/i}"
    l "Don't worry, I'm stronger than I look. I’m fine, Ishani—thanks for asking."

    scene lounge154
    with dissolve
    ta "Oh my god but look at that ass and that slim waist!"

    scene lounge155
    with dissolve
    ta "The perfect holster for my big..."

    scene lounge154
    with dissolve
    ta "Fat..."

    scene lounge155
    with dissolve
    ta "Cock!"

    scene lounge154
    with dissolve
    l "(Hmm I can feel how hard it is between my buttocks... It makes me so horny for it!)"
    l "Why don't you show me the damage this thing can do?"

    scene lounge156
    with dissolve
    l "And by that I mean I want it..."

    scene lounge157
    with dissolve
    l "In..."

    scene lounge156
    with dissolve
    l "My..."

    scene lounge157
    with dissolve
    l "Ass."

    scene lounge158
    with dissolve
    "{i}Luna can feel the futa's heavy breathing on the back of her neck.{/i}"
    "{i}Taylor's eyes are wide open, her heart drumming in her chest sending gallons of blood to her cock which is quivering rhythmically between Luna's buttocks.{/i}"
    "{i}The girl's words had quite an effect...{/i}"
    ta "You're the best, I've fucked a lot of bitches, but you..."
    ta "You... You know exactly what to say to turn me on like crazy!"

    scene lounge159
    with dissolve
    ta "But can your cute little ass handle it?"
    l "Well..."

    scene lounge160
    with dissolve
    l "Only one way to find out..."
    ish "The girl’s got a sense of adventure—I like that."

    scene lounge161
    with dissolve
    l "By the way... {w}You're the first one in my ass."

    scene lounge162
    with dissolve
    ta "What an honor! I feel a bit like Neil Armstrong on the moon, hehe."
    with hpunch
    l "Oh shit! it's already stretching me crazy!"
    ta "But with a slight difference..."

    scene lounge163
    with dissolve
    "{i}She's slowly gaining ground in the girl's ass.{/i}"
    ta "It’s something other than a flag that I’m going to plant there."
    "{i}Suddenly, Taylor retracts her cock almost completely, stopping just long enough to let the tension build...{/i}"

    scene lounge162
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge161
    with dissolve
    "{i}... Before brutally reintroducing it all at once.{/i}"

    scene lounge164
    with vpunch
    play audio "audio/lewd/01-single-moan-v3.ogg" volume 0.5
    l "FUCKING HELL!"
    ta "Oh yes...Finally, you're mine!"

    scene lounge165
    with dissolve
    ta "So... how does it feel? Think you can handle it?"

    scene lounge166
    with dissolve
    l "I-It hurts but... Oh... In a g-good way!"

    scene lounge165
    with dissolve
    ta "haha I'm not surprised."

    scene lounge166
    with dissolve
    ta "When I'm done with you you'll be a little anal queen."

    scene lounge167
    with dissolve
    ta "I'm gonna fuck your ass so hard it's gonna take the shape of my dick."

    scene lounge164
    with vpunch
    play audio "audio/grunt01.ogg" volume 0.5
    l "*Moan* A-Ah, so brutal!"
    play audio "audio/lewd/sex_rough01.ogg" fadein 2 volume 0.3
    ta "Other futa who visit your pretty little hole in the future will know I left my mark there."

    scene lounge167
    with dissolve
    ta "Oh yes... And they’re gonna be grateful for the perfect ass I shaped for futa cocks!"

    $ slowdissolve = Dissolve(2.5)
    scene lounge168 with slowdissolve
    ish "(Hmm, she's really pounding her hard.)"
    ish "(It feels a bit taboo, but... Seeing a futa fucking a girl who could be her daughter's age...)"
    ish "(It's so damn hot!)"

    scene lounge169
    with dissolve
    play audio "audio/lewd/sex_rough01.ogg" fadein 1 volume 0.3
    "{i}At that exact moment, a waitress unexpectedly appears, a tray in hand.{/i}"
    "???" "Sorry to bother you, but would you like some more champagne?"

    scene lounge170
    with hpunch
    "???" "Nooooo waaayyyyyy!!!"
    "???" "OH MY GOD, THE POOR GIRL!"

    scene lounge171
    with fade
    "{i}Poor girl, poor girl... It’s true, the sight that greets her when she enters the room is certainly impressive.{/i}"
    "{i}It's a truly brutal, almost animal mating, with both bodies glistening with sweat.{/i}"

    scene lounge172
    with dissolve
    play audio "audio/lewd/sex_rough01.ogg" fadein 1 volume 0.3
    "{i}That ass may be inexperienced, but Taylor doesn't care.{/i}"

    scene lounge173
    with vpunch
    "{i}She pushes the girl and her body to their physical limits, stretching her ass to its fullest extent.{/i}"
    "{i}Luna's buttocks tremble under the force of the unleashed futa's strikes.{/i}"

    scene lounge170
    with dissolve
    "{i}It’s enough to leave you speechless...{/i}"

    scene lounge174
    with dissolve
    ish "No thank you, we already have a {i}refreshment.{/i}"

    scene lounge175
    with dissolve
    ish "But... Mmmmh."
    ish "There might be room for a little more... If you'd like."

    scene lounge176
    with dissolve
    "{i}Her gaze lingering on the waitress's full breasts, a playful hunger in her eyes.{/i}"
    ish "Two big, juicy olives, just how I like them... Enough to make a delicious Martini..."

    scene lounge177
    with dissolve
    "???" "Sorry, but I’m taken... My boyfriend is bartending here, and..."

    scene lounge178
    with dissolve
    ish "He can come too... The more, the merrier!"

    scene lounge179
    with dissolve
    ish "I love that cute little tail you’ve got there."
    ish "I won’t ask how you keep it in place, hehe."

    scene lounge180
    with dissolve
    ish "How do you like mine? Don't be shy."
    ish "Is it bigger than your boyfriend's...?"

    scene lounge181
    with dissolve
    "???" "Oh, well...{w} A little bigger... {w}{size=20}no, a lot bigger...{/size} {w}hmmmm..."

    scene lounge182
    with hpunch
    "???" "No, no, no, no! I’ll let you get back to what you were doing... Have fun!"
    
    scene lounge183
    with fade
    play audio "audio/lewd/sex_rough02.ogg" fadein 1 volume 0.3
    "{i}Taylor and Luna stayed completely focused on their passionate fucking, never even noticing the intruder the entire time.{/i}"
    
    scene lounge171
    with dissolve
    "{i}It’s a full embrace — they’ve become one, united by the sacred bond of futa cock.{/i}"

    scene lounge184
    with dissolve
    ta "Who claimed that ass first Luna! Tell me!"
    l "You!"

    scene lounge172
    with dissolve
    play audio "audio/lewd/sex_rough02.ogg" fadein 1 volume 0.3
    ta "LOUDER!!"

    scene lounge173
    with vpunch
    l "*moan* O-O-OH... F-Fuck!!!"

    scene lounge185
    with dissolve
    l "TAYLOR WAS THE FIRST TO CLAIM ME THERE—MY ASS BELONGS TO HER!!"
    ta "Now I’m going to repaint the interior of my new property!"

    scene lounge172
    with dissolve
    ta "What about a good creamy white? The perfect color for a perfect bitch!"

    scene lounge173
    with vpunch
    ta "*moan* Oh fuck! Oh FUCK! O-OOH FUUUUUUUCK!!!"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene lounge187 with flashbulb
    play audio "audio/lewd/deep_voice01.ogg" fadein 1 volume 0.5
    "{i}Suddenly, Taylor's cock quivered violently, releasing a powerful, pulsing ejaculation.{/i}"
    l "*moan* Oh fuck... Yess... Fill me up!"
    
    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene lounge187 with flashbulb
    "{i}The pressure is so intense that Luna can feel every jet of hot semen pulsating deep inside her ass.{/i}"
    "{i}Her body instinctively contracting with pleasure around the futa's throbbing cock.{/i}"
    ta "A-AH WHAT A BITCH TO SQUEEZE MY DICK LIKE THAT!"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene lounge187 with flashbulb

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene lounge187 with flashbulb
    ta "WANT SOME MORE? FINE, TAKE IT!!"
    "{i}Driven by powerful futanari instincts, Taylor grinds against Luna’s body, desperately trying to breed her.{/i}"

    scene lounge188
    with fade
    "{i}After what feels like an eternity, the orgasm finally begins to subside, the jets growing weaker with each passing moment.{/i}"
    "{i}The futa slowly pulls her cock from Luna's ass, the tight embrace of her body resisting every inch of the withdrawal.{/i}"
    ta "Fuck, your little ass is so tight, it just doesn't want to let go of my dick!"

    scene lounge189
    with dissolve
    "{i}Her ass is completely filled, overflowing with a thick, impressive load of cum.{/i}"
    ta "Oh yes... That’s a perfect fit."
    ta "Saw that, Ishani? This is my work.{i} She says with a proud, satisfied tone.{/i}"
    "{i}Streams of Taylor's massive load spill from Luna's ass, dripping heavily onto the floor in a thick, wet mess.{/i}"
    ta "If your parents ask why you're limping tonight, just tell them you were hit by something... Big. Hehe."

    scene lounge190
    play sound "audio/slap.mp3"
    with hpunch
    ta "I declare you 'Taylored'!"
    l "HEY!!! FUC—"

    scene lounge191
    with fadehold
    play audio "audio/falling-259680.mp3" volume 2
    ish "Oh my god, Taylor! Did you really have to be so rough?! She’s a total wreck!"
    ta "I don’t see the problem... She loved it, I’m telling you!"

    scene lounge193
    with dissolve
    l "{size=20}Mmm...more... still such a baaadd giiirl... mmmh…{/size}"
    ta "See?! Hehe, this girl’s incredible—a true succubus who lives for futa cum."

    scene lounge192
    with dissolve
    "{i}Meanwhile, thick streams of sperm continue to spill from her ass, pooling into an ever-growing puddle that slowly drips onto the floor...{/i}"
    ish "Shit, you didn't miss it—looks like an asteroid crashed right in the middle!"
    ta "Haha, yes! Hit right in the ass by the 'Taylorode-69' asteroid!"
    ta "Anyway, she's all yours now."
    ta "I’m gonna take a break to recover and refill my balls before the grand finale. Have fun!"

    scene lounge194
    with fadehold
    "{i}The Indian futa gently helps Luna turn around with soft, delicate gestures, taking great care to comfort and spare her after the intense ordeal.{/i}"
    ish "Poor little thing... It’s okay, don’t worry. Just lie down on the table gently, and let me take care of you."

    scene lounge195
    with dissolve
    ish "I am gentle; my faith forbids me even to kill a mosquito."
    l "But... You were in the army...?"
    ish "Terrorists don’t count, sweetheart."
    ish "There are things that even karma won’t forgive."

    scene lounge196
    with dissolve
    "{i}Ishani slowly trails her tongue across Luna's soft belly, leaving a warm, tingling path as Luna arches her back in bliss.{/i}"
    ish "Mmm... delicious..."
    l "Oh... Hnnn, yes..."
    l "(My whole body feels like one giant erogenous zone... How does she make me feel this way?)"

    scene lounge197
    with dissolve
    "{i}Luna's legs tighten firmly around Ishani's waist, pulling her closer, their bodies entwining in heated desire.{/i}"
    ish "Ah... I can feel your whole body embracing me."
    ish "I love it... Surrender yourself completely, Luna."

    scene lounge198
    with dissolve
    l "*moan* Oh..."
    ish "You want me... And I want you... There’s no need to hold back."

    $ slowdissolve = Dissolve(2.5)
    scene lounge199 with slowdissolve
    ish "Look, Luna... See how deep it’s going to go inside you."
    ish "I’m going to drive into your belly and wring out every last drop of pleasure your pussy can give."

    scene lounge200
    with dissolve
    ish "Woah... That’s pretty unusual."

    scene lounge201
    with dissolve
    l "Hmm what?"

    scene lounge200
    with dissolve
    ish "Most girls seem a bit nervous beforehand..."
    ish "But you..."

    scene lounge201
    with dissolve
    l "Me?"

    scene lounge200
    with dissolve
    ish "You look so... eager... Like you’ve been craving this."
    l "I learned the hard way during my first time... And I loved every second of it."

    scene lounge202
    with dissolve
    "{i}She smirks mischievously, a spark of heated memory flashing in her eyes.{/i}"
    l "Thank you, Mrs. Andrews, for introducing me to great literature... and—"

    scene lounge203
    with dissolve
    "{i}Her voice drops into a sultry whisper.{/i}"
    l "...The pleasure of being utterly ravaged by a huge futa cock!"

    scene lounge204
    with dissolve
    ish "God, you’re such a little bitch already... No offense."
    l "None taken... As long as you can handle me."
    
    scene lounge205
    with dissolve
    "{i}She smirks, her voice dropping to a husky whisper.{/i}"
    ish "You better be careful... Hearing something like that can drive a futa absolutely wild."
    
    scene lounge206
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge207
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge206
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge207
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge203
    with vpunch
    l "Hmmf! {i}She bites her lip, struggling to stifle a moan.{/i}"
    ish "Oh... You like it when I play with your little clit, don’t you?"
    
    scene lounge208
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge209
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge208
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge210
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge208
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge207
    with vpunch
    l "*moan* A-Ah!"
    ish "The other futas don’t know what they’re missing by neglecting such a powerful tool."
    
    scene lounge206
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge207
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge206
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge211
    with dissolve
    ish "Boypussies are easy—you just have to pound them hard enough, and they’re soaring straight into the clouds."

    scene lounge208
    with dissolve
    ish "But with women... Now that’s a challenge I truly enjoy."

    scene lounge210
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)
    
    scene lounge208
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge210
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge212
    with dissolve
    l "(Shit, I feel... No way!)"

    scene lounge211
    with dissolve
    ish "Playing with it until your partner is entirely at your mercy..."

    scene lounge208
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge209
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge208
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge211
    with dissolve
    ish "Feeling your juices coating my cock before I’ve even entered your sanctuary is pure bliss..."

    scene lounge212
    with dissolve
    l "(HOLY SHIT! HOLY SHIT! HOLY SHIT! HOLY SHIT! HOLY SHIT!)"

    scene lounge206
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge207
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge206
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge207
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge213
    with hpunch
    play audio "audio/lewd/01-single-moan-v3.ogg" volume 0.5
    l "*moan* I'M COOOOOOOMING!!!"

    scene lounge214
    with vpunch
    l "AAAAAAAAAAAAAAAH!!"
    ish "It's okay, Luna, let it out."

    scene lounge213
    with dissolve
    l "(I can't believe it...)"

    scene lounge215
    with dissolve
    ish "Now, that’s real control..."

    scene lounge216
    with dissolve
    "{i}As if it were the signal she’d been waiting for... She began to slide the glans of her cock into Luna's wet pussy.{/i}"
    ish "Ah! Those two lips feel so good..."

    scene lounge217
    with hpunch
    play audio "audio/moan01.ogg" volume 0.5
    l "Oh!"
    ish "Alright, Luna, this is the girthiest part."
    ish "I'll give you a second to get used to it before we continue."

    scene lounge218
    with dissolve
    ish "God, teenage pussy are so tight!"
    ish "Are you in high school?"

    scene lounge203
    with dissolve
    l "Y-Yes... Last year... Mmmh..."
    ish "That's very good, These are the years to explore and have fun."

    scene lounge217
    with dissolve
    ish "I'll help you."
    ish "Break is over."

    scene lounge219
    with dissolve
    "{i}The uncomfortable pressure Luna felt a few seconds ago has disappeared.{/i}"
    "{i}Ishani keeps forcing her prick inside until…{/i}"

    scene lounge220
    with vpunch
    play audio "audio/slap.mp3" volume 0.5
    "{i}... She bottoms out.{/i}"
    ish "There it is."
    ish "Balls deep."
    l "F-fuck you're already hitting my womb!"
    ish "Oh yes I can feel it with the top of my cock... This is hot..."

    scene lounge221
    with dissolve
    ish "Look, it went inside you this far."
    ish "I can feel it."

    scene lounge220
    with dissolve
    play audio "audio/lewd/sex01.ogg" volume 0.2
    "{i}She then starts moving back and forth with short strokes.{/i}"

    scene lounge222
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge220
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge222
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge223
    with dissolve
    "{i}A look of complete ecstasy settles over Luna's face.{/i}"
    ish "*moan* Oh fuck yes, that is some good pussy."

    scene lounge224
    with dissolve
    "{i}Every mouvement of her dick inside Luna makes her squirm.{/i}"

    scene lounge225
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge224
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge225
    with dissolve
    "{i}Ishani's dick isn't the biggest, but the way it subtly shifts angles while she thrusts sends the girl to heaven.{/i}"

    scene lounge222
    with vpunch
    play audio "audio/lewd/sex01.ogg" volume 0.2
    l "Yes right here! Just right here Ahh!"
    
    scene lounge225
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge224
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge225
    with dissolve
    ish "I love watching your boobs sway while I fuck you... It’s so mesmerizing."

    scene lounge226
    with dissolve
    ta "The Senator would love her—she's exactly the type of girl she has a soft spot for."

    scene lounge224
    with dissolve
    ta "And with a body like that... She’s the icing on the cake."

    scene lounge225
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge224
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    $ slowdissolve = Dissolve(2.5)
    scene lounge227 with slowdissolve
    ta "(She has a thing for fucking idealistic interns at campaign HQ—hell, she even got one pregnant a few months ago...)"
    ta "(It cost a small fortune to cover it up, and it's a damn good thing we've got her on our side. If the opposition caught wind of it...)"

    $ slowdissolve = Dissolve(2.5)
    scene lounge228 with slowdissolve
    ish "Mmm... I love it when you look at me like that..."
    l "Like this?"
    "{i}Her eyes sparkle with longing as she bites her lip.{/i}"

    scene lounge229
    with dissolve
    l "Please, Ishani... Give me your cock..."

    scene lounge230
    with dissolve
    l "Pretty Please..."
    ish "{size=20}Oh my god!{/size}"

    scene lounge231
    with dissolve
    l "Pretty Pretty Please... Please!"
    ish "Damn, you're driving me crazy!"

    scene lounge232
    with dissolve
    play audio "audio/lewd/sample.ogg" volume 0.5
    "{i}She leans into Luna, which pushes her cock even deeper inside her, eliciting a particularly passionate moan from the girl.{/i}"
    ish "I want you to listen carefully to what I’m about to tell you."
    l "Yes? W-What is it?"

    scene lounge233
    with dissolve
    ish "I want to cum inside you."
    l "Ah... No, sorry, that won't be possible... Not in my pussy..."

    scene lounge234
    with dissolve
    ish "Oh, come on, you’re dripping with excitement at the thought of being bred by my cock."

    scene lounge235
    with dissolve
    play audio "audio/lewd/sex01.ogg" volume 0.2
    ish "Be honest."
    l "(Hmm... Shit, my heart's pounding like crazy!)"
    
    scene lounge234
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge235
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge236
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge235
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge234
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge235
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge236
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge235
    with dissolve
    ish "My balls are full again."

    scene lounge236
    with dissolve
    ish "Good..."

    scene lounge235
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge234
    with dissolve
    ish "Thick..."

    scene lounge235
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge234
    with dissolve
    ish "Futa..."

    scene lounge236
    with vpunch
    play sound "audio/slap.mp3"
    ish "SPERM!!"
    stop sound
    l "Oh my god! Oh my god! Oh my god! It’s—"

    scene lounge237
    with hpunch
    play audio "audio/lewd/01-single-moan-v3.ogg" volume 0.3
    l "COOOOOOOOOOMING!!!!!!"
    "{i}She let out a powerful squirt, drenching Ishani's cock, the table, and the floor as it sprayed from her.{/i}"
    ish "My God! Is the tide coming in, or what? I’m up to my balls in water!"
    
    scene lounge238
    with dissolve
    ish "Little minx, you let yourself cum while you keep me from doing the same, huh? Hehe."
    ish "So can I come inside your little pussy?"
    
    scene lounge235
    with dissolve
    "{i}She punctuates each word by fucking Luna with short, deliberate strokes.{/i}"

    scene lounge236
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge235
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge236
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge235
    with dissolve
    ish "You can take a morning-after pill for peace of mind..."

    scene lounge234
    with dissolve
    ish "Or..."

    scene lounge235
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge236
    with dissolve
    ish "... You could carry my child and become my little wife."

    scene lounge235
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge236
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge235
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge236
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge235
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge234
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge235
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge236
    with dissolve
    "{i}Her tone is hard to read—was she serious, or was this just another round of her filthy,over-the-top dirty talk?{/i}"

    scene lounge239
    with dissolve
    label choix24:
        menu:
            "Go ahead, cum inside. After all, the pill works 99 times out of 100. (Save your game here!)":
                $ choix24 = 1
                jump choice24_yes
            
            "On my face.":
                $ choix24 = 2
                jump choice24_no
    
    label choice24_yes:
        $ menu_flag = True
        scene lounge239
        l "Breed me... Creampie me... Fill me with every single futa swimmer of yours."
        l "Make a mess in my womb, give me everything you've got!"

        scene lounge240
        with dissolve
        ish "Y-You naughty... Ahhh!!! Oh God, I-I’m cumming!!! Aaaahh!!!"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene lounge241 with flashbulb
        play audio "audio/lewd/orgasm01.ogg" volume 0.4

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene lounge241 with flashbulb
        $ renpy.pause(delay=0.5, hard=False)

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene lounge241 with flashbulb
        ish "Fuuuuuuuuuuuuck! Take it!!!"
        l "Oh God, I-I’m cumming too! Don’t stop!!!"
        l "(Unbelievable... She’s cumming so hard, it’s splattering the entire back of my womb!)"
        
        scene lounge242
        with dissolve
        ish "Yes, open yourself up just like that..."
        ish "Hmm, let me plant my little seed in this oh-so-fertile soil."

        scene black
        with fade
        ish "Do me a favor and spread your legs wide open, let me see the result."

        scene lounge243
        with fade
        ish "This is one hell of a creampie... More than enough to get you pregnant easily."
        ish "You’re stuffed fuller than a Thanksgiving turkey."
        ish "So, are you happy with the milky, delicious, creamy treat I gave you?"
        l "Y-Yes... Thank you so much for fucking me this good..."
        ish "Oh, you’re more than welcome."

        scene lounge244
        with dissolve
        ish "Such a good girl."
        ish "But don’t think this is over, because now comes the grand finale."

        scene lounge245
        with dissolve
        ta "Hehehe..."

        scene lounge246
        with dissolve
        l "What?.."
        
        jump choice24_done
    
    label choice24_no:
        $ menu_flag = False
        scene lounge239
        l "No, sorry, I can't risk it."
        l "... But you can come all over my face if you want."

        scene black
        with dissolve
        ish "I understand, it's okay."

        scene loungec1-1
        with hpunch
        l "Ooof!!"
        ish "Ah! Hold your breath because I'm going to bury you under gallons of cum."
        ta "And I'm supposed to be the bully..."

        scene loungec1-2
        with dissolve
        l "That’s quite a promise—you’d better not disappoint me."
        l "Grace my fucking face with every single drop of your cum."

        scene loungec1-3
        with dissolve
        ish "Y-You naughty... Ahhh!!! Oh God!!!"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play audio "audio/lewd/orgasm05.ogg" volume 0.2
        scene loungec1-4 with flashbulb

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene loungec1-4 with flashbulb
        $ renpy.pause(delay=0.5, hard=False)

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene loungec1-4 with flashbulb
        ish "Aaaahh!!! F-fuuck!!"
        "{i}It might be the second time.{/i}"
        "{i}But she still releases thick, powerful jets of semen—like a dam breaking, unleashing a torrent of hot, concentrated futa cum all over the girl’s face.{/i}"
        "{i}Luna watches in delight, utterly captivated by the spectacle!{/i}"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play audio "audio/splattt-6295.mp3" volume 0.5
        scene loungec1-5 with flashbulb
        l "Give it to me all of it!"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene loungec1-6 with flashbulb
        play audio "audio/splattt-6295.mp3" volume 0.5
        ish "A-Ah! I can’t stop..."
        l "Not a single drop left!!"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene loungec1-7 with flashbulb
        l "AGAIN! Bury me under all the futa sperm you’re capable of!"
        l "Cover me completely!"

        scene loungec1-8
        with fadehold
        ish "Oh my... {i}*chuckle*{/i}"
        ish "How are you holding up?"
        ish "Need a snorkel to breathe through?"

        scene loungec1-9
        with hpunch
        l "More like a damn oxygen tank!"
        l "Did you see all that cum?! This is insane!"
        l "Seriously, how can your balls even hold that much in the first place?"

        scene loungec1-8
        with dissolve
        ish "Don’t think this is over, because now comes the grand finale."

        scene lounge245
        with dissolve
        ta "Hehehe..."

        scene loungec1-10
        with dissolve
        l "What?.."
        

        jump choice24_done
    
    label choice24_done:

    $ slowdissolve = Dissolve(2.5)
    scene lounge247 with slowdissolve
    l "(Shit... This is gonna hurt.)"

    scene lounge249
    with dissolve
    ta "God, look at that... It makes me want to join you in her pussy and fuck her together."
    ish "Haha, no, Taylor."
    ish "Two dicks in the same pussy? That’s still too early for her. Forget it."
    ta "Is it good?"

    scene lounge250
    with dissolve
    ish "Yeah, I’m all set."
    ish "Now it’s your turn."

    scene lounge248
    with dissolve
    l "I-I’m not so sure anymore... {w}Maybe we should stop."
    ta "It's okay! You're young, you can do it!"
    ish "Courage, it'll be a great experience!"

    scene lounge251
    with dissolve
    ta "You’ll have to adjust a bit, but you’re not going to say no to twice the pleasure."
    ta "Isha’s already in your pussy—we’re halfway there!"

    scene lounge252
    with dissolve
    ta "{size=20}Let's hope her holes are elastic enough, otherwise...{/size}"
    l "What did you say?!"
    ish "Nothing! It's going to be fine!"
    ish "Don't worry, she's trying to scare you, it almost never happens."
    l "ALMOST?!"

    scene lounge253
    with dissolve
    ta "Alright, make a little room for me!"

    scene lounge255
    with hpunch
    l "I-It’s... Wait a minute, wait a minute. Ahh!"
    ish "Oh come on Luna, enough crying, you're a big girl."
    ta "Oh shit... I can’t get enough of her ass."

    scene lounge253
    with dissolve
    ta "Haha, our dicks are neighbors, Isha! I can feel yours hitting the wall."

    scene lounge254
    with vpunch
    play audio "audio/simple-33.mp3"
    ta "I’ll knock back!"
    l "Ouch! F-F-Fuckkkkk!"

    scene lounge256
    with dissolve
    l "(They’re both inside me.)"
    l "(Damn, it feels like I’m being fucked by a truck!)"

    scene lounge253
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    image bg_daz3 = Movie(play="0001.webm", loop=True)
    label enter1:
        scene bg_daz3
        with dissolve
        ta "Ah... See? It goes in very easily."
        ish "Slowly, very slowly..."
        ta "You're getting fucked by two Futa cocks at once, Luna..."
        ish "That's quite an achievement, congratulations!"
        ta "What a good girl!"
        ta "But the tough part is just starting."
        jump enter1_done

    label enter1_done:

    scene lounge257
    with dissolve
    ish "Alright, let’s move in rhythm—like a military march!"

    scene lounge258
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge259
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge260
    with dissolve
    ta "It squeezes my cock like the perfect glove..."

    scene lounge259
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge258
    with dissolve
    ta "Are you sure you don’t want a little taste, Isha?"

    scene lounge259
    with dissolve
    $ renpy.pause(delay=0.3, hard=False)

    scene lounge258
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge259
    with dissolve
    ta "You’re seriously missing out!"

    scene lounge261
    with dissolve
    ish "I’m not into anal."
    ish "I prefer the hole that’s made for that."

    scene lounge262
    with dissolve
    ish "And God knows, Luna, you’ve got a high-quality baby tunnel..."

    scene lounge258
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge259
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge260
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge259
    with dissolve
    ish "It would make the perfect baby Futa factory!"

    scene lounge258
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene lounge259
    with dissolve
    ish "But the holes you’re pounding now?"

    scene lounge258
    with dissolve
    ish "Let’s just say what comes out of there isn’t heading to kindergarten... haha!"

    scene lounge263
    with vpunch
    ta "Ugh, Isha, stop saying that!"
    ta "If you think you can gross me out to keep her all to yourself, you’re dead wrong!"

    scene lounge264
    with dissolve
    ish "How are you holding up, Luna?"

    scene lounge265
    with dissolve
    l "It stretches my ass and pussy a bit, but overall, it feels good!"
    ta "Well, in that case..."

    scene lounge258
    with dissolve
    play audio "audio/lewd/sex_rough01.ogg" volume 0.2
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge259
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge260
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge259
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge258
    with dissolve
    "{i}The two futas quickly increased their tempo.{/i}"

    scene lounge259
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge260
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge259
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge258
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge259
    with dissolve
    "{i}Creating an orchestra of loud, meaty smacks echoing throughout the lounge.{/i}"

    scene lounge258
    with dissolve
    play audio "audio/lewd/sex_rough01.ogg" volume 0.2
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge259
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge260
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge266
    with dissolve
    l "(Shit, this is unbelievable!)"
    l "(There’s not a moment when I’m not filled with a dick!!!)"

    scene lounge268
    with dissolve
    play audio "audio/lewd/sex_rough01.ogg" volume 0.1
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge269
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge270
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge269
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge268
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge269
    with dissolve
    "{i}But the rhythm soon spirals out of control, favoring one of the two futa... who can’t resist chasing her own orgasm.{/i}"

    scene lounge270
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge269
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge268
    with dissolve
    ish "Hey, slow down a bit!"

    scene lounge269
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge270
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge269
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge268
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene lounge271
    with hpunch
    ish "You’re making two thrusts for every one of mine—you don’t have to fuck her twice as much as I do!"
    ta "Sorry but the Futa Code of Honor doesn’t apply with a slut this sexy!"

    scene lounge272
    with dissolve
    ta "And anyway, it’s more of a guideline than a strict rule."
    ish "You’re lucky I’m about to cum!"
    ta "Me too!"

    scene lounge273
    with vpunch
    ta "Hey, I’ve got an idea—what if we moved her there and came all over her?"
    ta "Like one of those bukkake scenes on FutaHub!"
    ish "I like this idea, let's do it!"

    $ slowdissolve = Dissolve(1.5)
    scene lounge274 with slowdissolve
    ish "What a well-behaved little girl…"
    ta "Yes, if the whole new generation is like her, then the future looks bright…"

    scene lounge275
    with dissolve
    ta "I mean look at her!"
    ish "She's so committed to her task that it's heartwarming."

    scene lounge276
    with dissolve
    ta "Do you think she'd like it?"
    ish "What?..Oh...The Platoon special baptism? You bet she would."

    scene lounge275
    with dissolve
    l "What are you talking about? What's the platoon's special baptism?"

    scene lounge277
    with dissolve
    ta "A tradition in the army that every new Futa joining the pack has to follow."
    ish "Imagine yourself kneeling in a tent, with 50 Futa lined up in front of you."

    scene lounge278
    with dissolve
    ta "Each of them stroking their rock-hard cocks after weeks of forced abstinence."
    ish "Their balls swollen to the size of a bull’s, brimming with pent-up sperm."

    scene lounge280
    with dissolve
    l "Yeah, I can easely imagine myself... Please continue..!"

    scene lounge279
    with dissolve
    ish "You kneel there, knowing what's about to happen."
    ish "Each Futa steps forward, one by one, claiming their turn, releasing everything they’ve been saving for weeks all over you."

    scene lounge274
    with dissolve
    ta "And you have to keep your mouth open the whole time, which isn’t easy when it can last several hours..."
    l "Hours? Seriously? How do you even endure that?"
    ta "You're not alone."
    ta "Everyone who’s finished covering you cheers you on afterward—it’s as much a bonding experience as it is an ordeal."

    scene lounge281
    with dissolve
    ish "But the fact that Taylor cheated by sneaking back in line several times while wearing a helmet didn’t help…"
    ta "Ah! Forgive me for being creative and resourceful, oh Priestess Ishani!"

    scene lounge279
    with dissolve
    ish "Only the most committed make it through the entire line."
    ish "A little faster, sweetie, I can feel it coming..."

    scene lounge280
    with dissolve
    l "And what happens if someone doesn’t make it?"
    ta "Well, let’s just say... They don’t earn the full respect of the pack."

    scene lounge277
    with dissolve
    ish "When it’s over, it’s as if an entire beam of white paint had fallen on the poor recruit..."
    ta "Leaving her literally pinned to the ground by the weight of the thick sperm covering her."

    scene lounge278
    with dissolve
    ish "But I have a feeling you wouldn’t have that problem, Luna."

    scene lounge282
    with dissolve
    l "Holy... You almost make me want to enlist..."
    ish "Heh, I guess there’s only one way to find out, right?"
    ta "We'll give you a little taste of what it's like!"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play audio "audio/lewd/orgasm05.ogg" volume 0.2
    scene lounge283 with flashbulb
    ish "Ahh—haaah! Nghh—!"
    "{i}Perfectly synchronized, the two futa release their first jets of thick semen onto Luna.{/i}"
    l "(Oh boy...)"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene lounge284 with flashbulb

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene lounge284 with flashbulb
    $ renpy.pause(delay=0.5, hard=False)

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene lounge284 with flashbulb
    ta "Oh fuck!... Yes!"
    ish "Control your jet, damn it, Taylor! You almost came on me!"
    ta "Hehe!"

    scene lounge285
    with dissolve
    "{i}Luna is in a trance, trying to catch the jets of semen with her tongue, like a carnival game. {/i}"
    ish "Just look at her! Ahhhhh!"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    scene lounge286 with flashbulb
    l "Yeeeeeeeeeeeeeeees!!! *moan*"
    ta "What?! Wait—you just got wet from being cummed on!"
    with vpunch
    ta "What a good little Futa cum whore you are!"

    scene lounge287
    with dissolve
    "{i}A veritable torrent of cum rains down on her—not just her face.{/i}"

    scene lounge288
    with dissolve
    "{i}But her chest...{/i}"

    scene lounge289
    with dissolve
    "{i}Hair...{/i}"

    scene lounge290
    with dissolve
    "{i}Hands as well...{/i}"

    scene lounge291
    with dissolve
    "{i}She even got cum in her eyes!{/i}"

    scene black
    with dissolve
    "{i}After a few more frantic ejaculations, things finally begin to settle... at last.{/i}"

    scene lounge292
    with dissolve
    ish "Oh fuck, I’m completely empty..."
    ta "Me too...{w} Shit, my balls hurt... She really pushed me over the edge."

    scene lounge293
    with fade
    ish "She doesn't really look like a well-behaved little girl anymore does she?"
    ta "Haha. More like a complete slut."

    scene lounge294
    with dissolve
    "{i}Luna still hasn’t come down from that endorphin rush.{/i}"
    "{i}Her little tongue wagging frantically as she tries to catch as much of the creamy Futa cum in her mouth as possible.{/i}"

    scene lounge296
    with dissolve
    ta "The perfect care mask for such a dirty slut, don't worry, it's good for the skin *laugh*"
    ish "You took it like a champ, you're one of us now Luna."
    l "{size=22}Mmmh... Yeah, hurrah!{/size}"
    
    scene lounge293
    with dissolve
    ta "And all this with just two Futa... Imagine with fifty. *chuckle*"
    ish "Phew..."

    scene lounge295
    with dissolve
    ish "Pizza?"
    ta "Yeah! I really need my strength back after producing so much cum." 

    scene lounge297
    with fadehold
    ish "You can finish the rest of the champagne if you like!"
    ta "Anyway... If you’re still thirsty after that..."

    scene lounge298
    with dissolve
    play audio "audio/door-close.mp3"
    $ renpy.pause(delay=3, hard=False)

    scene lounge299
    with dissolve
    l "Phew..."
    l "Um, how am I going to clean up this mess?"

    scene lounge300
    with dissolve
    l "*smirk* ..."

    if choix24 == 1:
        scene rs2-1bis
        with fade
        stop music fadeout 2
        l "Mmmmh..."

        scene black
        play music "music/nightclub/childhood.ogg" 
        "{i}Luna joined her friends and partied the night away.{/i}"
        "{i}But a few weeks later, strange symptoms appeared—nausea, followed by violent vomiting every morning.{/i}"
        "{i}Despite her regular gym sessions, she also noticed an unusual weight gain.{/i}"
        "{i}The revelation had come as a shock—two months after that wild night at the nightclub, she was pregnant.{/i}"

        scene preg1
        with dissolve
        "{i}Ishani, the Futa who had impregnated her that night, stood confidently by her side, taking full responsibility.{/i}"
        "{i}It had been an immense joy for her to learn that the child Luna was carrying was a healthy, vigorous little Futanari.{/i}"
        "{i}She took great care of Luna, tending to her every need.{/i}"

        scene preg2
        with dissolve
        "{i}Taking even greater pleasure in doing so in the presence of the girl’s stepmother...{/i}"
        "{i}For Carissa, it was sheer torture to watch this display of debauched affection...{/i}"
        "{i}... and to secretly long to be in the place of the Futa who had claimed Luna’s womb.{/i}"
        "{i}Claiming that it was important for a couple to sleep together in the marital bed, Ishani often stayed over.{/i}"
        "{i}She locked the bedroom door and then fucked the pregnant girl all night long.{/i}"
        "{i}Taking care to make Luna scream as loud as possible so that Carissa didn't miss a thing...{/i}"

        scene preg3
        with dissolve
        "{i}Casually, she placed a hand on her belly, gently caressing it, her fingers tracing slow circles.{/i}"
        ish "How does it feel to be a grandmother soon, Carissa?"
        c "It's absolutely w-wonderful! I'm happy for... You."

        scene preg4
        with dissolve
        "{i}But Carissa, despite her rage, is not defeated...{/i}"
        "{i}She knows the battle for Luna's second pregnancy will begin as soon as the birth is over.{/i}"
        "{i}And she has every intention of emerging victorious this time and taking back her precious stepdaughter...{/i}"

        scene preg5
        with dissolve
        "{i}By mutual agreement, they chose Ishani's best friend, Taylor, to be the child's godmother.{/i}"
        "{i}One year after the birth of her first child, Luna became pregnant again.{/i}"
        "{i}But we never really knew by whom...{/i}"

        scene preg6
        with dissolve
        $ renpy.pause(delay=100, hard=False)

        return

    else:
        scene black
        with dissolve
        $ renpy.pause(delay=1, hard=False)


#scene rs2

label fight:

    if choix21 == 2:

        scene rs2-1
        play music "music/nightclub/Guardians-of-tha-galaxy-Contraxia-Song.ogg" fadein 2 volume 0.5
        with fadehold
        l "Phew, those two would’ve eaten me alive!"
        l "But where’s Aida? I don’t see her anywhere..."
            
        
    else:
        scene rs2-1bis
        play music "music/nightclub/Guardians-of-tha-galaxy-Contraxia-Song.ogg" fadein 2 volume 0.5
        with fadehold
        l "Mmmmh..."
            

label fight_done:

    scene rs2-2
    with hpunch
    "{i}Suddenly, two men appeared in front of her, completely blocking her path.{/i}"
    "Creep 1" "Hey sexy. Are you feeling lonely? How about joining us for a party?"
    "Creep 2" "Yeah, it'd be fun."

    scene rs2-3
    with dissolve
    l "(Those two guys are drunk—I can smell the alcohol from over here.)"
    l "No thanks, I'll be fine."
    l "I'm just looking for my friends."

    scene rs2-4
    with dissolve
    "Creep 1" "Forget those losers—we could be much better friends than they are, you know."
    l "Hey!"
    "Creep 2" "Don't be a prude hehe."

    scene rs2-5
    with vpunch
    play sound "audio/slap-46792.mp3" volume 2
    l "Get your hands off me! What part of {b}no{/b} don’t you understand?"
    l "You motherfucker!"

    scene rs2-6
    with dissolve
    "Creep 2" "You think you're too good for us, don't you? You fucking bitch!"
    l "If you don't get off my back right now, I'm going to break your head!!"

    $ slowdissolve = Dissolve(2.5)
    scene rs2-7 with slowdissolve
    bar "Isn't your dad a painter?"
    "Samantha" "No, why?"
    bar "Because you’re a real work of art."

    scene rs2-8
    with dissolve
    "Samantha" "Whoa... It's..."

    scene rs2-9
    with dissolve
    "Samantha" "So cute!"

    scene rs2-10
    with dissolve
    bar "R-really? You... Think so?"

    scene rs2-11
    with dissolve
    l "LEAVE ME ALONE!!"
    "Samantha" "What's going on over there?"
    bar "I don’t know—"
    "Samantha" "Looks like these two jerks are targeting that girl."

    scene rs2-12
    with dissolve
    bar "Oh no, she's a friend!"
    bar "Sam, I need to go—sorry!"
    "Samantha" "Of course, I understand, don't worry."

    scene rs2-13
    with dissolve
    "Samantha" "Baran wait!"
    bar "Yes?"

    scene rs2-14
    with vpunch
    $ renpy.pause(delay=3, hard=False)

    scene rs2-15
    with dissolve
    "Samantha" "Fuck them up."

    scene rs2-16
    with dissolve
    bar "O-Ok."

    scene rs2-17
    with fadehold
    bar "Hey dickhead!"
    bar "Let her go."
    "Creep 2" "Who are you?! Wait your turn; this whore's ours for n—"

    scene rs2-18
    with vpunch
    play sound "audio/punch-6.mp3" volume 2
    "Creep 2" "Aaaaargh!"
    l "Baran!"
    
    $ slowdissolve = Dissolve(2.5)
    scene rs2-19 with slowdissolve
    a "(It's nice to drink something other than that damn Diet Coke—good thing my coach can't see me!)"

    scene rs2-20
    with dissolve
    a "???"

    scene rs2-21
    with dissolve
    a "Shit, I'm missing everything!"

    scene rs2-22
    with dissolve
    "Creep 1" "Nice punch, buddy, but it's not gonna be that easy with me."

    scene rs2-23
    with dissolve
    "Creep 1" "Whos this arab chick?"
    "Cree 1" "She looks fuckable too, not as much as the other one but still."

    scene rs2-24
    with dissolve
    "Creep 1" "EVERYONE! Please call the NSA! Al Qaeda invited itself to the party!"

    scene rs2-25
    with dissolve
    "Creep 1" "Hey Mustafa, where's the rest of your harem? Hahahaha!"

    scene rs2-26
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene rs2-27
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene rs2-26
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene rs2-28
    with vpunch
    play sound "audio/punch-6.mp3" volume 2
    a "KIAI!!!"

    scene rs2-29
    with hpunch
    play sound "audio/punch-6.mp3" volume 2
    "Creep 1" "ARRRGUCKKKKK!"
    
    scene rs2-30
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene rs2-31
    with dissolve
    play sound "audio/2-glass-break-sounds.mp3" volume 4
    $ renpy.pause(delay=2, hard=False)

    scene rs2-32
    with dissolve
    bar "Don't you dare disrespect Luna or the Monir siblings, you piece of shit!"

    scene rs2-33
    with dissolve
    play audio "audio/simple-33.mp3" volume 2
    a "*clap* Yeah!"
    "{i}Absorbed in their triumph, they don’t notice the man—or rather, the mountain—looming right behind them.{/i}"

    scene rs2-34
    with dissolve
    "{i}He grabs both siblings effortlessly, like a claw machine.{/i}"
    a "Hey, why am I taking off like this?!!!"
    "???" "First day open, and you've already started a war, forcing me to play the damn UN peacekeeper."
    "???" "We'll see if you're just as tough in front of the boss."

    scene rs2-35
    with dissolve
    "Samantha" "This is so unfair—you can’t blame them for doing the right thing!"
    l "They stepped in for me, and it’s those two who are entirely to blame!"
    stop music fadeout 5
    "???" "Oh, so it’s your fault? Then you’re coming with me, too."
    play music "music/nightclub/you're in a bathroom at a summer night party.ogg"


#scene owner
     
    scene ow1
    with fadehold
    bar "Hey You don't have the right!"
    bar "If my mother were here she'd kick your big gorilla ass!"
    "Bouncer" "Sit down and shut your mouth."

    scene ow2
    with dissolve
    "{i}In the small room, Luna's eyes were immediately drawn to the woman standing by the window.{/i}"
    "{i}She watched the hustle and bustle of the nightclub below, like a captain surveying her ship from a commanding vantage point.{/i}"

    scene ow3
    with hpunch
    "Bouncer" "Sit."

    scene ow4
    with dissolve
    "{i}The man—no, the titan—then moved to a corner of the room, positioning himself to keep an eye on everyone.{/i}"
    vic "Why is it, when something happens..."

    scene ow5
    with vpunch
    vic "It is always you three?!"

    scene ow6
    with dissolve
    l "Ahem, I beg your pardon? We don’t know you..."

    scene ow5
    with dissolve
    vic "Ah... yes, sorry, I lost track for a moment..."
    vic "So, you're the ones causing all this mess in my club?"

    scene englishow
    with dissolve
    play audio "audio/Yakuza Sound Effect.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene ow7
    with dissolve
    bar "We were just defending our friend against those two creeps who were messing with her!"
    a "Yes! And where are they anyway? Why should we be the only ones in trouble?"

    scene ow8
    with dissolve
    vic "Oh, don't worry about that. They're banned for life from now on."
    vic "And charlie took care of it, right charlie?"

    scene ow9
    with dissolve
    "Charlie" "Hehehe."

    $ slowdissolve = Dissolve(2.5)
    scene ow10 with slowdissolve
    "Creep 1" "FUCK! This guy blew out my knee! Aaaaah!"
    "Creep 2" "Get me out of here man!! I'm afraid of the dark!!!"

    $ slowdissolve = Dissolve(2.5)
    scene ow11 with slowdissolve
    "{i}Victoria knows a good business opportunity when she sees one.{/i}"
    "{i}And she doesn't miss the one in barely any clothes right in front of her.{/i}"
    vic "(Mmm, this girl on the left...)"

    scene ow12
    with dissolve
    vic "(The perfect blend of youth and sex appeal...){w} (Yes, she’d be absolutely perfect.)"
    vic "(This girl could be a real money-maker, with Futanari lining up to secure her services.)"
    
    scene ow13
    with dissolve
    vic "You know... Your little altercation scared off a lot of customers tonight and caused a lot of damage…"

    scene ow14
    with vpunch
    l "What?!"
    bar "But it wasn't our fault!"
    a "We only had to break, at most, three glass—"

    scene ow15
    vic "You appear to be under 21, so I'm legally required to contact your parents."

    scene ow16
    bar "We apologize for any inconvenience."

    scene ow17
    a "Please don't contact Mom."

    scene ow18
    with dissolve
    "{i}Playing her role flawlessly, Victoria feigned deep reflection with a dramatic air, giving the impression of hesitation.{/i}"
    vic "Ah, youth will have its fling... And you were defending your friends."
    vic "Fine, I'll let it go."

    scene ow19
    with dissolve
    a "Thank you very much!"
    l "(It was too easy, something's wrong.)"
    l "(And the look she just gave me worries me a little...)"
    vic "Charlie, get those two out of here. I want to talk to the girl in the orange top."
    l "(Fucking knew it.)"

    scene ow20
    with fade
    a "Hey what do you want from her?!"
    "Charlie" "Come on, you heard the boss."

    scene ow21
    with fadehold
    play sound "audio/door-close.mp3"
    "{i}The door closed on the titan and Luna's two friends, leaving her alone in Victoria Ashcroft's lair.{/i}"
    l "Am I in trouble?"
    vic "Noooo don't worry, I've got something else in mind."
    l "Hmm? And what's that?"

    scene ow22
    with dissolve
    vic "Something that could be profitable for both of us."
    vic "I have a business proposition for you, but first, give me your name and age."

    scene ow23
    with dissolve
    l "Ahem, Luna, 18, but... What exactly do you mean by 'business proposition'?"
    l "Are you asking me to work in this nightclub? I have no experience bartending, waitressing, or even being a bouncer."
    "{i}She let out an ironic laugh as she said the last word.{/i}"
    vic "Haha, no, it’s nothing like that!"

    scene ow24
    with dissolve
    vic "Luna, you see, this establishment isn’t just a nightclub. It also provides a whole range of other services."
    l "Oh? Like what?"
    vic "Well, in addition to the nightclub, we also..."

    scene ow25
    with dissolve
    vic "...have a strip club section."
    l "Oh, I can do that! I'm pretty good with poles..."
    vic "Oh, interesting. I’ll keep that in mind."

    scene ow26
    with dissolve
    vic "Of course, there are also the private VIP lounges."
    if choix21 == 1:
        l "Oh yeah... I’m already familiar with those."
    else:
        l "Oh, I'd love to see one."

    scene ow27
    with dissolve
    vic "A section dedicated to poker and other gambling activities."
    l "I'm a great blackjack player. And other BJ's stuff too..."
    vic "And on top of that, she has a sense of humor! You're a real gem."
    vic "But you’re not playing blackjack; it’s the bank that’s playing with you, believe me."

    scene ow24
    with dissolve
    vic "We also offer a special, tailor-made service that allows our customers to indulge in certain perversions... for a fee."

    scene ow28
    with dissolve
    l "W-w-what?!"
    l "Wait, do you offer prostitution in your club?"
    vic "Not exactly prostitution... It's more of a high-quality escort service aimed at an influential and important futa clientele."
    vic "And it's not really my club, I'm just the manager."
    vic "The club belongs to the Futa Faith Church."
    l "And the church agrees?!"
    l "And why does a church own a nightclub in the first place?"

    scene ow29
    with dissolve
    vic "Oh Luna, the {b}FFC{/b} has very particular and atypical principles. And one of those is influence."
    vic "If you ever cross their path, you'll understand... But let's get back to the subject at hand."
    vic "You should know, Luna, that we futa have a much higher-than-average need for sex."
    vic "Thanks to our ambitious and competitive nature, we are increasingly occupying important positions in politics, finance, and business among other things."
    vic "You have the perfect example right in front of you."

    scene ow30
    with dissolve
    vic "But all this leaves little room for a private life."
    vic "These powerful futa, having built their careers, no longer have the time to search for sex partners."
    vic "Some have families, others are famous and constantly scrutinized by the press, and some have particular fantasies they want to indulge..."
    vic "...and they’re willing to pay big bucks for it."
    vic "They need a discreet place in a suitable environment, away from prying eyes."

    scene ow31
    with dissolve
    vic "I'm the one who provides it."
    vic "And I want you to join us, Luna."
    vic "You’d make the kind of money any girl your age could only dream of."
    vic "And on top of that... I'm sure you'd really enjoy it."

    if choix21 == 1:
        scene ow32
        with dissolve
        l "W-w-what makes you say that?"
        vic "I have a sixth sense about these things..."
        vic "For example, I can sense a certain satisfaction emanating from you."

        scene ow33
        with dissolve
        l "Satisfaction?"
        vic "Yes."
        vic "It’s clear you had a great time tonight...{w} Was it a man or a futa?"
        "{i}Her voice, tinged with a slight English accent, is filled with amusement and genuine curiosity.{/i}"
        l "Well, no."

        scene ow34
        with dissolve
        vic "Oh really? I was convinced—"
        l "Actually... You're wrong. It wasn’t just one Futa."
        l "But two."

        scene ow35
        with dissolve
        "{i}Victoria, caught off guard, drops her pen in surprise, which falls onto her voluptuous chest.{/i}"
        vic "Wait a minute...No way... You can't be serious."
        "{i}She freezes for a moment, thinking it’s a joke, but quickly realizes after a few seconds that the girl is telling the truth.{/i}"

        scene ow36
        with dissolve
        "{i}For the first time, Victoria drops her icy façade and bursts into hearty laughter; it doesn’t happen often.{/i}"
        vic "Two futas? At the same time? At your age? And you're still standing on your own two legs?"
        vic "That must’ve been quite the experience for you. your potential is huge."

        scene ow37
        with dissolve
        "{i}It didn’t last long; she quickly regained her composure, looking as if she were negotiating an important contract.{/i}"

    else:
        scene ow37
        vic "I can already imagine the roleplay possibilities."
        stop music fadeout 2
        vic "Mother-daughter, superheroine Futa saving the sexy girl who thanks her by letting her use her slutty body."
    
    $ slowdissolve = Dissolve(2.5)
    scene ow38 with slowdissolve
    play music "music/lost-world.mp3" fadein 1 volume 0.5
    vic "Personally, I could totally picture you as a sexy nurse."
    
    scene ow39
    with dissolve
    l "Wow, I see you've regained your strength."
    "Futa patient" "I’m really fed up with needles."
    "Futa patient" "And what if today I were the one doing the injecting? What do you think, doc?"

    scene ow40
    with dissolve
    l "Okay, but first let me show you how it's done."
    "Futa patient" "Hehe, I'm in your hands, Doc."

    scene ow41
    with vpunch
    "Futa patient" "Wow!!"
    l "First, fill the needle with the contents of the reservoir—just like that."

    scene ow42
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene ow41
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene ow42
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene ow41
    with dissolve
    "Futa patient" "Apply yourself well, Doc, because I have a feeling it's going to be quite thick."

    scene ow43
    with dissolve
    l "Before each injection, make sure to sterilize your needle... Let me help you with that."

    scene ow44
    with dissolve
    l "Hawk..."

    scene ow45bis
    with dissolve
    $ renpy.pause(delay=0.1, hard=False)

    scene ow45
    with vpunch
    l "Tuah!"
    "Futa patient" "Haha yeah spit on that thing!"

    scene ow46
    with dissolve
    l "Be sure to spread evenly over the entire surface, it’s very important."

    scene ow47
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene ow48
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene ow47
    with dissolve
    l "Mmmm..."
    "Futa patient" "Oh yeah doc… Nurse that fucking dick."

    scene ow46
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene ow47
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene ow48
    with dissolve
    "Futa patient" "Can you show me again? I didn't quite catch that."
    l "Stupid Futa, you can't even memorize an easy task."

    scene ow47
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene ow46
    with dissolve
    "Futa patient" "I'm going to make you regret those words."

    scene ow47
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene ow46
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene ow47
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene ow46
    with dissolve
    "Futa patient" "Climb on the bed now."
    l "Don't tell me what to do, I'm a registered nurse, not some slut you can order around."
    l "{size=20}... But yes, I'll do it.{/size}"

    scene ow49
    with dissolve
    "Futa patient" "That's a really good girl."

    scene ow50
    with dissolve
    "Futa patient" "Suddenly, I’m regretting not going into medicine..."
    l "The psychological well-being of my futa patients is also very important to me."
    "Futa patient" "Yeah, I’ve been feeling a bit down from being stuck in bed for days... Do you think you could help me with that, Doc?"
    l "Awww, I’m going to give it my all to cheer you up!"

    scene ow51
    with dissolve
    l "Starting with my wet little pussy!"
    "Futa patient" "It’s time to put that huge needle in just the right spot!"

    scene ow52
    with hpunch
    l "*moan* Oooh!"
    "Futa patient" "Do you treat all your patients this way, or just the Futanari? Answer me!"
    l "O-o-only futa!"

    scene ow53
    with dissolve
    "Futa patient" "I'm so lucky that my personal nurse is such a futa whore!"
    "Futa patient" "From now on, you'll come to my room every day for your protein injection! Got it?! "
    
    scene ow54
    with dissolve
    "Futa patient" "I'm the doctor now! Say it!"
    stop music fadeout 3
    l "A-AT YOUR SERVICE D-DOCTOR!"

    $ slowdissolve = Dissolve(2.5)
    scene ow55 with slowdissolve
    play music "music/nightclub/you_re-in-a-bathroom-at-a-2016-summer-party.ogg"
    vic "Oh yes... I can totally see that happening."
    vic "I’ve even got a Futa client looking for a young dominatrix, and I think you'd be perfect for the role."
    
    scene ow56
    with dissolve
    vic "What do you think? I won’t hold it against you if you refuse, but I really believe you’d be fantastic."

    scene ow57
    with dissolve
    vic "I mean, just look at you—a gorgeous, curvaceous young beauty."
    vic "You’d be the jewel in the crown of the catalog, and customers would be falling over themselves for you... I wouldn’t blame them."

    scene ow58
    with dissolve
    l "(I might be crazy, but I find this proposal really interesting.)"
    l "(I like sex, I like futa, and if I can combine the two and get paid well on top of that...)"
    l "(I could meet influential people... Build a network.)"
    l "(It could be good for my future... After all, some of the most valuable information is shared on the pillow.)"

    scene ow59
    with dissolve
    l "Okay I accept."
    vic "Wonderful!"
    vic "I knew you had a big brain."
    vic "(In addition to those breasts that were far too large for a teenage girl...)"

    scene ow60
    with dissolve
    l "But I don’t want any video footage or trace of it whatsoever."
    l "I really don't want my school—or, even worse, my stepmom—to find out about this."
    
    scene ow61
    with dissolve
    vic "Don’t worry, we have a very strict policy regarding this."
    vic "But that applies to you as well."

    scene ow62
    with dissolve
    vic "Our customers demand the utmost discretion—no photos or videos, and you can’t tell anyone, not even friends or family."
    vic "Am I clear?"
    vic "I'm very serious—I wouldn’t want to have to punish a pretty young girl like you."

    scene ow63
    with dissolve
    l "(She's dead serious, like a heart attack—you definitely don't want to mess with her!)"
    l "Don't worry, I won't cause any trouble."
    vic "You're a very good girl."
    vic "But there's just one final formality to take care of."

    scene ow64
    with dissolve
    "{i}Before she had even finished speaking, Victoria stood up and walked toward Luna.{/i}"
    "{i}If you didn’t already know she was a futa, the subtle outline of her cock beneath her jumpsuit would have given it away instantly.{/i}"

    scene ow65
    with dissolve
    vic "Since you're a smart girl, you understand that I can’t hire you until I’ve put you to the test."
    vic "I don’t care about theory—I’m all about practical demonstrations."
    l "What comes to your mind?"
    vic "Oh, don't worry, nothing too bad."

    scene ow66
    play audio "audio/zipper.mp3"
    with fadehold
    vic "... Just a little handjob to seal the deal and see how motivated you are."
    l "Huh... Is this really necessary?"
    vic "You haven’t even started the job yet, and you’re already acting like a delicate little princess?"

    scene ow67
    with dissolve
    vic "This job isn’t for a princess—It’s for a slut so in heat, she could melt the Arctic just by stepping on it."

    scene ow68
    with dissolve
    vic "A slut for whom sex is as essential as the air she breathes."

    scene ow69
    with dissolve
    vic "Luna, are you the bitch I've been desperately searching for?"
    label choix22:
        menu:
            "YES":
                $ choix22 = 1
                jump choice22_yes
            
            "Get mad":
                $ choix22 = 2
                jump choice22_no
    
    label choice22_yes:
        $ menu_flag = True
        scene ow70
        with dissolve
        l "{size=19}Yes…{/size}"
        vic "Sorry, what did you say?"

        scene ow71
        with dissolve
        vic "Now I’m going from a delicate princess to a shy little girl—this just keeps getting better and better..."

        scene ow72
        with vpunch
        l "{b}I'M THE BITCH YOU'RE LOOKING FOR!{/b}"

        scene ow73
        with dissolve
        $ renpy.notify ("Victoria definitely appreciates this.")
        vic "Prove it."
        vic "I don't care about words; only actions matter to me."
        vic "Now come over here and jerk me off. {i}Although she was smiling, her tone remained commanding.{/i}"

        scene ow74
        with fade
        vic "Don’t be shy; come closer…"
        vic "My cock’s standing at attention for you. The least you could do is give it a hand."
        l "(I can see the veins pulsating, it's hot as fuck.)"

        scene ow75
        with dissolve
        vic "Yes! There we are!"
        vic "That's the face I want to see."
        l "W-What face? This is just my usual face."
        vic "I doubt it—unless you're always full of lust and envy... not that it's a bad thing."

        scene ow76
        with dissolve
        vic "Young lady! I didn’t realize you were sitting on such a fabulous asset!"
        vic "That’s an ass that’s been well-shaped and nurtured."
        vic "Compliments to your mother for doing such a great job!"
        vic "She can be proud of creating such a magnificent toy; Your future clients will take good care of it..."

        scene ow77
        with vpunch
        l "*Spit*"
        vic "Ah, that’s the mark of a good worker—not like those clueless girls who start the job all dry."
        l "I know my basics."
        vic "I see that... Time to get started on the manual labor now."

        scene ow78
        with dissolve
        "{i}Taking Victoria's cock in her hand, Luna feels the pulse of blood flowing through it.{/i}"
        "{i}And God knows, a cock like that needs plenty of blood...{/i}"

        scene ow79
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow80
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow81
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)
        
        scene ow80
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow79
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow82
        with dissolve
        play audio "audio/lewd/deep_voice01.ogg" volume 0.5
        vic "*moan* Oh, I love your touch—your little hand does very well on that big cock."

        scene ow83
        with dissolve
        l "Thanks! Most futas aren’t generous with compliments…"

        scene ow82
        with dissolve
        vic "I’m not like those rough American futas—I appreciate complimenting a job well done."

        scene ow79
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow80
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow81
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)
        
        scene ow80
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow79
        with dissolve
        vic "Am I the first British futa you've ever touched down there?"

        scene ow80
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow79
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow80
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)
        
        scene ow81
        with dissolve
        vic "Oh yes, to the base like this..."
        if choix4 == 1:
            l "Yes, but I've already sucked a Mexican one—actually, it was my principal."
        
        else:
            l "Yes, but I almost sucked a mexican one, my principal actually..."

        scene ow84
        with dissolve
        vic "What a perverse girl... though I was the same at your age."
        vic "I was such a hothead that my parents sent me to a boarding school in Oxford."
        vic "There was this ultra-uptight girl there—always top marks, always kissing up to the teachers."
        vic "No surprise, though; she was the headmistress’s daughter and just as insufferable as her mother."

        scene ow82
        with dissolve
        vic "All the students hated her… except me."
        l "Why not?"

        scene ow83
        with dissolve
        play audio "audio/lewd/deep_voice01.ogg" volume 0.5
        vic "For a very simple reason...{w} This girl was the biggest nymphomaniac the world had ever seen."
        l "Ah! That doesn’t surprise me; there are way more people like that than you’d think…"
        l "Please continue the story!"

        scene ow82
        with dissolve
        vic "I caught her alone in the futanari soccer team's locker room, licking the ice cubes they used to cool down between their legs..."
        l "Haha this is so gross, even for me."

        scene ow85
        with dissolve
        "{i}Changing technique, Luna concentrates on the top of the futanari's cock, running the tips of her fingers around the glans.{/i}"

        scene ow86
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ow85
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ow86
        with dissolve
        vic "Oh fuck yes..."

        scene ow86
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ow85
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ow86
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ow85
        with dissolve
        vic "Oh yes, feeling the tips of those fingers circling around my glans feels sooo good!"
        l "You seem to enjoy my touch very much... Is it that sensitive?"
        vic "Y-Yes very!"
        l "Interesting, what do you say about..."

        scene ow87
        with hpunch
        l "THAT!"
        vic "OH!!! WAIT!"
        "{i}She then presses her palm against as much of the glans surface as possible and begins to rub.{/i}"

        scene ow88
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ow87
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ow88
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ow89
        with vpunch
        play audio "audio/moan01.ogg" volume 0.5
        vic "Stop! Take your hands off me now!"

        scene ow90
        with hpunch
        vic "Hmm!... Fuck.... Aaaah!"
        "{i}The futa's cock began to tremble as a bead of precum mixed with sperm formed and grew at the tip.{/i}"
        vic "Ooooh... Ok... It's under control now..."
        vic "You little pervert! Sneaking up on me like that—you almost got me."

        scene ow91
        with dissolve
        l "I must say I'm impressed, it's rare to find someone who can resist that."
        "{i}Luna moves her hand and carefully scoops the bead of precum off with her finger.{/i}"
        vic "What are you..."

        scene ow92
        with dissolve
        l "My precious..."

        scene ow93
        with dissolve
        "{i}Luna let out a moan of pleasure as she placed it on her tongue, savoring it like a divine delicacy.{/i}"
        vic "..."

        scene ow94
        with dissolve
        "{i}For the second time that evening, Luna leaves her utterly speechless, captivated by the sheer level of perversion the girl displays.{/i}"
        vic "(Did she just orgasm from swallowing my semen, or am I dreaming?)"

        scene ow95
        with dissolve
        l "Mmmh I love the sweet taste of precum so much..."
        l "With a hint of bitterness from the sperm—looks like you were reeeally on the verge of cumming. *chuckles*"

        scene ow83
        with dissolve
        l "So... What have you done with the girl?"
        vic "Huh?.. Ah yes..."

        scene ow81
        with dissolve
        vic "Simple, I told her I was going to tell her mother if she didn't suck my cock right away."

        scene ow80
        with dissolve
        l "Haha, this is so fucked up... But I might have done the same thing."

        scene ow83
        with dissolve
        vic "Don't feel too sorry for her, she loved it when I fucked her like a beast in every corner of the school."

        scene ow82
        with dissolve
        vic "The problem came when it got out of school..."
        vic "Wanting to get back at her mother, I told her I wanted to fuck her in her parents' bed and stain their sheets with our love juice."

        scene ow79
        with dissolve
        l "Wow! That was pushing it a bit too far."
        vic "I know, it was childish... But a teenage Futa has no limits."

        scene ow80
        with dissolve
        vic "Her parents came home early and caught me fucking their model daughter in missionnary so hard that the bed broke in front of them."
        l "*choked laugh* Pfff—! And then?"

        scene ow81
        with dissolve
        vic "Grosso modo, After being expelled, I got involved in street crime, which taught me about business."
        vic "Driven by ambition, I eventually migrated to America."

        scene ow85
        with dissolve
        vic "...and here I am, being jerked off by a teenager with the potential of a Miss USA!"

        scene ow96
        with dissolve
        l "Entering Miss USA... Not a bad idea... I’ll think about it!"

        scene ow98
        with dissolve
        "{i}Following her words, Luna places her index finger on the futa’s frenulum…{/i}"
        "{i}...and her thumb on a specific spot on the top of the glans.{/i}"

        scene ow97
        with dissolve
        vic "W-W-Wait! It feels...!"
        "{i}Her sentence is interrupted as Luna begins a gentle back-and-forth motion with her thumb.{/i}"
        "{i}Sending an electric surge of pleasure through Victoria's body.{/i}"

        scene ow98
        with dissolve
        play audio "audio/lewd/deep_voice01.ogg"
        $ renpy.pause(delay=0.5, hard=False)

        scene ow99
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow98
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow99
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow98
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow99
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow100
        with vpunch
        stop sound
        vic "MMHAAAH! What... What is this?!"
        l "Most women focus on the back but often overlook the fact that a small area on the top, just below the urethra, is also highly sensitive."
        l "I stimulated both at the same time."
        l "It doesn't work on every cock, but when it does.... It's ecstatic."

        scene ow101
        with dissolve
        vic "Well, I can confirm that."
        vic "You're getting me all hot with this—I need to let the twins get some fresh air."
        "{i}Victoria unzips her jumpsuit, revealing two magnificent, full, round breasts.{/i}"
        l "Wow, they're incredible!"
        l "I'd love to have ones like that, but they'd probably break my back in two!"

        scene ow102
        with dissolve
        vic "Oh, yours aren’t bad either."
        vic "So, tell me... do you want to...?"

        scene ow103
        with dissolve
        vic "...Suck on this tit?"
        vic "And, if you could call me 'Mom' while you do it... It drives me absolutely crazy..."
        l "Hmm, I don’t know... That’s pretty kinky..."
        
        scene ow104
        with dissolve
        vic "Please, my dear... Make the lady happy."

        scene ow105
        with dissolve
        l "Mommy, I'm so hungry... Can I suck your wonderful breasts?"

        scene ow106
        with dissolve
        vic "That's my good girl."
        vic "Oh, you're going to be a good little earner for Mommy, aren't you?"
        l "Mmmh, yes, I will..."
        vic "Come and suck mommy's breasts, sweetie."
        "{i}Her sultry voice is filled with maternal affection and satisfaction.{/i}"
        "{i}The Futanari is clearly delighted that the young girl is indulging one of her most perverse fantasies.{/i}"

        scene ow107
        with dissolve
        "{i}Luna approaches slowly, mouth open and tongue out.{/i}"
        vic "Yes, come closer... Use that little tongue of yours."
        vic "And keeps jerking me off at the same time."

        scene ow108
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ow109
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ow108
        with dissolve
        vic "*moan* Ah, so good!"

        scene ow109
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow108
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow109
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow108
        with dissolve
        vic "Engage that breast in combat now... Kiss it, nice and slow."

        scene ow110
        with dissolve
        "{i}She didn’t hesitate and obeyed without question, firmly stroking the futa’s cock at the same time.{/i}"

        scene ow111
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow110
        with dissolve
        vic "That's a good latch! None of that weak-ass nipple sucking."

        scene ow111
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene ow110
        with dissolve
        vic "Get as much of that areola in your mouth as you can—that's the only proper way to do it."

        scene ow112
        with dissolve
        l "Hmmmmm..."
        vic "Haha, you really seem to be enjoying it—like a hungry puppy clinging to its mother's teat."

        scene ow110
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ow111
        with dissolve
        vic "Ah!.. This tongue massage... This is..."

        scene ow113
        with dissolve
        vic "SO FUCKING GOOD!!"
        "{i}Victoria's cock pulses dangerously in Luna's hand—this time, it's happening. The futa is about to release everything she's got.{/i}"

        scene ow114
        with hpunch
        "{i}Luna wastes no time; she jumps off the sofa, kneels down, and takes the futa's cock into her mouth.{/i}"
        vic "WHAT TH—"
        "{i}Not a drop of this exceptional British seed will be wasted on the carpet.{/i}"
        "{i}Luna is determined to ensure that every one of Victoria's swimmers finds a warm refuge in her throat...{/i}"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene ow115 with flashbulb
        play audio "audio/lewd/orgasm04.ogg" volume 0.7
        vic "Fuuuck take that load slut!"
        "{i}Moans echo throughout the office, fueled by the girl's expert tongue work.{/i}"

        scene ow116
        with dissolve
        "{i}Luna soon began to choke as the massive flow of semen poured into her mouth in powerful jets.{/i}"
        "{i}Though it’s thick and salty, the taste is surprisingly pleasant.{/i}"
        "{i}It seems that the English futa’s aristocratic background has given her a refined edge—even her sperm tastes richer.{/i}"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene ow117 with flashbulb
        play audio "audio/lewd/orgasm02.ogg" volume 0.3
        "{i}Any trace of aristocratic origin vanishes as, in a fit of excitement, Victoria suddenly leans forward and takes Luna's head in both hands.{/i}"

        scene ow118
        with dissolve
        "{i}The sudden movement impaled Luna's head a little more on the still convulsing cock.{/i}"
        l "MmmhmmgGhk!!"
        "{i}...Forcing the enormous quantity of sperm already in her mouth to go straight down into her stomach.{/i}"
        vic "I'm clearing some space in the cum dump that is your mouth because it's not over yet!"
        vic "The second serving is on its way!!!!"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene ow120 with flashbulb
        play audio "audio/lewd/13-ah-01.ogg" volume 2
        vic "O-OOH YES SAVOR IT GOOD!"

        scene ow118
        with dissolve
        play audio "audio/lewd/gag01.ogg" volume 2
        "{i}Luna's head bobs to the rhythm of Victoria's cock, pumping out load after load of sperm.{/i}"
        
        scene ow119
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ow118
        with dissolve
        l "(My head’s full of the taste and smell of her dick…)"

        scene ow119
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene ow118
        with dissolve
        l "(It’s like she’s having sex with my mouth...)"

        scene ow121
        with dissolve
        vic "You know, Luna, you're really full of surprises."
        vic "I really didn't expect so much dedication."

        scene ow122
        with dissolve
        "{i}Leaving Luna's mouth full of her sperm, she then rests her cock on her face as if to remind her who's really in charge here.{/i}"
        vic "A true blowjob artist!"
        vic "Now just one more thing to make it per—"

        scene ow123
        with vpunch
        play audio "audio/gulp.mp3"
        $ renpy.pause(delay=1, hard=False)

        scene ow124
        with dissolve
        l "AAAAH!"
        vic "Oh, sweet child!"
        vic "I don't even have to tell you what to do!"
        l "Mmm, the best English breakfast I’ve ever had…"

        scene ow125
        with dissolve
        vic "It’s a personal recipe—I’m glad you liked it!{w} Feel free to ask if you’d ever like some more."
        vic "Oh, Luna, you’ve turned out to be quite the investment."

        scene ow126
        with dissolve
        vic "You can go now."
        vic "Give Charlie your number and wait for me to contact you."
        l "I'll give it my all to make you proud of me...{w} Boss..."
        vic "Glad to have you on board. We're going to accomplish great things together..."

        scene ow8-8
        play audio "audio/zipper.mp3"
        with fadehold
        vic "I'm confident our cooperation will be highly profitable."

        scene ow8-8
        with dissolve
        l "Oh, I'm absolutely sure of it, ma'am."
        l "And if you want... I wouldn’t mind having a longer {i}interview{/i} with you sometime..."

        scene ow9-9
        with dissolve
        "{i}Luna then headed for the door, exaggeratedly wiggling her ass to impress her new boss.{/i}"
        "{i}Victoria didn’t miss a beat; her cock pulsed and began to rise with excitement.{/i}"

        scene ow10-10
        play sound"audio/door-close.mp3"
        with fadehold
        "{i}The door closed behind Luna, leaving the nightclub owner alone with a hard-on so stiff, even a blacksmith couldn’t soften it with a hammer.{/i}"

        scene ow11-11
        with dissolve
        stop music fadeout 1
        vic "That ass is going to be one of my finest investments..."
        vic "It was an incredible opportunity to find such a girl."


        jump choix22_done
    
    label choice22_no:
        $ menu_flag = False
        scene ow1-1
        with dissolve
        "{i}Stung to the core, she stood up abruptly and positioned herself in front of Victoria, who looked at her in surprise with her cock sticking out.{/i}"
        "{i}Luna may be a bitch, but there are limits to disrespect and humiliation.{/i}"
        l "You old hag. No one talks to me like that—not even my new boss."
        with vpunch
        l "Fucking futa cunt !"

        scene ow2-2
        with dissolve
        vic "..."

        scene dom1
        with vpunch
        l "You're the WORST slave I've ever had!!!!"

        scene dom2
        with hpunch
        l "DROP THAT!"
        l "Don't you ever touch your dick again without my permission you fucking piece of shit!"
        l "And it's 'Mistress Luna' for you from now on."

        scene ow2-2
        with dissolve
        vic "..."
        
        scene ow3-3
        with dissolve
        vic "God, that was good! Save it for your dominatrix act; it's perfect."
        "{i}She grabs Luna by the shoulders, looking down at her from her full height, making it clear that she's in control here.{/i}"
        vic "You passed the interview with flying colors. I’m very satisfied with what I saw."

        scene ow4-4
        with dissolve
        l "Ahem... Can you..."
        vic "Huh? what are you—"

        scene ow5-5
        with dissolve
        vic " Oh, sorry!"
        
        scene ow6-6
        with dissolve
        vic "*chuckle* I forgot to put the merchandise away."
        l "(Hmm, her glans rubs my clit just right... It feels so good.)"
        vic "You can go now. Give Charlie your number and wait for me to contact you."

        scene ow7-7
        with dissolve
        vic "I'm confident our cooperation will be highly profitable."

        scene ow8-8
        with dissolve
        l "Oh, I'm absolutely sure of it, ma'am."
        l "And if you want... I wouldn’t mind having a longer {i}interview{/i} with you sometime..."

        scene ow9-9
        with dissolve
        "{i}Luna then headed for the door, exaggeratedly wiggling her ass to impress her new boss.{/i}"
        "{i}Victoria didn’t miss a beat; her cock pulsed and began to rise with excitement.{/i}"

        scene ow10-10
        play sound"audio/door-close.mp3"
        with fadehold
        "{i}The door closed behind Luna, leaving the nightclub owner alone with a hard-on so stiff, even a blacksmith couldn’t soften it with a hammer.{/i}"

        scene ow11-11
        with dissolve
        stop music fadeout 1
        vic "That ass is going to be one of my finest investments..."
        vic "It was an incredible opportunity to find such a girl."


        jump choix22_done


    label choix22_done:

    scene s1
    with fadehold
    play music "music/all over again.mp3"
    "{i}Later that night...{/i}"

    scene s2
    with dissolve
    $ renpy.pause(delay=4, hard=False)

    scene s3
    with dissolve
    sav "Ah... This brings me back."
    sav "I used to freeze my ass off in this kind of neighborhood, waiting for something to happen."

    scene s4
    with dissolve
    sav "This place is a goldmine for busting low-level dealers who show up around the corner."

    scene s4bis
    with dissolve
    sav "Just gotta play the waiting game...{w} God, I forgot how boring it was."

    $ slowdissolve = Dissolve(2.5)
    scene s5 with slowdissolve
    if choix21 == 1:
        l "I really need to stop by a pharmacy and get on the pill ASAP..."
        l "At this rate, dodging pregnancies from horny futanari is gonna be an Olympic event!"
    
    else:
        $ renpy.pause(delay=5, hard=False)

    scene s6
    with dissolve
    l "‘I’m never cold’, my ass! I’d kill for a coat right now."
    l "Should’ve asked Baran to dropped off right at my building."
    l "But I understand... He couldn't wait to take Samantha home, hehe."

    $ slowdissolve = Dissolve(2.5)
    scene s7 with slowdissolve
    sav "When I think of that asshole boss back in the day—what a piece of work."
    sav "Couldn’t stand Futanari, always breathing down my neck, trying to make my life a living hell."

    scene s8
    with dissolve
    sav "He spent years trying to get me canned, spewing crap about how a Futa had no place in law enforcement."

    scene s9
    with dissolve
    sav "And now? Look at me...{w} Chief of the Flagstaff Police."
    sav "I wish that bastard were still alive to see me sitting at his old desk."

    scene s10
    with dissolve
    "{i}Her smirk turns into a devilish grin, her eyes narrowing with satisfaction.{/i}"
    sav "Oh, and his precious wife—his pride and joy."
    stop music fadeout 2
    sav "A Sixty-something sexy Gilf, a bimbo if there ever was one. Not even my type, but I couldn’t resist the opportunity."

    # scene flashback ici
    stop music
    play sound "audio/flashback-sound-6848.mp3"
    scene tapefb with fade
    pause 0.5
    scene bs1 with fade
    play sound "audio/Nature/bird-call-38512.mp3" volume 2
    play music "music/lost-world.mp3" fadein 1
    bea "I’ve been very happy to receive your call..."
    sav "I can see that, this old pussy's soaked."

    scene bs2
    with dissolve
    sav "Just stay like that Bea. Don't move... Let me admire you."
    bea "See? No need for lubricant."
    bea "Even at 69 years old."

    scene bs3
    with dissolve
    bea "With Richard, we’d go through an entire bottle of lube."
    bea "And that was when he could even get that toothpick of his down there to stand."
    
    scene bs4
    with dissolve
    sav "Careful, he's looking at us, you might hurt his feelings."
    bea "It’s too late for him to learn now!"
    bea "So, did you come up with a good excuse to skip work?"

    scene bs5
    with dissolve
    sav "Of course. I told him I was taking the day off to visit my beloved grandmother."
    sav "The one I adore more than anything in the world… and who’s been feeling a little down lately."

    scene bs3
    with dissolve
    bea "Mmm… It’s true, I do get depressed when I don’t get my regular dose of that cock."
    bea "But grandma?! Oh, I’ll show you just how old I am..."

    scene bs7
    with dissolve
    sav "Let's see what this old, big ass can do."

    scene bs6
    with hpunch
    play audio "audio/clap.mp3"
    bea "Oh! aaaah...Yes!"
    sav "Let’s give him a show to remember!"

    scene bs8
    with dissolve
    play audio "audio/lewd/gangbang01.ogg" volume 0.3
    sav "My God, is there an octopus hiding in that hole or is that just your dirty, slutty pussy clinging to me?!"
    bea "{size=20}Oh...I-I...{/size}"
    sav "I can't hear you, come on tell me how it is, make some noise!"

    scene bs9
    with vpunch
    bea "*moan* Yesss... Mmh... fuck that's good!!"
    bea "Better than anything I've had in 40 years of marriage to him!!!"

    scene bs10
    with dissolve
    play audio "audio/lewd/deep_voice01.ogg" volume 0.6
    sav "(Oh yes, Just look at me, old man... )"
    sav "(Do you hear that? )"
    sav "(That’s a sound you probably don’t hear too often... )"
    sav "(The sound of your wife’s soaking wet pussy getting pounded. )"
    bea "F-fuck, Savannah... I can't..!"

    scene bs11
    with dissolve
    sav "(For you, I'm not fit for the police, huh? )"
    sav "(But I sure fit inside your wife's pussy. Watch me. )"
    bea "I'm g-gonna cum... Already!!!"

    scene bs12
    with dissolve
    play audio "audio/lewd/orgasm07.ogg" volume 0.4
    "{i}...{/i}"

    scene bs13
    with dissolve
    sav "*groan*"
    bea "*moan* Mmmmhaaah!! YEEEEEEEEEES!"
    stop music fadeout 1

    $ slowdissolve = Dissolve(3)
    scene s11 with slowdissolve
    play music "music/ambience/New York City Ambience.mp3" volume 0.2 fadein 2
    sav "I screwed her right there in front of his portrait, made her scream like he never could."
    sav "It wasn’t about her; it was about him."

    scene s12
    with dissolve
    sav "My final, sweet revenge. Ecstatic doesn’t even begin to cover it."
    "{i}The satisfaction lingers on her face as she grips the steering wheel.{/i}"
    sav "What a whore that one was, I'm sure I wasn't the first futa… Maybe that's why he hated us so much... *smirk*."

    scene s13
    with dissolve
    sav "It’s a rat hole... but damn, I love this place."

    scene s14
    with dissolve
    sav "Cities might have mayors, but they belong to their police chiefs."
    "{i}Suddenly, Luna walks past the police car without even noticing it.{/i}"

    scene s15
    window hide
    with dissolve
    sav "Mayor Savannah Walker... now that would make one hell of a—"

    scene s16
    with dissolve
    sav "Oh!"
    "{i}But Savannah, on the other hand, immediately notices Luna...{/i}"
    sav "What do we have here?!"

    scene s17
    with dissolve
    sav "Wow, that certainly doesn't look like a drug dealer!"

    scene s18
    with dissolve
    sav "But she still looks more than suspicious..."
    sav "Duty calls!"

    scene s19
    with vpunch
    play sound "audio/police-siren-one-loop-loop-able-104019.mp3"
    sav "{b}Police! Stop right there!{/b}"
    stop music fadeout 1
    l "{b}AH !! WHAT’S HAPPENING !?{/b}"
    play music "music/all over again.mp3"
    queue music "music/The-Way-It-Was.ogg"

    scene s20
    sav "What are you doing?"

    scene s21
    with dissolve
    l "I-I was just... coming back home, that's all."
    l "Is that why you stopped me, Officer? Just to ask what I'm doing?"

    scene s22
    with dissolve
    sav "Police {i}Chief{/i}, young lady.{w} Do you want to be arrested for prostitution {i}and{/i} insubordination?"

    scene s23
    with dissolve
    l "Prostitu..."
    with hpunch
    l "I'm not a hooker! (Not yet, at least...)"

    scene s24
    with dissolve
    sav "That’s exactly what a hooker would say."
    sav "I mean... Look at you."

    scene s25
    with dissolve
    sav "What kind of girl goes out dressed like that at this hour?"
    sav "A girl with some not-so-Catholic intentions, for sure... {i}*smirk*{/i}"

    scene s26
    with dissolve
    l "Hey! I just got back from a party, that's all..."

    scene s27
    play audio "audio/record_scratch.mp3" volume 1
    sav "ID, now."

    scene s28
    with dissolve
    l "Uh... Well, I don't have it..."
    "{i}Of course she doesn't—her outfit is so tight there's no room for anything but her perfectly shaped, gorgeous ass...{/i}"
    "{i}And Savannah knows it…{/i}"

    scene s29
    with dissolve
    play audio "audio/car-door-close-6929.mp3"
    sav "Oh, I see... You're not exactly the cooperative type."

    scene s30
    with dissolve
    sav "A rebel, huh? No respect for authority? Well, let me give you a little life lesson, Che Guevara."

    scene s31
    with dissolve
    sav "Hands on the car, legs spread."
    sav "I'm going to conduct a {i}thorough{/i} search."
    "{i}The cop's fingers twitched with impatience, betraying her desire to lay her hands on that sexy and curvy body.{/i}"

    scene s32
    with dissolve
    l "But look at what I'm wearing! Do you really think there's room for anything suspicious?!"
    sav "If there is, you can bet my expert hands will find it."

    scene s33
    with vpunch
    sav "{b}DO IT! NOW!{/b}"
    l "Ok, ok! I’ll do it… Jeez."

    scene s34
    with dissolve
    l "There you go, happy?"
    l "...Chief?"

    scene s35
    with dissolve
    sav "Hmmm…"

    scene s36
    with dissolve
    sav "Very happy."

    scene s37
    with dissolve
    "{i}Savannah slowly begins to palpate Luna's waist, taking her time, her fingers brushing lightly as she explores.{/i}"
    sav "Hmm, doesn’t seem like anything’s here..."

    scene s38
    with dissolve
    l "See? Didn’t I tell you?"
    sav "It’s not over yet. There are plenty of other places to hide things..."

    scene s39
    with vpunch
    play sound "audio/simple-33.mp3"
    l "*Gasp* Hey!"

    scene s40
    with dissolve
    l "Don’t put your hand t-there...{w} H-Hum... {w}That’s police… {w}ah… {w}brutality!"
    sav "I’m sorry, but it’s procedure—we have to search absolutely everywhere."

    scene s41
    with dissolve
    sav "And I’m sure you could easily hide a {i}very{/i} long blade in there... {i}*smirking*{/i}"

    scene s42
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene s41
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene s42
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene s41
    with dissolve
    "{i}She began to move back and forth, applying light pressure to Luna’s crotch—a strange procedure indeed...{/i}"

    scene s42
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene s41
    with dissolve
    sav "I'm just doing my job..."

    scene s42
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene s41
    with dissolve
    sav "A job I'm fully committed to carrying out with the utmost rigor..."

    scene s43
    with dissolve
    l "(Oh my g-god...{w} I-It’s... {w}It needs to stop...)"

    scene s44
    with dissolve
    l "(This stimulation... I-It's hard to hold it...)"

    label choix25:
        menu:
            "moan a little.":
                $ choix25 = 1
                jump choice25_yes

            "Hold it.":
                $ choix25 = 2
                jump choice25_no
    
    label choice25_yes:
        $ menu_flag = True
        scene s45
        play audio "audio/lewd/13-ah-01.ogg" volume 2
        l "Ah ! *moan*"

        scene s46
        with dissolve
        sav "(What a sweet moan… I knew she was that kind of girl.)"

        scene s47
        with dissolve
        sav "Please remain silent during the search, even if you struggle with the {i}procedure.{/i}"

        scene s41
        with dissolve
        sav "You're trying to distract me, aren't you?"
        sav "... Maybe I'm about to find something there."

        scene s42
        with dissolve
        sav "Guess I'll just have to keep digging."

        scene s41
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene s42
        with dissolve
        $ renpy.pause(delay=1, hard=False)
        
        scene s41
        with dissolve
        "{i}It's too much for Luna, who can't help but moan again.{/i}"

        scene s42
        with dissolve
        play audio "audio/lewd/13-ah-01.ogg" volume 1
        l "*moan* {size=20}Hmmmmh...{/size}"

        scene s42
        with dissolve
        sav "Don't you dare get my hand wet."
        sav "I’ll take it as assault and be forced to bring you to the station."

        scene s41
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene s42
        with dissolve
        sav "Okay, all clear here—except that Flagstaff just discovered a new major source of fresh water..."
        l "(Ok, this cop has good jokes… and good fingers too. Mmmmh... )"



        jump choice25_done
    
    label choice25_no:
        $ menu_flag = False
        scene s1-1
        with dissolve
        l "(I have to hold back... I'm not going to give her the satisfaction.)"
        l "Humpf."

        scene s1-2
        with dissolve
        l "Is this part of the search? Or are you just enjoying yourself?"
        l "Ah... Chief of police or not, you're still a futa above all else."

        scene s1-3
        with dissolve
        sav "(Hmm…That’s a tough one.)"

        scene s47
        with dissolve
        sav "Please remain silent during the search."
        
        jump choice25_done

    label choice25_done:

    scene s48
    with dissolve
    sav "Hmm, there could be drugs hidden in these shoes... It's a common smuggling trick."

    scene s49
    with dissolve
    l "I’m wearing open-toe heels, if you hadn’t noticed."
    sav "Right... that wouldn’t make much sense."
    l "Clearly."

    scene s50
    with dissolve
    sav "Strippers stash their tips in their cleavage tho... maybe prostitutes do the same?"
    l "{i}For the hundredth time, I’m not a hooker!{/i}"

    scene s51
    with dissolve
    l "You’re overstepping your authority!"
    l "And for your information, I’m studying to be a lawyer! I know my stuff."
    sav "Oh, is that so?"
    sav "Then you should know better than anyone that cooperating during a police search is the smartest move, Miss Justice."

    scene s52
    with dissolve
    sav "I’m just doing my duty—protecting the community from crime and depravity."
    l "Is that stick I feel behind me what you use to protect the community?"
    sav "No, that's my gun."
    sav "But don't worry, I only use it on the worst criminals."

    scene s53
    with hpunch
    play audio "audio/clap.mp3"
    l "Ah !"
    sav "Do you have a license for those guns?"
    sav "Damn, the damages you could do with these weapons…"

    scene s54
    with dissolve
    l "Okay, I'm starting to see where this is going..."
    l "A-Are you done?! I’ve got nothing to hide !"
    sav "Well, you clearly can't hide those nipples... Why are they pointing like that? Hum?"
    l "I-I-it’s the cold!"

    scene s55
    with dissolve
    sav "Yes, of course, the cold... *smirks*"
    sav "I regret but I won’t be sure until I’ve checked every nook and cranny."

    scene s56
    with dissolve
    l "Ah! What the..."
    sav "Oops, sorry, my fingers slipped."
    "{i}Though the way her thumbs keep teasing Luna's nipples makes that excuse hardly believable...{/i}"

    scene s57
    with dissolve
    l "(Oh shit... She's applying just the right amount of pressure... Fuck!)"

    if choix25 == 1:
        scene s58
        with dissolve
        l "(Don’t moan again… Don’t moan again...)"
        sav "(I could use her nipples as ice picks—they’re so hard and sharp... )"

    else:
        scene s58
        with dissolve
        l "(Don’t moan… Don’t moan…. Don’t moan….)"
        sav "(I could use her nipples as ice picks—they’re so hard and sharp... )"
    
    scene s59
    with dissolve
    "{i}After a thorough inspection of the 'research' area that is Luna's chest, Savannah finally reaches the inevitable conclusion. {/i}"
    sav "Alright, you’re clean."
    l "Yeah, oddly enough, I feel kind of dirty after all of that..."

    scene s60
    with dissolve
    "{i}Acting as if she hadn’t just thoroughly patted and inspected Luna, the police chief casually began the conversation.{/i}"
    sav "Be careful going out dressed like that. Tonight, you were lucky to run into the police..."

    scene s61
    with dissolve
    sav "Sooo… You really just came back from a party, huh?"
    l "Yes, that’s what I told you."
    l "I’ve just arrived in town, and it was a way to decompress a bit."
    sav "Right... Right..."
    "{i}Savannah nods mechanically, barely registering Luna’s words. Her attention is entirely consumed by Luna’s striking physical features. {/i}"

    scene s62
    with dissolve
    sav "(My goodness, look at that... the face of an angel. Absolute perfection. )"

    scene s63
    with dissolve
    sav "(And speaking of perfection... )"
    sav "(Even the best Formula 1 circuit can’t compete with those curves. )"
    sav "(I’d give anything to trace every inch of them... )"

    scene s64
    l "Are you listening to me?!"
    sav "Y-Yes, of course! "
    l "Am I free to go? "
    sav "Um... "

    scene s65
    with dissolve
    sav "(I need a way to keep in touch with her... No way I let her go like that!... Think, Savannah, think! )"

    scene s66
    with dissolve
    "{i}After a few seconds of intense reflection, a spark of inspiration lights up her face. {/i}"
    sav "(Yes, that’s it! )"

    scene s67
    with dissolve
    sav "You know what? I apologize for that abusive search."
    sav "I was out of line—it gives a very bad image of us."
    sav "Especially with all the police brutality happening across the country... Tsss."
    "{i}This sudden 180° turn completely surprises the young girl, leaving her barely able to believe what she’s hearing.{/i}"

    scene s68
    with dissolve
    l "Ahem... Well... thank you."
    l "I accept your apology."
    l "But it’s not a big deal, you know... You were just doing your job... "

    scene s69
    with dissolve
    sav "On the contrary, it’s unworthy of a police chief to act that way."
    sav "That’s why I’d like to make it up to you by doing you a favor."
    l "A favor?"
    sav "You did say you were a law student, right? Which university, by the way?"

    scene s70
    with dissolve
    l "Um... To tell the truth, I'm only in my last year of high school..."
    l "But I'm studying in my spare time to prepare for university."

    scene s71
    with dissolve
    sav "Wait... High school? Wow, you look more mature..."

    scene s72
    with dissolve
    sav "A lot more mature... Hmmh..."

    scene s73
    with dissolve
    sav "(Was there a radioactive leak or something? That’s the only explanation I can think of for such a growth spurt... )"

    scene s74
    with dissolve
    sav "Ahem... I could open the doors of the police station from time to time for you to come and visit."
    sav "It would give you a chance to see how things work, observe interrogations, and watch lawyers in action—all with the police chief's authorization."

    scene s75
    with dissolve
    sav "What do you say?"
    l "Wow, that would be..."

    scene s76
    with dissolve
    l "... a great opportunity for me! But are you sure you wouldn’t mind?"
    sav "Not in the least."

    scene s77
    with dissolve
    sav "Plus, it’d get me out of the paperwork—having you around would be a pleasure..."

    scene s78
    with dissolve
    l "I’d be stupid to refuse such an offer—count me in!"
    sav "Perfect! Give me your number so we can set it up."
    l "Alright, it's..."

    scene s79
    with vpunch
    play sound "music/Heavy Chain Sound Effect.mp3" fadeout 2
    $ renpy.pause(delay=50, hard=False)

    $ slowdissolve = Dissolve(3)
    scene s80 with slowdissolve
    sav "Great! And I'm saving it as...{w} Miss...{w} Justice."
    l "It's Luna."
    sav "Miss...{w} Justice...{w} Luna."
    l "Whatever..."

    scene s81
    with dissolve
    sav "Well, I don't know if I'll end up regretting this—lawyers are kind of our natural enemies."
    sav "But I’m the kind of person who believes that a good deed always comes back around."

    scene s82
    with dissolve
    sav "One way or another..."
    l "I think so too."

    scene s83
    with dissolve
    l "But don’t worry, it'll be years before I start wreaking havoc in the courtroom."
    l "Anyway... I should get going."

    scene s84
    with dissolve
    sav "Want a ride? I can even turn on the siren just for you."
    l "Haha, thanks, but I’ll be fine. I live right next door."

    scene s85
    play audio "audio/Cb Radio Static - Sound Effects.mp3"
    "Radio" "{i}Chief, Mrs. Johnson says the pervert is back.{/i}"
    play audio "audio/Cb Radio Static - Sound Effects.mp3"
    "Radio" "{i}She also claims he’s completely drunk and naked... doing a striptease for her garden gnomes.{/i}"
    "Radio" "{i}Can you handle it?{/i}"

    scene s86
    with dissolve
    l " ...And obviously, I think someone needs your help, so..."
    sav "Ugh, not this again. This happens every weekend."
    l "Good night, Chief, and good luck with... the gnomes."

    scene s87
    with dissolve
    sav "Hurry up and get home. Don't stay out too long, it's not safe."
    l "Don't worry, Chief. I'm the real menace."
    sav "*chuckle* Yes you are."
    sav "I'll reach out about our little arrangement when I get the chance."

    scene s88
    with dissolve
    play audio "audio/Car Drive By   sound effect.mp3" volume 0.3
    l "Well, that was an interesting encounter."
    stop music fadeout 4
    l "And potentially a fruitful one... Alright, let's go. It'd be nice to be back before sunrise."
    
    scene cli1
    with fadehold
    play audio "audio/elevator-ding-at-arenco-tower-dubai-38520.mp3"
    $ renpy.pause(delay=2.5, hard=False)

    scene cli2
    play audio "audio/20131106_elevator-door-closing_zoomh6xy-87444.mp3"
    with dissolve
    play music "music/elevator-music-so-chill.mp3"
    $ renpy.pause(delay=1, hard=False)

    scene cli3
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene cli4
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene cli5
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    stop music
    scene cli6
    with vpunch
    play sound "audio/20131106_elevator-door-closing_zoomh6xy-87444.mp3"
    li "{b}HEY WTF!{/b}"
    l "Oh, sorry!"

    scene cli7
    with dissolve
    l "*laugh* My bad I wasn’t looking, I almost bumped into you."
    l "(Damn, nice package..)"
    l "(... I really have to stop thinking like a bitch all the time.)"

    scene cli8
    with dissolve
    l "Hi, do you live here?"
    li "..."

    scene cli9
    with dissolve
    l "Hum... Hello?"

    scene cli10
    with dissolve
    li "... "
    l "(Wait a minute... Is this really happening? Is a futa actually ignoring me? )"
    
    scene cli11
    with dissolve
    play music "music/elevator-music-so-chill.mp3" fadein 1
    $ renpy.pause(delay=2, hard=False)

    scene cli12
    with dissolve
    play sound "audio/20131106_elevator-door-closing_zoomh6xy-87444.mp3" fadeout 1
    $ renpy.pause(delay=1.5, hard=False)

    scene cli13
    with dissolve
    $ renpy.pause(delay=1.5, hard=False)
    stop music

    scene cli14
    with dissolve
    play music "music/One Cool minute.mp3" fadein 1
    l "Would it have ripped your face off to answer?!"

    scene cli15
    with hpunch
    l "Bitch!"

    scene cli16
    with dissolve
    l "That's weird… This girl looks familiar, like I've seen her somewhere before..."
    l "Anyway, maybe it'll come back to me."

    scene cli17
    with dissolve
    play audio "audio/phone/GTA IV Ringtone - Hooker.mp3" volume 0.5
    $ renpy.pause(delay=3, hard=False)

    scene cli18
    with dissolve
    l "Who's texting me at this hour?"

    scene cli19
    with fade
    nvl_narrator "Victoria added Luna to the group"
    n_nvl e2m1 "Hey Luna, am I interrupting?"
    e_nvl "Not at all, boss. I'm not home yet."
    e_nvl "Were you thinking about me already?"
    n_nvl e1m2 "Maybe I was... I just added you to the girls’ file."
    n_nvl e1m2 "From now on, our Futa clients will be able to see your profile."  
    n_nvl e1m2 "Now it’s just a matter of waiting until one of them can’t resist booking you."
    e_nvl "Mmm, sounds exciting... I can’t wait to see who’ll be the first to try me out."  
    n_nvl e1m2 "I’ll message you as soon as one of them bites. Get some rest—you’ll need your energy."  
    e_nvl "Oh, don’t worry, boss. I’ll be ready."  

    scene cli20
    with dissolve
    l "And there you go, that was quick."
    l "Gotta say, I did pretty well in the job interview *laughs*."

    scene cli21
    with dissolve
    l "I don't have my keys...{w} Hopefully, Carissa was her usual careless self this time."
    l "1... 2..."

    scene cli22
    with fade
    play audio "audio/dorm-door-opening-6038.mp3"
    l "{size=20}Perfect!{/size}"
    l "{size=20}No one around, coast is clear.{/size}"

    scene cli23
    with dissolve
    l "{size=20}Now all I have to do is crawl into bed as if nothin—{/size} "

    scene cli24
    play audio "audio/light-switch-81967.mp3"
    play music "music/tense_strings.wav"
    l "{size=20}Oh!{/size} {w} Shit…"

    scene cli25
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene cli26
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene cli27
    with dissolve
    c "You're in a lot of trouble, young lady..."
    c "Your curfew was midnight, and here you are, stumbling in at 4 AM."

    scene cli28
    with dissolve
    c "I called you ten times with no answer! I was worried sick!"
    l "I’m sorry, my phone was on silent..."

    scene cli29
    with dissolve
    l "And I got stopped by this cop on the way home and..."

    scene cli30
    with dissolve
    "{i}In the grip of anger, Carissa took two steps forward without realizing it, nearly bringing herself face to face with the young girl.{/i}"
    c "And that took four hours?"
    l "N-No..."

    if choix21 == 1:
        scene cli31
        with dissolve
        stop music fadeout 2
        "{i}Being so close, Carissa feels something bothering her, or rather she can smell it.{/i}"
        $ renpy.notify ("🦋🦋🦋")
        play music "music/øneheart-this-feeling.ogg" fadein 1 volume 0.6
        c "*Snif snif*"
        c "Wait a minute..."

        scene cli32
        with dissolve
        l "huh? What's the matter with you?"
        c "Why do you smell like so many perfumes at the same time?!"
        l "Back off!"

        scene cli33
        with hpunch
        play audio "audio/clap.mp3"
        c "Who were you with? Were there Futanari?!"
        c "I CAN SMELL THEM ALL OVER YOU!"

        scene cli34
        with dissolve
        l "N-No, get off me! You’re hurting me!"
        "{i}Carissa’s grip on her wrist tightened, her eyes blazing with anger.{/i}"
        with vpunch
        c "ANSWER ME!"
        l "I've danced with people, that's probably why!"

        scene cli35
        with dissolve
        "{i}And also being so close... She also finally took notice of Luna's debauched outfit.{/i}"
        c "You went out like that?!"
        c "YOU LOOK LIKE A WHORE!!"

        scene cli36
        with vpunch
        play audio "audio/clap.mp3" volume 2
        l "That’s enough! {i}The girl pulls away sharply from Carissa's grip.{/i}"
        l "WHAT DO THEY PUT IN THE WATER IN THIS TOWN TO MAKE THE FUTA SO CRAZY?"

        scene cli37
        with dissolve
        l "You’re not my mother!!"

        scene cli38
        with dissolve
        "{i}Carissa froze at the weight of those words—far more painful than any physical blow.{/i}"
        "{i}She would have preferred being hit instead...{/i}"

        scene cli39
        with dissolve
        stop music
        play audio "audio/door-close.mp3" volume 2
        c "Wait... I-I’m sorry."

        scene cli40
        with dissolve
        c "..."

        scene cli41
        with dissolve
        c "*Sigh* Ah... Fuck."
    
    else:
        scene cli42
        with dissolve
        "{i}Being so close, She finally took notice of Luna's debauched outfit.{/i}"
        c "Wait... You went out dressed like that?"

        scene cli43
        with dissolve
        l "What? It's 2028, for god's sake! I'm not a nun in some damn convent!"

        scene cli44
        with dissolve
        c "Don't you dare speak to me like that! You're the one in the wrong here!"

        scene cli45
        with dissolve
        stop music fadeout 2
        c "..."

        scene cli46
        with dissolve
        play music "music/øneheart-this-feeling.ogg" fadein 1 volume 0.6
        c "(Hmmm... Fuck.)"

        scene cli47
        with dissolve
        c "(God this is so inappropriate, how can I have a hard-on in front of her?! She’s so...)"

        scene cli48
        with dissolve
        "{i}Driven by an irresistible animal instinct, Carissa gets dangerously close to her stepdaughter...{/i}"
        c "Hum... I mean..."

        scene cli49
        with dissolve
        c "You’re like my daughter and..."

        scene cli36
        with vpunch
        play audio "audio/clap.mp3" volume 2
        l "{i}The young girl abruptly disengaged herself from Carissa's grip, overcome by emotion.{/i}"
        l "I am NOT your daughter."

        scene cli38
        with dissolve
        "{i}Carissa froze at the weight of those words—far more painful than any physical blow.{/i}"
        "{i}She would have preferred being hit instead...{/i}"

        scene cli39
        with dissolve
        stop music
        play audio "audio/door-close.mp3" volume 2
        c "Wait... I-I’m sorry."

        scene cli40
        with dissolve
        c "..."

        scene cli41
        with dissolve
        c "*Sigh* Ah... Fuck."

    scene black
    stop music fadeout 1
    with fadehold
    play sound "audio/suspens/fx-cinematic-ringing-saw-blade-riser-effect-246590.mp3" volume 3
    $ renpy.pause(delay=2, hard=False)

    scene chapt3
    play sound "audio/suspens/braam-01-d-brvhrtz-226162.mp3" volume 0.3
    $ renpy.pause(delay=100, hard=False)

    $ slowdissolve = Dissolve(2.5)
    scene chap3warning with slowdissolve
    $ renpy.pause(delay=100, hard=False)

    scene chap3warning2
    with dissolve
    play sound "audio/suspense-001-102557.mp3"
    $ renpy.pause(delay=1000, hard=False)

    #reveil

    scene wu1
    stop music
    with fadehold
    play audio "audio/Classic Alarm Clock.mp3"
    $ renpy.pause(delay=3, hard=False)

    scene wu2
    with vpunch
    l "AAAAAAAAAAAH NO!! I DON’T WANT TO BECOME A SEX SLAVE FOR A FUTA MUMMY!!!!"

    scene wu3
    with dissolve
    l "Phew, easy it was just a dream, Luna...{w} But it feeled so real!"

    scene wu4
    with dissolve
    l "She was hot though... I mean... As much as a 5000 years old futa can be."
    "{i}The dream scene is currently in development and will be available later.{/i}"

    scene wu5
    with slideleft
    l "No one... She must already be at work."

    scene wu6
    with dissolve
    l "I’ve been such a jerk lately, I didn’t even ask her how things are going over there..."

    scene wu7
    with slideright
    play music "music/shower-in-bathroom2.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene wu8
    with dissolve
    l "I have an idea."

    scene wu9
    with dissolve
    l "I’ll stop by her work later today and apologize."

    scene wu10
    with dissolve
    l " After all, she only wants what’s best for me."
    stop music fadeout 1

    scene wu11
    with fade
    play music "music/scotch-and-soda.mp3" fadein 2
    l "And now for my favorite part of the day... choosing the outfit."

    scene wu12
    with dissolve
    l " It’s Sunday. The Lord’s Day. Maybe... just maybe, I should take it easy for once and actually dress appropriately..."

    scene wu13
    l "OH!"
    "{i}She freezes, her eyes catching something tucked away in the back of her closet.{/i}"
    l "Oh wow... I totally forgot about this suit!"
    l "I love it! But... maybe it’s a bit much?"

    scene wu14
    with dissolve
    "{i}With excitement, she pulls it out... It's absolutely not Sunday-appropriate.{/i}"

    $ slowdissolve = Dissolve(2.5)
    scene wu15 with slowdissolve
    l "Hmmf... *pant*"
    l "Where’s that goddamn zipper?!"

    scene wu16
    with dissolve
    l "Shit, this thing is *really* tight."

    scene wu17
    with dissolve
    l "Come on, tits—get in there!"
    l "Almost... just a little more!"

    scene wu18
    with dissolve
    l "And—tada! One more kilo and this would've been a lost cause."

    scene wu19
    with dissolve
    l "Damn, look at that. I’d fuck myself if I could."

    scene wu20
    with dissolve
    l "The way it hugs {i}everything{/i}... yeah, this outfit is pure sin."

    scene wu21
    with dissolve
    l "Hmm... but something’s missing. An accessory, maybe?"

    scene black
    with dissolve
    l "Speaking of sin... that gives me an idea."
    play audio "audio/searching-for-keys-102453.mp3"
    l "{i}She rummages through her jewelry box until her fingers brush against something familiar.{/i}"
    l "{i}With a sly little smirk, she lifts a necklace and fastens it around her neck.{/i}"

    scene wu22
    with dissolve
    if choix18 == 2:
        $ renpy.notify ("🦋🦋🦋")
        l "I know, I'm not religious, but it complements my outfit perfectly."
    else:
        l "There. It complements my outfit perfectly."

    scene wu23
    with dissolve
    l "Perfect. Now I'm back to being a good girl."
    l "I'm officially protected from hell..."

    scene wu24
    with dissolve
    l "...Even if I still look like a total slut. But I think it's still a way to spread some happiness around me."
    "{i}She strikes a pose, admiring her reflection, sinfully tight outfit, daring neckline, and now, a symbol of purity resting right in the middle of it all.{/i}"

    scene wu25
    with dissolve
    l "And now, the shoes... which will, of course, be heels."

    scene wu26
    with dissolve
    l "Because the only thing better than being a bitch..."
    play audio "audio/girl-laugh-6689.mp3"
    l "... is being a tall bitch. *laughs*"

    scene wu27
    with dissolve
    play audio "audio/kiss-sound-effect-43309.mp3"
    l "Muah! Bye, you sexy thing."

    scene wu28
    with dissolve
    l "Let’s get going! A bright new day begins!"
    play sound "audio/dorm-door-opening-6038.mp3"

    scene wu29
    stop music
    "???" "..."

    scene wu30
    with dissolve
    "???" "{i}Incroyable!{/i} I was just about to knock, what a delicious coincidence."

    scene wu31
    with dissolve
    "???" "How did you know I was here?"

    scene wu32
    with dissolve
    play music "music/Bond 77 (S31 re-edit).mp3" volume 0.5
    "???" "Hidden hallway cameras?"

    scene wu33
    with dissolve
    "???" "A sixth sense for danger?"

    scene wu34
    with dissolve
    "???" "{i}Très bien!{/i} Well planned, truly."
    "???" "You can never be too careful."
    "???" "Cartel hit squads, rogue agents... they do love a surprise visit."

    scene wu35
    with dissolve
    l "Lucky guess, I suppose. Who {i}are{/i} you?"

    scene wu36
    with dissolve
    "???" "Straight to the point. I like that in a woman."

    scene wu37
    with dissolve
    "???" "My maiden name... is Rouge."

    scene wu38
    play sound "audio/suspens/007 _ James Bond _ Theme (mp3cut.net).mp3" volume 0.5
    with dissolve
    viv "Viviane Rouge. Alias {i}La Spectre Rose.{/i}"
    viv "Former DGSE, yes, the French secret service. {size=20}Impressive I know...{/size}"

    scene wu39
    with dissolve
    l "..."

    scene wu40
    with dissolve
    viv "And, as fate would have it...{w=1} also your landlady."
    viv "I'm just here for a quick routine inspection, standard procedure after a new tenant moves in."
    viv "Just a quick tour, and you’re all set!"

    scene wu41
    with dissolve
    l "Oh, I’m really sorry, but I’m alone right now and was just heading out. Could we maybe do this another day?"
    viv "Of course, not a problem at all."

    scene wu42
    with dissolve
    l "Great, thanks... um—"
    viv "Viviane! {w}Viviane Rouge."

    scene wu43
    with dissolve
    l "Thanks, Viviane."
    
    scene wu44
    with dissolve
    viv "Have an adventurous day, young adventurer!"

    scene wu45
    stop music fadeout 3
    with dissolve
    viv "..."

    scene wu46
    with dissolve
    play sound "audio/suspens/007 _ James Bond _ Theme (mp3cut.net).mp3" volume 0.5
    viv "Time to launch Operation X."

    #bureau avocat

    scene co1
    with fadehold
    play music "music/keyboard-sound-200501.mp3"
    $ renpy.pause(delay=4, hard=False)

    scene co2
    with dissolve
    $ renpy.pause(delay=4, hard=False)

    scene co3
    with vpunch
    stop music
    c "Humf..."

    scene co4
    with dissolve
    play music "music/Freshly Squeezed (Instrumental).mp3" volume 0.6
    c "Ah, I can't concentrate, I can't get last night out of my head..."
    c "How could she say that to me?! I've always been cool with her... Maybe a little too much!"

    scene co5
    with dissolve
    play sound "audio/high-heels-46265.mp3" fadein 1
    "{i}Footsteps echo through the vast expanse of the law firm.{/i}"
    "{i}The way someone walks can speak volumes.{/i}"

    scene co6
    with dissolve
    play sound "audio/high-heels-46265.mp3" fadein 1
    "{i}Each step snaps against the floor like a whip, the rhythm so precise, so perfectly synchronized, it borders on mechanical.{/i}"

    scene co7
    with dissolve
    n "Well well well,Very impressive! I use to be the first at the office everyday... until now."
    n "So, how’s our new star doing?"
    c "Hello, Mrs. Bernstein."

    scene co8
    with dissolve
    play sound "audio/Yakuza Sound Effect.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene co9
    with dissolve
    n "Settling in well?"
    c "Yes, thank you!"

    scene co10
    with dissolve
    n "Oh! My… What is this?"

    scene co11
    with dissolve
    n "Who’s this stunning young woman?"
    c "That’s my stepdaughter, Luna..."

    scene co12
    with dissolve
    n "{i}Very{/i} pretty."
    n "And she seems to like big balls..."
    c "Yeah, it was during our vacation in Mauritius two years ago, she was adorable back then."

    scene co13
    with hpunch
    c "...Before she turned into a little pest!"

    scene co14
    with dissolve
    n "Is everything okay? You don’t look like yourself."
    c "Oh sorry, it’s just that I got a little carried away... We had a fight last night..."
    c "But I don’t want to bother you with it."

    scene co15
    with dissolve
    n "Oh, nonsense! None of that with me!"
    n "This is a Futanari firm, not some stuffy old office with bitter, uptight partners."
    n "What did you two argue about?"

    scene co16
    with dissolve
    c "Stupid things, She broke her curfew yesterday and was insolent."
    n "Don’t feel bad then, you did the right thing."

    scene co17
    with dissolve
    n "You have to be a little hard on them sometimes, it’s for their own good."

    scene co18
    with dissolve
    n "That’s what I would’ve done with her..."

    scene co19
    with dissolve
    n "...been very hard."
    n "Trust me, I know a thing or two about it."

    scene co20
    with dissolve
    n "I raised Futanari triplets, let me tell you, it was pure chaos when they all hit their teenage rebellion phase at the same time..."

    scene co21
    with dissolve
    c "Damn, I can’t even imagine. One teenage girl is tough enough, but three? And Futa on top of that."
    c "How did you manage that?"

    scene co22
    with vpunch
    n "Strict discipline, Carissa."
    c "*Gasp*"

    scene co23
    with dissolve
    n "Plus, we lived in a small, traditional suburb."
    n "I made them take on small jobs for the neighbors to channel their excess energy."
    n "Plenty of housewives needed an extra hand mowing lawns, cleaning pools, and so on while their husbands were at work."

    scene co24
    with dissolve
    n "I’ll never forget their big smiles every time they came home. Must’ve been the joy of a job well done..."
    n "They grow up so fast... I remember their Bat Mitzvahs like they were yesterday."

    scene co25
    with dissolve
    c "A job well done... Yes."
    c "(... or something else entirely.)"
    c "(Three teenage Futa full of hormones in a suburb full of housewives neglected by their husbands... )"
    n "Carissa? Are you daydreaming?"

    scene co26
    with dissolve
    c "No-no, not at all! It must’ve been a very lively neighborhood!"
    n "Oh, it sure was! There were lots of young kids, strangely, there was a baby boom when we moved here."

    scene co11
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene co27
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene co28
    with dissolve
    n "Carissa, do you know if Luna’s biological mother was Jewish?"

    scene co29
    with dissolve
    c "Huh? Uh... I don’t think so. Why?"

    scene co30
    with dissolve
    n "Too bad... {size=20}that would’ve been perfect.{/size}"

    scene co31
    with dissolve
    n "Anyway I’ll let you back to work, and bring her in someday!"

    scene co32
    with dissolve
    stop music fadeout 1
    n "I'd love to meet her in person."

    #scene prison
    if choix6 == 2:
        scene bp1
        with fadehold
        play music "music/Locked-Up.ogg" volume 0.3 fadein 1
        "{i}Flagstaff Correctional Facility for Women and Futanari.{/i}"

        scene bp2
        with dissolve
        b "Arrrrrrrrrrgh!"
        "???" "Nine!"

        scene bp3
        with vpunch
        b "{i}*breathing heavily*{/i} Huurgh!"
        "???" "Last one, come on!"

        scene bp4
        with hpunch
        b "AAAAAAAAAAH!"
        "???" "Yeah, that’s it!"

        scene bp5
        with fade
        "???" "Damn, that was 150 kilos! You're amazing."
        "???" "You futa are tough as nails, I wish I could have been born like you."

        scene bp6
        with dissolve
        "???" "I mean... Screwing these bitches with a strap-on or making them eat my pussy is one thing, but..."

        scene bp7
        with dissolve
        "???" "Fucking them with your own cock, filling them up, claiming them as yours... damn, that’s got to be pure ecstasy."
        b "You’re right, there's nothing better."
        b "Why are you here?"

        scene bp8
        with dissolve
        "Raquel" "What, you really don’t know me? I’m Raquel baby!"
        "Raquel" "I'm the only woman in Arizona who's ever raped a futa."

        scene bp9
        with dissolve
        b "Wait, are you serious bitch?"
        "Raquel" "I tell ya, it's a hundred percent true!"
        b "Tell me more..."

        scene bp10
        with dissolve
        "Raquel" "Yeah, it was a cute, uptight futa librarian."
        "Raquel" "I couldn't resist, I couldn't help myself."
        "Raquel" "I forced her to lie down between two empty shelves of books on tax regulations--the perfect place for no one to run into us hehe."

        scene bp11
        with dissolve
        b "Go on."
        "Raquel" "I ripped off her pants and putted her cock inside me."
        b "Hmm... Yeah... Continue."
        "Raquel" "Then... I started to ride her, big, brutal, heavy thrust."
        b "Nice... Then?"

        scene bp12
        "Raquel" "Then... It was over."
        with vpunch
        b "What the fuck! why!?"
        "Raquel" "You know what I said about no one ever coming into the tax-regulations section?"
        "Raquel" "Well, this time someone came, an old lady. Sooooo..."
        b "What?"
        b "Did you do her too?"

        scene bp13
        with hpunch
        "Raquel" "God sake no! {size=20}She wasn’t a futa...{/size}"

        scene bp12
        with dissolve
        "Raquel" "She wanted to know about the taxes involved in buying an ocean-going boat to sail around the world."
        "Raquel" "Trying to find something like that in Arizona’s regulations is as stupid as trying to sell warships to Switzerland..."

        scene bp14
        with dissolve
        b "Why?"
        "Raquel" "Because... there's no sea in Switzerland, just like in Arizo— Ugh, whatever!"

        scene bp15
        with dissolve
        "Raquel" "She started screaming, which alerted the security guard, and blah, blah, blah—you know the rest."

        scene bp16
        with dissolve
        "Raquel" "But I can tell you... given how hard she was the whole time, and the way she was eating me up with her eyes in the courtroom, she loved it."
        "Raquel" "Of course that little sadist didn’t admit it, and I ended up with 10 years in jail."

        scene bp17
        with dissolve
        b "Being impulsive in a public place, where witnesses could show up at any moment... Yeah, that’s what screwed me over too."
        "Raquel" "Oh really? What happened?"
        b "I was on the subway, looking for a target for my usual daily groping session."

        scene bp18
        with dissolve
        b "And then I find the ideal girl, a young white one with a dream body, if you'd seen her, a real goddess with insane curves and a slutty dress."
        b "The icing on the cake is that she seems to be all alone, so I approach her slowly from behind."

        scene bp19
        with dissolve
        b "Then I start grabbing her tits, my god those tits.... I can still feel them in my hands."
        b "She doesn't protest much, so I try to take it to the next level and..."

        scene bp20
        "Raquel" "And?!..."
        b "She had more guts than I thought, she pushed me away brutally... And it turned out she wasn't alone either."

        scene bp21
        with dissolve
        b "This crazy Arabic Bruce Lee chick came out of nowhere... fast as hell!"
        b "I didn’t even see her coming before she kicked me right in the face!"
        "Raquel" "Damn, she must’ve been a total powerhouse to take you down like that!"
        "{i}Bobby shifts uncomfortably, scratching the back of her head.{/i}"
        b "Uh... yeah. She was huge..."
        b "(No way I tell her that it was actually a tiny teenage girl. )"

        scene bp22
        with hpunch
        b "Those two are gonna pay for sending an upstanding citizen like me into this hellhole!"
        "Raquel" "Well, you did say you wanted to grop—"

        scene bp23
        b "I'll find them... starting with that bitch with the perfect body. I know exactly which subway line she takes..."
        "Guard" "Promenade’s over, scum! Move your asses!"

        scene bp24
        with dissolve
        "Raquel" "{i}*smirk*{/i} ...Yeah, but you’re stuck here, come." 

        scene bp25
        with fade
        stop music fadeout 2
        b "Not forever, one day I'll get out."
        b "Oh wait... I almost forgot about that..."
        "Raquel" "What?"

        $ slowdissolve = Dissolve(2.5)
        scene bp26 with slowdissolve
        play audio "audio/Girl Humming Sound Effect.mp3" volume 2
        "{i}*The girl is humming.*{/i}"

        scene bp27
        with dissolve
        "???" "(I can't believe they put me in this coed prison... )"
        "???" "(I need to call my mom, she has to get the lawyer on this as soon as possible before...)"

        scene bp28
        with dissolve
        b "Hey, you. New girl."

        scene bp29
        with dissolve
        play music "music/Prison-Break-OST-06-T-Bag_s-Coming-For-Dinner.ogg"
        "???" " (Oh shit, no... )"
        "Raquel" "You shouldn't stay by yourself in a place like this, it's full of wolves here."

        scene bp30
        with dissolve
        b "So what could a sweet-looking girl like yourself have done to end up in prison?"

        scene bp31
        with dissolve
        "???" "Well... I-I’ve—"
        b "Stop. Doesn't matter now."
        b "I've seen that pretty little face, and that’s all I need to know."
        b "Listen up, newbie. In this joint, you need a protector."
        b "And there’s nothing better than a tough futanari who knows how things work around here."

        scene bp32
        "Raquel" "{i}*muttering*{/i} {size=22}You’ve been here two days...{/size}"

        scene bp33
        b "What’s your name?"
        "???" "Em—"
        b "Stop. I don’t really give a shit."

        scene bp34
        with dissolve
        b "I’m Bobby. That’s the only name that matters."

        scene bp35
        with dissolve
        b "The one you’ll be screaming soon enough."
        b "After your shower, come to my cell."
        "???" "Um... Maybe we can work something out? Please..."
        "???" "I—I come from a wealthy family. Maybe my mother could... pay you. Give you whatever you want..."

        scene bp36
        "Guard" "Damn."
        "Guard" "Did I missed it?"

        scene bp37
        with dissolve
        "Raquel" "What?"
        "Guard" "The meeting of the prison’s baddest bitches."

        scene bp38
        with dissolve
        "Guard" "I’m an honorary member, you know... Maybe I should put in a little extra effort to keep my status."

        scene bp39
        with dissolve
        "Guard" "You, the Futa. I know your kind thinks with their dicks, but try using your brain for once."

        scene bp40
        with hpunch
        "Guard" "Move! Didn't you hear the call?"

        scene bp41
        with dissolve
        b "{size=20}Don’t forget, after the shower I want you in my cell, don’t make me go after you.{/size}"

        scene bp42
        with fade
        "Emily" "Oh no fuck, fuck, fuck! what am I going to do?!"
        "Raquel" "Tch... I had my eye on this one."
        b "Heh, too bad. She's mine now."
        stop music fadeout 2
        b "I might leave you some scraps... but don’t count on it."

        scene bp43
        with fadehold
        play music "music/Prison-Break-OST-02-Strings-Of-Prisoners.ogg" volume 0.5
        $ renpy.pause(delay=3, hard=False)
    
        $ slowdissolve = Dissolve(2.5)
        scene bp44 with slowdissolve
        play audio "music/shower-in-bathroom2.mp3" volume 0.5
        $ renpy.pause(delay=5, hard=False)
    
        $ slowdissolve = Dissolve(2.5)
        scene bp45 with slowdissolve
        b "I’ll get my revenge..."

        $ slowdissolve = Dissolve(2.5)
        scene bp46 with slowdissolve
        b "You’ll pay, bitch, just wait."

        scene bp47
        with dissolve
        $ renpy.pause(delay=100, hard=False)

        scene bp48
        with dissolve
        $ renpy.pause(delay=100, hard=False)

        scene bp49
        with dissolve
        stop music fadeout 2
        $ renpy.pause(delay=100, hard=False)

        scene bp50
        with dissolve
        play music "music/One Cool minute.mp3" fadein 1 volume 0.5
        "Fanny the futa" "(Curvy asian chick... My favorites. )"

        scene bp51
        with dissolve
        $ renpy.pause(delay=100, hard=False)

        scene bp52
        with dissolve
        "Fanny the futa" "Oops... I dropped my soap~ how clumsy I am!"

        scene bp53
        with dissolve
        "Fanny the futa" "Hey, sweetie... mind picking it up for me?"
        "Girl" "H-Huh...?"

        scene bp54
        with dissolve
        "Fanny the futa" "Now."
        "Girl" "O-Okay..."

        scene bp55
        with dissolve
        "Fanny the futa" "Mmm, yeah... just like that. Nice and slow. Take your time~"
        "Fanny the futa" "You seem to be struggling. Here, let me help you."

        scene bp56
        with dissolve
        "Fanny the futa" "That was so nice of you... I think it’s only fair I return the favor."
        "Girl" "Nah, it’s okay, no need!"
        "Fanny the futa" "Tsk, tsk... I insist! Hygiene is important, after all..."
        "Fanny the futa" "So how about I thoroughly clean every inch of your pussy... With my cock? Sounds fair, right?"
        "Girl" "{b}W-Wait! No!{/b}"
        "{i}Fanny doesn’t let her finish, she's thrusting her cock deep into her already-soaked pussy from the hot shower.{/i}"
        play audio "audio/lewd/660305__lovecraft_xavier__moan.ogg"

        scene bp60
        with hpunch
        "Girl" "{b}Ohh!{/b}"
        "Fanny the futa" "Ohh yes! Wet and tight as I like... Is it because of the shower or you really wanted this? Huh?"

        scene bp58
        with dissolve
        "Girl" "S-Sho-Shower!"
        "Fanny the futa" "You lying bitch."

        scene bp59
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene bp57
        with dissolve
        play audio "audio/lewd/sex01.ogg" volume 0.5
        "Fanny the futa" "How dare you tease me like that with that big ass, eh?!"

        scene bp59
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene bp57
        with dissolve
        play audio "audio/lewd/660305__lovecraft_xavier__moan.ogg" volume 3
        "Fanny the futa" "This isn’t some anime, Miss Slutty Asian Chick!"

        scene bp59
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene bp57
        with dissolve
        "Fanny the futa" "You really think I’m just gonna sit here blushing while you shake those round, yellow tits?!"

        scene bp61
        with dissolve
        "Fanny the futa" "Come on! Tell me to stop in Japanese, that shit turns me on!"
        "Girl" "I-I’m f-from N-New Yorkkkkkk!!"

        scene bp62
        with dissolve
        b "Hi, Fanny."
        b "The guard's gone for a piss, I'd say you've still got 2 minutes."

        scene bp63
        with dissolve
        "Fanny the futa" "Hey, Bobby! Thanks."   
        "Fanny the futa" "Want a piece?"

        scene bp64
        with dissolve
        b "Thanks, but I've already made arrangements."

        scene bp65
        with dissolve
        "Fanny the futa" "Hey, you—say hello to Bobby!"
        "{i}She grabs the girl's mouth, forcing it open.{/i}"
        "Fanny the futa" "Come on! Say it!{w=0.5} Kon{w=0.5}-ni{w=0.5}-chi{w=0.5}-waaaaa!"
        "Girl" "Hnnngh!... You're...{w=0.5} so{w=0.5} hard{w=0.5} inside{w=0.5} meee!"

        scene bp58
        with dissolve
        "Fanny the futa" "Huh, that's not good."

        scene bp66
        with dissolve
        "Fanny the futa" "Maybe your mouth need to be cleaned too..."

        scene bp67
        with dissolve
        "Fanny the futa" "Bite this!"
        play audio "audio/coughgag.mp3"
        "Girl" "HMMMMFUC!!"

        scene bp68
        with dissolve
        "Fanny the futa" "I swear I’ll make you speak Japanese after pounding you harder!!"
        play sound "audio/lewd/sex01.ogg" volume 0.5

        scene bp69
        with vpunch
        play audio "audio/slap.mp3"
        "Girl" "AAAAAAH SHIT!!!"

        scene bp68
        with dissolve
        $ renpy.pause(delay=2, hard=False)

        scene bp69
        with vpunch
        play audio "audio/slap-46792.mp3"
        "Girl" "F-fuck stop!"
        "Fanny the futa" "Still no? Fine... I'll use my special mating press."
        "Fanny the futa" "I want you to know that you brought this entirely on yourself."

        scene bp68
        with dissolve
        play audio "audio/lewd/sex_rough01.ogg" volume 0.5
        $ renpy.pause(delay=0.5, hard=False)

        scene bp69
        with vpunch
        $ renpy.pause(delay=0.5, hard=False)

        scene bp68
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene bp69
        with hpunch
        $ renpy.pause(delay=0.5, hard=False)

        scene bp68
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene bp69
        with vpunch
        play audio "audio/lewd/660305__lovecraft_xavier__moan.ogg"
        $ renpy.pause(delay=0.5, hard=False)

        scene bp68
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene bp69
        with hpunch
        $ renpy.pause(delay=0.5, hard=False)

        scene bp71
        with vpunch
        play audio "audio/yamete kudasai sound effect.mp3"
        "Girl" "Yamete kudasai!!!"
        "Fanny the futa" "Ah! See?! I knew you could do it!"

        scene bp72
        with dissolve
        stop music
        "Fanny the futa" "Now all I have to do is dye your hair pink and call you {i}Sakura{/i}!"

        scene bp73
        with dissolve
        "Fanny the futa" "Shit I’m coming!"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene bp74 with flashbulb
        play sound "audio/lewd/orgasm01.ogg"
        "Fanny the futa" "AH! TAKE THIS IN YOU ASIAN WOMB! SLUT!"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene bp75 with flashbulb
        play audio "audio/grunt01.ogg"
        "Girl" "N-NOT INSIIIIIIIIIIIIDE!!"
        "Fanny the futa" "Too late for that..."

        scene bp76
        with dissolve
        "Fanny the futa" "Ah it's been so long... God bless co-ed prisons."

        scene bp77
        with vpunch
        play music "music/tense_strings.wav"
        "Guard" "Oh, for fuck’s sake, not again! We need backup! Showers, Sector 4!"

        scene bp78
        with dissolve
        "Guard" "A Futanari is {i}‘attacking’{/i} another inmate... again!"
        play music "music/This-Is-War.ogg" fadein 3 volume 0.8

        $ slowdissolve = Dissolve(4.0)
        scene bp79 with slowdissolve 
        $ renpy.pause(delay=3, hard=False)

        $ slowdissolve = Dissolve(2.0)
        scene bp81 with slowdissolve
        $ renpy.pause(delay=4, hard=False)

        $ slowdissolve = Dissolve(2.0)
        scene bp80 with slowdissolve
        $ renpy.pause(delay=4, hard=False)

        $ slowdissolve = Dissolve(2.0)
        scene bp82 with slowdissolve
        $ renpy.pause(delay=4, hard=False)

        $ slowdissolve = Dissolve(2.0)
        scene bp83 with slowdissolve
        "???" "Oh my God! You're Catherine Dillinger, the famous bank robber! Got any advice for me?"

        scene bp84
        with dissolve
        "Catherine" "I robbed my first store the day my father died."
        "???" "{i}*chuckle*{/i} What?! Why?"

        scene bp85
        with dissolve
        "Catherine" "Because sacrilege makes the perfect alibi. Never forget that."

        scene bp86
        with dissolve
        "Catherine" "But they caught me in the end, so..."
        "???" "Yeah, but way later than me! Haha!"

        scene bp87
        with dissolve
        stop music fadeout 3
        $ renpy.pause(delay=3, hard=False)

        scene bp88
        with vpunch
        play audio "audio/lewd/sex01.ogg" volume 0.3
        "Raquel" "Sorry, this area’s off-limits."

        scene bp89
        with dissolve
        "???" "What?! Let me through, this is my cell!"

        scene bp90
        with dissolve
        "Raquel" "Sorry, but Bobby’s busy right now..."
        "???" "What’s that noise? What’s going on in there?!"

        scene bp91
        with dissolve
        "Raquel" "She’s just explaining the rules to the new girl."
        stop music fadeout 1
        "Raquel" "Might take a while. Sorry."
        play music "music/Ben Frost - Stomp (mp3cut.net).mp3"

        scene bp92
        play sound "audio/lewd/sex_rough02_deep_voice.ogg"
        b "Oh yeah keep squirming! That makes it more exciting!"

        scene bp93
        with dissolve
        b "You little fucktoy, you’re so light! I could break you in two if I’m not careful!"
        "Emily" "T-T-That hurt so much! You’re tearing-g me apart!!"
        b "Oh yes... It's because you've got such a tiny little pussy... Such a good grip!"

        scene bp94
        with dissolve
        "Emily" "PLEASE STOOOP!!!"
        b "Fine... Let’s change position, but don’t count on me to stop."

        scene bp95
        with fade
        play audio "audio/lewd/sex01.ogg" volume 0.5
        b "Is that better?"

        scene bp96
        with dissolve
        play sound "audio/moan01.ogg" volume 1
        "Emily" "NOOOOOOOOOOOO!"

        scene bp97
        with dissolve
        b "Tsss... I see, you're just an ungrateful little bitch."
        b "Don't count on me to be nice from now on."

        scene bp99
        with dissolve
        "Emily" "W-Wait no! It feels... G-Good!"
        b "Liar."
        stop audio

        scene bp98
        with dissolve
        play sound "audio/lewd/sex_rough02_deep_voice.ogg"
        b "Too late for playing the good girl now."

        scene bp100
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene bp98
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene bp100
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene bp98
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene bp103
        with hpunch
        b "I'm going to train my cardio on your little ass!"
        b "I need to be in top shape when I get my hands on that Luna bitch!"
        stop music fadeout 3
        "Emily" "W-What?! Ah... what are you t-talking about—"

        scene bp101
        play music "audio/lewd/sex01.ogg" volume 0.3
        "???" "Damn, she’s going on really hard on her."

        scene bp102
        with dissolve
        "Raquel" "You know how the youngster are nowadays, you have to be hard on them to get some result..."
        b "{size=20}Kiss me!{/size}"
        "Emily" "{size=20}No way!{/size}"
        stop music

        scene bp104
        play audio "audio/lewd/sex_rough02_deep_voice.ogg"
        "Emily" "It's my first kiss! Please don't! I want to give that to my boyfriend!"
        play music "music/Ben Frost - Stomp (mp3cut.net).mp3"
        b "Oh, you turn me on even more by saying that..."

        scene bp105
        with dissolve
        b "Open your mouth."
        "Emily" "Humf...Fine-ah..."
        "{i}Despite a few token protests, Emily obeyed obediently, her mind already clouded by the pleasure that had taken the place of the pain.{/i}"

        scene bp107
        with dissolve
        "{i}Bobby loved it.{/i}"
        "{i}Now penetrating the girl's mouth as well as her pussy, stealing the first kiss from this little unknown boyfriend...{/i}"

        scene bp106
        with dissolve
        "{i}It was truly ecstatic for Bobby, because what the Futa was really looking for in sex... Was above all a feeling of absolute power.{/i}"

        scene bp108
        with dissolve
        "{i}Bobby takes advantage of her dominant position to get as much saliva into the girl's mouth as possible.{/i}"
        "{i}Holding her head firmly in place with her powerful hand, forbidding her to break contact and forcing her to swallow it all...{/i}"

        scene bp109
        with dissolve
        play audio "audio/lewd/sex_rough01.ogg" volume 0.5
        "{i}At the same time, she continued to lash out on the girl with powerful strokes.{/i}"
        "{i}With hard, rough dick pounding, that could make outside ears think someone was being brutally beaten in here.{/i}"

        scene bp110
        with dissolve
        b "Look at you... You cockdrunk little whore."
        b "Seems like getting fucked by my dick is the best thing you've ever experienced."

        scene bp111
        with dissolve
        b "Your little toes are wiggling with pleasure, you like it when I treat you rough like this, don't you?!"
        b "Or is it maybe being used like a toy by a Futa... Such a shameful girlfriend you are."

        scene bp112
        with dissolve
        play sound "audio/lewd/orgasm03.ogg"
        "Emily" "*moan* Ohhh!"

        scene bp113
        with dissolve
        b "That’s such a cute moan. Is it starting to feel good when I bang your womb?"

        scene bp114
        with hpunch
        play sound "audio/slap.mp3"
        b "Let me give it a harder PUSH!"

        scene bp110
        with dissolve
        play sound "audio/lewd/660305__lovecraft_xavier__moan.ogg" volume 2       
        "Emily" "Fuuuck!"

        scene bp115
        with dissolve
        play sound "audio/lewd/698526__magicalmysticva__female-sexual-moan-sound-effect-sample.ogg" volume 5
        b "Hey, you want to get ouf of here? I think I have an idea."
        "Emily" "YYYYYYYYYES please! I just want to leave this place f-fast!"
        b "A girl named Katia got out of prison yesterday... Do you know why?"

        scene bp113
        with dissolve
        "Emily" "W-Why?!!"

        scene bp114
        with dissolve
        b "The guards found out her futa cellmate had impregnated her."

        scene bp113
        with dissolve
        b "They immediately transferred her to a low-security facility. A real paradise."

        scene bp114
        with dissolve
        "Emily" "Ah!... Wait a minute..."

        scene bp113
        with dissolve
        b "Ok the plan is quite simple..."

        scene bp114
        with dissolve
        b "I will fuck an entire nursery inside of you."

        scene bp113
        with dissolve
        "Emily" "{b}What?!{/b}"

        scene bp114
        with dissolve
        b "I’m sure they’ll give you an out of prison card if they see you’re pregnant!"

        scene bp110
        with vpunch
        "Emily" "NO! I’m too young to be a baby momaaaaaaaaa!"

        scene bp114
        with dissolve
        b "Ok as you want... but I hate to waste."

        scene black
        with vpunch
        b "Com’here!"

        scene bp116
        with dissolve
        b "The food in prison isn't healthy enough for a growing girl like you."
        b "From now on I'll feed you an extra portion of my own."

        scene bp117
        with dissolve
        "Emily" "Wait... what? You want me to eat... T-t-this?"
        b "Of course!"

        scene bp118
        with dissolve
        b "You think my high-quality mashed potatoes are going to end up in the toilet? No way."

        scene bp119
        with dissolve
        b "It’s meant for you. All of it."
        b "And I want to see you take every bit without wasting a drop."
        "Emily" "But that's disgusting!"

        scene bp120
        with dissolve
        b "Oh I see..."
        b "Maybe you've changed your mind and want to carry my little babies?"
        b "I'd love to impregnate that pretty pink little pussy..."

        scene bp121
        with dissolve
        "Emily" "No no!... Um... I'm actually really hungry!"
        b "I knew you were a good girl."
        b "Massage my balls now."

        scene bp122
        with dissolve
        b "Don't be afraid, these balls are made of steel, you can feel how full they are, eh?"
        "Emily" "Y-yes it’s really heavy-"
        b "From now on, you'll give me half of all your meals, and all your desserts too, hehe."

        scene bp119
        with dissolve
        "Emily" "But... I'm going to starve to death! Please don't do this!"

        scene bp124
        with dissolve
        b "Exactly."
        b "I'll starve you."
        b "I want to put you in a situation where you're begging me to let me feed you..."
        b "I want you to salivate just thinking about the delicious creamy food inside my balls... Oh yes, it'll be great!"
        "{i}Diabolical even, Bobby could clearly show some inspiration in the way she dominate her bitches.{/i}"

        scene bp123
        with dissolve
        b "{b}Ah just talking about that makes me crazy! I'm going to cum right now!{/b}"
        b "I'll make you lick on the floor everything you've missed so you better open wide, Bitch!"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene bp125 with flashbulb
        play sound "audio/grunt01.ogg"
        b "Oh yes! You're in luck, this one is thick and creamy just right, you'll love it!"
        "{i}Despite the spasms of pleasure, the futa managed to ejaculate her first load directly into poor Emily's mouth.{/i}"
        "{i}Bobby's cum was so thick and sticky that it clung directly to the girl's tongue.{/i}"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene bp126 with flashbulb
        play sound "audio/splattt-6295.mp3"
        "{i}The viscous texture and bitter taste disgusted her.{/i}"
        "{i}And she sharply tried to turn her head away from the second jet, which came crashing down on her angelic face.{/i}"
        with vpunch
        "Emily" "Eww!! this is horrible!"

        scene bp127
        with vpunch
        b "Hey come back here! I'm not done!"
        b "Good girls finish all their food!"
        "{i}Bobby continued to ejaculate into her mouth with powerful jets of sperm that didn't seem to weaken...{/i}"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene bp128 with flashbulb
        "Emily" "HoW cAn YoU sTiLL bE cUmMinnnnnnnnng!"
        b "It’s that look of disgust on your face, it just makes me want to give you more!"

        scene bp129
        with fade
        "{i}Then, after yet more powerful spurts, Emily's mouth was filled to the brim...{/i}"
        "{i}Each gag of disgust makes the thick Futa sperm bubble and gurgle in her mouth.{/i}"
        "{i}She looks disgusted by the taste and seems just seconds away from spitting it all out.{/i}"
        b "No, no, no, young lady. You're going to make an effort to keep everything..."
        b "Here's a tip: wiggle that little tongue of yours to break up the bigger chunks..."
        b "Shit! That’s salmon I just ejaculated! I swear I can see them trying to jump their way out of here!"

        scene bp130
        with dissolve
        b "You know what to do with that wonderful soup I just gave you, right?"
        b "Swallow."
        "{i}Bobby's voice is impatient and full of excitement, you can tell she's enjoying every second of this twisted show.{/i}"

        scene bp131
        with dissolve
        play audio "audio/gulp.mp3"
        "Emily" " (Fuck, it feels like her cum is alive and clinging to my throat.)"
        "{i}You can see the real effort on her face.{/i}"
        b "God... So sloppy... I love this shit."
        "{i}Bobby was seriously pent up, it's like trying to swallow glue.{/i}"
        "{i}Getting it all down is a real ordeal.{/i}"
        play audio "audio/gulp.mp3" volume 2
        "{i}After one last gulp, loud and strained, she finally managed to finish.{/i}"
        b "Are you going to thank me for this copious meal?"

        scene bp132
        with dissolve
        b "By the way, was it good?"
        "Emily" "Oh y-y-yes, it was... delicious! Thank you Bobby!"
        b "Show me."

        scene bp133
        with dissolve
        play sound "audio/cough-cough-103526.mp3"
        "Emily" "Ahhhhhh *cough cough*"
        b "Nice. You finished your plate like a good girl."

        scene bp134
        with vpunch
        "Raquel" "Oh shit..."

        scene bp135
        with dissolve
        "Raquel" "{size=21}Go tell Bobby right away that we have company.{/size}"
        "Guard" "Why are you looking at me like that! Go back to your cells, you maggots!"

        scene bp136
        with fadehold
        "Guard" "What the hell?!"

        scene bp137
        with dissolve
        "Guard" "What happened to her? What's on her face?"
        b "She tripped over a tube of toothpaste and got it all over her."

        scene bp138
        with dissolve
        "Guard" "Why are you sweating?"
        b "H-ha, hum... I just carried her here so she could rest for a bit."
        b "That new girl weighs more than she looks."
        b "I took good care of her... even gave her a nice, {i}hard{/i} chocolate bar."
        b "She was so {i}hungry{/i} for it... Right, Emily?"

        scene bp137
        with dissolve
        "Emily" "Y-Yes... It was very good. I can still feel the taste... on my tongue..."

        scene bp139
        with dissolve
        "Guard" "You’re so full of shit..."
        "Guard" "Thankfully I won't have to put up with you anymore."
        b "What’s that supposed to mean? Am I being transferred?"
        "Guard" "No... You’re being released. Early."

        scene bp140
        with hpunch
        b "What?!"

        scene bp141
        "Emily" "{size=22}Thanks god!{/size}"

        scene bp139
        with dissolve
        "Guard" "Yeah. Thank the damn new futanari legislation."
        "Guard" "Prisons are overflowing with Futa sex offenders. They need the space."
        "Guard" "And believe it or not... you're listed among the least dangerous. {size=22}That says a lot...{/size}"
        "Guard" "Get your ass over here."

        scene bp142
        with dissolve
        "Guard" "I hope I never see your face in here again... though something tells me I will."
        b "Oh, you’ll miss me. But first, I’ve got something important to take care of."

        scene bp143
        with dissolve
        "Raquel" "Make her squeal for me, okay?"
        b "Oh, I will… And by the way, little Emily is yours. Think of her as my parting gift."
        "Raquel" "You may not have been here long, but you became one of our best. Thank you... truly."

        play sound "audio/jaildoorclose-6173.mp3" volume 5.0
        scene black
        play music "music/heavy-rain-116612.mp3"
        "Guard" "Go to hell, futa trash."

        $ slowdissolve = Dissolve(2.5)
        scene bp144 with slowdissolve
        $ renpy.pause(delay=4, hard=False)

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play sound "audio/thunder-for-anime-161022.mp3" volume 2.0
        scene bp145 with flashbulb
        $ renpy.pause(delay=4, hard=False)

        scene bp146
        with dissolve
        b "Yes..."
        b "It feels good to have the wind and rain on my face again after all this time."

        scene bp147
        with dissolve
        play sound "audio/thunder-for-anime-161022.mp3" volume 2.0
        b "Can you hear that thunder? That’s the sound of my anger echoing through the sky!!!"
        b "I'M COMING TO FUCK YOU LITTLE BITCH!!!"

        scene bp148
        with dissolve
        b "..."

        scene bp149
        with dissolve
        b "But first I need to find a coat..."
        stop music

    else:
        scene black
        $ renpy.pause(delay=3, hard=False)

    # scene clip
    
    scene jt21
    play sound "audio/tv-white-noise-152056.mp3"
    $ renpy.pause(delay=1, hard=False)
    stop sound

    scene cpsc7
    play music "music/Britney-Manson-FΛSHION-_Single_-2023_.ogg" volume 0.3
    "Reporter 1" "Piper Snake swept the entire Futanari category, taking home every award—including Best Scene for “Double Fantasy: The Futa Affair.”"
    "Reporter 2" "What a scene! I’ve watched it at least fifty times. Honestly, it’s incredible what the human body can endure."

    $ slowdissolve = Dissolve(2.0)
    scene cpsc8 with slowdissolve
    "Reporter 1" "Rumor has it Lisa Foxx stormed out of the Hilton Palace, where the AVN 2028 ceremony is being held."
    "Reporter 1" "... right after Piper was crowned Best Futa Performer of the Year."
    "Reporter 2" "Not surprised. Lisa’s always been hot-blooded, and with her new rivalry against Piper for the throne? Things are only going to get steamier."

    $ slowdissolve = Dissolve(2.0)
    scene cpsc9 with slowdissolve
    "Reporter 1" "No surprises on the female front—Angela White just picked up her 15th AVN trophy."
    "Reporter 2" "Yeah, it’s starting to feel a little too predictable. There’s just no real competition anymore..."

    $ slowdissolve = Dissolve(2.0)
    scene cpsc10 with slowdissolve
    "Reporter 1" "Haha, look at her!"
    "Reporter 2" "Piper just can’t help herself! She’ll go for a pair of buttocks no matter what, even if they’re made of gold!"

    $ slowdissolve = Dissolve(2.0)
    scene cpsc11 with slowdissolve
    "Reporter 1" "Don’t get me wrong, I love Angela—but it’s time for a fresh face to rise."
    "Reporter 1" "The industry needs a new queen."
    "Reporter 2" "Yes—and I’m sure Piper and Lisa wouldn’t mind some fresh meat on the scene either..."
    stop music

    scene jt21
    play sound "audio/tv-white-noise-152056.mp3"
    $ renpy.pause(delay=1, hard=False)
    stop sound

    scene cpsc33
    play music "music/suspens.mp3"
    "Journalist" "... Disturbing reports coming in of clashes between Red Army units in the heart of Moscow!"
    "Journalist" "You heard that right! Soviet soldiers are fighting each other as we speak..."
    stop music

    scene jt21
    play sound "audio/tv-white-noise-152056.mp3"
    $ renpy.pause(delay=1, hard=False)
    stop sound

    scene cpsc1
    play music "music/♫ Eerie And Mysterious Music ♪ - Searching.mp3"
    "Crawford" "Look at that face."
    "Crawford" "Does that look like someone announcing a national tragedy?"
    "Crawford" "No... that's the face of a sociopath."

    scene cpsc2
    with dissolve
    "Crawford" "Folks, meet President Harper, the man who claims to ‘love democracy.’"
    "Crawford" "By the way... the CEO of the company that built this very drone you’re looking at?"
    "Crawford" "He’s a close friend of Harper’s... and a major backer of his campaign."
    "Crawford" "Just one of many in his infamous ‘network.’"

    scene cpsc3
    with dissolve
    "Crawford" "... He also just happens to be locking up his political opponents... you know, for ‘national security’ reasons! How convenient!"

    scene cpsc4
    with dissolve
    "Crawford" "Oh, but don’t worry! These aren’t camps!"
    "Crawford" "They’re just... ‘temporary patriotic housing units’ for ‘troublemakers’ who ‘dare to question’ his authority."
    stop music fadeout 2
    "Crawford" "Feeling safer yet, America?"

    scene cpsc5
    play music "music/Semper-Fidelis-John-Philip-Sousa.ogg"
    with dissolve
    "Crawford" "I didn’t serve in the Marines just to watch my country turn into a damn dictatorship!"
    "Crawford" "We deserve better than this paranoid little tyrant."
    "Crawford" "We need real strength, real leadership, and let’s be honest..."

    scene cpsc6
    with dissolve
    "Crawford" "Never has the Republican Party been better represented than by an elephant... strong, bold, and, well... a magnificent long trunk."

    scene cpsc5
    with dissolve
    "Crawford" "Vote Crawford for President! Because America should stand tall, not cower behind barbed wire!"
    stop music

    scene jt21
    play sound "audio/tv-white-noise-152056.mp3"
    $ renpy.pause(delay=1, hard=False)
    stop sound

    scene sydney
    play audio "audio/Sydney Sweeney Has Great Jeans.mp3" volume 2
    $ renpy.pause(delay=3, hard=False)

    scene jt21
    play sound "audio/tv-white-noise-152056.mp3"
    $ renpy.pause(delay=1, hard=False)
    stop sound

    scene cpsc12
    play music "music/tense_strings.wav"
    "Charles" "Demographics are crashing, Katie."
    "Charles" "Guys aren't chasing girls anymore—they say it's “too much work.”"
    "Charles" "And honestly? I kinda get it. Women’s standards have gone completely off the rails."
    "Charles" "So what do these boys do? They give up on dating and line up to become futa’s little sissies, by the thousands!"
    "Charles" "They’re everywhere now—no matter where you go, you run into them!"

    scene cpsc13
    with dissolve
    "Charles" "A sissy on the left, moaning as a futa gropes him in broad daylight!"

    scene cpsc14
    with dissolve
    "Charles" "One on the right, blowing a futa like it’s the most natural thing in the world!"

    scene cpsc15
    with vpunch
    "Charles" "These boys could be your sons! We need to do something, NOW!"

    scene cpsc16
    with hpunch
    "Charles" "Instead, they should be looking to fuck hot, sexy women like you Katie!!"
    "Katie" "{b}Excuse me?!{/b}"
    "Charles" "It's also your duty to put them back on the right track, you have to give them a chance!"

    scene cpsc17
    with dissolve
    "Katie" "Ahem...Thank you, Charles, for those interesting facts about the 'SissieMaxxing' movement."
    "Charles" "Thanks to you, katie."

    scene cpsc18
    with dissolve
    "Katie" "And now, let's move on to the weather with..."

    scene cpsc19
    with dissolve
    "Charles" "Futa BBC… {w=1.5}Fucking… {w=1.5}Middle aged man…{w=1.5} Like a slut…{w=1.5} Oh yeah that’s good."

    scene cpsc20
    with dissolve
    "Katie" "Um… Charles, you forgot to disconnect."
    "Charles" "Oh."
    stop music

    scene jt21
    play sound "audio/tv-white-noise-152056.mp3"
    $ renpy.pause(delay=1, hard=False)
    stop sound

    scene cpsc21
    play sound "audio/tv-news-opener-ident-logo-154236.mp3"
    $ renpy.pause(delay=5, hard=False)

    play music"music/broadcast-news.mp3"
    scene cpsc22
    with dissolve
    "Jack" "Welcome back to FBS News!"
    "Jack" "We’d like to start by saying thank you. Our channel keeps growing, and it’s all thanks to you!"
    "Jack" "Even though you're oh-so-subtle with your constant reminders and that charming hashtag, #WhenUpdate?"

    scene cpsc23
    with dissolve
    "Jack" "But first, Nancy, I have to say—you look beautiful today."

    scene cpsc24
    with dissolve
    "Nancy" "Thank you. I couldn’t find my usual blazer this morning."

    scene cpsc25
    "Tech guy 1" "They’re fucking."

    scene cpsc26
    with dissolve
    "Tech guy 2" "As sure as I'm stoned."

    $ slowdissolve = Dissolve(2.5)
    scene cpsc27 with slowdissolve
    "Jack" "But let’s turn now to a more tragic story..."

    scene cpsc28
    with dissolve
    "Jack" "In Summit City, a special investigator has been dispatched to examine the circumstances surrounding the attack."

    scene cpsc29
    with dissolve
    "Nancy" "A special agent futa... Let’s hope she does a better job than she did in Philadelphia."
    play sound "audio/girl-laugh-149491.mp3"
    "Nancy" "Then again, it shouldn’t be too hard—this time, the culprits are already dead. {i}*laughs*{/i}"

    scene cpsc30
    with dissolve
    "Jack" "Ahem. This event has left an indelible mark on society—and has deeply shaken America, not just the Futanari community."

    if choix20 == 1:
        $ renpy.notify ("🦋🦋🦋")
        "Jack" "The tragic death of a mother and child left a profound impression on the nation."
    
    else:
        scene black
        $ renpy.pause(delay=0.1, hard=False)
    
    scene cpsc31
    with dissolve
    "Nancy" "And yet, it gave President Harper a valuable lead over Senator Crawford in the presidential race."

    scene cpsc32
    with dissolve
    "Nancy" "Could this be the beginning of the end for Crawford's campaign?"
    stop music

# scene sarah couch
    
    scene ma1
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene ma2
    with vpunch
    play sound "audio/big-pillow-hit-101877.mp3" volume 3
    "???" "Damn bastard!"

    scene ma3
    play music "music/Lag.mp3" fadein 2
    sar "AAAARGH! I can’t take being stuck here anymore. I'm going insane!"

    scene ma4
    with dissolve
    sar "It feels like it’s been forever!"

    scene ma5
    with dissolve
    ar "It's been 24 hours, Sarah."

    scene ma6
    with dissolve
    sar "Arianna! You’re back!"
    ar "I see you’re making yourself very comfortable... on my $4,000 designer couch."

    scene ma7
    with dissolve
    sar "$4,000?! For a couch?!"

    scene ma8
    with dissolve
    sar "No offense, but it's kinda immature to spend that much on something like that, don't you think?"

    scene ma9
    with dissolve
    sar "What’s that?"
    ar "Supplies for you. Some food, hair dye... new clothes."
    sar "HAIR DYE?!"

    scene ma10
    with dissolve
    ar "You're going to change your appearance and get rid of those ridiculous dreadlocks... they're not your style anyway."
    ar "The piercings too."
    sar "Okay, but there's another problem... something important."
    ar "What?"

    scene ma11
    with vpunch
    sar "I..."
    with hpunch
    sar "NEED..."
    with vpunch
    sar "TO..."
    with hpunch
    sar "FUUUUUUUUUCK!!!"

    scene ma12
    with dissolve
    ar "Damn it, Sarah, we're in deep shit, and that's what you're thinking about?! You haven’t changed a bit."
    sar "Ah! Look who's talking, you're one to judge."

    scene ma13
    with dissolve
    ar "Humpf... Well, don’t count on me to find you a hooker and risk her recognizing you."
    ar "You're going to have to go without for a while."

    scene ma14
    with dissolve
    sar "I know, I know—I can't think straight when my balls are full."
    ar "Just jerk off, but don’t leave a mess."

    scene ma15
    with vpunch
    ar "I’m warning you. If I find a single drop of cum in the bathroom, you're out!"
    
    scene ma16
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene ma17
    with dissolve
    $ renpy.pause(delay=1, hard=False)
    
    scene ma16
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene ma17
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene ma18
    with dissolve
    sar "Tss tss, no jerk-off."
    sar "I’ll only accept the touch of a fatal beauty’s throat or pussy. It's a matter of principle."

    scene ma19
    with dissolve
    ar "Well, your principles are going to give you blue balls for a while, because I doubt you'll get that chance anytime soon."
    
    scene ma20
    with dissolve
    sar "Speaking of which... what's the plan?"

    scene ma21
    with dissolve
    ar "..."

    scene ma22
    with dissolve
    ar "I'm organizing your extraction to Mexico."
    ar "I've got family and a lot of friends in the Yucatan, and it's far from all the chaos here, you should be fine."

    scene ma23
    with dissolve
    sar "Mexico... Like the end of a western."
    sar "Thank you, Arianna... I don’t even know how to thank you, really."
    ar "By keeping your head down and listening to me."
    sar "Promise!"

    scene ma24
    with dissolve
    ar "Make some room for me and pass me the chips. What’s on the TV?"
    sar "Oh! A reality show is about to start, it’s called {i}'The Switcheroo'{/i}, you’re going to love it!"
    sar "The participants are locked in a house and date each other."
    sar "But at random moments, they have to switch partners for the day."

    scene ma25
    with dissolve
    sar "You’ll see, it’s awesome!"
    ar "That sounds stupid..."
    ar "I have to see this!"
    sar "Hahahaha!"
    stop music fadeout 2


# scene thé Yua
    
    scene ytea1
    with fadehold
    l "Damn it! Every futa I’ve run into has been drooling over me—it's disgusting!"
    l "…At least have the balls to come up and say something."
    l "I’ve got some time to kill... Maybe I could see if that nice Asian futa is at home."

    scene ytea2
    with dissolve
    l "What was her name again? Um... Yiha? Whooha?"
    l "...Ah—Yua!"

    scene ytea3
    with fade
    play sound "audio/doorbell1-333427.mp3"
    $ renpy.pause(delay=5, hard=False)

    scene ytea4
    with dissolve
    play sound "audio/doorbell1-333427.mp3"
    y "Who could that be? I wasn’t expecting anyone..."

    scene ytea5
    with dissolve
    y "Li Na came by yesterday, I doubt she’d show up again so soon..."

    scene ytea6
    with dissolve
    y "W-Who’s there?"
    l "It’s Luna, the girl from the elevator. You invited me for tea. I hope I'm not disturbing you..."

    scene ytea7
    with dissolve
    "{i}At the sound of the girl’s voice, Yua’s doubts dissolved, and a bright smile broke across her face.{/i}"
    y "Of course I remember you!"

    scene ytea8
    with dissolve
    y "(God, I look a mess...)"

    scene ytea9
    with dissolve
    y "{size=23}Ahem... Give me two seconds to slip into something a little more…presentable.{/size}"
    l "Okay, take your time!"

    scene ytea10
    with fadehold
    play sound "audio/dorm-door-opening-6038.mp3" volume 2
    play music "music/Wicked-Game.ogg" fadein 1 volume 0.3 noloop
    "{i}Yua hurries to change. A minute later, she comes back and opens the door.{/i}"

    $ slowdissolve = Dissolve(2.5)
    scene ytea11 with slowdissolve
    "{i}She’s swapped her shoes for a pair that, perhaps unconsciously, betray her current state of mind...{/i}"

    $ slowdissolve = Dissolve(2.5)
    scene ytea12 with slowdissolve
    "{i}She stands there at her absolute best, wearing a dress that hugs her curves and breasts in just the right way.{/i}"

    scene ytea13
    with dissolve
    l "Uh—wow... You... you look really great. You didn’t have to do all that just for me."
    y "Oh, it’s nothing, really..."

    scene ytea14
    with dissolve
    y "Just something simple I threw on."
    "{i}Inside, her heart is racing. Luna’s reaction is exactly what she’d hoped for—and more.{/i}"
    "{i}She tries to sound casual, but can’t quite hide the warmth in her eyes.{/i}"
    y "Please, come in."

    scene ytea15
    with dissolve
    l "Sorry for dropping by like this. I know I was supposed to come next week..."
    y "No need to apologize. Honestly…I was feeling a little lonely."
    y "You’re a very welcome surprise."

    scene ytea16
    with dissolve
    l "I really like your apartment. It’s so pretty... Though... It feels a bit empty."
    y "Mm. I like having space. Makes it easier to... Move around."
    y "And to leave quickly... If I ever need to."

    scene ytea17
    with dissolve
    y "But there are a few things I never want to leave behind."
    y "Things, or... People I’d rather keep close."
    "{i}She lets that hang in the air, just long enough to make Luna blush.{/i}"
    y "Nice outfit."
    y "I like it a lot. You remind me a bit of Michelle Pfeiffer as Catwoman."

    scene ytea18
    with dissolve
    l "Are you kidding? I’m nowhere near as hot as she was in that movie."
    l "That latex suit... Phew."
    y "Did you know the Catwoman outfit was vacuum-sealed after she put it on?"
    y "It was so restrictive that if they didn’t occasionally open it up, she’d pass out from the heat and lack of oxygen."

    scene ytea19
    with dissolve
    l "Damn, I didn’t know that. That’s some serious commitment."
    y "I have to admit... She was one of the first to awaken my instincts as a young futanari. {i}*chuckles*{/i}"
    l "Oh, it made me question a lot of things when I first saw it too!"

    scene ytea20
    with dissolve
    y "But you’re just as exceptional, I think you look fantastic!"
    y "In China, everyone would treat you like a queen! And the Chinese futanari... Well... oh my..."
    l "You’re too kind, Ma'am, haha."
    y "Oh, come on, call me Yua. Be good friends, you and me..."

    scene ytea21
    with dissolve
    y "Settle in and make yourself comfortable..."
    y "I’ll prepare the tea. Something warm to loosen you up."
    l "Thank you... You’re already making me feel very welco—"

    scene ytea22
    with vpunch
    l "HEY! You’ve got the new Futamag already?!"
    l "It’s not supposed to be out for two more days!"
    l "And I know that... Because I’m subscribed. Don’t judge me."

    scene ytea24
    with dissolve
    l "Wait a second..."
    l "That’s her! That’s the girl I passed in the corridor yesterday!"
    l "I knew she looked familiar..."
    y "Oh? So you've met my daughter?"
    with hpunch
    l "Your daughter?!"

    scene ytea23
    with dissolve
    l "Oh my God!!! I-Is that you?! Did you really pose for Futamag?"
    y "Guilty. I was flipping through it earlier and forgot to put it away... How embarrassing."
    "{i}Truth is, she’d placed it there deliberately, quietly hoping Luna would notice it.{/i}"
    y "My daughter asked me to pose as a favor. I wasn’t sure at first, but... It ended up being quite the enjoyable experience."
    y "They even invited me back—for a follow-up shoot. This time, for one of their more... Explicit magazines."
    "{i}Hard to say what could be more explicit than a full nude shoot...{/i}"
    stop music fadeout 2

    $ slowdissolve = Dissolve(2.5)
    scene ytea25 with slowdissolve
    y "And here's for you!"
    l "Thanks."

    scene ytea26
    with dissolve
    y "..."
    l "Hmm? Yua?"

    scene ytea27
    with dissolve
    y "..."
    y "{size=23}Yes...{/size} Ahem! Yes sorry!"

    scene ytea28
    with dissolve
    y "Be careful, the tea might be a little hot. Don’t forget to blow on it."

    scene ytea29
    with dissolve
    l "Thanks for saving me from a nasty tongue burn. I’ll {i}blow{/i} on it... Real {i}hard.{/i}"
    "{i}She puts just a little extra emphasis on certain words.{/i}"
    "{i}Because, deep down, Luna shares something with 60-year-old truckers and construction workers: she just can’t resist a good sex joke.{/i}"

    scene ytea30
    with dissolve
    y "(Blow... heh. Okay, that’s funny.)"

    scene ytea31
    with dissolve
    y "(Ugh, come on, Yua—you’re a grown-up futa! Don’t be ridiculous. She didn’t do it on purpose)"

    scene ytea32
    with dissolve
    "{i}She did it on purpose...{/i}"
    l "(She’s so sweet... )"

    scene ytea33
    with dissolve
    l "(I still can’t believe she posed for Futamag, it’s surreal! )"

    scene ytea23
    with slideleft
    play sound "audio/turn-a-page-336933.mp3"
    l "(Just like the size of her cock... I never would’ve guessed. Seriously. )"
    l "(I always heard Asian futas weren’t as well-endowed as others. )"
    l "(But clearly, she’s the exception. )"

    scene ytea24
    with slideleft
    play sound "audio/turn-a-page-336933.mp3"
    l "(Must be good genes... Cause her daughter’s just as gifted. )"

    scene ytea34
    with dissolve
    l "So, Yua... are you married?"
    y "No, I’m free as a bird... if anyone’s bold enough to try their luck."

    scene ytea35
    with dissolve
    play music "music/Inuyasha.mp3"
    y "But I was married once, a long time ago. Back in China."
    y "She was an extraordinary woman."

    scene ytea36
    with dissolve
    l "Oh? How did you meet her? I’m sure it must have been very romanti—"

    scene ytea37
    y "It was when I was in the Triads."

    scene ytea38
    with vpunch
    play sound "audio/Spitting drink.mp3"
    l "PFFFFF!!"

    scene ytea39
    with dissolve
    l "T-Triads?! You mean like... the {i}actual{/i} Triads? The mafia kind?!"

    scene ytea40
    with dissolve
    y "Yes... Back then, I was in charge of handling their money. Laundering it. Moving it."
    y "I was good at it... Too good."
    y "That kind of talent makes you indispensable... and impossible to walk away from."

    scene ytea41
    with dissolve
    l "But... you did walk away."
    y "Not at first. I stayed for her... my wife. She was the only thing that made that life bearable."

    scene ytea42
    with dissolve
    y "Until... the boss... a futa like me, but cold as ice, decided she was a liability. A weakness."
    y "I wasn’t even there when it happened."

    scene ytea43
    with dissolve
    l "I’m... I’m so sorry."
    y "That’s when I knew. I couldn’t stay another second."

    scene ytea44
    with dissolve
    y "I took what I could, money, contacts... and vanished. Came here."
    y "A new name. A new life. Far from bloodied hands and crime."

    scene ytea22
    with dissolve
    l "And now you’re... posing in Futamag and serving tea to strange girls from your building?"
    y "Haha! Life takes strange turns, doesn’t it?"

    if choix8 == 1:
        scene ytea45
        with dissolve
        $ renpy.notify ("🦋🦋🦋")
        y "Thank you for talking with me the other day. I really appreciated the attention."
        y "You have a good heart, Luna. Don’t let this world take that from you."
        l "Thanks, I'll try."
    
    else:
        scene ytea45
        with dissolve
        y "But I’m done running. I want something real this time."

    scene ytea46
    with dissolve
    l "And you’re not afraid they’ll come after you? To get revenge?"
    y "I’ve kept a low profile. Changed my name, moved far. Never used the money carelessly."
    y "The matriarch... she was already elderly when I left. If she’s even alive, she’s not the one pulling strings anymore."
    y "It’s probably her daughter running things now."
    y "And I doubt she inherited her mother’s resentment... I don’t think I’m in any danger. Not anymore."
    l "You say that like you’ve already made peace with the possibility..."
    y "If they come, they come. I have no illusions about the life I lived."
    y "But for now, I’m still here. Pouring tea. Talking to a beautiful girl in my living room."

    scene ytea47
    with dissolve
    stop music fadeout 3
    "{i}Wanting to divert the conversation from a topic that struck uncomfortably close to home, Yua pose a question.{/i}"
    play music "music/F-80 - Twister - La Plage.ogg"
    "{i}A question that had lingered in the back of her mind since the moment she first saw Luna.{/i}"
    y "So... do you have a boyfriend? Or a girlfriend, perhaps? No judgment either way."
    y "I bet you must be really popular."
    "{i}What she doesn't say out loud is the real question burning on her tongue: had another futa already claimed this lovely girl as hers?{/i}"

    scene ytea48
    with dissolve
    l "No, neither. I’m completely single."

    scene ytea49
    with dissolve
    y "Oh, that’s... great! I mean... hah... you're right to take your time. Choose wisely."

    scene ytea50
    with dissolve
    l "Honestly, the more time goes by, the less interest I have in boys. I think... my orientation’s shifted recently."

    scene ytea51
    with dissolve
    y "Oh? So you’re leaning more toward girls now?"
    y "Forgive me if I’m being too forward—I can get a little intense sometimes."
    y "If I’m overstepping, just say so, alright?"

    scene ytea52
    with dissolve
    l "It’s fine. I’m not the kind of girl with taboos, you know..."
    l "Not exactly girls, per se... more like..."

    scene ytea53
    with dissolve
    y "Hmm? More like...?"
    "{i}Yua brings the teacup to her lips, more out of instinct than thirst.{/i}"
    "{i}She's trying to mask the flicker of nervous excitement, though her eyes remain locked, predatory, on Luna.{/i}"

    scene ytea54
    with dissolve
    l "Hmm..."
    "{i}She pause for a few seconds, leaving Yua hanging on her every word.{/i}"

    scene ytea55
    l "... exclusively futanari."

    scene ytea56
    with vpunch
    y "AH!"

    scene ytea57
    with dissolve
    l "Oh, are you okay?! Did you burn yourself? You're all red."
    stop music fadeout 2
    y "W-What?! Oh... Y-Yes, that’s it! I’m just so clumsy!"

    scene ytea58
    with dissolve
    play music "music/All-In.ogg" fadein 1
    queue music "music/Seductive Serenade - Sensual R&B.ogg"
    y " I mean...No, I’m sorry, I... I’ve been single for so long, and..."
    y "Being in the company of such a beautiful girl brings out a certain instinct in me..."
    y "God, I feel pathetic... I haven’t even kissed anyone in such a long time."
    y "I don't know how to do it anymore."

    scene ytea59
    with dissolve
    l "You’re not pathetic."
    l "I find you very touching, in fact."

    scene ytea60
    with dissolve
    y "..."

    scene ytea61
    with dissolve
    l "I’m very flattered, you know... but I don’t think it’s reasonable..."
    y "Of course. I know..."
    y "You’re so young... I know this is wrong."

    scene ytea62
    with dissolve
    l "Nevertheless... I could maybe help you get back on your feet."
    l "I have an idea. Come closer to me..."

    scene ytea63
    with fadehold
    y "What do you have in mind?"

    scene ytea64
    with dissolve
    l "You said you haven’t kissed anyone in a long time, right?"
    l "I can’t date you but maybe I could help you... regain your confidence."
    y "Hmm? What do you—"

    scene ytea65
    with vpunch
    play sound "audio/lewd/kissing.mp3" volume 2.0
    "{i}Before Yua could answer, Luna leaned in with no hesitation.{/i}"
    "{i}She apply a warm pressure against the thin, soft lips of the older futa.{/i}"

    scene ytea66
    with dissolve
    y "!!!"

    scene ytea67
    with dissolve
    play sound "audio/lewd/cunnilingus01.ogg" volume 2.0
    "{i}At first stunned by the girl's boldness, Yua rapidly surrendered herself completely to the moment.{/i}"

    scene ytea68
    with dissolve
    "{i}She melted into the kiss, the faint taste of the tea they’d just shared lingered between them turning the moment into something even more intimate.{/i}"

    scene ytea69
    with dissolve
    "{i}Their two tongues trying to wrap around each other, as if they were living beings trying to mate, trying to force their way inside, fighting for every inch.{/i}"

    scene ytea70
    with dissolve
    "{i}The futa suddenly thrusts her tongue deep into the girl’s mouth, and Luna eagerly wraps her lips around it, sucking it hungrily like a cock.{/i}"

    scene ytea71
    with dissolve
    "{i}Yua’s hands begin to wander, almost unconsciously, tracing the generous curves of Luna’s body.{/i}"

    scene ytea72
    with dissolve
    "{i}At first her touch is slow, tentative... but soon it grows bolder, more insistent, more demanding.{/i}"

    scene ytea73
    with dissolve
    "{i}A shift that does not escape Luna’s notice.{/i}"
    l "Hmmm... Yua... No, stop."

    scene ytea74
    with dissolve
    "{i}But Yua doesn’t stop. It’s as if the words never reach her—her body moves on its own, driven by a rush of impulse that drowns out reason.{/i}"
    l "I t-think that’s enough for toda--"

    scene ytea75
    with dissolve
    "{i}Yua forces Luna deeper into the kiss, her lips pressing harder, her hands roaming restlessly over every curve they can reach.{/i}"
    y "More... I need more..."
    "{i}The futa is in a trance—lost, intoxicated—chasing the sensation of Luna’s body the way an addict chases their next high.{/i}"

    scene ytea76
    with vpunch
    play sound "audio/record_scratch.mp3" volume 2.0
    "{i}Then Luna’s palms press against her chest, not harsh, but steady. Firm enough to break through the fog this time.{/i}"
    l "Ahem ! Let’s stop right here !"

    scene ytea77
    with dissolve
    y "..."
    "{i}The haze in Yua’s mind shatters. Slowly realising that she almost completely lost control.{/i}"

    scene ytea78
    with dissolve
    y "Ah—Luna, I... I’m sorry. I got carried away."
    l "You don’t have to apologize. I was the one who jumped on you first, haha..."

    scene ytea79
    with dissolve
    l "You know... For someone who doesn’t have kissed since a long time, you sure know how to do it... Damn."

    scene ytea80
    with dissolve
    "{i}She lets out a nervous laugh, trying to ease the tension, she takes a quick step back toward the door.{/i}"
    l "Anyway... I should go."
    y "S-So soon!? Stay a bit more!"

    scene ytea81
    with dissolve
    y "Wait—Luna! "
    l "But that was fun! Let's do that again!"

    scene ytea82
    with dissolve
    play sound "audio/door-close.mp3"
    "{i}But the girl is already gone, the sound of the closing door echoing in the apartment.{/i}"
    "{i}Yua stands frozen for a moment, then slowly brings her fingers to her mouth, still tingling from the kiss.{/i}"

    scene ytea83
    with dissolve
    "{i}She licks the last traces of Luna's saliva from her lips.{/i}"
    y "...Phew."

    scene ytea22
    with dissolve
    stop music fadeout 1
    y "Come back to me quickly, Luna..."

    stop music fadeout 2


# scene de crime
    scene inv1
    with fadehold
    play music "music/Ming theme.ogg" fadein 1 volume 1.5
    $ renpy.pause(delay=100, hard=False)

    scene inv2
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene inv3
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene inv4
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene inv5
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene inv6
    with dissolve
    play audio "audio/Yakuza Sound Effect.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene inv7
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene inv8
    with dissolve
    min "Almost done?"

    scene inv9
    with dissolve
    play sound "audio/stairs-44770.mp3"
    $ renpy.pause(delay=2, hard=False)

    scene inv10
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene inv11
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene inv12
    with dissolve
    r "Almost, if I don’t puke first."

    scene inv13
    with dissolve
    min "I told you not to wolf down six waffles."
    min "And mixing blueberries with peanut butter? Really?"
    r "What can I say? Night driving makes me hungry."
    r "Seriously though, what rotten luck... We’d just finished up in Philly."

    scene inv14
    with dissolve
    r "The mailwoman sees my wife more than I do."
    r "If she took a lover someday, I honestly couldn’t blame her."
    min "Is the mailwoman a futa?"

    scene inv15
    with vpunch
    r "W-W-Why?"
    min "No reason. Just saying... ignorance is bliss."

    scene inv16
    with dissolve
    r "Ha! You need to quit with the jokes—I actually liked you better when you were brooding."

    scene inv17
    with dissolve
    r "Most of the attackers were from Boston—ex-military, and, coincidentally, former bank robbers too."

    scene inv18
    with dissolve
    min "Doesn’t surprise me. It looks a lot like an armored truck heist."
    r "Yeah, but this time it wasn’t a truck full of cash they hit but a limo full of Futas. No offense, Ming..."
    min "None taken. It’s just a fact."
    r "{size=20}Ha, classic Ice Ming.{/size}"

    scene inv19
    with dissolve
    min "I heard that."
    r "{b}Oh shit—{/b}"

    scene inv20
    with hpunch
    play sound "audio/vomit-150122.mp3" volume 0.5
    min "Oh my god... Are you ok ?"

    scene inv21
    with dissolve
    r "Me and the waffles have officially broken up. We’re going our separate ways."
    r "Should be faster now that I’ve dropped the extra baggage."

    scene inv22
    with dissolve
    r "Okay Ming I'm here."

    scene inv23
    with dissolve
    r "Oh damn it's high..."
    min "Yeah, well—try not to puke {i}again{/i}. Just {i}hearing{/i} it was bad enough the first time."

    scene inv24
    with vpunch
    r "WOOHOO! MIIIIIIING, CAN YOU SEE ME?!"
    min "Not sure..."

    scene inv25
    with dissolve
    min "I see a guy dancing on a roof in the distance waving his arms around like a moron... Is that you?"

    scene inv26
    with dissolve
    min "Careful shifting left... you might block out the sun."
    r "Oh come on, I’m not {i}that{/i} massive!"

    scene inv27
    with dissolve
    min "Talk to me about the sniper."
    r "Well... the conditions were tougher than they looked."
    r "The two rows of buildings lining the street create unpredictable wind currents. Makes it hard to compensate, especially for long-range shots."

    scene inv28
    with dissolve
    min "The truck?"
    r "They stole it in Sedona last month."
    r "And the van they torched a kilometer from the SWAT takedown? That one was stolen in Phoenix just two days ago."

    scene inv29
    with dissolve
    min "What about the weapon and ammo?"
    r "Remington M24, compact, good rate of fire, solid choice."
    r "Fun fact, this model actually gets more accurate the more you shoot. Warms up fast."

    scene inv30
    with dissolve
    min "Thanks for the ballistics lesson, Ray. And the ammo?"

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play sound "audio/suspens/dramatic-camera-zoom-6393.mp3"
    scene f67 with flashbulb
    r "7.62 rounds. Same as an AK-47—guaranteed heavy damage. Perfect for hunting people... and it’s a popular brand."

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play sound "audio/suspens/dramatic-camera-zoom-6393.mp3"
    scene f34 with flashbulb
    r "As for the others, M4, 5.56 NATO caliber. Probably army surplus. Pretty common stuff."

    scene inv30
    with dissolve
    min "So, untraceable."
    r "Yeah. You’ll find this stuff in gun shops from coast to coast."

    scene inv31
    with dissolve
    r "Average shooter—according to the initial police report. He even left his casings behind."
    min "Screw the initial findings."

    scene inv30
    with dissolve
    min "You were in the Rangers. Enlighten me, what’s your gut say?"
    r "Hmmf..."

    scene inv32
    with dissolve
    r "Doesn’t look like much at first—but every detail screams {i}professional{/i}. His shots were average..."
    r "{i}Perfectly{/i} average."
    min "Elaborate."

    scene inv33
    with dissolve
    r "First shot’s usually the least accurate, cold barrel."
    r "That’s why target order matters. At this range, you start with the easiest one."

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play sound "audio/suspens/dramatic-camera-zoom-6393.mp3"
    scene f58 with flashbulb
    min "Like the stationary cop..."
    r "Exactly. Then he moved on... took his time with the others."
    r "It’s like that scene in {i}Jack Reacher{/i}. You’ve seen it?"

    scene inv34
    with dissolve
    min "I don’t watch movies."
    r " Figures... Still, Rosamund Pike’s {i}smoking{/i} hot in it."

    scene inv35
    with dissolve
    r "And Ming—there was one guy in the truck, three in the van, and one on that rooftop. That’s five. Maybe six if the shooter had a spotter."
    r "The SWAT only took down four in that dingy warehouse."

    scene inv36
    with dissolve
    min "And now they want us to close the case fast..."
    min "So either the Arizona boys flunked basic math... or someone’s real eager to sweep this under the rug."
    r "Something's unsettling."

    if choix20 == 1:
        $ slowdissolve = Dissolve(2.5)
        scene inv38 with slowdissolve
        r "A few witnesses said the attackers looked surprised... disoriented, even."
        r "Then they retracted their statements shortly after the CIA chief spoke to them in person."
        min "You mean her? The same bitch who screwed us in Philly and blocked us from doing our damn job?"
        min "Fantastic."
        
    else:
        $ slowdissolve = Dissolve(2.5)
        scene inv37 with slowdissolve
        $ renpy.notify ("🦋🦋🦋")
        r "A few witnesses said the attackers looked surprised... disoriented, even."

        scene inv38
        with dissolve
        r "Then they retracted their statements shortly after the CIA chief spoke to them in person."
        min "You mean her? The same bitch who screwed us in Philly and blocked us from doing our damn job?"
        min "Fantastic."

        scene inv39
        with dissolve
        $ renpy.pause(delay=100, hard=False)

        scene inv40
        with dissolve
        "Little Girl" "(She's got big titties... )"

        scene inv41
        with dissolve
        $ renpy.pause(delay=100, hard=False)

    if choix20 == 1:
        scene inv43
        with dissolve
        $ renpy.notify ("🦋🦋🦋")
        $ renpy.pause(delay=100, hard=False)

        scene inv44
        with dissolve
        $ renpy.pause(delay=100, hard=False)
    
    else:
        scene black
        with dissolve
        $ renpy.pause(delay=0.1, hard=False)


    $ slowdissolve = Dissolve(2.5)
    scene inv36 with slowdissolve
    r "It's a huge shit sandwich we're about to eat..."
    min "Screw the suits, we’re getting to the bottom of this."

    scene inv42
    with dissolve
    min "They’re gonna learn just how much of a pain in the ass I can be."
    min "First stop: the morgue. I’ve got a feeling the bodies’ll tell us plenty about that son of a bitch marksman."
    stop music fadeout 1
        

# scene bar Marko
    scene maba1
    with fadehold
    $ renpy.pause(delay=100, hard=False)

    scene maba2
    with dissolve
    play sound "audio/coin-inserting-sound-197622.mp3" volume 2.0
    $ renpy.pause(delay=3, hard=False)
    play music "music/How-Soon-Is-Now_-_2008-Remaster_-_-ezmp3.cc-_ (1).ogg" volume 0.5

    scene maba3
    with dissolve
    "Bar Girl" "There it is, one whiskey on the rocks for you, Marko!"
    mar "Thanks."

    scene maba4
    with dissolve
    "Bar Girl" "Haha, your accent always makes me smile!"
    "Bar Girl" "Whistle if you need a refill."
    mar "Will do."
    "Bar Girl" "I'll whistle when I need one too, probably after my shift..."

    scene maba5
    with dissolve
    "Boy" "Let’s go to my place baby!"

    scene maba6
    "Girl" "I love you Bryan!"

    scene maba7
    "Bryan" "You’re so hot Jess!"

    scene maba8
    with vpunch
    play sound "audio/punch-7.mp3" volume 2.0
    mar "Hey!"

    scene maba9
    with dissolve
    "Bryan" "Hum? We got a problem?"

    scene maba10
    with dissolve
    mar "Not if you buy me another whiskey to replace the one you just spilled."

    scene maba11
    with dissolve
    "Bryan" "Hahaha... Do you hear that Jess?"
    "Bryan" "I barely understood, but this guy thinks it’s {i}my{/i} fault he’s so clumsy!"

    scene maba12
    "Bryan" "Fuck you."

    scene maba13
    with dissolve
    "Bryan" "Come on, baby."

    scene maba14
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene maba15
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene maba16
    with dissolve
    $ renpy.pause(delay=3, hard=False)
    
    $ slowdissolve = Dissolve(2.5)
    stop music fadeout 5
    scene maba17 with slowdissolve
    "Bryan" "Can't believe that guy."
    "Jess" "Did you see how he kept his mouth shut?"

    scene maba18
    with dissolve
    play music "music/nightclub/On-The-Beach.ogg"
    $ renpy.pause(delay=3, hard=False)

    scene maba19
    with dissolve
    "Bryan" "That’s because he ran into an Alpha. He knows his place."
    "Jess" "Show me what’s mine tonight, baby..."

    scene maba20
    with dissolve
    mar "Excuse me."

    scene maba21
    with dissolve
    "Bryan" "{i}You again?!{/i}"
    "Jess" "Bryan... he’s got a bat."

    scene maba22
    with dissolve
    "Bryan" "Whoa—what the hell!?"

    scene maba23
    with dissolve
    "Bryan" "You think you can impress me in front of my girlfriend with that little bat?"
    "Bryan" "I'm the fucking quarterback—"

    scene maba24
    with vpunch
    play sound "audio/punch-6.mp3" volume 3.0
    mar "Fucking {i}Gen Z.{/i}"

    scene maba25
    "Jess" "AAAAAAAAAAAAAH!! BRYAN!"

    scene maba26
    with dissolve
    "Bryan" "{i}Argh!{/i}"
    mar "You just couldn't help yourself, could you?"

    scene maba27
    with dissolve
    mar "That’s the problem with your generation... No one’s suffered enough."
    mar "You wouldn’t have lasted two seconds in Serbia, you scrawny gringo punk."

    scene maba26
    with dissolve
    mar "All I asked for... was a little respect."
    "Jess" "Don’t hurt him! I’ll {i}never{/i} be prom queen if you do!"
    
    scene maba28
    with dissolve
    mar "Quarterback, huh?"  
    mar "See how well you run with one knee."  

    scene maba29
    with dissolve
    "Bryan" "No—please! That’s my only shot at college!"

    scene maba30
    with dissolve
    "Jess" "( It's horrible, I'm so scared! )"
    "Jess" "(Jess, come on—just once in your life, prove you’re not the dumb girl everyone thinks you are. )"
    "Jess" "(Do something heroic! )"

    scene maba31
    with dissolve
    "Jess" "...Oh! I know!"

    scene maba32
    with hpunch
    "Jess" "(A selfie! )"

    scene maba33
    with dissolve
    "Jess" "(I need a good shot of his head... you know, for the police. )"
    "Jess" "(...Ugh. God, I look {i}awful.{/i} )"

    scene maba34
    with dissolve
    mar "You want to say goodbye to your knee before I blow it out?"

    scene maba35
    "Bryan" "AHHHHHHHHHHHHHH!"

    scene maba36
    with hpunch
    "Jess" "No! Stop! Please!"
    "Jess" "We understand, sir, and we're sorry."

    scene maba37
    with dissolve
    mar "..."

    scene maba38
    with dissolve
    mar "{i}Tssk.{/i}"

    scene maba39
    with dissolve
    mar "You should’ve just bought me another drink."

    scene maba40
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene maba41
    with vpunch
    "Jess" "FUCKING BOOMER!"
    stop music fadeout 2
  
    
# scene trajet Luna

    scene str1
    with fadehold
    play music "music/F-80 - Twister - La Plage.ogg"
    "{i}Meanwhile, in the streets of Flagstaff...{/i}"
    l "Okay, according to the map, I’ll turn left a little further ahead, then cross Red Street."

    scene str2
    with dissolve
    l "{i}Red{/i} Street... funny name."

    scene str3
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene str4
    with dissolve
    "Futa" "..."

    scene str5
    with dissolve
    l "..."

    scene str6
    play audio "audio/wolf-whistle-14621.mp3"
    with dissolve
    "Futa" "{i}*whistle*{/i}"
    "Girl" "Hey!"

    scene str7
    with slideleft
    $ renpy.pause(delay=4, hard=False)

    scene str8
    with dissolve
    l "Ah, now I get it... "

    scene str9
    with dissolve
    l "Red like that..."

    scene str10
    with dissolve
    l "This city's funny, though. The atmosphere shifts drastically from one neighborhood to another."

    scene str11
    with dissolve
    l "Kinda like a video game town..."

    scene str12
    with dissolve
    l "{i}...*smirk*{/i}"

    scene str13
    with hpunch
    "Futa Hooker" "Hey there, little one."
    "Futa Hooker" "Looking for a good time? 100 bucks."

    scene str14
    with dissolve
    "{i}The Futa hooker gives Luna a slow, appraising look from head to toe.{/i}"
    "{i}Then, she quickly changes her mind—realizing that a girl like Luna definitely doesn’t need to pay for a Futa to fuck her.{/i}"
    
    scene str15
    with dissolve
    "Futa Hooker" "Hmm... You know what?"
    "Futa Hooker" "Let’s just say a looooot of femboys got thoroughly wrecked last night, so I’m doing pretty well, cash-wise."
    "Futa Hooker" "So, on second thought... for you? It’s on the house."
    "Futa Hooker" "Think of it as my gracious contribution to your sex education..."
    "Futa Hooker" "You’ll learn more with me than you ever would at school, believe me."

    scene str16
    with dissolve
    l "Uh... T-Thanks, but I’m just passing through, so... Maybe another time?"
    "Futa Hooker" "Sure. If you change your mind, you’ll know where to find me—I’m not going anywhere."

    scene str17
    with dissolve
    "Futa Hooker" "And hey, gotta support local businesses, right?"
    l "Haha y-yeah!"

    scene str18
    with fade
    l "I kinda like this neighborhood. {i}*Chuckles*{/i}"

    $ slowdissolve = Dissolve(2.5)
    scene str19 with slowdissolve
    "Old Man" "Ah, what a pleasure to see real tits once in a while..."

    scene str20
    with dissolve
    "Old Man" "Welp, back to reality... Back to my wife."

    scene str21
    with dissolve
    "Old Man" "HOLY COW!!"

    scene str22
    with dissolve
    "Old Man" "What’s that?! Is that a Pornstar?!!"

    scene str23
    with dissolve
    "Old Man" "Damn it!"
    "Old Man" "Looking at this youngster showing off like that in public without being able to taste it drives me crazy!"
    "Old Man" "Boys her age are enjoying this every day."
    "Old Man" "And here I am, spending a lot of money for some bitches like an idiot... It’s so frustrating!"

    scene str24
    with dissolve
    "Old Man" "Even that face is perfe—"
    "Old Man" "Wait a minute..."

    scene str25
    with dissolve
    "Old Man" "She looks familiar..."

    if choix1 == 1:
        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play sound "audio/suspens/dramatic-camera-zoom-6393.mp3"
        scene str26 with flashbulb
        $ renpy.pause(delay=4, hard=False)
        
    else:
        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play sound "audio/suspens/dramatic-camera-zoom-6393.mp3"
        scene str26bis with flashbulb
        $ renpy.pause(delay=4, hard=False)


    scene str27
    with vpunch
    "Old Man" "It’s her!!"

    scene str28
    with dissolve
    l "(Huh... Why is that old fart looking at me like that?)"

    if choix1 == 1:
        scene str29 
        with dissolve
        l "(Wait… Is this? )"
        
    else:
        scene str29bis 
        with dissolve
        l "(Wait... Is this?)"
    
    if choix1 == 1:
        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play sound "audio/suspens/dramatic-camera-zoom-6393.mp3"
        scene str30 with flashbulb
        l "Holy shit."
        
        
    else:
        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play sound "audio/suspens/dramatic-camera-zoom-6393.mp3"
        scene str30bis with flashbulb
        l "Holy shit."
    
    scene str31
    with dissolve
    "{i}Luna raises her head, her gaze drawn to the bright neon lights she notices with amusement.{/i}"

    scene str32
    with dissolve
    l "Well well well..."

    scene str33
    with dissolve
    "Old Man" "Oh... W-What’s that?"

    scene str34
    with hpunch
    "Old Man" "Wait! It’s not what it looks like! I thought this was the subway entrance!"
    l "Oh, the subway entrance... Yeah, I can see that. Easy mistake to make... {i}laughs{/i}"

    if choix1 == 1:
        scene str35
        with dissolve
        l "Did you enjoyed yourself, old man?"

        scene str36
        with dissolve
        l "Remember those {i}lungs{/i}? The ones you just saw weren't as beautiful as mine, eh?"
        
    else:
        scene str35bis
        with dissolve
        l "I hope you tipped those poor girls well, because they really deserve it."

        scene str36bis
        with dissolve
        l "Because someone like you could never lay a hand on a girl like me... Creep!"

    if choix1 == 1:
        scene str37
        with dissolve
        stop music fadeout 2
        "Old Man" "(I swear to God, I have to fuck this girl before I die. )"
        
    else:
        scene str37bis 
        with dissolve
        stop music fadeout 2
        "Old Man" "(I swear to God one day I'll make that insolent little bitch regret her words. )"
    
    scene str1-1
    with fadehold
    play music "music/F-80 - Twister - IRREEL (extended).ogg" fadein 2 volume 0.6
    "{i}After a few more minutes of walking, Luna finally arrives in Flagstaff’s business district.{/i}"
    "{i}Over the years, the town has drawn many entrepreneurs—{/i}"
    "{i}—fueled by rapid growth and an influx of businesses and institutions led by the Futanari community.{/i}"

    scene str1-2
    with dissolve
    "{i}A huge futanari flag on a building facade is proof of their influence on the city.{/i}"

    scene str1-3
    with dissolve
    "{i}What was once a quiet Arizona town...{/i}"

    scene str1-4
    with dissolve
    "{i}…Has quickly transformed into one of the economic powerhouses of the southern United States, and the unofficial Futa capital of the country.{/i}"

    scene str1-5
    with dissolve
    l "Who knows, maybe I'll work here one day…"

    $ slowdissolve = Dissolve(2.0)
    scene str38 with slowdissolve
    $ renpy.pause(delay=5, hard=False)

    scene str39
    with dissolve
    l "Oh!"

    scene str40
    with dissolve
    l "He looks so cute with his little hat!"
    
    scene str41
    with dissolve
    l "Can I pet him, just a little?"

    scene str42
    with dissolve
    "???" "Of course! My little Goliath is absolutely adorable."

    scene str43
    with dissolve
    l "Goliath? Haha, that’s a funny name for such a cutie—"

    scene str44
    with vpunch
    play audio "audio/dog-bark-type-02-293292.mp3"
    "Goliath" "GRRRRRRRRRRRRRRRRRRRRRRRRRRRR!!!!"

    scene str45
    with dissolve
    l "AHHHHHHHHHHHHHHHHH!!"

    label choix26:
        menu:
            "Calm down.":
                $ choix26 = 1
                jump choice26_yes
            
            "Freak out! (Save your game here)":
                $ choix26 = 2
                jump choice26_no
    
    label choice26_yes:
        $ menu_flag = True
        scene str46
        with vpunch
        l "Holy shit!"

        scene str47
        with dissolve
        "???" "That’s strange…"
        "???" "He must’ve smelled something dirty about you. Only explanation."

        scene str48
        with dissolve
        l "Oh, is that so?"
        l "Goliath… I get it."

        scene str49
        with dissolve
        l "But before we get too friendly, I feel like I should tell you a little story, about a tiny little man named David."

        scene str50
        with dissolve
        "Goliath" "Kyah..."

        scene str51
        with dissolve
        "???" "Bitch, don’t you dare traumatize my dog like that!"

        scene str52
        with dissolve
        l "Byeeeee Goliaaaaaaath! Hehe!"

        scene str53
        with dissolve
        stop music fadeout 2
        l "{b}Chihuahua are for pussys by the way!{/b}"

        jump choice26_done
    
    label choice26_no:
        $ menu_flag = False
        scene str56
        play audio "audio/punch-6.mp3"
        with vpunch
        play music "music/tense_strings.wav"
        l "LET ME GO FUCKING GREMLIN!!!"

        scene str57
        with hpunch
        play audio "audio/punch-6.mp3"
        "???" "GOLIATH!! "

        scene str58
        with dissolve
        $ renpy.pause(delay=2, hard=False)

        scene str59
        with dissolve
        "Goliath" "KYAAAAAAAAAH!!!!"

        scene str60
        with dissolve
        $ renpy.pause(delay=2, hard=False)

        scene str61
        with hpunch
        play audio "audio/bone-crack-121580.mp3" volume 2
        l "I PANICKED! I DIDN’T MEAN TO HURT HIM I SWEAR!!"

        scene str62
        with dissolve
        "???" "GOLIAAAAAAAAAAAATH!!!"
        stop music fadeout 2

        $ slowdissolve = Dissolve(4)
        scene str66 with slowdissolve
        "{i}This story quickly went viral on social media, and the tragic fate of poor Goliath—{/i}"
        "{i}—left crushed on the ground after an ill-fated attempt at orbital launch, deeply moved public opinion.{/i}"
        "{i}The wave of outrage made it nearly impossible for Luna to defend herself, especially with the press dubbing her the infamous “dog killer.”{/i}"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play sound "Camera flash sound effect.mp3"
        scene str67 with flashbulb
        "{i}Despite Carissa’s efforts to defend her in court, the Chihuahua Owners’ Lobby proved to be a powerful force.{/i}"
        "{i}Luna was ultimately sentenced to four years in the mixed Female/Futanari correctional facility of Flagstaff.{/i}"

        scene str63
        with fade
        play music "music/forever.mp3" fadein 1
        l "I was supposed to be in low-security! That was part of the deal!"
        "Guard" "For the last time—shut the fuck up, you dog killer!"

        scene str64
        with dissolve
        "Guard" "We’re overcrowded, so you’ll be sharing a cell with two other inmates."
        l "What? We just passed like three empty cells!"
        "Guard" "I picked it myself. I think you're gonna {i}love{/i} it here..."
        "Guard" "{size=20}They offered me money to make your life a living hell. But I refused, told them I’d do it for pleasure.{/size}"
        l "...Why?!"
        "Guard" "{size=20}I have a Chihuahua.{/size}"
        "Guard" "OPEN THE 204!"

        scene str65
        with vpunch
        play sound "audio/jaildoorclose-6173.mp3"
        "Guard" "Detainees! Got a little surprise for you."
        "???" "Oh? Is that a new one?"

        scene str68
        with dissolve
        "Futa mommy" "Don’t worry, officer. There’s not much room, but we’ll make it work."
        "Futa mommy" "Right Fanny?"
        "Fanny the futa" "Oh Yeah... we’ll squeeze in real tight."
        "Fanny the futa" "Wouldn’t want a delicate little thing like you catching a cold. {i}*Chuckles*{/i}"

        scene str69
        with dissolve
        "Guard" "Hands out."
        l "Ahem... are the cells co-ed too?"
        "Guard" "Oh, come on. I’m sure these two futanari can behave themselves around you."
        "Guard" "I mean... I probably shouldn’t tell you why they’re in here, but hey—everyone deserves a second chance."
        "Guard" "Right, girls?"
        "Futa mommy" "Of course, officer! Please, she could be my daughter!"
        "Fanny the futa" "My libido’s practically dead, I swear."

        scene black
        with dissolve
        play sound "audio/jaildoorclose-6173.mp3"
        $ renpy.pause(delay=3, hard=False)

        scene str70
        with fade
        l "So... Where am I sleeping?"
        "Futa mommy" "There’s only one bed. So you’ll have to get used to sharing."
        "Fanny the futa" "The upside? You’ll be nice and warm all night... {i}*smirks*{/i} "

        scene str72
        with dissolve
        "Fanny the futa" "I’ve been begging the prison store for two years to get me an artificial vagina, like the ones you see in those TV ads."
        "Fanny the futa" "... and now they’ve sent me the perfect model. My prayers have been answered."

        scene str71
        with dissolve
        "Futa mommy" "Your reputation got here before you did, sweetheart... We know who you are, a very bad little girl."
        l "(Shit.)"

        scene str73
        with dissolve
        l "..."

        scene str74
        with dissolve
        $ renpy.pause(delay=50, hard=False)

        scene str74
        "Futa mommy" "Damn, my eyes are up there sweetie."
        "Futa mommy" "I feel kind of violated."

        scene black
        with hpunch
        play sound "audio/clap.mp3"
        "Futa mommy" "Come here."

        $ slowdissolve = Dissolve(2.5)
        scene str75 with slowdissolve
        stop music fadeout 3
        $ renpy.pause(delay=2, hard=False)
        "Futa mommy" "Do you like this angle too? You have a much better view of my underboobs like that."

        scene str76
        with dissolve
        "Futa mommy" "Are you comfortable?"
        l "Y-yes..."
        "Futa mommy" "Good."

        scene str77
        with dissolve
        l "You said your libido was dead!"
        "Fanny the futa" "I said almost dead."

        scene str78
        with dissolve
        l "And you... You said that I could be you’re daughter!"
        play music "music/Prison-Break-OST-06-T-Bag_s-Coming-For-Dinner.ogg" volume 2
        "Futa mommy" "Oh honey..."

        scene str79
        "Futa mommy" "I fucked my daughter. That’s why I’m here."

        scene str80
        with dissolve
        "Futa mommy" "And you look...{w=1.5} Just...{w=1.5} Like...{w=1.5} her."

        $ slowdissolve = Dissolve(2.5)
        scene str82 with slowdissolve
        "{i}During the long years of her imprisonment, Luna became little more than a living toy for her two futa cellmates.{/i}"
        "{i}Their favorite game? Dressing Luna up like a dog—and then fucking her like a bitch in heat for hours on end.{/i}"
        "Fanny the futa" "You’re such a good pet! I think it’s time you got a bigger bone as a reward."

        scene str83
        with vpunch
        play sound "audio/lewd/01-single-moan-v3.ogg" volume 0.5
        l "OoOoOoOh!!!"
        play sound "audio/lewd/squeak-45410.mp3"
        "Fanny the futa" "Oh yes, bark for us now!"
        l "Mmmf! A-Awoof...!"
        play sound "audio/lewd/squeak-45410.mp3"
        "{i}Somewhere far above, from the gates of doggy heaven,{/i}"
        "{i}Goliath is surely watching, with a wag of his ghostly tail and a deep sense of revenge well served.{/i}"

        scene str84
        with dissolve
        "{i}Or maybe...{w=1.5} The person who's having the most fun at the moment isn't the one you think...{/i}"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play sound "audio/GTA V WastedBusted - Sound Effect (HD).mp3"
        stop music fadeout 2
        scene str81 with flashbulb
        $ renpy.pause(delay=7, hard=False)
        return
        


        jump choice26_done
    
    label choice26_done:

    scene str54
    with fade
    play music "music/F-80 - Twister - La Plage.ogg" fadein 1
    l "This is so cool."  

    scene str55
    with dissolve
    l "Just walking into the building, you know this is top-tier stuff."
        

# Luna visite cabinet avocat

    scene off1
    with fadehold
    $ renpy.pause(delay=100, hard=False)

    $ slowdissolve = Dissolve(2.5)
    scene off2 with slowdissolve
    stop music fadeout 3
    $ renpy.pause(delay=4, hard=False)

    scene off3
    with dissolve
    play music "music/Dance of the Dream Man (Instrumental).mp3" fadein 1 volume 0.5
    l "Hi, my name’s Luna Scott. I’m here to see my stepmother."

    scene off4
    with dissolve
    "Lucy" "... And do you need a lawyer for that?"

    scene off5
    with dissolve
    l "What? Oh—no, no."
    l "My stepmother, Carissa, she is a lawyer. I’m just here to—"

    scene off6
    "Lucy" "Sounds complicated. I’m not sure we can take your case."

    scene off5
    with vpunch
    l "It’s not a case! I just—"

    scene off6
    "Lucy" "I’ll call Mrs. Bernstein, but no promises."

    scene off7
    with dissolve
    l "Wait, she works here!"
    "Lucy" "Yes, I know that my boss works here, thank you."

    scene off8
    "Lucy" "Mrs. Bernstein? Sorry to bother you again. Could you come to the reception, please?"
    n "{i}*muttering*{/i} {size=20}Lucy... this is already the sixth time today, and-{/size}"

    scene off9
    "Lucy" "She’s on her way. You can wait here."

    scene off14
    with dissolve
    "Lucy" "If you’d like, you can sit in one of the two white chairs."
    "Lucy" "They’re between the two plants."
    "Lucy" "There’s a little white table in between—though it’s not quite the same shade of white."

    scene off9
    with dissolve
    "Lucy" "But it’s also between the plants, just like the chairs."

    scene off10
    with dissolve
    l "..."

    scene off11
    with dissolve
    l "Oooookay... Thanks!"

    $ slowdissolve = Dissolve(2.5)
    scene off12 with slowdissolve
    $ renpy.pause(delay=4, hard=False)

    scene off13
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene off15
    with dissolve
    "Andy" "Hey Lucy."

    scene off16
    with dissolve
    "Lucy" "Hey Andy."

    scene off15
    with dissolve
    "Andy" "Why didn't you let me spend the night at your place last night..."

    scene off16
    "Lucy" "I’d like to chat but this is peak activity time at the office so it’s really not convenient for me to talk right now."

    scene off17
    with dissolve
    "Andy" "Hum..."

    scene off18
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene off19
    with dissolve
    l "Ahem.. Hey...!"

    scene off17
    with dissolve
    "Andy" "Alright Lucy."

    scene off20
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene off21
    with dissolve
    "Andy" "That plant wasn't there yesterday."
    
    scene off22
    with dissolve
    "Andy" "Did you see it arrive?"

    scene off23
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene off24
    with dissolve
    l "No... I think it got here before me."

    scene off25
    with dissolve
    "Andy" " Sometimes they disappear, like they’ve gone out for a little walk, and then they just come back a few days later."

    scene off26
    with dissolve
    "Andy" "But nobody believe me."

    scene off23
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene off24
    with dissolve
    l "This gotta be a fucking prank... {w=1.5}Right ?"

    scene off27
    with dissolve
    play sound "audio/20131106_elevator-door-closing_zoomh6xy-87444.mp3" fadeout 1
    n "I’m sorry, Mr. Kazuma, but we can’t afford to associate our image with anyone connected to the Japanese « Underworld »."
    n "I’m sure you understand why that would be... problematic."
    "Mr. Kazuma" "I understand. Arigatou, Miss Bernstein."

    scene off28
    with dissolve
    play sound "audio/20131106_elevator-door-closing_zoomh6xy-87444.mp3" fadeout 1
    "Mr. Kazuma" "Shitsurei shimasu."

    scene off29
    with fade
    "{i}Nomi Bernstein enters the reception area exuding both professionalism and quiet authority.{/i}"
    "{i}Her eyes find Luna immediately...{/i}"

    scene off30
    with dissolve
    n "Ah, you must be Luna."

    scene off31
    with dissolve
    n "I have to admit, you're just as pretty with clothes on as you are without..."

    scene off32
    with vpunch
    l "I beg your pardon!?"

    scene off33
    with dissolve
    n "Oh, sorry! Nothing kinky about that—don’t worry."
    n "I recognized you from the photo Carissa keeps on her desk."

    scene off34
    with dissolve
    l "Oh... right. The one of me in my bathing suit... bathing... Carissa loves that photo."
    l "It’s so embarrassing..."
    "{i}Luna smiled weakly, but her skin was burning.{/i}"
    "{i}She suddenly remembered exactly which swimsuit that was, and how little it left to the imagination.{/i}"
    "{i}... And now her stepmom's boss had seen it.{/i}"
    n "Don’t be embarrassed."

    scene off35
    with dissolve
    n "A woman should use every weapon at her disposal to get what she wants, and beauty is one of them."
    n "And from that point of view... you're armed to the teeth."
    "{i}Despite it being a compliment there was something primal beneath it.{/i}"
    "{i}Power. Control. And interest. Definitely interest. Luna swallowed hard.{/i}"

    scene off36
    with dissolve
    n "Anyway, follow me. I’ll take you to her."
    l "Great, thank you!"

    scene off37
    with dissolve
    l "(That’s a nice ass for a futa granny... Holy fuck. )"
    "{i}Luna fell into step behind her, trying to focus on anything other than the way Nomi’s hips moved when she walked.{/i}"
    stop music fadeout 2

    scene off38
    with fadehold
    play music "music/elevator-music-so-chill.mp3"
    $ renpy.pause(delay=2, hard=False)

    scene off38
    l "Being here..."

    scene off39
    with dissolve
    l "Honestly, I wish I were a lawyer already."
    l "I used to read Carissa’s law books when I was younger. She doesn’t know that, but I kind of devoured them."

    scene off40
    with dissolve
    n "Mmh. Ambition suits you… And it doesn’t surprise me."
    l "Why?"

    scene off41
    with dissolve
    n "There’s this bold, almost electric energy coming from you..."

    scene off42
    with dissolve
    n "So much energy... I can practically feel it—in my hands..."

    scene off43
    with dissolve
    n "Seriously though."
    n "Law rewards sharp minds, but it favors presence just as much."
    n "How you carry yourself. When you speak. When you don’t."

    scene off44
    with dissolve
    n "Like a good teasing... Controlled, just enough to leave them wanting more."

    scene off45
    with dissolve
    n "And if charm just happens to be one of your assets... well, why let it go to waste?"
    "{i}This futa didn’t just flirt, she maneuvered, like everything she said had layers.{/i}"

    scene off46
    with dissolve
    stop music fadeout 4
    "{i}Despite the sincere advice, Luna felt her cheeks warm again, but she held Nomi’s gaze.{/i}"

    $ slowdissolve = Dissolve(2.5)
    play music "music/F-80 - Twister - Joakim's theme.ogg" fadein 1
    scene off47 with slowdissolve
    "{i}For a moment, there’s only stunned silence.{/i}"
    "{i}The sexual tension thickens with every passing second.{/i}"
    "{i}A thrill runs through Nomi, her nipples tightening with excitement, clearly outlined beneath the soft fabric of her dress.{/i}"
    "{i}Their breathing quickens, echoing in the tight, enclosed space.{/i}"
    "{i}The sensual latex of Luna’s outfit confronts the luxurious wool of Nomi.{/i}"
    "{i}And her dress begins to strain dangerously as blood rushes to her cock.{/i}"

    scene off48
    with dissolve
    "{i}The desire to impregnate this beautiful, fertile young body is becoming impossible to resist.{/i}"
    "{i}The look in her eyes tells us one thing.{/i}"
    "{i}... That she's about to throw herself at Luna and slam her against the wall of the elevator.{/i}"
    "{i}Before putting this big, hard, granny futa dick inside this dripping young pussy.{/i}"

    scene off47
    with dissolve
    "{i}It's about to happen just...{w} Right...{/i}"

    scene off49
    play music "music/elevator-music-so-chill.mp3"
    with dissolve
    play sound "audio/20131106_elevator-door-closing_zoomh6xy-87444.mp3" fadeout 1
    $ renpy.pause(delay=1.5, hard=False)

    scene off50
    with dissolve
    $ renpy.pause(delay=2.5, hard=False)

    scene off51
    with dissolve
    n "After you."

    scene off52
    with dissolve
    l "Thank you..."
    l "(That elevator ride was fucking long, another second and I'd be on my knees sucking her cock... )"

    scene off53
    with dissolve
    "{i}She stepped forward, acutely aware of Nomi’s gaze at her back.{/i}"
    l "Hum... Mrs Bernstein?"
    n "I had a sudden rush of nostalgia."

    scene off54
    with dissolve
    n "Suddenly, something made me think of the firm, rounded hills of the Negev Desert back home in Israel."
    "{i}After a moment's deliberate waiting to admire the view, Nomi finally decides to come out.{/i}"

    scene off55
    with dissolve
    n "Now, follow me."
    l "(She lets me go first... then tells me to follow? )"

    scene off56
    with dissolve
    l "(Yeah... That wasn’t just manners. )"
    "{i}Luna knew for a fact that Nomi was playing a game, the question was, did she want to play too?{/i}"
    stop music

    scene off57
    with slideleft
    play music "music/office-ambience-24734.mp3" volume 2
    c "Bernstein & Associates. Carissa Scott speaking."
    "Caller" "{i}I—I need legal advice. It’s... complicated.{/i}"
    c "Good. Boring is beneath me. What’s the situation?"
    "Caller" "{i}My wife... she got me pregnant.{/i}"

    scene off58
    with dissolve
    c "Congratulations! That’s not usually a legal issue, unless the baby isn’t yours—"
    "Caller" "{i}She also got my mother pregnant.{/i}"

    scene off59
    c "Oh."
    c "Y-Your mother?"
    "Caller" "{i}Yes. My own mother. While I was three months pregnant with her baby, she was...{/i}"
    "Caller" "{i}FUCKING my mom behing my back! THIS BITCH!{/i}"
    "Caller" "{i}You know how the Futanari are... All the same.{/i}"

    scene off60
    with dissolve
    c "Y-Yes, I know what you mean... Ahem… And you want to press charges?"
    "Caller" "{i}I don’t even know what for. Infidelity? Emotional trauma? Incest?! I just… God, I can’t even sleep anymore.{/i}"
    "Caller" "{i}But you know what the worst part is?{/i}"
    c "*Gulp* There's worse?.."
    "Caller" "{i}I still want her. Even now.{/i}"
    "Caller" "{i}I can't stop thinking about her big, fat, veiny...{/i}"

    scene off61
    with vpunch
    c "Alright alright! Sounds like you’re torn between hate... and jealousy. You should may—"

    scene off62
    with dissolve
    n "Here we are."

    scene off61
    with dissolve
    "Caller" "{i}Jealousy? Of my old hag mother? NEVER!{/i}"

    scene off63
    with dissolve
    c "{size=20}What the hell...{/size}"
    "{i}Carissa, mid-call, freezes when she sees Luna's outfit and her eyes go wide.{/i}"
    "Caller" "{i}She turned my life into a porn parody. I want her punished. Humiliated. Destroyed.{/i}"
    "Caller" "{i}She {i}used{/i} me. Knocked me up and smiled through our vows.{/i}"
    "Caller" "{i}She moaned for her. I’m sure my own mother moaned for my Futa wife like she was in heat...{/i}"

    scene off64
    with hpunch
    "Caller" "{i}Hello? Are you still with me?{/i}"
    c "I—I’ll call you back."

    scene off65
    with dissolve
    l "Hey Cari! Surprised to see me here?"
    c "Yes, it's a pretty big surprise..."
    c "Luna... what on earth are you wearing?"

    scene off66
    with dissolve
    "{i}Nomi smiles, eyes very much not on Carissa. She's sitting just to the side, arms crossed, clearly in no rush to leave.{/i}"
    "{i}Her gaze travels openly over Luna, slowly, with appreciation too obvious to be mistaken as anything else.{/i}"

    scene off67
    with dissolve
    c "Luna, this is a workplace. You can’t just show up here dressed like—"

    scene off68
    with dissolve
    c " —like that."
    l "Why? I think it's cute."
    n "Me too."
    n "Come on, Carissa, young people today use fashion to express their personalities."
    n "And Luna seems like a very confident girl..."

    scene off69
    with dissolve
    "{i}Carissa’s gaze cuts sharply toward her boss.{/i}"

    scene off70
    with dissolve
    "{i}She immediately catches the hungry glint in Nomi’s eyes, the slow, lingering way they trace over Luna’s curves.{/i}"
    "{i}That a sixty-something futanari would so shamelessly leer at her beloved daughter-in-law, ignites a flicker of fury deep in Carissa’s chest.{/i}"

    scene off69
    with dissolve
    "{i}Disgust coils through her.{/i}"
    "{i}Not because of Nomi’s age.{/i}"
    "{i}But because Luna is hers.{/i}"

    scene off71
    with dissolve
    c "Yes... Cute... That’s not the first word that came to my mind first."
    stop music fadeout 2
    l "Oh, you're not going to start that again, are you? I came to apologize for last night."

    scene off72
    with dissolve
    play music "music/Once more with you.mp3" fadein 1 volume 0.7
    l "Maybe I’ve been a bit naughty... I hope I didn’t upset you too much."
    "{i}She tilted her head slightly, lips curling into a teasing smile as she spoke in a soft, coy tone, her eyes wide with feigned innocence.{/i}"

    scene off73
    with dissolve
    "{i}A spark lit up Carissa’s face, a gleam of excitement that shattered any last trace of restraint.{/i}"

    scene off74
    with dissolve
    "{i}Overwhelmed by the urge to feel Luna close, she stepped forward and pulled her into a tight embrace, pressing their bodies together.{/i}"

    scene off75
    with dissolve
    c "Oh, honey... It’s already forgotten, sweetie. You {i}are{/i} my daughter, the one I love more than {i}anything{/i} in this world."

    scene off76
    with vpunch
    play sound "audio/bone-crack-121580.mp3"
    l "O-Okay okay but you’re hugging me really hard right n-n-now!"

    scene off77
    with dissolve
    n "Mmmh?..."
    "{i}From the corner of the room, Nomi watched Carissa’s tender display with narrowed eyes, her gaze drawn to certain... telling details.{/i}"

    scene off78
    with dissolve
    "{i}There was something in the way Carissa’s fingers lingered on Luna’s body... the way her voice dipped, warm and velvet-soft.{/i}"
    "{i}No... this wasn’t just motherly affection.{/i}"
    "{i}Nomi was beginning to seriously doubt that what Carissa felt for her stepdaughter was anything close to innocent...{/i}"

    scene off79
    with dissolve
    n "(Oh, Carissa... Don’t tell me it’s what I think it is. This is so wrong. )"
    n "(But I get it, living with a goddess like that, who’s not even your real daughter... must be hard. Really {i}hard.{/i} )"
    n "(Now this... is going to be fun. )"

    scene off80
    with dissolve
    c "But next time, just give me a little heads-up, okay? And... maybe bring a jacket?"

    scene off81
    n "Is that all?"

    scene off82
    with dissolve
    c "Mmh... sorry? What do you mean, Mrs. Bernstein?"
    n "I just assumed you’d show the same discipline at home that you do at the office."

    scene off83
    with dissolve
    n "I mean, Luna clearly needs structure..."
    n "When one of my daughters stepped out of line, she got a firm spanking, it always straightened things out."

    scene off84
    with dissolve
    n "But hey... I suppose everyone has their own methods."
    n "I’m not here to judge... though I do like my collaborators to have a bit of backbone."
    n "But I’m sure you have plenty of other qualities to make up for it..."

    scene off85
    with dissolve
    "{i}Carissa’s stomach tightened. She didn’t want to disappoint her boss, not when Nomi’s eyes gleamed with expectation.{/i}"

    scene off86
    with dissolve
    "{i}But the idea of punishing Luna like that... it didn’t sit right with her.{/i}"

    scene off87
    with dissolve
    n "(Years of swaying juries... If I can’t convince you to spank that gorgeous ass, I might as well retire. )"

    scene off88
    with fade
    stop music fadeout 2
    $ renpy.pause(delay=100, hard=False)

    scene off89
    with vpunch
    play music "music/No Cadillac.mp3" volume 2
    queue music "music/getaway.mp3"
    
    c "COME HERE!"
    l "H-Hey! What are you doing?! STOP!"
    "{i}The girl yelped, legs kicking slightly as she landed with a soft thud, definitely caught off guard.{/i}"

    scene off90
    with dissolve
    "{i}Carissa leaned in close, her hand resting just on the curve of Luna’s backside.{/i}"
    c "You think all you have to do is flash that big... smile of yours—{i}her eyes slid teasingly over Luna’s ass.{/i}"

    scene off91
    with dissolve
    c "—and I’ll forget everything in a heartbeat?"

    scene off92
    with dissolve
    l "C-Carissa this is so embarrassing! People are staring at us!"

    scene off93
    with dissolve
    c "I’ll show you some discipline!"

    scene off94
    play sound "audio/spanking/Spanking - 1.mp3"
    l "Ouch!"

    scene off93
    with dissolve
    c "You should be... Ashamed of yourself!"

    scene off94
    play sound "audio/spanking/Spanking - 1.mp3"
    $ renpy.pause(delay=2, hard=False)
    
    scene off93
    with dissolve
    c "Bad girl!"

    scene off94
    play sound "audio/spanking/Spanking - 1.mp3"
    l "Ah... Shit!"

    scene off93
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene off94
    play sound "audio/spanking/Spanking - 2.mp3"
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene off93
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene off94
    play sound "audio/spanking/Spanking - 2.mp3"
    with hpunch
    $ renpy.pause(delay=1, hard=False)

    scene off93
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene off94
    play sound "audio/spanking/Spanking - 2.mp3"
    with vpunch
    "{i}Carissa was a little embarrassed at first, but she's enjoying it more and more with each spank.{/i}"

    scene off93
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene off94
    with dissolve
    play sound "audio/spanking/Spanking - 2.mp3"
    $ renpy.pause(delay=1, hard=False)

    scene off95
    with vpunch
    l "Ouch! Easy, Carissa! That start to stings like hell!"
    c "Oh, hush."
    c "With a butt like that, I’m surprised you can even feel it."

    scene off96
    with dissolve
    n "Mmm, that’s it, Carissa... Don’t be gentle. Push that lesson deep into her..."
    n "Do it harder."
    n "Discipline, when properly applied, does wonders on arrogant young minds."
    "{i}A crowd had begun to gather around the three, men and women alike drawn by curiosity... though it was mostly men, their eyes fixed and hungry.{/i}"

    scene off97
    with dissolve
    play sound "audio/spanking/Spanking - 2.mp3"
    "{i}Nomi had straightened up in her seat, eyes locked on the scene with delectation.{/i}"
    "{i}Her tongue flicked over her lips as she watched every smack with growing delight.{/i}"
    play sound "audio/spanking/Spanking - 2.mp3"
    n "Yes... Don’t be shy."
    n "Cocky little things like her only learn one way."
    n "Mmm... There’s just something satisfying about breaking down a brat."
    play sound "audio/spanking/Spanking - 2.mp3"
    n "Makes it {i}clear{/i} to her who's in charge."

    scene off98
    with dissolve
    "{i}Luna glanced over her shoulder, catching Carissa’s boss watching with open hunger.{/i}"
    "{i}Their eyes met, Nomi answered with a slow, malicious wink.{/i}"

    scene off99
    with dissolve
    l "(Look at her. )"
    l "(That bitch is loving every second of my suffering.)"

    scene off100
    play sound "audio/spanking/Spanking - 3.mp3"
    with hpunch
    "{i}Another sharp smack landed, sending a jolt through her.{/i}"
    l "F—FUCK!!!"
    c "Don’t let yourself get distracted, young lady! Your punishment is far from over!"
    play sound "audio/lewd/13-ah-01.ogg"
    "{i}A blush crept across her cheeks as a moan slipped out, uninvited.{/i}"
    l "(Ugh... It hurts—but... I’d be lying if I said it’s not starting to feel kinda good... )"
    l "(Oh god... Don’t tell me I’ve just unlocked ANOTHER messed-up fetish... )"

    scene off97
    with dissolve
    "{i}Nomi leaned forward now, her voice honeyed and wicked.{/i}"
    n "You know, Carissa..."
    c "Y-Yes Mrs Bernstein?"
    n "I think it’d have a lot more impact if you unzipped that suit and gave her bare ass the attention it deserves."

    scene off101
    with dissolve
    l "What?!"
    c "Uh... You’re— "
    n "Come on, don’t hold back now. Let’s see that pretty little ass turn red the right way."

    scene black
    with vpunch
    c "Right, boss!"
    l "{i}Wait!{/i} I’m not wearing—! "
    "{i}The zipper slid down with a slow hiss. Then—silence. A heavy, awkward silence.{/i}"
    "{i}You could hear a fly buzzing across the room.{/i}"

    $ slowdissolve = Dissolve(1.5)
    scene off102 with slowdissolve
    "{i}Carissa froze. Nomi arched a brow. The crowd gawked.{/i}"
    c "Oh my god—Ahem. Luna, you’re—"

    scene off103
    with dissolve
    n " —She’s going {i}full commando.{/i}"
    n "Mmm... Cheeky {i}and{/i} perverted. {size=21}What a delightful little discovery.{/size}"
    n "Oh, now you really deserve it. Carissa, do it."

    scene off92
    with dissolve
    l "I just— I love the feel of latex on my— ANYWAY! Carissa, rezip it! Now!!"

    scene off104
    with dissolve
    n "Do it, Carissa."
    l "Rezip it!"
    n "Tame the body, and the mind will follow. Keep going, Carissa."

    scene off102
    with vpunch
    c "You little slut!"

    scene off105
    play sound "audio/spanking/Spanking - 2.mp3"
    $ renpy.pause(delay=1.5, hard=False)

    scene off102
    with dissolve
    c "Shaming me like this in the workplace!"
    c "Are you not ashamed of yourself?!"

    scene off105
    play sound "audio/spanking/Spanking - 3.mp3"
    $ renpy.pause(delay=1.5, hard=False)

    scene off102
    with dissolve
    c "Answer me when I’m speaking to you, young lady!"

    scene off105
    play sound "audio/spanking/Spanking - 4.mp3"
    $ renpy.pause(delay=1.5, hard=False)

    scene off102
    with dissolve
    play sound "audio/lewd/13-ah-01.ogg" volume 2
    l "Y-Yes! I feel humiliated enough as it is!"

    scene off105
    play sound "audio/spanking/Spanking - 2.mp3"
    $ renpy.pause(delay=1.5, hard=False)

    scene off102
    with dissolve
    $ renpy.pause(delay=1.5, hard=False)

    scene off105
    play sound "audio/spanking/Spanking - 4.mp3"
    $ renpy.pause(delay=1.5, hard=False)

    scene off102
    with dissolve
    $ renpy.pause(delay=1.5, hard=False)

    scene off106
    with dissolve
    play sound "audio/spanking/Spanking - Sound Effect.mp3"
    n "Don’t worry, Carissa. I don’t mind at {i}all.{/i}"
    "{i}From the way she lazily strokes her cock, it’s clear the sight of Luna’s bouncy, firm ass is turning her on immensely.{/i}"

    scene off107
    with dissolve
    n "Do you see how red her ass is getting, Carissa? Like a pair of ripe, juicy peaches..."

    scene off108
    play sound "audio/spanking/Spanking - 5.mp3"
    c "Yes, Mrs. Bernstein!"

    scene off107
    with dissolve
    n "That’s the mark of a proper punishment."

    scene off108
    play sound "audio/spanking/Spanking - 3.mp3"
    $ renpy.pause(delay=1.5, hard=False)

    scene off107
    with dissolve
    n "Now, while we’re at it, do you have anything you’d like to say to her?"

    scene off108
    play sound "audio/spanking/Spanking - 4.mp3"
    l "Ah! that hurt's SO GOO— MUCH!"

    scene off107
    with dissolve
    "{i}Carissa’s expression shifted, something in fact has been bothering her for a long time already.{/i}"

    scene off108
    play sound "audio/spanking/Spanking - 2.mp3"
    $ renpy.pause(delay=1.5, hard=False)

    scene off107
    with dissolve
    c "I’ve raised this girl since she was little. Treated her like my {i}own{/i} daughter."

    scene off108
    play sound "audio/spanking/Spanking - 3.mp3"
    $ renpy.pause(delay=1.5, hard=False)

    scene off107
    with dissolve
    c "And yet—she still calls me {i}Carissa!{/i}"

    scene off108
    play sound "audio/spanking/Spanking - 5.mp3"
    "{i}A loud, stinging smack cut through the room, sharper than the last.{/i}"

    scene off107
    with dissolve
    c "From now on, I want you to call me {i}Mom!{/i}"

    scene off108
    play sound "audio/spanking/Spanking - 2.mp3"
    $ renpy.pause(delay=1.5, hard=False)

    scene off107
    with dissolve
    c "Is that clear? {i}Say it!{/i}"

    scene off108
    with hpunch
    play sound "audio/spanking/Spanking - 3.mp3"
    l "Y-Yes! Mom!!"

    scene off109
    with dissolve
    l "(Oh shit, shit, shit... I can feel it coming. No, Luna,hold it together! )"
    l "(Not here... not in front of everyone! )"

    label choix27:
        menu:
            "Open the floodgates!":
                $ choix27 = 1
                jump choice27_yes
            
            "Hold back!":
                $ choix27 = 2
                jump choice27_no
    
    label choice27_yes:
        $ menu_flag = True
        scene off108
        with hpunch
        play sound "audio/spanking/Spanking - 3.mp3"
        $ renpy.pause(delay=1, hard=False)
        stop music

        scene off110
        play sound "audio/record_scratch.mp3" volume 2
        l "{b}OoOoOoOh Ahh Fuuuck!!{/b}"

        scene off111
        play music "music/Awkward.ogg"
        with vpunch
        play sound "audio/water-2-44681.mp3" volume 8
        c "..."

        scene off112
        with dissolve
        "{i}It was like a literal geyser erupting from Luna, the splash echoing as it hit the floor.{/i}"
        play sound "audio/water-2-44681.mp3" volume 8
        n "No way! It can't be!"
        n "(Getting spanked made her come?! Just like that?! )"

        scene off97
        with dissolve
        n "(I’ve had a lot of experience, but I’ve never seen anything like that in my entire life. )"
        $ renpy.notify ("Nomi liked it")
        n "(Oh, Luna... you just keep getting more and more intriguing. )"
        n "Alright, Carissa. I think she’s learned her lesson. You can stop now."
        n "This little public humiliation has gone on long enough..."
        n "(I know anything I need about you now, Luna... )"

        scene off113
        with dissolve
        n "I must be paying you all too well if you’ve got time to stand around gawking."
        n "Back to work. Now!"

        scene off114
        with dissolve
        l "{size=20}Oh my god... This is so fucking embarassing that I want to die.{/size}"

        scene off115
        with dissolve
        "{i}Nomi stood up, then paused for a few seconds—looking at Carissa with a smile, but this time, with also a deep sense of respect.{/i}"
        n "I’m impressed, Carissa. You’ve got guts, I like that."
        n "I think you’ve got a great future with us."

        scene off118
        with dissolve
        n "It was truly touching... the love between a daughter and her stepmother. Quite {i}intense.{/i}"
        n "If Luna ever finds herself looking for an internship, our doors are always open."
        n "I’d hate to see a such a {i}huge{/i} talent like that end up at a rival law firm."

        scene off116
        with dissolve
        n "And don't worry about the floor, I'll get it cleaned."
        stop music fadeout 2
        c "..."

        jump choice27_done
    
    label choice27_no:
        $ menu_flag = False
        scene off108
        with hpunch
        play sound "audio/spanking/Spanking - 3.mp3"
        $ renpy.pause(delay=1, hard=False)

        scene off117
        with dissolve
        l "(Hmmm... )"
        l "(Okay, everything’s under control now... )"
        l "(But not for long if this doesn’t stop soon! )"

        scene off97
        with dissolve
        "{i}As if she’d heard Luna’s silent plea, Nomi suddenly come to Luna's rescue.{/i}"
        n "Alright, Carissa. I think she’s learned her lesson. You can stop now."

        scene off113
        with dissolve
        "{i}She turned to the crowd, still gathered like moths to a flame, watching Luna’s humilliation with far too much interest.{/i}"
        n "I must be paying you all too well if you’ve got time to stand around gawking."
        n "Back to work. Now!"

        scene off114
        with dissolve
        l "{size=20}Oh my god... This is so fucking embarassing that I want to die.{/size}"

        scene off115
        with dissolve
        "{i}Nomi stood up, then paused for a few seconds—looking at Carissa with a smile, but this time, with also a deep sense of respect.{/i}"
        n "I’m impressed, Carissa. You’ve got guts, I like that."
        n "I think you’ve got a great future with us."

        scene off118
        with dissolve
        n "It was truly touching... the love between a daughter and her stepmother. Quite {i}intense.{/i}"
        n "If Luna ever finds herself looking for an internship, our doors are always open."
        n "I’d hate to see such a {i}huge{/i} talent like that end up at a rival law firm."

        jump choice27_done
    label choice27_done:

        play music "music/One Cool minute.mp3" fadein 2

    if choix27 == 1:
        scene off119
        with fadehold
        l "..."
        c "..."
        c "You know, there’s no shame in what happened... It was just a physiological response. Your body simply—"
        with vpunch
        l "Oh, shut up!!"
        l "Let’s just... forget that ever happened."

        scene off120
        with fadehold
        l "For God’s sake, Carissa!"
        l "Did you have to go so hard? My ass has never been this sore in my life!"
        l "(Well... not since Taylor. Yesterday. Anyway.)"

        scene off121
        with dissolve
        c "I’m so sorry I had to lay a hand on you, my darling..."
        c "But I couldn’t afford to look weak in front of her, you understand that, don’t you?"
        c "Nomi’s evaluating my leadership potential. In this firm, you either dominate... or get dominated."
        l "yeah yeah yeah I understand."

    else:
        scene off120
        with fadehold
        l "For God’s sake, Carissa!"
        l "Did you have to go so hard? My ass has never been this sore in my life!"
        if choix21 == 1:
            l "(Well... not since Taylor. Yesterday. Anyway.)"
        else:
            l "(Though... at this rate, it might just become a regular thing while I’m in this town. )"

        scene off121
        with dissolve
        c "I’m so sorry I had to lay a hand on you, sweetie..."
        c "But I couldn’t afford to look weak in front of her, you understand that, don’t you?"
        n "Nomi’s evaluating my leadership potential. In this firm, you either dominate... or get dominated."
        l "yeah yeah yeah I understand."
    

    if choix6 ==2:
        scene off122
        with dissolve
        l "Well? Are you almost done? Can we go home together now?"
        c "Of course, sweetheart. Just give me two minutes to wrap things up."
        l "All right! I’ll be over there, very {i}carefully{/i} sitting down."

    else:
        scene off122
        with dissolve
        l "Well? Are you almost done? Can we go home together now?"
        c "I’m sorry, honey, I’ve still got a pile of calls to make. Want me to call you an Uber?"
        l "Nah, it’s fine. I’ll take the metro."
        c "Just... be careful, alright?"
        l "Relax. What could possibly happen to me? You worry too much."
        

# rencontre FFC et HB

    scene black
    with dissolve
    stop music fadeout 2
    $ renpy.pause(delay=3, hard=False)
    play music "music/Samuel-Barber-Agnus-Dei-_HD_.ogg" volume 2
    

    scene ffchb1
    with fadehold
    "{i}An abandoned underground parking garage on the outskirts of Flagstaff.{/i}"

    scene ffchb2
    with dissolve
    "{i}Mother Althea stared straight ahead with steely eyes.{/i}"

    scene ffchb3
    with dissolve
    "{i}Her face was rather pretty, hinting at a certain beauty beneath the veil, but it was hard to place an age on it, as it seemed timeless.{/i}"

    scene ffchb2
    with dissolve
    "{i}The Reverend Mother is a leader, though less so than in other places.{/i}"
    "{i}Here, she was the first among equals, or perhaps just a little more than that, but not by much.{/i}"
    "{i}Within the Futanari Church, every Futa who donned the veil found their thirst for power magnified.{/i}"
    "{i}This was certainly true of the two sisters standing beside Reverend Mother Althea.{/i}"

    scene ffchb4
    with dissolve
    "{i}Romanda attempted to conceal her anger beneath her mask.{/i}"
    "{i}She let her discomfort show, nervously smoothing the front of her dress every 10 seconds.{/i}"

    scene ffchb5
    with dissolve
    "{i}Older but still retaining a certain elegance, Sister Romanda was the eldest Futanari present.{/i}"
    "{i}She never hesitated to remind others of this fact, wielding it as leverage in every dispute.{/i}"
    "{i}She also serves as the representative of the Red Faction within the Futanari Faith Church.{/i}"

    scene ffchb16
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene ffchb6
    with dissolve
    "{i}Lelaine, on the other hand, seems like a warm woman, amused by the situation.{/i}"
    "{i}But don’t be deceived, she was every bit as cunning as the rest.{/i}"
    "{i}And incidentally, she has the biggest pair of breasts in the whole church... But I digress.{/i}"

    scene ffchb7
    with dissolve
    "{i}And her more-than-attractive style of dress was designed above all to make people think less of her.{/i}"
    "{i}You don’t rise to become the representative of the White Faction by mere chance.{/i}"

    scene ffchb17
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene ffchb18
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene ffchb2
    with dissolve
    "{i}According to Amyrlin, Althea’s mentor, trying to be a mother to the faction reps while treating them as equals was no easy task.{/i}"

    scene ffchb8
    with dissolve
    "{i}It was like walking a tightrope with hungry dogs snapping at you from both sides.{/i}"
    "{i}To make it through, you had to watch your step and not think too much about the dogs.{/i}"

    scene ffchb9
    with dissolve
    "{i}But you could never forget they were there...{/i}"

    scene ffchb10
    with dissolve
    "{i}The two glanced furtively at each other, each seemingly trying to discern whether the other had any clue about what was happening.{/i}"

    scene ffchb11
    with dissolve
    "{i}They exchanged sullen looks before turning their furrowed brows toward Althea.{/i}"
    rom "By the goddess Futanari..."

    scene ffchb12
    with dissolve
    rom "May her light shine on us forever!"

    scene ffchb13
    with dissolve
    rom "I saw a cat in that trash can 5 minutes ago, but the more I think about it, the more certain I am that it was a rat."

    scene ffchb14
    with dissolve
    rom "What are we doing here? Some of us have more important things to do."

    scene ffchb15
    with dissolve
    rom "Like you, Mother..."
    "{i}Punctuated by a salute, the last sentence was perhaps a little too respectful... Not enough to be ironic, of course.{/i}"

    scene ffchb19
    with dissolve
    "{i}Very intelligent, Romanda never put herself in danger.{/i}"
    "{i}Morons rarely became representatives, and when they did, they didn’t remain in the position for long.{/i}"

    scene ffchb20
    with dissolve
    alt "We're waiting for someone, my child."

    scene ffchb21
    with dissolve
    lel "Waiting for who, Mother?"

    scene ffchb22
    with dissolve
    "{i}The question goes unanswered as, at that very moment, an engine roars to life and a vehicle emerges.{/i}"

    scene ffchb23
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene ffchb24
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene ffchb25
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene ffchb26
    with dissolve
    alt "(A 1964 Sedan... magnificent.)"
    play sound "audio/car-engine-turn-off.mp3"
    "{i}Althea had always loved cars—a passion she inherited from her father in childhood.{/i}"

    scene ffchb27
    with dissolve
    play sound "audio/car-door-close-6929.mp3"
    $ renpy.pause(delay=15, hard=False)

    scene ffchb28
    with vpunch
    rom "W-What... THEM!? Mother, what does this mean!"
    alt "Be worthy of your rank and remain calm, Sister Romanda."

    scene ffchb29
    with dissolve
    "{i}Despite Romanda’s outburst, Lelaine remained seemingly calm.{/i}"
    "{i}However, that didn’t stop her from nervously readjusting her veil, an unnecessary gesture.{/i}"
    "{i}True to the traits of her faction, she was curious to uncover the purpose of this meeting...{/i}"

    scene ffchb30
    with dissolve
    "???" "Ladies..."

    scene ffchb31
    with dissolve
    "???" "I would never have believed a meeting between the Holy Brotherhood and the Futanari Faith Church was possible, hehe."

    scene ffchb32
    with dissolve
    stop music fadeout 4
    "???" "But then, I suppose a critical situation calls for exceptional measures..."
    play music "music/VN soundtrack/Night Time.mp3" volume 2.5

    scene ffchb33
    with dissolve
    play audio "audio/Yakuza Sound Effect.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene ffchb32
    with dissolve
    alt "(This man expresses himself with all the grace of a car dealer trying to sell you a vehicle that’s more rust than car.)"

    scene ffchb34
    with dissolve
    rom "What blasphemy it is to use the word “holy” to describe an organization of rats."

    scene ffchb35
    with dissolve
    alt "Come now, Sister."
    alt "Faith manifests differently in each of us, some are simply more virtuous than others..."

    scene ffchb36
    with dissolve
    mat "I couldn’t have said it better myself."
    mat "We're here to negotiate a truce."

    scene ffchb37
    with dissolve
    alt "A truce? Oh, I'm sorry... You must be mistaken."
    alt "We are a church, not a party to this conflict. Isn’t that right, sisters?"
    lel "Yes, Mother."
    rom "Yes, Mother."
    rom "Just a church. Enriching us with spirituality."

    scene ffchb38
    with dissolve
    mat "Not just spirituality..."
    mat "Your church has a massive warchest, quietly bankrolling nearly every Futanari extremist faction in the country, and even abroad."
    mat "And the fact that you showed up tonight? It means you're at least curious... Or concerned."

    scene ffchb39
    with dissolve
    "{i}Althea offered a tense smile, realizing that any pretense of innocence was now pointless.{/i}"
    
    scene ffchb40
    with dissolve
    lel "Asking that just after committing a massacre and slaughtering 3 of our own... Pretty ballsy, huh?"

    scene ffchb41
    with dissolve
    mat "I know what everyone’s thinking... But it wasn’t us."
    mat "It looks like a third party is out there, fanning the flames, trying to start a war."
    mat "We’re getting raided by the FBI more and more often... almost like they’ve got someone feeding them information."
    if choix20 == 1:
        $ renpy.notify ("🦋🦋🦋")
        mat "Killing women and children is not in our principles, after all, we all cherish God here, don't we?"
        
    else:
        mat "Killing civilians is not in our principles, after all, we all cherish God here, don't we?"

    scene ffchb42
    with dissolve
    alt "Does Legion know about these talks? Or are you going behind his back?"

    scene ffchb43
    with dissolve
    mat "Legion’s a ghost, even to us."
    mat "He pulls the strings from whatever hole he’s hiding in."
    mat "It’s time for a new leadership."
    mat "Give me the room to move, and I won’t forget who helped me."

    scene ffchb44
    with dissolve
    mat "Do your best to keep your hounds in check, and I’ll do the same, at least for a while."
    mat "I’ll also make sure the attacks on your churches stop immediately."
    mat "The country’s headed for division either way, we may as well begin now."
    mat "We are open to discussing Futanari sovereignty over certain territories in the New America."
    mat "As well as our own, of course..."

    scene ffchb39
    with dissolve
    alt "An interesting proposition... But not enough, I’m afraid."

    scene ffchb38
    with dissolve
    mat "I also happen to know you’re {i}desperately{/i} trying to build your futa mega-cathedral... and that the authorities keep shutting you down."
    mat "The Governor may be incorruptible, but he has other vices... We can apply pressure."
    mat "Accept the offer, and I can assure you, the construction can begin immediately."

    scene ffchb45
    with dissolve
    "{i}The cathedral... The sacred fortress the Futanari Faith Church has dreamed of for years, and for Althea, it’s everything.{/i}"

    scene ffchb46
    with dissolve
    "{i}With it, they would stand alongside temples, mosques, and churches, not as an oddity, but as equals.{/i}"
    "{i}A cathedral so immense and majestic it would eclipse Notre-Dame or Cologne.{/i}"
    "{i}They’ll hear the bells. They’ll kneel, whether in awe or fear, it doesn’t matter.{/i}"

    scene ffchb47
    alt "I accept."

    scene ffchb48
    rom "What?!"

    scene ffchb49
    lel "Hmmn?"

    scene ffchb50
    mat "Fantastic."

    scene ffchb51
    with dissolve
    "???" "..."

    scene ffchb52
    with dissolve
    mat "As a gesture of good faith, I’ll take care of this issue personally."
    mat "As long as you build it in Flagstaff, I see no reason to object."

    scene black
    with dissolve
    play sound "audio/car-door-close-6929.mp3"
    mat "See you soon, partners..."

    play sound "audio/car-engine-starting-43705.mp3"
    scene ffchb53
    with fadehold
    "{i}The car’s departure echoed through the garage, leaving behind a heavy silence — shattered moments later by one of the sisters’ sudden outburst.{/i}"

    scene ffchb54
    with vpunch
    rom "What was that, Mother?! Are we really going to deal with them?!"
    lel "I'm not sure the Panarch would approve..."
    "{i}Although Lelaine’s mention of the Panarch may sound like a thinly veiled threat, Althea knows she won’t act on it.{/i}"
    "{i}Undermining a superior or filing a denunciation is frowned upon within the Church,{/i}"
    "{i}and doing so would directly jeopardize Lelaine’s chances of rising in the hierarchy.{/i}"

    scene ffchb55
    with dissolve
    alt "Don’t tell anyone, but some documents related to our economic activity have disappeared."
    alt "There’s a mole in the Church."

    scene ffchb56
    with hpunch
    rom "Are you sure?!"
    lel "No sister would ever do that. Any one of us would sooner die than betray her own..."
    "{i}Lelaine cast a sideways glance at Romanda, as if trying to convince herself of her own words.{/i}"

    scene ffchb55
    with dissolve
    alt "Yes, there's no doubt about it."
    alt "He’s right... A third camp seems to be working in the shadows."

    scene ffchb57
    with dissolve
    alt "The real question is... What exactly are they after?"
    stop music fadeout 2



# scene dirty public/metro bathroom

    if choix6 == 1:
        scene mlb1
        with fadehold
        play music "music/subwaysound.mp3"
        $ renpy.pause(delay=100, hard=False)
            
        scene mlb2
        with dissolve
        l "This line is so fucking garbage compared to the other one, holy shit."

        scene mlb3
        with dissolve
        l "How the fuck did this thing end up here? Ew, I don’t want to know..."

        scene mlb4
        with dissolve
        play sound "audio/Announcement sound effect.mp3"
        "Speaker" "{i}Next stop: Eisenhower Station. Please watch for doors opening on the left-hand side.{/i}"
        stop music

        scene mlb5
        play music "music/subway-station-ambient-sound-effect.mp3" volume 0.5
        with dissolve            
        play sound "audio/subway-brakes-89019.mp3"
        $ renpy.pause(delay=100, hard=False)

        scene mlb6
        with dissolve
        play sound "audio/Announcement sound effect.mp3"
        "Speaker" "{i}Please stand clear of the doors.{/i}"

        scene mlb7
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene mlb8
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene mlb9
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene mlb10
        with dissolve
        l "Huh?"

        scene mlb11
        with dissolve
        stop music fadeout 3
        l "I swore I saw something go by, it was fast..."

        scene mlb12
        play sound "audio/suspens/horror-jump-scare-effect-4-250456.mp3"
        $ renpy.pause(delay=5, hard=False)

        scene mlb13
        play sound "audio/subway-passing-72568 (mp3cut.net).mp3" volume 0.5
        $ renpy.pause(delay=4, hard=False)

        $ slowdissolve = Dissolve(2.5)
        scene mlb14 with slowdissolve
        play music "music/subwaysound.mp3"
        $ renpy.pause(delay=3, hard=False)

        scene black
        play sound "audio/flickering-neon-1.mp3"
        $ renpy.pause(delay=0.2, hard=False)

        scene mlb14
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene black
        play sound "audio/flickering-neon-1.mp3"
        $ renpy.pause(delay=0.2, hard=False)

        scene mlb14
        with dissolve
        $ renpy.pause(delay=0.2, hard=False)

        scene black
        play sound "audio/flickering-neon-2.mp3"
        $ renpy.pause(delay=0.5, hard=False)

        scene mlb15
        with dissolve
        l "Please don't... Tell me I don't have to finish the ride in the dark."

        scene black
        play sound "audio/flickering-neon-1.mp3"
        $ renpy.pause(delay=0.2, hard=False)

        scene mlb16
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene black
        play sound "audio/flickering-neon-1.mp3"
        $ renpy.pause(delay=0.2, hard=False)

        scene mlb16
        with dissolve
        $ renpy.pause(delay=0.2, hard=False)

        scene black
        play sound "audio/flickering-neon-2.mp3"
        $ renpy.pause(delay=0.5, hard=False)

        scene mlb17
        "???" "Well, hello stranger... Did this fine piece of ass got a name?"

        scene mlb18
        with vpunch
        l "AHHHHHHHHHH!"

        scene mlb19
        with dissolve
        "{i}Luna spins around.{/i}"
        "{i}Standing in front of her is a younger girl, slightly shorter than her, with huge black sunglasses that are far too big for her small face...{/i}"

        scene mlb20
        with dissolve
        "{i}...making her look like a bug-eyed fashion mistake.{/i}"

        scene mlb21
        with dissolve
        "???" "What’s this? {i}She points at Luna’s cross necklace.{/i}"
        "???" "You a nun or somethin’?"

        scene mlb22
        with dissolve
        "???" "I better bring you back to the right side..."

        scene mlb23
        with dissolve
        l "Holy shit... You scared the hell outta me! Where the hell did you come from?!"

        scene mlb24
        with dissolve
        "???" "I come from the shadows, baby. Gotta blend into my environment. It’s part of the job."

        scene mlb25
        with dissolve
        $ renpy.pause(delay=100, hard=False)

        scene mlb26
        with dissolve
        l "(I thought I was pretty gifted in that department... but this brat’s got even bigger boobs than me! )"

        scene mlb27
        with dissolve
        l "(Ugh... I hate to admit it, but I’m kinda jealous... )"

        scene mlb28
        with dissolve
        l "What job? Rodent control?"
        "???" "Nah, smartass..."

        scene mlb29
        with dissolve
        "???" "I specialize in gropin’ perfect asses like yours. Full-time. No breaks. No holidays."

        scene mlb30
        with dissolve
        l "{size=21}Great. Another Bobby...{/size}"
        l "Listen, brat, I don’t have time to babysit some—"

        scene mlb31
        with hpunch
        "???" "Brat?! I just turned eighteen and—"

        scene mlb32
        with dissolve
        "???" "...Wait a minute..."

        scene mlb33
        with dissolve
        "???" "Wait... did you say {i}Bobby{/i}? Big, black futa, walks around like her dick’s god’s gift to the world?"
        l "Yeah..."
        l "So you do know her?"
        "???" "Yeah... her and Latisha, they’re like the top dogs in the group. She’s always making fun of me and—"

        scene mlb34
        with dissolve
        l "Wait, what group? What are you even talking about?"

        scene mlb35
        with dissolve
        "???" "The {i}Futa Groper Club{/i}! Hundreds of futas from all over the country are members!"
        "???" "The goal is to grope... or better, {i}fuck{/i} as many females in public as possible."

        scene mlb36
        with dissolve
        "???" "The {i}hotter{/i} the target, the higher the score."
        "???" "The most dominant futas mentor the newbies... teach 'em how to become Futanari Alphas."
        "???" "Bobby and her crew basically run the whole group chat. Real queenpin shit."

        scene mlb37
        with dissolve
        "???" "Wait a sec... I'll show you."

        scene mlb38
        with dissolve
        "???" "Look."

        scene mlb39
        with fade
        $ renpy.pause(delay=100, hard=False)

        $ slowdissolve = Dissolve(1.5)
        scene mlb40 with slowdissolve
        l "(Oh my god... )"
        l "(Bobby’s like the Andrew Tate of young futas. )"
        l "(This is way worse than I thought... This is like... a full-on organized crime ring. )"

        scene mlb41
        with dissolve
        l "(Good to know. )"
        l "(I might be able to use this... later. )"

        scene mlb42
        with dissolve
        l "...A secret groper ring? Seriously?"
        l "And what’s a kid like you gonna grope ? leprechauns? Hah! Come on, be serious."
        "???" "You think this is a joke?"
        "???" "Futanari aren’t supposed to be shy little wallflowers, we're born to conquer."
        "???" "We take control. We claim what we want. We fuck our way to the top."
        "???" "Being a futa means being Alpha."
        "???" "You don't ask for permission... you take what's yours."

        scene mlb43
        with dissolve
        l "(Damn... she’s really brainwashed. Kinda sad, honestly.)"

        if choix19 == 1:
            $ renpy.notify ("🦋🦋🦋")
            l "(This whole thing’s just proof futas need, like... social supervision or something.)"
            l "(They’ve all got the sex drive of a whole herd of horny bulls... {i}each.{/i})"
            l "(...Not that I’m complaining about it or anything...)"
        
        else:
            $ renpy.notify ("🦋🦋🦋")
            l "(If only she realized futanari could be more than just slaves to their hormones...)"
            l "(She’s still a young futa... so maybe there’s hope for her yet.)"

            scene mlb36
            with dissolve
            "???" "You’re staring real hard, babe."
            "???" "You better not fall in love with me..."

            scene mlb44
            l "(I take it back... this one’s definitely lost.)"
        
        scene mlb45
        with dissolve
        "???" "That stuck-up cunt’s always lookin’ down on me! I swear, I’ll make her pay!"
        "???" "I’d like to steal her favorite bitch! That’s the ultimate humiliation for an Alpha Futa."
        "???" "I’d send pics to the group chat in real time, she’d lose all her clout in seconds."

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play sound "audio/suspens/dramatic-camera-zoom-6393.mp3"
        scene mc2-10 with flashbulb
        b "Exactly, your MINE!"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play sound "audio/suspens/dramatic-camera-zoom-6393.mp3"
        scene mc2-33 with flashbulb
        b "Your ass is MINE!"

        scene mlb46
        with dissolve
        "???" "If only..."
        "???" "If only I could pull that off... but how...?"

        scene mlb47
        with dissolve
        l "..."

        scene mlb48
        with dissolve
        l "(Maybe this is a good chance to mess with this little wannabe alpha... and get back at Bobby at the same time.)"

        scene mlb49
        with dissolve
        l "What’s your name, kid?"
        la "S-Stop calling me— ...ugh. It’s Layal."
        l "Nice to meet you Layal, I’m Luna."

        scene mlb50
        with dissolve
        l "You know, Layal... I never told you how I met Bobby."
        l "She cornered me on the metro, grabbed my boobs outta nowhere, then made me jerk her off."
        l "Oh, and she declared my ass hers, just like that."

        scene mlb51
        with dissolve
        la "Wait... You’re..."
        with vpunch
        la "You’re her {i}bitch!?{/i}"
        l "I mean... I didn’t say that exactly..."
        l "But uh... in her head? Yeah. I guess I kinda... am. Sort of."

        scene mlb52
        with dissolve
        l "All we gotta do... is play along a little."
        l "We send a few photos to your little discussion group."
        l "Maybe one with your dick in front of my face to make it look like I'm going to give you a blowjob."
        l "Show everyone that you, Layal, ambitious young futa-in-the-making, managed to steal Bobby’s favorite slut."

        scene mlb53
        with dissolve
        l "Just picture it... Bobby humiliated in front of the whole club."
        l "She loses her rank, her rep, her... futa-cred or whatever the hell you call it."
        l "And you? You rise to the top. A brand new Alpha in the pack."
        l "(God... with all these dumb titles, it’s starting to sound like some trashy teen werewolf show.)"

        scene mlb54
        with vpunch
        la "Oh. My. God. This is awesome!"
        la "You’d really do that for me!?"

        scene mlb55
        with dissolve
        la "Ugh... it sucks to admit, but... I’m kinda terrible at this whole groper thing."
        l "Yeah, I figured."
        l "I mean, what kind of groper announces herself with a cheesy pick-up line before even laying a hand?"
        stop music fadeout 1
        l "Let me take care of it."

        scene mlb56
        with fade
        play music "music/Numb Feelings.mp3"
        queue music "music/Last Words.mp3"
        queue music "music/Numb Feelings.mp3"
        queue music "music/Last Words.mp3"
        queue music "music/Numb Feelings.mp3"
        queue music "music/Last Words.mp3"
        l "Just like that. Perfect."
        la "I can’t believe we’re actually doing this!"
        la "You think they’ll fall for it?!"
        l "Oh, they will."

        scene mlb57
        with dissolve
        l "Trust me... a horny futa doesn’t think, she reacts."
        l "This is gonna work like a charm."
        l "All we have to do is pull your cock out of your pants, and snap a shot with it right under my nose..."

        scene mlb58
        with dissolve
        play sound "audio/zipper.mp3"
        "{i}She tugs down Layal’s waistband. Her cock springs free.{/i}"
        l "Oh..."

        scene mlb59
        with dissolve
        la "So? How’s my dick?"
        la "Bigger and more Alpha than Bobby’s, right?"

        scene mlb60
        with dissolve
        l "Oh yes, Layal... You’re... definitely bigger."
        la "HA! I knew it! Layal’s big Arabic futa cock — 1, Bobby’s sad little Black futa dick — 0!"
        l "(Poor thing... I don’t have the heart to tell her Bobby’s actually bigger... by a lot.)"

        scene mlb61
        with dissolve
        la "Hang on — just a sec — let me grab my phone!"
        la "Strike a pose!"

        scene mlb62
        with dissolve
        "{i}Luna lowers herself beside Layal’s cock as she angles her face close. She smirks at the camera, putting on just enough of a show.{/i}"
        l "(It’s not oversized... but it’s still a nice, cute futa cock. )"
        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play sound "Camera flash sound effect.mp3"
        scene mlb62 with flashbulb
        $ renpy.pause(delay=0.1, hard=False)

        scene mlb63
        with dissolve
        la "Look! They're already going nuts on the group chat!"

        scene mlb64
        with dissolve
        la "Ah! Bobby’s here!!"
        la "And she seemes pissed as fuc—"

        scene mlb65
        with dissolve
        la "Oh—! You’re touching it... O-okay..."
        "{i}Luna wraps her fingers around it, slowly. Her gaze lingers on the shape.{/i}"

        scene mlb66
        with dissolve
        l "(And the scent... Hnnnng... it’s intoxicating. )"
        l "(Maybe those pheromone rumors are real... futas giving off heat like some kind of drug. )"

        scene mlb67
        with dissolve
        l "(God... I want to take this cock in my mouth...)"
        l "Layal..."
        la "Y-Yes..!?"
        l "Take another picture."
        
        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play sound "Camera flash sound effect.mp3"
        scene mlb68 with flashbulb
        la "Wait...shit, hey! Ah—W-What are you doing?!"
        l "Shhh... I’m just sucking your cock."

        scene mlb69
        with dissolve
        la "B-But... I thought we were just pretending! A-Ah!"
        l "We were."
        l "But let’s be real, they wouldn’t have bought it if we kept it PG."

        scene mlb70
        with dissolve
        play sound "audio/lewd/solo_suck01.ogg"
        l "Besides... Having a dick right in front of my face kinda got me... Horny."
        la "W-Well... I-I mean... I’m not complaining!!"

        scene mlb71
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene mlb72
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene mlb73
        with dissolve
        l "(Hmm... I must admit, there's something satisfying about being able to suck a futa-dick without constantly fighting off my gag reflex. )"

        scene mlb72
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene mlb71
        with dissolve
        $ renpy.pause(delay=0.5, hard=False)

        scene mlb72
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene mlb73
        with dissolve
        "{i}As Luna eagerly continued the surprise blowjob, her attention was drawn to the soft, panicked squeaks coming from above.{/i}"

        scene mlb74
        with dissolve
        "{i}Layal was clearly struggling, her body tense, hips twitching, and her voice a mix of high-pitched moans and frustrated little curses.{/i}"
        la "{size=22}N-No, no... I can do it! I can hold on just a bit longer!{/size}"

        scene mlb73
        with dissolve
        stop sound
        l "(Wait... she's not going to— )"
        "{i}She didn’t even have time to finish the thought before her instincts were proven right.{/i}"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play sound "audio/lewd/sample.ogg"
        scene mlb75 with flashbulb

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene mlb75 with flashbulb
        $ renpy.pause(delay=0.5, hard=False)

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene mlb75 with flashbulb
        play sound "audio/splattt-6295.mp3" volume 0.5
        la "OH! NOOOO I CAN'T DO IT!!!"
        "{i}With a sudden jolt, Layal came right into Luna’s mouth.{/i}"

        scene mlb76
        with dissolve
        "{i}Luna’s expert mouth was simply too much for someone as young and inexperienced as Layal.{/i}"
        play sound "audio/moan01.ogg"
        "{i}The futa let out a choked cry, unable to hold back.{/i}"

        scene mlb75
        with dissolve
        "{i}Her cock wasn’t the largest Luna had ever handled, but the sheer volume of cum it unleashed was startling.{/i}"
        "{i}A trait of the Futanari species: bred for reproduction, their bodies could produce sperm in nearly industrial quantities.{/i}"
        "{i}Luna blinked in surprise, her cheeks puffed out from the unexpected load. And she had to admit—though impressed—she was also a little disappointed.{/i}"
        "{i}Futas weren’t exactly known for being premature...{/i}"

        scene mlb76
        with dissolve
        "{i}Still, Luna wasn’t the type to waste an opportunity. Regaining control, she looked up at Layal, her mouth still full{/i}"
        la "I’m so s-sorry!"
        l "Mmph... Quick, take a video!"
        la "O-okay!"

        scene mlb77
        with dissolve
        la "Look at that Bobby! Your bitch has got a mouthful of my kids!"
        la "Hold on, I'll zoom in so you can all enjoy!"

        scene mlb78
        with dissolve
        l "(I'll play along! For helping her... And also because I have a {i}lot{/i} of fun.)"
        la "Can you hear them... B-Bitch? They want you to swallow."

        scene mlb79
        with dissolve
        la "Look straight at the camera... and do it."
        l "(She’s picking this up fast... Maybe she’s got what it takes to be an Alpha futa after all... )"

        scene mlb80
        with dissolve
        "{i}Luna turns her gaze to the camera, a mischievous glint in her eyes.{/i}"
        play sound "audio/gulp.mp3" volume 3
        "{i}She begins to swallow... slowly, teasingly...{/i}"
        play sound "audio/gulp.mp3" volume 3
        "{i}Then gulps down the rest of Layal’s thick load without hesitation.{/i}"

        scene mlb81
        with dissolve
        l "AH!"
        l "Your wish is my command, Layal. And I must say..."

        scene mlb82
        with dissolve
        "{i}Luna licks her lips, lapping up what's left of Layal's cum around her mouth with slow tongue movements.{/i}"
        stop music fadeout 2
        l "That your sperm is so much better than Bobby's..."

        scene mlb83
        with dissolve
        "{i}After cutting the live stream, Layal collapses on a seat, breathless and eyes lost in a haze of ecstasy.{/i}"
        la "Shit... oh my god... I’ve never felt anything that good."
        la "You damn near sucked the soul outta me... but hey...Bobby’s rep is dead. Buried. FINISHED."
        la "Damn... thanks! Lu—"

        scene mlb84
        play sound "audio/land2-43790.mp3"
        with vpunch
        play music "music/inner-light-inertia.mp3" fadein 1
        queue music "music/Last Words.mp3"
        queue music "music/No Cadillac.mp3"
        queue music "music/Numb Feelings.mp3"
        queue music "music/my-head-is-empty-i-was-only-temporary.mp3"
        queue music "music/stellar.mp3" fadein 1
        queue music "music/Last Words.mp3"
        queue music "music/No Cadillac.mp3"
        queue music "music/Numb Feelings.mp3"
        queue music "music/my-head-is-empty-i-was-only-temporary.mp3"
        queue music "music/stellar.mp3" fadein 1
        l "Who told you we were done?"
        la "Heh?"

        scene mlb85
        with dissolve
        l "You have no idea who you're dealing with."
        l "Get your ass on the floor."
        
        scene mlb86
        with dissolve
        l "Now."
        "{i}Luna, poured into a scandalous latex suit that hugged every sinful curve of her outrageously sexy body, barked her orders like a ravenous succubus...{/i}"
        
        scene mlb87
        with dissolve
        la "H-Huh?!"

        $ slowdissolve = Dissolve(2.5)
        scene mlb88 with slowdissolve
        "{i}The young futa obeys, entangled in the web of the black widow standing over her.{/i}"
        l "Yes, perfect, don't move now."
        l "You're all mine."

        scene mlb89
        with dissolve
        l "First things first... I need to get out of this suit. I’m boiling in here."
        l "And you’re getting naked too. Wouldn’t be fair if I’m the only one."

        scene mlb90
        with dissolve
        la "But... what if someone sees us?"

        scene mlb91
        with dissolve
        l "An Alpha futa doesn’t worry about that... You want to be an Alpha, don’t you?"

        scene mlb92
        with dissolve
        la "Y-Yeah..."
        l "Then trust me. Do what I say."

        scene mlb93
        with dissolve
        la "Okay...{w} but...{w} could you, um...{w} keep the heels on?"

        scene mlb94
        with dissolve
        l "Oh, you’re one of those... You have good taste..."

        scene mlb95
        with dissolve
        l "I was planning on it anyway... Because..."

        scene mlb96
        with dissolve
        play sound "audio/clothesdrop.mp3" volume 3
        $ renpy.pause(delay=100, hard=False)

        scene mlb97
        with dissolve
        l "I, too, think that..."

        scene mlb98
        with dissolve
        l "Nothing is sexier than a naked girl in heels."

        scene mlb99
        with dissolve
        la "Oh my god... you’re so fucking sexy."
        l "Layal..."
        la "Y-Yeah?"

        scene mlb100
        with dissolve
        l "You’re even bigger... and harder than before."
        l "Didn’t you say you were drained? How’s that possible?"
        la "It’s... because of you. And... also..."
        l "Also?"

        scene mlb101
        with dissolve
        la "This is...{w=2} my first time."

        scene mlb102
        with dissolve
        l "Oh my god... that’s actually kinda cute."
        la "You really think so?"

        scene mlb101
        with dissolve
        la "It’s kinda pathetic... The average futa pops her cherry at like, 14."
        la "I’m a disgrace of a futa..."

        scene mlb103
        with dissolve
        l "(Huh... I’ve never taken a futa’s virginity before. )"
        l "(Doesn’t happen often that I get to be the one in charge with a futa… Could be real fun. )"
        l "(And hey... It was a futa who took my virginity... so maybe it’s only fair I return the favor. )"

        scene mlb104
        with dissolve
        "{i}Like a panther, Luna suddenly dropped to all fours in front of the startled young futa.{/i}"
        "{i}Her two round, firm breasts bouncing wildly with the sharp movement.{/i}"
        l "Don’t worry. I’ll be gentle... You'll do just fine."

        scene mlb105
        with dissolve
        l "But... Maybe try to avoid the vagina teeth... If you can."
        with vpunch
        la "WHAAAT?!"
        l "(Haha God, I’m such a bitch. )"

        scene mlb106
        with dissolve
        l "Ah yeah... slides in like butter..."
        la "Oh! f-fuck this pussy feels so good!"

        scene mlb107
        with dissolve
        la "Oh shit...{w=1} I’m...{w=1} I’M C—"

        scene mlb108
        with hpunch
        l "Don’t you fucking DARE!"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene mlb107 with flashbulb
        play sound "audio/lewd/sample.ogg"
        $ renpy.pause(delay=0.5, hard=False)

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene mlb109 with flashbulb
        play sound "audio/splattt-6295.mp3" volume 1
        "{i}The moment Layal’s cock sank into Luna’s pussy, she lost it... The sensation was too intense, too raw… she couldn’t hold back.{/i}"
        "{i}A second climax... and a second torrent of futa seed for Luna. But this time, it wasn’t flooding her mouth...{/i}"
        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene mlb109 with flashbulb
        play sound "audio/splattt-6295.mp3" volume 0.5
        "{i}It was pouring straight into her pussy, clenched tight around Layal’s cock like a noose tightening on a condemned man’s neck.{/i}"

        scene mlb110
        with dissolve
        l "Layal... It’s your first time, and you’re already trying to knock me up with your futa spawn?"
        l "We barely even know each other..."
        with vpunch
        la "I—I’m s-sorry!"

        scene mlb111
        with dissolve
        "{i}Her thick, swollen nipples stood rock-hard on her heavy, heaving chest.{/i}"
        l "Yeah... doesn’t really look like you’re sorry. You’re still drowning in that post-orgasm haze."

        scene mlb112
        with dissolve
        l "Congrats, by the way... You’re not a virgin anymore."
        l "And just so you know... I’m nowhere near satisfied so don’t even think I’m done with you yet."

        scene mlb113
        with dissolve
        play sound "audio/lewd/sex_rough02.ogg" volume 0.5
        "{i}Luna started to roll her hips in slow, torrid thrusts.{/i}"
        "{i}And with both her balls emptied, the futa could finally handle the overwhelming pleasure... at least a little better.{/i}"

        scene mlb114
        with dissolve
        "{i}With steady, grinding motions, Luna twisted her hips, pivoting on herself... Never letting Layal’s cock slip out for even a second.{/i}"

        scene mlb115
        with dissolve
        l "Ah, yeah... that’s better! Pound me, Layal! Come on!"
        la "This is... fantastic!"
        "{i}The young futa now had a front-row seat to Luna riding her like a wild Amazon in heat.{/i}"

        scene mlb116
        with dissolve
        la "{size=22}Oh god... this feels incredible... I gotta record this.{/size}"

        scene mlb117
        with dissolve
        "{i}As she hits record, Layal accidentally reactivates the live stream on the Futanari Groper Club chat, without even realizing it.{/i}"

        scene mlb118
        with vpunch
        l "Wait... Layal, are you seriously recording me right now?!"
        la "Y-Yeah... But it’s just for me. For later..."
        l "I don't fucking care! Don't do this without my consent!"

        scene mlb120
        with dissolve
        la "Wait..."
        la "Oh shit."

        scene mlb119
        with dissolve
        la "I fucked up... It’s live streaming..."
        with vpunch
        l "WHAAAAAT?!"
        "{i}Suddenly, notification sounds erupt!{/i}"
        "{i}Messages from futanari flood the screen, scrolling at breakneck speed, overlapping each other in a chaotic, horny digital storm.{/i}"

        scene mlb121
        with vpunch
        l "...A whore?"
        "{i}She yanked Layal’s cock out with a sharp motion and turned toward the camera with a cold smirk.{/i}"
        l "Calling me a whore like that..."
        l "You thirsty futa bitches really think you can run your mouths from behind a screen?"

        scene mlb122
        with dissolve
        "{i}She leaned in closer her eyes sharp and her voice dripping with mockery.{/i}"
        l "If you want a taste of this so-called whore..."
        l "Why don’t you come get it yourselves?"
        l "I’ll make YOU crawl for it."
        l "(I feel like I'm shooting a porno... It makes me so fucking horny holy shit... )"

        scene porn2
        with dissolve
        l "I'm sure I'd be a great porn actress... Maybe one day... To experiment a little."

        scene mlb123
        with dissolve
        l "I’m not goin’ anywhere with you, Aisha."
        l "You think you can put a burqa on me and fuck me whenever you want? No way."
        l "The only thing you’ll be allowed to do... is watch."
        "{i}Luna leaned in toward the screen—slowly—her devilish smile curling at the corners of her lips.{/i}"
        "{i}Her eyes half-lidded, voice dropping to a soft, venomous whisper...{/i}"
        l "Go on... Fap on me behind your little screen..."
        "{i}She smirked darkly.{/i}"
        l "Like the pathetic futa loser you really are."

        scene mlb124
        with dissolve
        l "Oh? So you’re all big, bad alphas?"
        l "Fine... Then I challenge every last one of you to show up and make me crawl."
        l "But you better be ready to back up all that mouth."
        l "Stream off. Fuckers."
        l "(...Maybe poking the hornet’s nest wasn’t my brightest idea. )"
        l "(Great. Now I’ve got a whole pack of futa on my ass... )"

        scene mlb125
        with dissolve
        l "(But first... )"
        "{i}She’s grinning, tightening her grip on the poor Layal, who was struggling.{/i}"
        "{i}The young futa had been nothing more than a warm, trembling sextoy for Luna’s endless hunger...{/i}"
        "{i}Used and toyed with while Luna casually argued with the pack of predators on the live chat.{/i}"
        l "{i}*Growl*{/i} Let’s handle the one I’ve already got right here."

        scene mlb126
        with dissolve
        la "P-Please... I-I can’t take much more..."

        scene mlb127
        with dissolve
        l "Oh, baby..."
        l "You’ll take as much as I want."
        l "And when I’m done with you?"

        scene mlb128
        with dissolve
        l "You’ll be hooked on pussy like it’s the finest drug."

        scene mlb129
        with dissolve
        $ renpy.pause(delay=2, hard=False)

        scene mlb130
        with dissolve
        la "Oh... I’m all the way inside you... How can it feel this good?! It’s like—"

        scene mlb129
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene mlb128
        with dissolve
        l "Like you finally found your true purpose?"

        scene mlb129
        with dissolve
        la "Y-Yes!"

        scene mlb130
        with dissolve
        $ renpy.pause(delay=1.5, hard=False)

        scene mlb129
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene mlb128
        with dissolve
        l " I’m happy you got to experience that... with me, Layal. Really."

        scene mlb129
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene mlb130
        with dissolve
        l "But... what a shame you’re not even big enough to reach the best spots."

        scene mlb129
        with dissolve
        $ renpy.pause(delay=1, hard=False)

        scene mlb128
        with dissolve
        l "HNNGH—f-fuck!"

        scene mlb129
        with dissolve
        l "What’s wrong? Gonna cum again?"

        scene mlb128
        with dissolve
        la "N-N-No...!"

        scene mlb129
        with dissolve
        $ renpy.pause(delay=1.5, hard=False)

        scene mlb130
        with dissolve
        l "Liar. I can feel that cock twitching... Don’t you fucking dare."

        scene mlb129
        with dissolve
        la "AAAAAAAAHRG—"

        scene mlb131
        with hpunch
        "{i}Feeling Layal’s shaft jerk inside her, Luna spun sharply and grabbed it with a tight, unforgiving grip.{/i}"

        scene mlb132
        with vpunch
        "{i}At the same time, she pinned Layal’s arms down with her heels, locking her completely in place.{/i}"
        la "H-Hey! I can’t move! L-Let me go—"

        scene mlb133
        with dissolve
        la "Arg! What are you—"
        "{i}Luna continues to squeeze Layal's cock to stop the flow of semen... In a painful way for the young futanari.{/i}"

        scene mlb131
        with dissolve
        l "Uh-uh. You’re not creampieing me twice by surprise..."
        l "Nope."
        l "Get that futa cum right back in those balls."
        l "Now."

        scene mlb133
        with dissolve
        l "From now on... I decide when you cum."

        scene mlb134
        with dissolve
        l "Holy shit, it's coming out anyway! It's like trying to block a river with your bare hands!"

        scene mlb135
        with vpunch
        l "Layal! what the fuck?!"
        "{i}Layal squirmed, whining and begging...{/i}"
        la "It hurts! Please let go! I’m gonna fucking explode!!"

        scene mlb136
        with hpunch
        "{i}But before Luna could even loosen her grip...{/i}"
        "{i}A powerful eruption blasted through her fingers...hot, unstoppable.{/i}"
        "{i}Because in the end... Nature always finds a way.{/i}"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene mlb137 with flashbulb
        $ renpy.pause(delay=0.5, hard=False)

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene mlb137 with flashbulb
        "{i}The futa’s cock slipped free from Luna’s grip—jerking like a wild, uncontrollable garden hose.{/i}"
        l "Tch... Fucking hell, seriously?!"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene mlb138 with flashbulb
        "{i}No matter how tight her grip...{/i}"
        "{i}Some things just couldn’t be contained.{/i}"
        l "(...Great. Guess I just pumped the fucking pressure up. )"

        scene mlb139
        with dissolve
        "{i}Layal layed there, mind drowning in dopamine, riding the high of the best moment of her life.{/i}"
        "{i}There was no doubt... This would be burned into the young futa’s memory forever.{/i}"

        scene mlb140
        with dissolve
        "{i}And as for her cum... Well... That would be sticking to Luna’s skin for a few days, too.{/i}"
        l "Layal! Make it stop!!"
        la "I... I c-can’t! Aah—!"
        "{i}The thick load continued to explode out in heavy jets, splattering across Luna’s belly and thighs in messy, hot streaks.{/i}"

        $ slowdissolve = Dissolve(2.5)
        scene mlb141 with slowdissolve
        "{i}This raging cascade of thick, snow-white cum is a perfect testament to the sheer potency of futa seed.{/i}"
        "{i}Nature clearly did its job...{/i}"
        "{i}Endowing futanari with sperm far more concentrated, virile... and overwhelming than any man’s.{/i}"

        $ slowdissolve = Dissolve(2.5)
        scene mlb142 with slowdissolve
        "{i}Maybe... Just maybe...{/i}"
        "{i}They were built to replace men altogether... Who knows?{/i}"

        $ slowdissolve = Dissolve(2)
        scene mlb143 with slowdissolve
        l "Phew... That’s it? You tapped out already?"
        l "I mean... not bad for your first time."

        scene mlb144
        with dissolve
        l "But you might wanna hit the stamina gym sometime."
        l "...Layal?"

        scene mlb145
        with dissolve
        l "Don’t tell me you’ve already floated off to dreamland."
        la "{size=22}I’m... in heaven...{/size}"
        l "Huh. Guess I can add “Fucks futas into a coma” to my résumé."
        stop music fadeout 2

        $ slowdissolve = Dissolve(2.5)
        scene mlb146 with slowdissolve
        la "Ah, yes... I can feel the Alphatitude rushing through my veins now..."
        la "So {i}that’s{/i} what it feels like to breed your first female... So fucking good."

        scene mlb147
        with dissolve
        la "Now I’m truly exhauste—"

        scene mlb148
        with vpunch
        l "READY FOR ROUND THREE?!"

        scene mlb149
        with dissolve
        la "N-N-NOT AGAIN!"
        la "My cock hurts like hell—I’m done! I-I c-can’t fuck you anymore!"

        scene mlb150
        with dissolve
        l "And you call yourself an Alpha futa?!"
        l "Let me tell you what a REAL futa is."

        scene mlb151
        with dissolve
        l "No matter how exhausted she is, when she sees a pussy like this—she gets hard."
        l "She breeds—pounding again and again, even if it kills her. Breeding comes first."

        scene mlb152
        with dissolve
        la "..."

        scene mlb153
        with dissolve
        la " It must be true... My heart’s beating like crazy..."
        l "That’s because all your blood is rushing to your second brain..."

        scene mlb154
        with dissolve
        l "Mmm, yeah... that’s better..."
        l "And a futa’s second brain is... her cock."

        scene mlb155
        with dissolve
        "{i}Layal slowly stands, moving toward Luna like a sleepwalker.{/i}"
        la "PuuSsYy..."
        stop music fadeout 4
        l "Yes... look. This is my little womb, and it can be all yours... if you can satisfy me enough..."

        scene mlb156
        with dissolve
        play music "music/Off the Grid.mp3"
        "{i}In a hard, brutal motion, Layal thrusts her hips forward, pointing her stiff cock at Luna’s entrance, forcing it inside with impatient hunger.{/i}"
        l "Oh yes... I love this new confident side of you..."

        scene mlb157
        with dissolve
        la "Ohhh, f-fuck! Take it!"
        "{i}The thick shape of her cock and the harsh stretching she gives Luna compense the fact that she's not the best endowed Futanari out there.{/i}"

        scene mlb158
        with vpunch
        l "AHHHHHHHHH!"
        l "Taking me by surprise huh?!"
        la "Such a slutty little... Hum... SLUT!"

        scene mlb159
        with dissolve
        l "(Heh... look at that. So cute… trying her best at dirty talk. )"
        l "(But when it comes to that... I’m the reigning champion. )"
        l "That’s it, rut me like an animal."
        l "You exist to fill my womb... nothing else."

        scene mlb160
        with dissolve
        la "Oh yeah...?"
        la "And you? What are you made for, huh?"
        la "Just look at you! Like a perfect little sex doll... made to take futa cock and pump out babies!"

        scene mlb161
        with dissolve
        la "And those big, milky jugs? Mmm, just right for feeding the next generation of futa..."
        l "(Damn... She’s actually good! )"

        scene mlb162
        with dissolve
        l "Drop the boobs and concentrate on the pussy, kid."
        l "You like how tight I am? This little hole’s going to milk every drop out of you."
        play sound "audio/lewd/orgasm01.ogg" volume 0.5
        "{i}The entire deserted wagon echoes with their shared moans and the loud, meaty slaps of flesh as Layal’s hips crashing against Luna’s ass with relentless force.{/i}"

        scene mlb163
        with dissolve
        la "Hey! Give me your number so we can stay in touch!"
        l "Tsk... You think I’m that easy?{w} ...Hmm. Well, in a way...{w} yeah, I am."
        l "But if you want to fuck me more than once, that takes skill."
        l "I only let futas who really know what they’re doing earn a second round..."

        scene mlb164
        with dissolve
        la "Oh yeah? Then I guess I better fuck you so good you beg for a second round."
        la "I’m an ALPHA! I ruin sluts like you!"
        l "That’s a good start! {i}Ah!{/i} Pound harder!!"

        scene mlb165
        with dissolve
        play sound "audio/lewd/gangbang01.ogg" volume 0.5
        la "You’ll be the one texting me first... dripping, needy, craving this cock all over again."
        l "Ahhh! fuck, yes! That thick cock belongs inside me! Don’t you dare stop now!"

        scene mlb166
        with dissolve
        "{i}The sensations coming from her pussy makes disappear all remaining trace of Luna's self control.{/i}"
        "{i}Her face twists into expressions of ecstasy and her mouth emits the animal moans of a well breeded female...{/i}"

        scene mlb167
        with vpunch
        play sound "audio/land2-43790.mp3"
        "{i}Layal, pounding the teenage girl mercilessly, push her forward with each brutal thrust."
        "{i}Until Luna’s pinned against the glass door by nothing but the force of her relentless hips.{/i}"

        scene mlb168
        with dissolve
        l "Oh shit!"
        "{i}While Layal pounds Luna hard against the metro glass, a sudden blinding light cuts through the car, signaling the passage of another train.{/i}"

        scene mlb169
        with dissolve
        "{i}A second later, the parallel metro slows down just enough for the two cars to align window to window, creating a perfect, living screen.{/i}"

        scene mlb170
        with dissolve
        play sound "audio/lewd/13-ah-01.ogg" volume 2
        "{i}Luna, bent over with her breasts squished lewdly against the fogged-up glass, moans without a shred of shame{/i}"
        "{i}Layal, on the other hand, looks wide-eyed and panicked from the shock of being so openly on display.{/i}"

        scene mlb171
        with dissolve
        "{i}Her flushed face makes eye contact with an entire audience of stunned (... or cheerfull) strangers.{/i}"
        l "(Mmm, fuck... all those eyes on me... they can see everything. My tits, my pussy getting wrecked... gods, it’s so fucking hot. )"
        with hpunch
        "Old Lady" "DEAR. SWEET. HEAVENS!"
        la "Oh my god! They're seeing us! We have to stop!!"
        "{i}Luna doesn’t flinch.{/i}"

        scene mlb172
        with dissolve
        "{i}She throws her head back, sweat-slick hair clinging to her cheeks, her voice cutting through the air like a whip.{/i}"
        l "Keep. Fucking. Me."
        "{i}She slams her hips backward, grinding on Layal’s cock.{/i}"
        l "Let them watch."

        scene mlb173
        with dissolve
        play sound "audio/lewd/sex01.ogg"
        l "Mmm... want some, grandma?"
        l "I'm sure you haven't had an orgasm since the invention of steam trains..."

        scene mlb174
        with hpunch
        "Old Lady" "You should be ASHAMED of yourselves!"
        "Old Lady" "You’re a disgrace to all women—no, to all DECENT beings!"

        scene mlb173
        with dissolve
        "{i}An old man, clutching his chest, stumbles back and collapses into a seat, pale and wheezing.{/i}"
        l " (Was that a heart attack? Gods, I hope not... )"
        "{i}But then another deep thrust rocks through her, and any concern melts into heat.{/i}"

        scene mlb175
        with dissolve
        "{i}The train continues to pass by, and more people begin to notice the scene.{/i}"
        "{i}Some, like the old lady, are scandalized, but others...{/i}"
        "{i}Others widen their eyes in wonder, like this boy in the same car, mouth open, eyes wide, he just saw it’s first real pair of boob of his life.{/i}"

        scene mlb176
        with dissolve
        "{i}Thanks, Luna.{/i}"
        "Boy" "Bro... those are real... I can die now."

        $ slowdissolve = Dissolve(2.5)
        scene mlb177 with slowdissolve
        "{i}And then, in the next car… Another futanari.{/i}"

        scene mlb178
        with dissolve
        "{i}Tall, confident, fresh off her shift at Hooters... and painfully hard beneath her pants after a long, pent-up day.{/i}"

        scene mlb179
        with dissolve
        "{i}She locks eyes with Layal for a few seconds, in a gaze burning with excitement... And envy.{/i}"
        "{i}The young futa holds her gaze, defiant. Her grip tightening instinctively on Luna’s shoulders.{/i}"
        "{i}As if afraid that, at any moment, the taller, older futa might step in... And steal 'her' female.{/i}"

        scene mlb180
        with dissolve
        "{i}She never takes her beautiful, feline-green eyes off the scene...{/i}"
        "{i}Drinking it in, savoring every thrust, every moan, every glistening curve of Luna’s sweat-slicked body.{/i}"
        "{i}She watches with a hunger she doesn’t bother to hide.{/i}"
        "{i}And just before the train vanishes into the tunnel, she locks eyes with Layal one last time, murmuring to herself...{/i}"
        "Futanari Stranger" "{size=22}Lucky bitch...{/size}"

        scene mlb181
        with dissolve
        "{i}She presses a hand discreetly between her thighs, rubbing in slow strokes that only make her bulge swell harder.{/i}"
        "Futanari Stranger" "What a waste... Leaving a girl like that to some young futa."
        "Futanari Stranger" "Tonight... I’m getting off too. One way or another."

        scene black
        with dissolve
        "{i}And just like that, the train is gone.{/i}"
        "{i}It lasted only seconds, but everyone saw it...{/i}"

        scene mlb182
        with dissolve
        play sound "audio/lewd/sex_rough02.ogg" volume 0.5
        "{i}... A girl completely lost in lust, getting wrecked by a futa’s cock, right there in the middle of the subway.{/i}"

        scene mlb183
        with dissolve
        l "Ah! Finally alone!"
        l "So... how did it feel to have an audience? First time for me too. Kinda fun, huh?"
        la "Y-Yeah! I was a little scared, but... It was awesome!"
        la "And seeing you like that, taking my dick in front of everyone..."

        scene mlb184
        with dissolve
        la "It was... it was... Oh shit!!"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        play sound "audio/lewd/orgasm02.ogg"
        scene mlb184 with flashbulb
        la "Ahhhhhhhhhhh!!!"
        "{i}Layal’s third orgasm... And Luna’s second creampie...{/i}"
        "{i}But still just as hot, just as thick as the ones before.{/i}"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene mlb185 with flashbulb
        "{i}Feeling that hot load painting her insides pushes Luna over the edge.{/i}"
        play audio "audio/lewd/orgasm04.ogg"
        l "Fill me! Show me what that cock's really for!!"

        $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
        scene mlb186 with flashbulb
        la "Ohhh take that load, FEMALE!! I’m fucking breeding you!!"
        "{i}The young futa keeps pumping, her hips slamming forward with every messy thrust, each one unleashing another torrent of seed deep inside.{/i}"

        scene mlb187
        with fade
        la "F-F-Fuck... I can’t stop... "
        l "Oh yeah... I can feel it dripping out of me! Wait, I'll spread it for you..."
        "{i}Luna's fingers spread herself wider, letting the mess pour freely.{/i}"

        scene mlb188
        with dissolve
        "{i}A thick, creamy torrent spills out, slowly at first, then in heavy, pulsing drips.{/i}"
        "{i}It's not just leaking... it’s flowing—warm and thick, painting her thighs with the aftermath of Layal’s third orgasm.{/i}"
        l "Holy shit—there’s even more coming out!"
        stop music fadeout 2
        la "I’m not... feeling so good..."

        scene mlb189
        with dissolve
        l "Layal?"
        la "Ah..."

        scene black
        with vpunch
        play audio "audio/falling-259680.mp3" volume 2
        l "LAYAL!!"

        scene black
        $ renpy.pause(delay=2, hard=False)

        scene mlb190
        with fade
        play music "music/Lag.mp3" fadein 1
        $ renpy.pause(delay=1, hard=False)

        scene mlb190
        with fade
        l "Miss?"

        scene mlb190
        with fade
        $ renpy.pause(delay=1.5, hard=False)

        scene mlb191
        with fade
        l "Miss, are you alright?"
        la "H-Hmm... W-what?"
        l "You passed out suddenly, you scared the shit out of me."

        scene mlb192
        with dissolve
        la "Wait...{w=1} so...{w} It was a d-dream?{w} We didn’t...{w} hnn... fuck?"

        scene mlb193
        with vpunch
        l "What?! Did you hit your head too hard on the floor or something?"
        l "Why would you say that!? I don't even know you."

        scene mlb194
        with dissolve
        la "Ah! I'm sorry!"
        la "Damn...{w} {size=21}So I'm still a virgin...{/size}"

        scene mlb195
        with dissolve
        l "..."

        scene mlb196
        with dissolve
        l "Hahaha! Of course we fucked. Multiple times, actually."

        scene mlb197
        with dissolve
        la "Ah shit... Thank god... You really got me good."
        la "What... what happened?"

        scene mlb198
        with dissolve
        l "You passed out right after creampying me. I'm guessing you were {i}pretty{/i} dehydrated after cumming that much..."

        scene mlb199
        with dissolve
        la "My clothes...?"
        l "I dressed us both. Didn’t want us showing up at the next station buck naked."
        l "Oh—and I put my number in your phone while you were out, by the way."

        scene mlb200
        with dissolve
        l "Though honestly? I doubt this'll go beyond a one-time fuck."
        l "But hey, don’t be shy. Ask for tips, send pics… could be fun."

        scene mlb201
        with dissolve
        l "And don’t beat yourself up about passing out like that... You can’t keep up with me because..."

        scene mlb202
        with dissolve
        l "I’m an Alpha bitch."
        stop music fadeout 2


        
    else:
        scene black
        with fadehold
        $ renpy.pause(delay=0.1, hard=False)

        $ slowdissolve = Dissolve(2.5)
        scene 0001 with slowdissolve
        play music "music/subway-station-ambient-sound-effect.mp3"
        $ renpy.pause(delay=3, hard=False)

        scene 0002
        with dissolve
        l "...Did you hear her?! She offered me an internship! That’s huge!"
        l "Who knows, maybe one day we’ll be working in the same firm."

        scene 0003
        with dissolve
        l "Don’t worry, I’ll try not to overshadow you."
        c "Yes, yes... that was very generous of her..."

        scene 0004
        with dissolve
        "{i}But as tempting as the offer was, Carissa couldn’t ignore the knot in her stomach.{/i}"
        "{i}Accepting it meant handing Luna over to her futanari boss...{/i}"
        "{i}...and there was no mistaking the kind of “mentorship” Nomi Bernstein had in mind.{/i}"

        scene 0005
        with dissolve
        l "Okay, I need to hit the bathroom. Don’t leave without me, got it?"

        scene 0006
        with dissolve
        c "Do you want me to come with you?"
        l "I’m not a kid, I can pee by myself."
        l "What do you think I’m gonna find in there, an SM dungeon?"

        scene pt1
        with slideleft
        stop music
        l "I'd have preferred an SM dungeon..."
        l "Ah... public bathrooms..."
        l "Why is it that as soon as you open the door, it’s like stepping into a chemical war zone?"
        l "No, seriously, there are Geneva Conventions for less than this!"

        scene pt2
        with dissolve
        l "And what the hell kind of perfume is that?! Chanel Decomposition Number 5?!"
        l "People should be ashamed of themselves."

        scene pt3
        with dissolve
        l "Wait, what's that? Is that blood?!"

        scene pt4
        with dissolve
        l "I don't even want to imagine what happened in there... holy shit."

        scene pt5
        with dissolve
        l "Okay, take a deep breath... GO!"

        scene pt6
        with dissolve
        $ renpy.pause(delay=2, hard=False)
    
        scene pt7
        with vpunch
        l "{b}DAMN!!{/b}"
        l "{b}Those fuckers don’t even flush!{/b}"
        l "Why not?! Is it some kind of rebellion? A political statement?"
        l "“No to capitalism, yes to visible shit”?!"

        scene pt8
        with dissolve
        l "Ah. Of course.{w} No lock.{w} Naturally."

        scene pt9
        with dissolve
        l "Eww, this cockroach better be dead..."
        play music "audio/suspens/tension-30994.mp3"

        scene pt10
        with dissolve
        play sound "audio/creaking-door-41706.mp3"
        $ renpy.pause(delay=5, hard=False)

        scene pt11
        with dissolve
        play sound "audio/Scary Footsteps Sound Effect.mp3"
        $ renpy.pause(delay=4, hard=False)

        scene pt12
        with dissolve
        l "(Shit, someone's coming... )"
        stop sound

        scene pt13
        with vpunch
        l "Don't go in the cabin! The lock’s broken, but there’s already someone inside!"
        "{i}The footsteps halt—dead silence.{/i}"

        scene pt14
        with dissolve
        play sound "audio/Scary Footsteps Sound Effect.mp3"
        "{i}Then, as her warning lands… they start again. This time, heading straight for the cabin.{/i}"

        scene pt15
        play sound "audio/suspens/horror-jump-scare-effect-4-250456.mp3"
        $ renpy.pause(delay=10, hard=False)

        scene pt16
        with dissolve
        l "(What the fuck... )"

        scene pt14
        with hpunch
        play sound "audio/door-knock.mp3"
        "{i}Suddenly, a sharp knock on the door startles her.{/i}"

        scene pt17
        with dissolve
        l "Are you stupid?! I said it's occupied!"

        scene pt18
        with dissolve
        play sound "audio/Scary Footsteps Sound Effect.mp3"
        "{i}After a few seconds in front of the door, the mysterious person walks away.{/i}"

        scene pt19
        with dissolve
        l "Phew that was scary..."
        stop sound

        scene pt20
        with dissolve
        $ renpy.pause(delay=3, hard=False)

        scene pt21
        with hpunch
        play sound "audio/door-slam-172171.mp3"
        l "AAAAAAAAAAH!!!"
        stop music fadeout 3
        b "Heh... My patience finally paid off. I’ve finally found my favorite piece of white chocolate."

        scene pt22
        with dissolve
        l "Oh no... I’m so fucked..."
        b "You have no idea."

        scene pt23
        with vpunch
        play sound "audio/punch-6-166699.mp3"
        l "Ouch!"
        play music "audio/suspens/tension-30994.mp3"
        b "They threw me in jail because of you and your bitch ninja friends!"
        b "Do you have any idea what a place like that does to someone as sensitive as me?"

        scene pt24
        with dissolve
        l "Pffft. Sensitive? Don't make me lau—"

        scene pt25
        with vpunch
        play sound "audio/punch-7.mp3"
        b "A few days in that hellhole was more than enough to mess me up—I think I deserve some compensation."

        scene pt26
        with dissolve
        b "...And this perfect white ass?"

        scene pt27
        with dissolve
        b "Yeah, that’s just the kind of compensation that’ll help me forget my trauma..."

        scene pt28
        with dissolve
        b "Sweet jesus, look at you in this whore suit! This is a fuckable piece of meat."

        scene pt29
        with dissolve
        b "So.{w=1} Very.{w=1} Fuckable..."

        scene pt30
        with dissolve
        b "What’s that?"
        b "Haha a crucifix on a slut like you ?! What a fucking joke."
        b "I’m not a vampire, even god can’t save you from me!"
        l "You're right, I should have brought some rat poison..."
        b "That's the sassy bitch I like! It just makes me want to fuck you more..."

        scene pt31
        with dissolve
        "{i}Luna realizes just how dangerous the situation is—and standing between her and the exit, holding her tightly.{/i}"
        "{i}But despite the fear pounding in her chest... there’s something else.{/i}"
        "{i}Excitement.{/i}"

        scene pt32
        with dissolve
        l "(She’s between me and the door—and there’s no way I’m escaping in these goddamn heels!)"
        l "(I love them... but Aida was right. Impractical as hell. )"

        scene pt33
        with dissolve
        l "(Fine. I’ll play along... at least until I get the chance to strike. )"
        l "Come on... I can’t wait any longer. I want more than last time."
        b "I knew you’d come around eventually. Trust me, it’s going to be even better this way..."

        scene pt34
        with dissolve
        b "So, tell me what you want."
        l "I want to suck it."
        b "Oh so the little white whore is finally honest!"
        b "You’re the biggest pervert in the room."

        scene pt35
        with dissolve
        l "Get over there, pull down your pants, and let me do my thing..."
        b "Oh it's refreshing to take orders for once, you won't have to tell me twice."

        scene pt36
        with dissolve
        "{i}The trick works, and without suspecting a thing, Bobby moves and finally unblocks Luna's path to the door.{/i}"
        b "Are you a melomaniac, Luna? Do you play an instrument?"
        l "Uh... not really. Why?"
        b "That’s a shame, but don’t worry… I’ll teach you."

        scene black
        with hpunch
        play sound "audio/zipper.mp3"
        b "I'll show you the instrument you're going to play... I think you'll love it."

        scene pt37
        with dissolve
        b "I was out of drums, would a big, fat flute do? For the color I only have black, sorry."

        scene pt38
        with dissolve
        b "Come on, come test it, blow it..."
        l "(Oh fuck... )"

        scene pt39
        with dissolve
        l "(Hmmm that’s a pretty big fat cock... )"
        l "(I've never had a black one...They say once you go black you never go back... I wonder if it's true. )"
        l "(Does sperm taste different too?)"
        l "(Ugh, come on Luna, why would it be any different? Don’t start getting weird... )"

        scene pt40
        with dissolve
        l "(Still, I want to be sure. )"
        l "(God I want to do that cock so bad! )"
        
        scene pt41
        with dissolve
        b "Well? Impressed? No need to answer. Your silence says it all."
        b "And the way you look at it... Don't be afraid, once inside you'll beg me for more."

        scene pt40
        with dissolve
        l "(What should I do? )"

        label choix28:
            menu:
                "No way! If she wants {i}affection{/i} she can use her hand!":
                    $ choix28 = 1
                    jump choice28_no
                
                "Give this futa some love...":
                    $ choix28 = 2
                    jump choice28_yes
        
        label choice28_no:
            scene pt42
            with dissolve
            l "(What the hell are you thinking?! )"
            l "(I don't think sucking a sociopath futa's dick is such a good idea...)"
            
            scene pt43
            with dissolve
            l " (She just got out of prison, and she's already stalking me, cornering me in some sleazy bathroom?)"
            l "(No way, this is some completely insane shit! )"

            scene pt44
            with dissolve
            l "(The exit’s clear... Stick to the plan and get out. Carissa’s waiting for me. )"
            l "(I don’t want that psycho bitch anywhere near her! )"
            b "What are you waiting for?"

            scene pt45
            with dissolve
            l "Mmm, it's a nice cock, no doubt... but I'm a demanding slut."
            l "Can you make it harder? I only work with iron-hard cock."

            scene pt46
            with dissolve
            b "H-Harder!? O-Of course I can!"

            scene pt47
            with dissolve
            b "{b}Hmmpf!!{/b}"
            "{i}Bobby focused with all her might, helped by the sight of Luna’s plunging cleavage.{/i}"
            "{i}Her cock started to twitch, slowly rising and growing harder.{/i}"

            scene pt48
            with dissolve
            l "Hmmm... that’s it? I expected more."
            l "There's a futa at my school, Jade,  who can get a lot harder than that. Just saying..."
            "{i}Luna may be a bimbo, but she’s a smart one. She knows exactly how to use the futa’s vanity against herself.{/i}"

            scene pt49
            with dissolve
            b "Mmmmf, gimme a second! My body needs time to pump the blood!"

            scene pt47
            with dissolve
            $ renpy.pause(delay=2, hard=False)

            scene pt50
            with dissolve
            b "See?"

            scene pt51
            with vpunch
            l "MORE!"

            scene pt52
            with dissolve
            b "There you go!"

            scene pt53
            with dissolve
            b "Now all we have to do is raise the flag!"
            b "I can't get harder than that! Do you think it's enough for your highne—"

            scene pt54
            play music "music/Tchaikovsky - The Nutcracker, II. March.mp3" volume 1.5
            with hpunch
            play sound "audio/punch-6-166699.mp3" volume 2
            l "TAKE THAT!"
            l "Actually, I love classical music, do you know {i}The Nutcracker{/i} by Tchaikovsky!?"

            scene pt55
            with vpunch
            play sound "audio/bone-crack-121580.mp3"
            l "Here! Let me play it for you, BITCH!"

            scene pt56
            with dissolve
            b "Aaahhh! You—ARGH—F-FUCKING—!"

            scene pt57
            with vpunch
            play sound "audio/punch-6-166699.mp3" volume 2
            l "Kyaaaaa!"
            "{i}Luna follows up with a kick to Bobby’s butt, shoving her into the toilet stall.{/i}"

            scene pt58
            with dissolve
            l " Quick, quick, quick! Let’s get out of here while I still can!"

            scene pt59
            with dissolve
            l "Ugh! freaking heels!"

            scene pt60
            with slideright
            l "Come on, Carissa! I don't want to miss this train!"
            c "Luna, are you okay?"

            scene pt61
            with dissolve
            l "Hop hop hop! Move it!"
            c "Hey, don’t push me!"

            scene pt62
            with dissolve
            c "You were quick... did something happen?"
            l "It was filthy and crawling with cockroaches, that’s all."
            stop music fadeout 4
            l "One of them was so big it could’ve eaten me alive. But I managed to crush it with my heels..."

            scene pt63
            with vpunch
            b "She killed my future kids, that heartless bitch!!!"

            scene pt64
            with dissolve
            b "Oh my God, I get it! I’ll never go near that bitch again, I promise!"
            

            jump choice28_done

        label choice28_yes:
            scene pt42
            with dissolve
            l "(She still got beaten up and arrested because of me... )"
            l "(I mean... the way she lashes out, it’s pretty clear she just needs some affection. )"

            scene pt65
            with dissolve
            l "(And lucky for her, there’s no one better than me to show a futa some love, hehe. )"
            b "What are you waiting for?"

            scene pt66
            with dissolve
            stop music fadeout 2
            l "Yeah, I’m coming, someone’s waiting for me outside, so I don’t have much time."

            scene pt67
            with dissolve
            play music "music/Last Words.mp3"
            queue music "music/Numb Feelings.mp3"
            queue music "music/Last Words.mp3"
            queue music "music/Numb Feelings.mp3"
            l "You’ll have to settle for just a blowjob. Best I can do, sorry!"

            scene pt68
            with dissolve
            b "Well, that all depends on you."
            b "If I see you’re motivated, and I’m satisfied, maybe I’ll let you go... maybe."

            scene pt69
            with dissolve
            l "Oh my gosh... look at that thing—it’s the size of my forearm!"

            scene pt75
            with dissolve
            l "So... Big... And veiny..."
            b "Don't worry, you've got a big mouth..."

            scene pt76
            with dissolve
            b "(Is that damn bitch completely cockdrunk already? Nice... )"
            b "Ah I never get tired of seeing a white girl fallin’ in love with black chocolate..."
            b "But I thought you were in a hurry?"
            l "Oh, yes... right!"

            scene pt70
            with dissolve
            "{i}Luna slide her tongue along the big hard black cock of Bobby, making her dick twitches of impatience.{/i}"
            l "You're totally right. I’ll get to work right away..."

            scene pt71
            with dissolve
            play sound "audio/lewd/solo_suck01.ogg"
            l "Mmmmh... Oh yes, the first taste of precum is always the best..."
            l "It's so biMMph! MMmmm..."
            b "Quit talkin' and start suckin' girl!"

            scene pt72
            with dissolve
            "{i}The moment the tip slips into Luna’s mouth, Bobby can’t help but let out a deep, primal moan.{/i}"

            scene pt73
            with dissolve
            b "Oh shit... So G-Good!"

            scene pt74
            with dissolve
            b "Can't believe I'm finally in this arrogant little white mouth..."

            scene pt77
            with dissolve
            l "(let's try to push her over the edge fast... )"
            l "(I'll suck her dick like I'm drinking the world's best milkshake through a straw. )"

            scene pt78
            with dissolve
            play sound "music/JustSuckingSounds.mp3" volume 5
            "{i}Following these words, Luna concentrated solely on Bobby's glans.{/i}"
            "{i}Placing the surface of her lip in a very tight way around it, and then...{/i}"
            b "Ah yes! Squeeze it tight with you mouth, just like that..."

            scene pt79
            with dissolve
            $ renpy.pause(delay=1, hard=False)

            scene pt80
            with dissolve
            $ renpy.pause(delay=1, hard=False)

            scene pt79
            with dissolve
            $ renpy.pause(delay=1, hard=False)

            scene pt78
            with dissolve
            "{i}She start to move her head back and forth rapidly, creating a strong suction with her mouth.{/i}"

            scene pt79
            with dissolve
            $ renpy.pause(delay=1, hard=False)

            scene pt80
            with dissolve
            $ renpy.pause(delay=1.5, hard=False)

            scene pt79
            with dissolve
            $ renpy.pause(delay=1, hard=False)

            scene pt78
            with dissolve
            "{i}At the same time, Luna is using her tongue like a master painter working on the Mona Lisa of blowjobs.{/i}"

            scene pt79
            with dissolve
            b "Shit!"

            scene pt80
            with dissolve
            b "You're trying to make me come quickly so you can get it over with, aren't you?"

            scene pt79
            with dissolve
            $ renpy.pause(delay=1.5, hard=False)

            scene pt78
            with dissolve
            b "Vicious little bitch... it won't work."

            scene pt81
            with dissolve
            l "Hmmmmm..."
            b "At your age you’ve already got the talent of an experienced hooker..."

            scene pt83
            with dissolve
            stop sound
            l "Please... I'm not a prostitute. Don't say that."
            b "From where I'm standing, you look like a whore to me, you dumb bitch!"
            b "Less words."
            b "More tongue on my dick."
            b "Now."

            scene pt84
            with dissolve
            play sound "audio/lewd/deep_voice01.ogg"
            l "Yes Bobby."
            b "Good bitch."
            l "(She talks down to me... like I’m beneath her.)"
            l "(...but I’d take anything for that cock.)"
            l "(Oh god... the way she degrades me... I’m so wet I can barely think.)"

            scene pt82
            with dissolve
            $ renpy.pause(delay=1, hard=False)

            scene pt81
            with dissolve
            b "You've even picked up those little hooker tricks, trying to make me cum with just two licks of—ah!"

            scene pt82
            with dissolve
            $ renpy.pause(delay=0.5, hard=False)

            scene pt81
            with dissolve
            $ renpy.pause(delay=0.5, hard=False)

            scene pt82
            with dissolve
            $ renpy.pause(delay=0.5, hard=False)

            scene pt81
            with dissolve
            $ renpy.pause(delay=0.5, hard=False)

            scene pt82
            with vpunch
            play sound "audio/grunt01.ogg" volume 0.5
            b "...Tongue!"

            scene pt81
            with dissolve
            $ renpy.pause(delay=0.5, hard=False)

            scene pt82
            with dissolve
            $ renpy.pause(delay=0.5, hard=False)

            scene pt81
            with dissolve
            $ renpy.pause(delay=0.5, hard=False)

            scene pt82
            with dissolve
            $ renpy.pause(delay=0.5, hard=False)

            scene pt81
            with dissolve
            b "Hnnf... Feels good, but it’s not nearly enough for me."

            scene pt85
            with dissolve
            l "Mmh... You can’t blame me for trying."
            l "Guess we’ll just have to do it the old-fashioned way..."

            scene pt86
            with dissolve
            play sound "music/JustSuckingSounds.mp3" volume 5
            b "Oh, yes... Bring them pretty pink dick suckin' lips over here."

            scene pt73
            with dissolve
            l "(I can’t believe I’m on my knees, sucking this pervert’s cock… in a filthy public bathroom, no less. )"
            l "(What would Carissa think if she ever found out? )"

            scene pt87
            with dissolve
            l "(She’d probably be so disappointed... after raising me, only to turn out like this. A dirty little slut. )"
            l "(God... why does that thought turn me on so much?)"

            scene pt88
            with dissolve
            b "Look me in the eye when you suck me."
            l "Hmmmpf?"
            "{i}Her wide eyes flicked up, startled, but obedient. Her cheeks burned with humiliation.{/i}"
            "{i}She hated how much she loved this.{/i}"
            b "Yes... just like that. I love seeing you like this."

            scene pt78
            with dissolve
            b "You really know how to do it, don't you?"

            scene pt80
            with dissolve
            b "Ah! Yes you do..."

            scene pt89
            with dissolve
            b "Oh yeah, Luna. Look at you, you’re the perfect slut."
            b "You know how to use that fine mouth to milk that black meat."
            b "You’ll go far in life sucking cock like that."
            stop sound

            scene pt90
            with slideleft
            play music "music/subway-station-ambient-sound-effect.mp3"
            "{i}Meanwhile...{/i}"
            "{i}Carissa stood on the metro platform, glancing down the tunnel for any sign of the next train. {/i}"

            scene pt91
            with dissolve
            c "Hmm... she's taking a while. That’s odd."
            "{i}She had no idea her daughter-in-law was just a few levels below, on her knees in a stinking public bathroom...{/i}"
            "{i}...eyes glazed over, mouth full of cock, drowning in lust and filth while Carissa waited, none the wiser.{/i}"

            scene pt92
            with dissolve
            c "Maybe I should go check on her..."
            "{i}She had no idea what she was about to walk into, or how deeply her step-daughter had fallen.{/i}"
            stop music

            scene pt93
            with slideright
            play music "music/Numb Feelings.mp3"
            queue music "music/Last Words.mp3"
            queue music "music/Numb Feelings.mp3"
            queue music "music/Last Words.mp3"
            "{i}Meanwhile, Bobby had the idea of checking Luna's throat depth using only her cock as instrument.{/i}"
            b "Come on, Luna. You can do it. You {i}want{/i} to do it, don’t you?"

            scene pt95
            with dissolve
            "{i}Her tone dripped with condescension, one hand tangled in Luna’s hair, the other resting casually on her own hip.{/i}"
            "{i}Luna was on her knees, face flushed, lips stretched around Bobby’s thick, throbbing cock.{/i}"

            scene pt94
            with dissolve
            b "Let’s see what you’re really capable of..."
            play sound "audio/coughgag.mp3"
            b "Open your mouth wide, it's the widest part, once through it'll be good."
            b "And then I can finally fuck it..."

            scene pt96
            with dissolve
            l "(Shit... I can’t even breathe... )"
            l "(I should hate this. I should pull back. )"
            l "(This is disgusting, on a dirty bathroom floor, gagging like some common whore... )"

            scene pt97
            with dissolve
            l "(...but it feels so fucking good. )"
            l "(I’m so wet I can feel it dripping down my thighs... Oh god, what’s wrong with me? )"

            scene pt98
            with dissolve
            l "(Am I sick or something? Other girls are not like this... Right? )"
            "{i}From gagging so hard, tears streamed down Luna’s face, and excess saliva dripped onto the floor, her pussy overflowing as well.{/i}"
            "{i}It was like her entire body was leaking, desperate to please this powerful, throbbing futanari cock.{/i}"
            b "You’re crying? Already? I haven’t even finished using you yet."

            scene pt99
            with dissolve
            b "Let’s see how deep this throat goes, huh? Let’s see how much of a filthy bitch you really are."

            scene pt100
            with dissolve
            "{i}She began feeding herself deeper down Luna’s throat, slow and steady, savoring every inch.{/i}"
            b "There we go... good little cocksleeve. That’s what you were made for."

            scene pt101
            with dissolve
            b "Open up wide for me."
            b "Let it all out. Show me what kind of little thing you really are when nobody’s watching..."

            scene pt102
            with vpunch
            play audio "audio/coughgag.mp3"
            b "C’mon baby, yeah that’s it gimme that throat!"
            l "(I should stop her. I should say no. But I don’t. )"

            scene pt106
            with dissolve
            l "(I open wider. )"
            l "(I take more. )"

            scene pt103
            with dissolve
            b "I want you to understand, I'm not forcing you into anything."

            scene pt104
            with dissolve
            play audio "audio/lewd/gag01.ogg"
            $ renpy.pause(delay=1, hard=False)

            scene pt105
            with dissolve
            b "This was all your decision."
            b "{i}You're{/i} the one who chose to get on your knees and start sucking my cock."

            scene pt104
            with dissolve
            $ renpy.pause(delay=1, hard=False)

            scene pt103
            with dissolve
            $ renpy.pause(delay=1, hard=False)

            scene pt104
            with dissolve
            "{i}With every thrust, Luna’s throat stretched obscenely around the futa’s cock, the bulge rising and falling in rhythm.{/i}"

            scene pt105
            with hpunch
            play audio "audio/cough-cough-103526.mp3"
            b "{i}You're{/i} the one who took it so deep down your throat."

            scene pt99
            with dissolve
            l "(She's right...)"

            scene pt100
            with dissolve
            l "(I could've stuck to my plan and walked away...)"

            scene pt101
            with dissolve
            $ renpy.pause(delay=1.5, hard=False)

            scene pt102
            with dissolve
            play audio "audio/coughgag.mp3"
            $ renpy.pause(delay=2, hard=False)

            scene pt101
            with dissolve
            l "(But I stayed... knowing exactly what would happen.)"

            scene pt96
            with dissolve
            l "(I've turned into such a slut...{w} And the worst part?)"

            scene pt103
            with dissolve
            l "(I fucking love it...)"

            scene pt104
            with dissolve
            play sound "audio/lewd/gag01.ogg"
            $ renpy.pause(delay=1, hard=False)

            scene pt103
            with dissolve
            b "And now, I'm going to cum in your mouth and make you mine!"

            scene pt98
            with dissolve
            b "Because deep down, you’ve already accepted it—you're my little whore now!!!"
            b "I'M... F-FF-FUCKING CUMMING!!!"

            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            play sound "audio/grunt01.ogg"
            scene pt107 with flashbulb

            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            scene pt114 with flashbulb
            $ renpy.pause(delay=0.5, hard=False)

            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            scene pt107 with flashbulb
            b  "TAKE EVERYTHING!!"
            play sound "audio/gulp.mp3"
            l "(Mmmm Ah there's so much... It's so wa—)"
            play sound "audio/door-close.mp3"

            scene pt108
            with vpunch
            play music "music/tense_strings.wav"
            c "Is anyone there?"

            scene pt110
            b "{size=20}Fuck!{/size}"

            scene pt109
            l "Hmmmmpf!!!? ( Oh my god, I forgot about her!! She can't see me like this!)"

            scene pt111
            with dissolve
            c "Hello?"

            scene pt112
            with hpunch
            c "Oh my God! What the hell is THAT?!!"

            scene pt113
            with dissolve
            stop music fadeout 2
            c "This can't be right, there's no way this place is open to the public."
            c "I must’ve picked the wrong public toilet... This place is disgusting!"

            scene pt115
            with dissolve
            play audio "audio/suspens/wood-creak-single-v3-14657.mp3"
            c "Luna? Are you here?"

            scene pt116
            with dissolve
            play music "audio/suspens/tension-30994.mp3"
            c "I heard something... It's coming from over there."

            scene pt118
            with dissolve
            b "{size=20}Go ahead. Answer her.{/size}"

            scene pt117
            with dissolve
            l "Y-Yeah! I’m here!"
            c "You okay? You've been in there a while..."

            scene pt119
            with dissolve
            play audio "audio/zipper.mp3"
            "{i}Bobby yanks down Luna’s bodysuit with one hand, exposing her bare ass without hesitation.{/i}"

            scene pt120
            with dissolve
            "{i}The cold, dirty air hits her skin, followed immediately by Bobby’s hand gropping her ass.{/i}"
            b "{size=20}Damn, how a lil’ white girl end up with an ass that fine and fat?{/size}"
            l "{size=20}W-What the hell?! You can’t... She's out there!{/size}"

            scene pt121
            with dissolve
            b "{size=20}That’s the point. You like it dirty, don’t you?{/size}"
            l "(Fuck! Don't tell me she's planning to fuck me right here! )"

            scene pt122
            with vpunch
            play sound "audio/spanking/Spanking - 2.mp3"
            l "Ah!"
            b "{size=20}Hehe oh yeah, that'll do it...{/size}"

            scene pt123
            with dissolve
            c "What was that noise?"
            l " I-I just clapped my hands because..."
            l "There was a song stuck in my head!"

            scene pt124
            with dissolve
            l "It was something like, um..."
            l "La-la-laaa, hmm-hmm!"

            scene pt121
            with dissolve
            $ renpy.pause(delay=0.5, hard=False)

            scene pt122
            with vpunch
            play sound "audio/spanking/Spanking - 5.mp3"
            $ renpy.pause(delay=1, hard=False)

            scene pt124
            with dissolve
            l "Ah!"
            l "...La-la-laaa!"

            scene pt121
            with dissolve
            $ renpy.pause(delay=0.5, hard=False)

            scene pt122
            with vpunch
            play sound "audio/spanking/Spanking - 4.mp3"
            $ renpy.pause(delay=1, hard=False)

            scene pt126
            with dissolve
            c "I don’t recognize that song..."
            c "Are you sure you’re okay? You’re acting kind of weird..."

            scene pt125
            with dissolve
            b "Tell her you’re sick. Lie for me, slut."
            "{i}Bobby slide her futanari cock between Luna’s legs and start to move it.{/i}"

            scene pt127
            with dissolve
            l "F-Fuck! I... I just need a minute! M-My stomach...ngh...acting up..."

            scene pt128
            with dissolve
            b "{size=20}And it’s not gonna get any better after I've pounded it with my dick.{/size}"

            scene pt127
            with dissolve
            c "Ew. Don’t stay too long in there."

            scene pt128
            with dissolve
            c "This place is disgusting. Looks like no one's cleaned it in years..."

            scene pt129
            with dissolve
            "{i}Bobby spits in her hand, strokes herself once, then try to forces the head inside Luna, hard enough to make her jolt.{/i}"
            l "Y-Yeah... {w=1}it’s so...{w=1} {i}*moan*{/i} disgusting...{w=1} {size=20}shit...{/size}"
            l "(Oh god... she’s putting it in... She’s really doing it while Carissa is standing right there... )"
            play sound "audio/lewd/660304__lovecraft_xavier__moans.ogg" volume 2

            scene pt130
            with vpunch
            l "AH!"
            "{i}Under the sheer pressure, the head of Bobby’s cock finally pushes into Luna’s soaking pussy.{/i}"
            "{i}And even though she was expecting it, she couldn't hold back a sharp scream.{/i}"

            scene pt131
            with dissolve
            c "What was that scream?"
            play sound "audio/knocking.mp3"
            c "{i}*Knock*{/i} Luna?"
            l "N-Nothing! I just...{w=1} bumped myself. Haha...{w=1}"
            l "Only me, right? Bumping into things while sitting on the toilet!"
            c "Yeah, you’d have to be a real klutz to—"

            scene pt132
            with vpunch
            play sound "audio/lewd/sample.ogg"
            l "OoOoH f-fuck!"
            play sound "audio/lewd/sex_quiet01.ogg"
            c "What?! Did you hit something agai—"
            l "I—I want to apologize again for yesterday!"
            l "{size=20}Stop humping me so hard when I'm talking!{/size}"
            l "From now on, I’ll try to take things less personally..."

            scene pt133
            with dissolve
            b "{size=20}Start by taking my dick properly, you little bitch!{/size}"

            scene pt135
            with dissolve
            c "Hold on... Those sounds..."
            c "Don’t tell me that’s what I think it is..."

            scene pt136
            with dissolve
            stop music fadeout 2
            c "Luna..."
            with hpunch
            play sound "audio/metal-gear-solid-alarm.mp3" volume 0.5
            c "Are you crying right now?!"
            play sound "audio/lewd/sex_quiet01.ogg"
            "{i}It’s amusing to see the mental acrobatics Carissa goes through to make sense of the situation and justify it to herself.{/i}"
            play music "music/Off the Grid.mp3"
            "{i}In her mind, Luna is a somewhat angelic girl, temperamental, to be sure, but full of life and good intentions.{/i}"

            scene pt137
            with dissolve
            play sound "audio/lewd/sex01.ogg" volume 0.5
            "{i}...and not the little succubus in the stall, stuffed full of futa cock, moaning and drooling from the pleasure of getting ravaged in this taboo situation.{/i}"

            scene pt134
            with dissolve
            play sound "audio/lewd/sex01.ogg" volume 0.2
            c "You can tell me anything, sweetie."
            c "I know it’s not easy right now, having to leave everything behind to move here..."

            scene pt138
            with dissolve
            play sound "audio/lewd/sex01.ogg" volume 0.5
            l "I’m not cryi—well, yes I’m crying... sniff {i}*fake sob*{/i}"
            l "You don’t realize how...{w=1} {size=20}Oh!{/size}{w=1} It’s so hard for me right now!"

            scene pt139
            with dissolve
            l "{size=20}Right there! Just like that! Yes, that feels so good!{/size}"
            l "(God, this big black futa cock is hitting all the right spots!)"
            b "{size=20}Good girl. Such a polite little thing, keeping your voice steady while I play with your pussy.{/size}"
            c "I can imagine... You can always talk to me about your feelings."

            scene pt140
            with dissolve
            c "You should really open up more!"
            b "{size=20}Sorry, but she’s already busy opening up... to me.{w=2} Completely.{/size}"

            scene pt137
            with dissolve
            l "You’re right!"
            play sound "audio/lewd/sex_rough02_deep_voice.ogg" volume 0.6
            l "{size=20}Ah...{/size} I’m so lucky to have you!"

            scene pt138
            with dissolve
            b "{size=20}Call me Mommy while I fuck you, my little slut!{/size}"
            with vpunch
            l "{size=20}Ffffuck...{/size} I love you, Mommy!"

            scene pt141
            with dissolve
            play sound "audio/lewd/sex_rough02.ogg" volume 0.2
            c "Oh... Luna...{w=1} You have no idea how happy I am to hear that from you..."

            scene pt142
            with dissolve
            play sound "audio/lewd/sex_quiet01.ogg"
            l "(I feel so guilty... She speaks to me from the heart and here I am, taking that pervert's cock... And loving it. )"
            b "{size=22}Open wide. It’s your pussy juice. Suck it off my finger.{/size}"

            scene pt143
            with dissolve
            play sound "audio/lewd/solo_suck01.ogg"
            l "{size=22}Mmm...{/size}"
            l "{size=22}So that’s how I taste? Mmmh... I like it...{/size} "
            b "{size=22}My God, you’re pushing the limits of perversion.{/size}"

            scene pt144
            with vpunch
            play audio "audio/coughgag.mp3"
            b "{size=22}Let’s see the limits of your throat.{/size}"

            scene pt143
            with dissolve
            $ renpy.pause(delay=2, hard=False)

            scene pt144
            with dissolve
            play sound "audio/cough-cough-103526.mp3"
            "{i}She slid two slick fingers deeper into Luna’s mouth, spreading them apart to stretch her, testing how much she could take.{/i}"
            "{i}A wet, humiliating gurgle slipped out around them.{/i}"

            scene pt143
            with dissolve
            play sound "audio/lewd/solo_suck01.ogg"
            b "{size=22}A real first-class throat. I swear, I could probably stick my whole arm down there.{/size}"

            scene pt144
            with dissolve
            play audio "audio/coughgag.mp3"
            "{i}She twisted her fingers deeper, feeling Luna’s mouth tremble around them.{/i}"
            stop sound

            scene pt145
            with dissolve
            play music "music/Ben Frost - Stomp (mp3cut.net).mp3" fadein 2 volume 0.5
            "{i}Bobby pull her phone from her pocket, the screen lighting up as she flicked to the camera.{/i}"
            l "{size=22}Hey! What are you going to do with that!? I—I’m not consenting to this!{/size}"
            b "{size=22}I think we already crossed the line of consent when you put my dick in your mouth.{/size}"
            "{i}She angled the phone, framing Luna’s flushed face and tear-bright eyes.{/i}"
            b "{size=22}Now shut up... and smile.{/size}"

            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            play sound "Camera flash sound effect.mp3"
            scene pt146 with flashbulb
            "{i}Bobby turned it so Luna could see her own wrecked expression, mouth parted, cheeks wet with spit, tears and arousal.{/i}"
            b "{size=22}Look at this. Anyone else would say you look like a messy slut.{/size}"
            b "{size=22}But to me? You look perfect. All my friends are gonna be very pleased with you...{/size}"
            l "{size=22}F...friends?!{/size}"
            b "{size=22}Did you think I was the only futa in this town doing what I do?{/size}"
            b "{size=22}No sugar, there's a lot of us hunting in this town, look they're already starting to respond...{/size}"

            $ renpy.movie_cutscene("video1.webm")

            scene pt145
            with dissolve
            l "(Shit... I’m gonna have all the futa gropers in the city searching for my ass now... )"
            l "({i}“SashaBigCock”{/i}... must be a real poet hiding behind a name like that... )"

            scene pt147
            with dissolve
            c "Luna, I saw a flash under the door. What was that?"
            l "I—I was just... taking a selfie!"
            l "You know what Generation Z is like! Always... um... always taking pictures for social networks!"

            scene pt148
            with dissolve
            b "{size=22}Ah... Your good girl act turned me on so much.{/size}"
            "{i}She thrust deeper, savoring the way Luna’s body clenched around her.{/i}"
            b "{size=22}Maybe I should open the door...{/size}"
            b "{size=22}Let her see what kind of filthy little liar you really are.{/size}"
            l "{size=22}N-No! Please don’t—{/size}"

            scene pt149
            with dissolve
            play sound "audio/lewd/sex01.ogg"
            "{i}Her voice cracked into a choked sob as Bobby’s hips slammed forward again.{/i}"
            l "{size=22}Sh-she’s right there... you’re gonna make me—{/size}"
            b "{size=22}Then make her go. Because I’m going to cum. Right now.{/size}"
            "{i}Luna’s legs shook violently, her back arching as Bobby used her without pity, every thrust landing hard enough to make the stall walls shudder.{/i}"

            scene pt150
            with vpunch
            l "Carissa!"
            l "G-Go away because I’M— I’M COMINNNNNG—!! In... in two minutes!!!"

            scene pt151
            with dissolve
            play sound "audio/lewd/01-single-moan-v3.ogg"
            c "Okay, okay! You don’t have to yell at me."
            c "I’ll wait outside. But... make it quick."

            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            scene pt152 with flashbulb
            play sound "audio/lewd/orgasm01.ogg"
            "{i}With a final brutal thrust, Bobby buried herself to the hilt, her cock throbbing deep inside Luna.{/i}"
            "{i}She felt it... thick, hot pulses flooding her, filling her so much it almost hurt.{/i}"

            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            play sound "audio/lewd/orgasm02.ogg"
            scene pt152 with flashbulb

            $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
            scene pt152 with flashbulb
            l "Ahhh—!!! {i}Her voice broke into a wild moan of pleasure.{/i}"
            "{i}As if the contact of the futa’s hot sperm with her clenching pussy had set off a chain reaction, Luna’s whole body arched.{/i}"
            "{i}The pleasure detonated behind her eyes, ripping a strangled cry from her throat.{/i}"
            b "That’s it! Fucking cum from being bred!"
            "{i}Luna’s vision swam, her body trembling uncontrollably as she felt every spurt.{/i}"
            b "Ohhh, f-fuck—take it! Take it, you fucking slut! {i}Her voice was ragged and triumphant.{/i}"

            scene pt153
            with fade
            "{i}Bobby slowly pulled out of Luna’s spent, twitching pussy, letting her cock rest heavily across the girl’s bulging ass.{/i}"
            "{i}A final jolt rippled through her shaft, and with a low groan, she released one last thick spurt of semen.{/i}"
            "{i}It arced high before splattering wetly against the stained bathroom wall.{/i}"
            play sound "audio/splattt-6295.mp3"
            "{i}The obscene sound echoed through the narrow toilet cubicle, sealing the tragic fate of all those poor, doomed black futa babies it contained.{/i}"

            scene pt154
            with dissolve
            "{i}But even after that final messy spurt against the wall, there was still a considerable dose left inside Luna...{/i}"
            "{i}...thick, seeping warmth dripping down her thighs.{/i}"
            "{i}More than enough to get her pregnant.{/i}"
            "{i}Deep inside, the race had already begun...{/i}"
            "{i}billions of determined futa spermatozoid thrashing forward in a single-minded stampede to claim her fertile prize.{/i}"
            "{i}Let’s just hope, for Luna’s sake, she wasn’t about to ovulate right now.{/i}"
            b "Ah, yes... That’s exactly what was missing between those two big buns... a big, creamy stuffing."

            scene pt155
            with dissolve
            "{i}She gave Luna’s hips a possessive squeeze.{/i}"
            b "I swear, I just made the most perfect sandwich in the world."
            l "Oh... shit... I’m full... So that’s what a turkey feels like on Thanksgiving..."
            l "You really had to {i}creampie{/i} me, huh?"
            b "Of course. Any futa would’ve done the same"
            "{i}She leaned closer, her breath warm on Luna’s neck.{/i}"
            b "We’re destined to breed perfect little asses like yours."
            l "(There’s no way I’m carrying this pervert’s child... )"
            stop music fadeout 3
            l "(Tomorrow, before school, I’m picking up some contraceptive pills. )"
            
            scene pt156
            with fadehold
            play music "music/No Cadillac.mp3" fadein 1
            b "You behaved well, and you took your first black cock like a champ!"
            b "Yeah, that’s exactly where a bitch like you belongs."

            scene pt157
            with dissolve
            b "Cock-drunk and drooling beside a filthy toilet... Just as used and nasty as you are."
            b "I don’t bother going back to used bitches... so I guess this is the last time we’ll see each other.."

            scene pt158
            with dissolve
            "{i}She leaned in, her voice dropping to a low, amused whisper.{/i}"
            b "I wonder if you’ll survive this little game of hide and seek... My friends will be hunting for you. You’re prey now."
            b "More than ever before."
            "{i}A cold shiver ran down Luna’s spine as Bobby straightened up.{/i}"

            scene pt159
            with dissolve
            b "I know it seems brutal, but trust me... you’ve seen nothing yet if you cross paths with those three."

            scene pt160
            with dissolve
            "{i}She started toward the door, then paused.{/i}"
            b "Little tip... stay away from buses."
            b "That’s Latisha’s favorite hunting ground, and she doesn’t give a fuck how many people are around."

            scene pt161
            with dissolve
            play sound "audio/door-close.mp3" volume 2
            $ renpy.pause(delay=4, hard=False)

            scene pt162
            with dissolve
            l "Oh my god, Luna..."
            l "Stop thinking with your vagina, you dumb bitch!"

            $ slowdissolve = Dissolve(1.5)
            scene pt163 with slowdissolve
            play music "music/subway-station-ambient-sound-effect.mp3"
            $ renpy.pause(delay=3, hard=False)

            scene pt164
            with dissolve
            b "Yo, hello!"
            c "Ahem... hello."
            b "It’s a damn good day, huh? Very...{w=1.5} Fullfilling."

            scene pt165
            with dissolve
            c "Not too bad. You look... in a very good mood."
            b "Mmm. Let’s just say I got to spend some time with a real hottie."

            scene pt166
            with dissolve
            b "Been eyein’ her for a long time, you know?"

            scene pt167
            with dissolve
            b "Finally got my hands on her, and damn... Worth every second."
            b "This little nympho couldn’t get enough."

            scene pt168
            with dissolve
            "{i}Carissa shifted uncomfortably, wondering why this total stranger was telling her all this.{/i}"

            scene pt169
            with dissolve
            b "Anyways... You have yourself a good night."
            c "Well... goodnight, I suppose."
            b "Enjoy your ride home."

            scene pt170
            with dissolve
            b "I sure enjoyed mine..."

            scene pt171
            with dissolve
            l "I'm here!"
            c "Luna! You took your time! Come on let's go!"

            scene pt170
            with dissolve
            l "{size=22}Uh, can we take the next one?{/size}"
            stop music fadeout 1


            


    label choice28_done:


        
# scene air force one
    
    scene afo0
    with fadehold
    $ renpy.pause(delay=100, hard=False)
    play music "music/Air force one/Swan lake Extended HD Version cut 1.mp3" fadein 1
    
    scene afo1
    with fade
    $ renpy.pause(delay=2, hard=False)

    $ slowdissolve = Dissolve(1.5)
    scene afo2 with slowdissolve
    $ renpy.pause(delay=3, hard=False)

    scene afo3
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    $ slowdissolve = Dissolve(1.5)
    scene afo4 with slowdissolve
    $ renpy.pause(delay=3, hard=False)

    $ slowdissolve = Dissolve(1.5)
    scene afo5 with slowdissolve
    $ renpy.pause(delay=4, hard=False)

    $ slowdissolve = Dissolve(1.5)
    scene afo6 with slowdissolve
    $ renpy.pause(delay=4, hard=False)

    $ slowdissolve = Dissolve(1.5)
    scene afo7 with slowdissolve
    $ renpy.pause(delay=4, hard=False)
    stop music

    scene afo8
    with hpunch
    play sound "audio/table-slam-open-fist.mp3" volume 5
    $ renpy.pause(delay=3, hard=False)

    scene afo9
    with dissolve
    play sound "music/Air force one/oh....wav"
    $ renpy.pause(delay=3, hard=False)

    scene afo10
    with dissolve
    "Lawrence" "Humpf."

    scene afo11
    with dissolve
    "Lawrence" "Lucky."

    scene afo12
    with dissolve
    play music "music/Air force one/Swan lake Extended HD Version cut 2.mp3"
    $ renpy.pause(delay=3, hard=False)

    $ slowdissolve = Dissolve(1.5)
    scene afo13 with slowdissolve
    $ renpy.pause(delay=4, hard=False)

    $ slowdissolve = Dissolve(1.5)
    scene afo14 with slowdissolve
    $ renpy.pause(delay=4, hard=False)

    $ slowdissolve = Dissolve(1.5)
    scene afo15 with slowdissolve
    $ renpy.pause(delay=4, hard=False)

    $ slowdissolve = Dissolve(1.5)
    scene afo16 with slowdissolve
    $ renpy.pause(delay=4, hard=False)

    $ slowdissolve = Dissolve(1.5)
    scene afo17 with slowdissolve
    stop music fadeout 1
    dav "Ah, I'm in a good mood today... Do you know why Lawrence?"
    "Lawrence" "I'd say it's because of your sudden boost in the polls."
    dav "Bingo!"

    $ slowdissolve = Dissolve(1.5)
    play music "music/Air force one/Swan lake Extended HD Version cut 1.mp3" fadein 1
    scene afo18 with slowdissolve
    $ renpy.pause(delay=4, hard=False)

    $ slowdissolve = Dissolve(1.5)
    scene afo19 with slowdissolve
    $ renpy.pause(delay=4, hard=False)

    $ slowdissolve = Dissolve(1.5)
    scene afo20 with slowdissolve
    $ renpy.pause(delay=4, hard=False)

    $ slowdissolve = Dissolve(1.5)
    scene afo21 with slowdissolve
    play sound "music/Air force one/ricanement.wav"
    $ renpy.pause(delay=4, hard=False)
    stop music

    scene afo22
    with vpunch
    play sound "music/Air force one/Human EatingCrunch - Sound Effect.mp3"
    dav "Hm, crunchy. These pears are {i}really{/i} generous with the pips..."

    scene afo23
    with fade
    play music "music/Air force one/After The Chase _ Drive (2011).mp3" fadein 2 volume 0.6
    dav "Lucky for us those fanatics chose to strike now."
    dav "If they didn’t exist, we’d have to invent them."
    dav "Shame we didn’t manage to catch at least one of them alive, though..."

    if choix20 == 1:
        scene afo24
        with dissolve
        $ renpy.notify ("🦋🦋🦋")
        dav "Of course, it’s heartbreaking—for that little girl, and for her mother. But they’re true martyrs now."
        dav "I wish it hadn’t cost so much. But... their deaths may have turned the tide in our favor."
        "Lawrence" "Yes sir."
        
    else:
        scene afo25
        with dissolve
        "Lawrence" "Yes sir."

    scene afo25
    with dissolve
    dav "Why the long face, Lawrence? do you get airsick?"
    "Lawrence" "It's all about Crawford..."

    scene afo26
    with dissolve
    "Lawrence" "The closer it gets, the more I’m worried that the bottom is gonna fall out of this whole thing."
    dav "It won't be long before it's over."
    dav "That’s the price we have to pay to keep this country from turning into a {i}Futa Dominium.{/i}"
    "Lawrence" "This legend?"
    dav "Not at all, Lawrence."
    dav "They all carry that instinct to dominate, some just hide it better than others. Believe me."

    scene afo27
    with dissolve
    dav "I’ll do anything to stop it, even if it means the world sees me as a monster."
    dav "We just need to stay calm, and start prepping our speech for this bitch’s eulogy."
    dav "Don’t forget. You're doing it for your country."
    dav "Anyway..."
    dav "What about all the mess that's going on in the USSR at the moment?"

    scene afo28
    with dissolve
    "Lawrence" "The Russians are calling it a large-scale anti-terrorist operation."
    "Lawrence" "But satellite images show armored vehicles moving into Moscow."
    "Lawrence" "And some Russian warships seem to be fleeing, seeking refuge in Chinese and North Korean ports."
    "Lawrence" "Fighter jets bombed the Sochi residence where Sergei Malenkov, the General Secretary of the Party, was vacationing."

    scene afo29
    with dissolve
    "Lawrence" "We don’t know if he’s alive. The red phone..."

    scene afo30
    with dissolve
    "Lawrence" "... Isn’t answering anymore, sir."

    scene afo31
    with dissolve
    dav "Are we witnessing a coup d’état in the world’s largest nuclear power?"
    "Lawrence" "At this point... I’d say there’s 9 chances out of 10, Mr. President."
    
    scene afo32
    with vpunch
    play sound "audio/jingle-breaking-news-radio-6343.mp3"
    "Journalist" "{i}It’s now confirmed. Malenkov, the leader of the Soviet Union, is dead!{/i}"

    scene afo33
    with dissolve
    "Journalist" "{i}Spetsnaz forces have stormed the final pockets of resistance in the name of their commander, Darya Kruscheva.{/i}"

    scene afo34
    with dissolve
    "Journalist" "{i}Kruscheva, known as the “Red Daughter”, has proclamed herself the new leader of the Communist world...{/i}"

    scene afo35
    with dissolve
    "Lawrence" "Make that 10 out of 10 now."
    dav "Put the armed forces on full alert. Activate our nuclear strike command."
    dav "We’re going to DEFCON 1..."

    scene afo36
    with dissolve
    dav "And I want a full report on this Kruscheva as soon as possible..."
    stop music fadeout 3


# scene livreur
    
    scene fed1
    with fadehold
    $ renpy.pause(delay=100, hard=False)

    scene fed2
    with dissolve
    play audio "audio/049264_truck-passing-1-64117.mp3"
    $ renpy.pause(delay=3, hard=False)

    scene fed3
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene fed4
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene fed5
    with dissolve
    $ renpy.pause(delay=3, hard=False)

    scene fed6
    with dissolve
    play music "music/One Cool minute.mp3" fadein 1
    "Matt" "We've seen a lot of military vehicles since this morning..."

    scene fed7
    with dissolve
    "Jeff" "It’s this damn martial law, man. We’re considered a secessionist state now."

    scene fed8
    with dissolve
    "Jeff" "My Father says it’s the same in Kansas."
    "Jeff" "They’re {i}everywhere{/i}, deployed in less than 24 hours."
    "Jeff" "Harper is a fucking cancer."

    scene fed9
    with dissolve
    "Matt" "Don’t say that. What did you want him to do? We were on the brink of total chaos."
    "Jeff" "Oh, and that’s changed since yesterday?"
    "Matt" "The USSR is advancing its pawns in the Arctic. What do we do if Canada or Greenland falls next?"

    scene fed10
    with dissolve
    "Jeff" "You're not wrong on that."
    "Jeff" "Those fucking maple syrup eaters think they can hold onto the world's second-largest country forever?"
    "Jeff" "They should join our union willingly before someone decides to make it happen the hard way."

    scene fed11
    with dissolve
    "Jeff" "But... when the guy in charge starts talking about locking people up in camps, things start to stink..."
    "Matt" "It’s not Treblinka, don’t exaggerate."

    scene fed12
    with dissolve
    "Matt" "No, right now the worst thing would be having a weak leader, or worse..."

    scene fed10
    with dissolve
    "Jeff" "Worse? What do you mean?"

    scene fed13
    "Matt" "A woman."

    scene fed14
    with dissolve
    "Jeff" "..."

    scene fed15
    with dissolve
    "Jeff" "HAHAHA Damn, you’re unbelievable! {i}*Both laugh*{/i}"
    "Jeff" "Good thing you’re my brother-in-law!"

    scene fed16
    with dissolve
    "Jeff" "Alright, smoke break’s over, let’s go. I’ll go load the rest."

    scene fed17
    with fade
    "Jeff" "I wonder how my sister puts up with him, hehe."

    scene fed18
    stop music
    with hpunch
    play audio "audio/punch-7.mp3"
    "Jeff" "Huh?"

    scene fed19
    with dissolve
    "Jeff" "Matt? What was that noi—"

    scene fed20
    with vpunch
    play sound "audio/suspens/cinamatic-impact-210686.mp3"
    "Jeff" "Matt!!"

    scene fed21
    with dissolve
    play sound "audio/suspens/cinamatic-impact-210686.mp3"
    "Jeff" "FUCK! WHO ARE YOU?!"

    scene fed22
    play sound "audio/punch-6.mp3"
    $ renpy.pause(delay=0.5, hard=False)

    scene fed23
    play music "music/Fragments official music video by Rusanda Panfili & Johannes Winkler (mp3cut.net).mp3" fadein 2
    with fadehold
    play audio "audio/car-door-close-6929.mp3"
    $ renpy.pause(delay=5, hard=False)

    scene fed24
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene fed25
    with dissolve
    "???" "Humff—mmfff!!"

    scene fed26
    with dissolve
    "Gabriel" "Don't be afraid."
    "Gabriel" "I'm sorry I had to rough you up like that."

    scene fed28
    with dissolve
    "Gabriel" "He’s not dead don’t worry."

    scene fed27
    with dissolve
    "Matt" "Hmphff—ppaaff—pleashhh—fffamily!!"

    scene fed26
    with dissolve
    "Gabriel" "You're contributing a stone to a project that is greater than yourself. And I thank you for that."

    scene fed29
    with dissolve
    "Gabriel" "And nice boxer by the way."

    scene fed30
    with dissolve
    stop music fadeout 3
    $ renpy.pause(delay=3, hard=False)

    #scene triad

    scene trd1
    with fadehold
    "{i}In the mist-veiled mountains near Shanghai...{/i}"

    $ slowdissolve = Dissolve(2.5)
    scene trd2 with slowdissolve
    "{i}The hidden heart of the Jade Serpent Triad, their headquarters.{/i}"

    scene trd4
    play music "audio/Chinese Guqin  _ Flowing water Guqin.mp3"
    queue music "music/Upward to to the moon (Instrumental).mp3" volume 0.7
    $ renpy.pause(delay=3.2, hard=False)

    scene trd3
    $ renpy.pause(delay=3, hard=False)

    scene trd5
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene trd6
    with dissolve
    $ renpy.pause(delay=100, hard=False)
    
    scene trd23
    with dissolve
    play audio "audio/Yakuza Sound Effect.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene trd7
    with dissolve
    play sound "audio/running-sounds-6003.mp3" volume 0.7
    "old guy" "I'm the one! I'm the one who found her!"

    scene trd8
    with dissolve
    "old guy" "If I don't get promoted after this!"

    scene trd9
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene trd10
    with dissolve
    "Old guy" "I need an audience with the Dragon Head right now!"
    stop sound

    scene trd11
    with hpunch
    play sound "audio/blade_draw-99885.mp3" volume 2
    "Blonde girl" "One more step and I'll slit your throat"

    scene trd12
    with dissolve
    "{i}One of the lieutenants glances at her boss to decide whether to end this reckless man's life or grant his request.{/i}"

    scene trd13
    with dissolve
    $ renpy.pause(delay=4, hard=False)

    scene trd14
    with dissolve
    "{i}With a delicate wave of her hand, she beckons her lieutenants to let the man through.{/i}"

    scene trd15
    with dissolve
    play sound "audio/body-falling-on-rug-14824.mp3"
    "Old guy" "Forgive me for taking up your precious time, Dragon Head, but I assure you, this is worth it!"

    scene trd16
    with dissolve
    "Old guy" "I’ve spent years turning the world upside down searching for her... and now, one of my personal spies has delivered this."

    scene trd17
    with dissolve
    "Old guy" "I have the honor of informing you that I’ve found the traitress Lian!"
    "Old guy" "She was hard to find... Despite the money, she lives a surprisingly simple life."

    scene trd18
    with dissolve
    "Old guy" "But luckily... the same can’t be said for her daughter. Hehe."
    with vpunch
    tia "Where is she?!"

    scene trd17
    with dissolve
    "Old guy" "She’s hiding out in the United States, in a city called Flagstaff."
    "Old guy" "She changed her name and goes by Yua now."
    "Old guy" "Shall I have my men intervene?"

    scene trd18
    with dissolve
    tia "No, just keep an eye on her. Make sure she doesn’t vanish again."
    "Old guy" "As you command, Dragon Head..."

    scene trd19
    with dissolve
    tia "Good work. You’ve proven your worth, you’ll be properly rewarded."
    "Old guy" "Thank you for your generosity. I expected nothing... serving you is more than enough for me."

    scene trd20
    with dissolve
    tia "Yanyue. Feihong. We need to wrap up our current business over the next few days."

    scene trd21
    with dissolve
    tia "And cancel my trip to the Beijing branch."
    tia "We’re going to America."

    scene trd22
    with dissolve
    stop music fadeout 5
    tia "She'll learn that a dragon never forgets."

    scene black
    stop music fadeout 1
    with fadehold
    play sound "audio/suspens/fx-cinematic-ringing-saw-blade-riser-effect-246590.mp3" volume 3
    $ renpy.pause(delay=2, hard=False)

    scene chapt4
    play sound "audio/robot/robotic-transform-1-103289.mp3" volume 1.5
    $ renpy.pause(delay=100, hard=False)

    #scene urss
    scene urss1
    play music "music/Hymn-To-Red-October.ogg" volume 2
    with fadehold
    "{color=#0fca18}{font=font/DS-DIGII.TTF}24 Hours Earlier — Secret Spetsnaz Base, Siberia{/font}{/color}"

    scene urss2
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene urss3
    with dissolve
    play sound "audio/eerie-chopper-240501.mp3" fadein 2 volume 1
    $ renpy.pause(delay=100, hard=False)

    scene urss4
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene urss5
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene urss6
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene urss7
    with dissolve
    "Katya" "Fly comrades."

    scene urss8
    with dissolve
    "Katya" "Fly to victory."

    scene urss10
    with dissolve
    play audio "audio/Yakuza Sound Effect.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene urss9
    with dissolve
    "???" "Comrade Colonel!"

    scene urss11
    with dissolve
    "Soldier" "Darya requests your report."

    scene urss12
    with dissolve
    "Katya" "Escort me to her."
    "Soldier" "Yes Colonel!"
    stop sound

    scene urss13
    with slideleft
    $ renpy.pause(delay=100, hard=False)

    $ slowdissolve = Dissolve(2.5)
    scene urss14 with slowdissolve
    $ renpy.pause(delay=100, hard=False)

    scene urss15
    with dissolve
    "Soldier" "I must say... it is an honor, Comrade Katya."
    "Soldier" "Your feats during the Second Afghan War are still told at the academy."
    "Soldier" "That heroic charge through Kabul, leading your men through the toxic gas, that was..."

    scene urss16
    "Katya" "...was what left me unable to take off this mask for more than an hour a day."
    "Katya" "Heroism is like making a pact with the devil... there’s always a price to pay."

    scene urss17
    with dissolve
    "Katya" "A true Soviet soldier should forge their own exploits, not jerk off to someone else’s."
    "Katya" "Understand?"
    "Soldier" "Y-yes, Comrade Colonel!"

    scene urss18
    with vpunch
    "Soldier" "Stand aside, make way for the colonel!"

    scene urss19
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene urss20
    with dissolve
    "Katya" "Hmmmh..."

    scene urss21
    with dissolve
    "Soldier" "Something wrong comrad colonel ?"

    scene urss22
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene urss23
    with dissolve
    "Katya" "Name?"

    scene urss24
    with dissolve
    "???" "I-Ivanov."

    scene urss25
    with dissolve
    "Katya" "Comrade Ivanov... tell me, are you moonlighting as a coal miner?"

    scene urss26
    with dissolve
    "Ivanov" "N-no, Comrade Colonel!"

    scene urss27
    with hpunch
    "Katya" "Then why does your uniform look like it crawled out of a mine shaft?"

    scene urss28
    with dissolve
    "Katya" "This is the Red Army, Ivanov, not your mother’s pigsty."

    scene urss29
    with dissolve
    "Katya" "Though judging by this jacket, perhaps the pigs threw you out."
    "Ivanov" "Comrade C-Colonel, I—"

    scene urss30
    with dissolve
    "Katya" "Silence. Apologies don’t polish buttons."
    "Katya" "By next inspection, I want to see my face shining back at me, and trust me, comrade, you don’t want me staring at you twice."

    scene urss31
    with dissolve
    "Katya" "Take note, comrades: uniforms are like mistresses. Neglect them, and they will embarrass you in public."
    with vpunch
    "Soldiers" "YES, COMRADE COLONEL!"

    scene urss32
    with dissolve
    "Soldier" "Comrade Colonel, that was a remarkable display of authori—"
    with vpunch
    "Katya" "Save the speeches."
    "Katya" "Let’s hurry up, we’re not here for theater. We won’t keep Darya waiting."
    "Katya" "She’s stressed enough as it is."
    play music "music/soviet/молчат дома - крыши.mp3"

    scene urss33
    play sound "audio/lewd/sex_rough01.ogg" volume 0.5
    "Irina" "Ah! Oh, Comrade Darya... you’re so strong!"
    dar "Mmm... such a good little fuck you are."

    scene urss34
    with dissolve
    "Irina" "I’m loyal to you with all my heart and soul!"
    "Irina" "I’d do anything for the good of the Party!"
    dar " A little Siberian whore as my personal secretary... that can be arranged."

    scene urss40
    with dissolve
    "Irina" "I want that promotion... I’ll prove I’m worthy!"
    
    scene urss43
    play sound "audio/slap.mp3"
    with hpunch
    dar "I’ll be the judge of that."

    scene urss46
    with vpunch
    "Irina" "Hhmphhh—!"
    dar "Remember, Irina... in politics, appetite and ambition are often the same thing."
    dar "And I hope you're hungry, because your political career depends on it."

    scene urss45
    with dissolve
    play sound "audio/lewd/solo_suck01.ogg"
    "Irina" "Hmmm...Hmmmm..."
    dar "Oh yes... those hungry wolf eyes... I love that."

    scene urss44
    with dissolve
    "{i}Irina manages to calmly take a third of this imposing cock into her mouth without a single gag reflex.{/i}"
    "{i}The young woman knows what she's doing.{/i}"
    "{i}Instead of tensing up, she relaxes completely so that the back of her throat gradually envelops her Futanari superior's cock like a glove.{/i}"
    "{i}Very quickly, muscle memory kicks in and Irina begins to move back and forth smoothly.{/i}"

    scene urss45
    with dissolve
    "{i}Her lips tightened perfectly around it, producing the most obscene sound in order to stimulate her partner as much as possible.{/i}"

    scene urss47
    with dissolve
    "{i}*SluRRRRppp* Uhnuuuuuuuuu!{/i}"
    dar "Damn... I feels like my dick is being sucked into a black hole."
    "{i}She sucks the tip vigorously while looking Darya straight in the eyes without blinking.{/i}"
    play sound "audio/grunt01.ogg"
    "{i}She is quickly rewarded with a loud grunt of pleasure from the futa, clearly appreciatings the stimulation.{/i}"

    scene urss48
    with dissolve
    dar "*Grunts* Ah! Enough of this lovey-dovey crap."
    dar "I’m the one in control."

    scene urss49
    with hpunch
    play sound "audio/coughgag.mp3"
    "Irina" "Hhff—!"
    "{i}Darya thrusts abruptly into Irina's throat, making it bulge under the sudden pressure of her cock.{/i}"
    "{i}Despite all the possible relaxation methods, having a penis of this size pushing its way through your throat is a demanding experience.{/i}"

    scene urss51
    with dissolve
    "{i}Her eyes water, but she looks up, hungry and obedient, her lips stretching around Darya’s cock as drool drips down her chin.{/i}"
    dar "That's it. That's the sign of a quality blowjob, stay like that, don't move."

    scene urss48
    with dissolve
    "{i}At twenty-seven, she’s already risen higher than most officers twice her age.{/i}"

    scene urss49
    with dissolve
    $ renpy.pause(delay=1.5, hard=False)

    scene urss48
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene urss44
    with dissolve
    "{i}Whenever a door closed on her career, a private meeting with a member of the Politburo (usually a Futa) seemed to open it again.{/i}"

    scene urss48
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene urss49
    with dissolve
    play sound "audio/coughgag.mp3"
    $ renpy.pause(delay=2, hard=False)

    scene urss48
    with dissolve
    "{i}Some would call it luck. Others...{/i}"

    scene urss47
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene urss48
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene urss47
    with dissolve
    dar "{size=20}So that's why they call you the vacuum cleaner...{/size}"

    scene urss48
    with dissolve
    "Irina" "Mmmmh?"

    scene urss49
    with dissolve
    dar "I'm going to try you like you've never been tried before."
    "{i}The Futanari leans forward, placing both hands firmly on the table... hinting at what was to come.{/i}"
    dar "Let’s see if this mouth can take a good, heavy pounding, shall we ?"

    scene urss50
    with dissolve
    "Irina" "(Come on Irina... You can do this!)"
    "Irina" "(My mouth is a pussy... My mouth is a pussy... Just take it, think about the reward.)"
    play sound "audio/lewd/01-single-moan-v3.ogg"

    scene urss52
    stop music fadeout 2
    with vpunch
    dar "Now... feel the power of my communist cock!"

    scene urss53
    "..."

    scene urss54
    with dissolve
    "Soldier" "Ahem... maybe it's a way to... manage stress?"

    scene urss55
    with dissolve
    "Katya" "The weakness of the flesh, comrade... a fatal flaw of our species."

    scene urss56
    with fadehold
    "Irina" "Damn, that hurts... I pushed myself to the limit again today."
    "Irina" "But it was worth it."

    scene urss57
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene urss58
    with dissolve
    "Katya" "Sore throat, comrade?"

    scene urss59
    with dissolve
    "Irina" "Comrade Katya."
    "Irina" "So, for what matter did..."

    scene urss60
    "Katya" "Let’s go."
    "Irina" "..."

    scene urss61
    with hpunch
    "Irina" "Hey!"
    "Irina" "You have to return her salute to another offic..."

    scene urss62
    "Katya" "You're not an officer, you are a whore."

    scene urss63
    with dissolve
    "Katya" "And you still got cum on your mouth."

    scene urss64
    with vpunch
    "Irina" "W-What ?! No t-there is noth..."

    scene urss65
    with dissolve
    "Irina" "Tsss, {i}suka blyat{/i}."

    scene urss66
    with slideleft
    "Soldier" "Operation Red Dawn is underway, Comrade Darya."

    scene urss67
    with dissolve
    dar "Leave us alone."

    scene urss68
    with dissolve
    play music "music/VN soundtrack/th1.ogg" fadein 2 volume 2
    dar "Come here, Katya. Join me."

    scene urss69
    with dissolve
    "Katya" "All units have been deployed and are prepared to execute their orders to the very end."
    "Katya" "The last Spetsnaz teams departed for Moscow twenty minutes ago. By now, they should already be in position."

    scene urss70
    with dissolve
    dar "Good... very good, Katya."
    dar "Alea jacta est. The die is cast."

    scene urss71
    with dissolve
    "Katya" "This is still treason, Darya. By tonight, we could both end up shot in some basement."

    scene urss72
    with dissolve
    dar "No, Katya."
    dar "By tonight, we either die... or we save the Motherland from the rot consuming it from within."
    "Katya" "And if the Party stays loyal to the Premier?"

    scene urss73
    dar "Then Moscow will burn before dawn."

    scene urss74
    play sound "audio/machine sound.mp3" volume 2
    with dissolve
    "{i}A heavy silence settles through the bunker. Somewhere in the distance, machinery hums beneath the Siberian ice.{/i}"
    "Katya" "What about the Americans?"

    scene urss75
    with dissolve
    "Katya" "The moment satellites detect troop movements around Moscow, they’ll panic."
    dar "They won’t intervene."

    scene urss76
    with dissolve
    dar "Washington is drowning in its own chaos — riots, corruption scandals, elections..."

    scene urss77
    with dissolve
    dar "They can barely govern themselves anymore."
    
    scene urss78
    with dissolve
    dar "Besides... the Americans fear uncertainty more than they fear us. For now..."
    dar "Grandfather... I will make you proud."

    scene urss79
    with dissolve
    "Katya" "If this works... history will remember you as the futa who rebuilt the Soviet Union."
    dar "And if it fails?"

    scene urss80
    "Katya" "Then they’ll erase us from history entirely."

    scene urss81
    with dissolve
    dar "Leave the Americans to me."
    dar "Once Moscow is secured... I’ll speak to Washington personally."
    "Katya" "Negotiations?"

    scene urss82
    dar "No. Terms."
    dar "Are you with me Katya ? My sister-in-arms."

    scene urss80
    with dissolve
    "Katya" "..."
    "Katya" "Always, Darya."

    scene urss83
    with dissolve
    dar "Then we have nothing to fear."
    stop music fadeout 3

    scene black
    with fadehold
    "{i}Present time.{/i}"
    stop music

    #scene reveil 0.4
    scene r2-1
    with hpunch
    play sound "audio/alarm/clock-alarm-8761.mp3"
    l "NO! JUST FIVE MORE MINUTES PLEASE!"

    scene r2-2
    with dissolve
    l "I literally just closed my eyes..."
    l "My bed loves me."
    l "Why are you trying to separate us?"
    play sound "audio/phone/GTA IV Ringtone - Hooker.mp3"

    scene r2-4
    $ renpy.pause(delay=2, hard=False)

    scene r2-4
    l "Hmmm... Who’s that ?"
    play music "music/VN soundtrack/daytrip.mp3" fadein 1

    scene r2-5
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-5-1
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-5-2
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-5-3
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-5-4
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-5-5
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-5-6
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-5-7
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-5-8
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-5-9
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-5-10
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-5-11
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-6
    with fade
    l "Oh crap! I need to hurry if I want to stop by the pharmacy before class!"

    scene r2-7
    with dissolve
    l "Now... what should I put on?"
    l "I’m feeling kind of reasonable today, so let’s leave the latex aside this time."

    scene r2-8
    with dissolve
    l "Let’s try to look like a “normal” schoolgirl..."
    l "And I think I have just the right outfit for that..."

    scene black
    with vpunch
    play sound "audio/clothesdrop.mp3"
    l "Ah, perfect."

    scene r2-9
    play sound "audio/suspens/impact-406635.mp3"
    $ renpy.pause(delay=1.5, hard=False)

    scene r2-10
    play sound "audio/suspens/impact-406635.mp3"
    $ renpy.pause(delay=1.5, hard=False)

    scene r2-11
    play sound "audio/suspens/impact-406635.mp3"
    $ renpy.pause(delay=1.5, hard=False)

    scene r2-12
    with dissolve
    l "Hmmm yeah that's nice."
    l "What? A schoolgirl can still be sexy..."

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play sound "audio/Camera flash sound effect.mp3"
    scene r2-13 with flashbulb
    l "So good that I absolutely have to take a picture of it."

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play sound "audio/Camera flash sound effect.mp3"
    scene r2-14 with flashbulb
    l "I should watch my diet, I'm starting to get a big fat butt."

    $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
    play sound "audio/Camera flash sound effect.mp3"
    scene r2-15 with flashbulb
    l "Oh, nice..."
    l "This one is my fa-vo-ri-te!"

    scene r2-16
    with fade
    l "{i}*speaking to her phone*{/i} Ok Sira, send photos to my cloud."
    "Sira AI" "📱>{i}Understood.{/i}"
    "Sira AI" "📱>{i}Sending photo. . . to random contact.{/i}"
    stop music

    scene r2-17
    play sound "audio/record_scratch.mp3" volume 4
    l "...Wait."
    "📱>{i}[[Photos sent to: Principal Rodriguez]{/i}"

    scene r2-18
    with vpunch
    l "WHAT?!"
    l "CANCEL CANCEL NOW !!!"
    play sound "audio/phone/notification-18-270129.mp3"
    "📱>{i}[[New message received]{/i}"
    l "Oh no..."
    play music "music/lets-fly-away.mp3" fadein 1

    scene r2-19
    with dissolve
    play sound "audio/ReceiveText.ogg"
    $ renpy.pause(delay=100, hard=False)

    scene r2-20
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-21
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-22
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=1, hard=False)

    scene r2-23
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-24
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=1.5, hard=False)

    scene r2-25
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-26
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-26
    l "(She won't delete it, right?...)"
    
    scene r2-27
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-27
    l "(Fuuuuuck...)"

    scene r2-28
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-29
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-30
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-31
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-32
    play sound "audio/ReceiveText.ogg"
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-33
    with hpunch
    l "Ugh! FUCK! AI is totally garbage!"
    "Sira AI" "📱>{i}Sorry, I am not a garbage, I am an efficient digital assistant.{/i}"
    l "No Sira! You’re just a dumb bitch!"
    stop music fadeout 2

    $ slowdissolve = Dissolve(1.5)
    scene r2-34 with slowdissolve
    $ renpy.pause(delay=10, hard=False)

    scene r2-35
    play music "music/VN soundtrack/morning_sunrise_instrumental.mp3" fadein 1
    with dissolve
    $ renpy.pause(delay=6, hard=False)

    scene r2-36
    with dissolve
    c "Damn..."

    scene r2-37
    with dissolve
    c "Those Kardashian girls...Hmm... the things I’d do to th—"

    scene r2-38
    play sound "audio/door-close.mp3" volume 2
    with vpunch
    l "I’m heading to school, bye!"

    scene r2-39
    with dissolve
    c "Wait a minute!"
    c "Don’t think you can sneak out without giving me a kiss first, young lady."

    scene r2-40
    with dissolve
    l "Hurry up, I'm going to be late..."

    scene r2-41
    play sound "audio/kiss-sound-effect-43309.mp3" volume 2
    with hpunch
    l "Mwah!"

    scene r2-42
    with dissolve
    c "Oh yeah, that's my magic potion to start the day right."
    c "...a kiss from my sweet daughter."

    scene r2-43
    with dissolve
    l "Bye, Caris—"

    scene r2-44
    "{i}She freezes, catching the heated glint in Carissa’s eyes.{/i}"
    "{i}Memories of yesterday’s humiliating public spanking flash through her mind, and suddenly everything clicks.{/i}"

    scene r2-45
    with dissolve
    l "Hum... I mean... bye..."

    scene r2-46
    l "...Mommy."

    scene r2-47
    with dissolve
    c "..."

    scene r2-48
    with dissolve
    l "You look weird, are you okay?"
    c "Y-Yes I’m okay baby...Hurry, leave, don’t be late to school."

    scene r2-49
    with dissolve
    c "Have a... wonderful day, honey."

    scene r2-50
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-51
    with dissolve
    stop music fadeout 2
    $ renpy.pause(delay=100, hard=False)

    #MORNING SHOW

    scene ms1
    with dissolve
    play sound "audio/MORNING SHOW/boogie-woogie-logo-116102.mp3"
    $ renpy.pause(delay=6, hard=False)

    $ slowdissolve = Dissolve(1.5)
    scene ms2 with slowdissolve
    play sound "audio/MORNING SHOW/Bumper TV Talk Show Free Template.mp3"
    "Johnny" "And I’m Johnny Fallow!"
    "Johnny" "Tonight, I’ve got the absolute pleasure of talking to the woman at the center of a full-blown cultural earthquake."
    "Johnny" "She’s the CEO of the biggest futanari-focused porn studio in the country."

    scene ms3
    with dissolve
    play sound "audio/MORNING SHOW/CASINO JACKPOT - MEGAWIN - BIG WIN Sound Effect ( HD ) No Copyright.mp3"
    "Johnny" "Allure Star Studios, also known as A.S.S. {i}*chuckles*{/i} recently reported profits surpassing Paramount and every old-school entertainment giant out there."
    "Johnny" "Some call it a fantastic business vision."
    "Johnny" "Others say it’s a sign civilization is going downhill fast."

    scene ms4
    play sound "audio/MORNING SHOW/Bumper TV Talk Show Free Template.mp3"
    with dissolve
    play music "audio/MORNING SHOW/crowd-cheer-and-applause-406644.mp3"
    queue music "audio/MORNING SHOW/short-crowd-cheer-6713.mp3"
    queue music "audio/MORNING SHOW/crowd-cheer-and-applause-406644.mp3"
    "Johnny" "Please welcome Amber Rollins! {i}*cheers sound*{/i}"

    scene ms5
    with dissolve
    am "Hello everyone! Happy to be here."
    "Johnny" "Oh my god, you look amazing!"

    scene ms6
    with dissolve
    stop music fadeout 1
    am "Haha, already flirting with me, Johnny?"
    am "Careful... I might just hold you to that."

    scene ms7
    with dissolve
    "Johnny" "Oh boy—now you’re making me nervous! {i}*laughs*{/i} Please, have a seat!"
    play music "music/VN soundtrack/chill_wave.mp3" fadein 1

    scene ms8
    with fade
    "Johnny" "Amber, first important question..."
    "Johnny" "How does it feel to be the person whose work has half the internet... Jercking off on women with dicks?"

    scene ms9
    with dissolve
    play sound "audio/MORNING SHOW/Sitcom Laughing - Sound Effect.mp3"
    am "*laughs* Not gonna lie, it feels pretty great, Johnny."
    am "That's the great thing about Futa porn, you get the best of both sexes."
    "Johnny" "Alright, alright — now let’s talk business."

    scene ms10
    with dissolve
    "Johnny" "There’s something raising eyebrows in political circles."

    scene ms11
    with dissolve
    play sound "audio/MORNING SHOW/Hallelujah Chorus Meme Sound Effect.mp3"
    "Johnny" "Recent financial reports show that the Futanari Faith Church, which has been exploding in popularity over the last decade, now owns 17%% of your company."

    scene ms12
    with dissolve
    "Johnny" "The Vatican has publicly criticized and disavowed this branch of Christianity because of its… questionable practices."
    "Johnny" "I mean, we’re talking about a church that performs exorcisms by ‘entering’ the subject to drive out the demon inside—if you catch my drift..."

    scene ms13
    with dissolve
    "Johnny" "Anyway... Critics claim this proves your studio’s not {i}just{/i} entertainment."
    "Johnny" "Some say you’re running a coordinated influence campaign."
    "Johnny" "Others go as far as calling it a propaganda machine pushing a future where futanari individuals “replace men.”"
    "Johnny" "How do you respond to {i}that{/i}?"

    scene ms14
    with dissolve
    am "Let’s start by grounding this in reality."
    am "The Futanari Faith Church has an investment branch, and like any other investor, they buy shares in companies they think will turn a profit."
    am "And our company is {i}very{/i} profitable."
    am "That’s all there is to it."
    "Johnny" "So you’re telling me it’s just financial?"

    scene ms15
    with dissolve
    play sound "audio/MORNING SHOW/Conspiracy Theory Sounds Effects No Copyright.mp3"
    "Johnny" "No grand futanari plan to take over the world?"
    "Johnny" "Johnny Fallow is officially disappointed..."

    scene ms16
    with dissolve
    play sound "audio/MORNING SHOW/Boxing Bell Sound FX.mp3"
    am "Johnny, it’s as much propaganda as the rumor that Soros invests in your show purely out of charity."
    play sound "audio/MORNING SHOW/Sitcom Laughing - Sound Effect.mp3"
    "Johnny" "Oof! Alright, alright — taking hits this early in the morning!"

    scene ms17
    with dissolve
    am "Oh, Johnny... if you’re shaken already, you’re not ready for round two."

    scene ms18
    with dissolve
    play sound "audio/MORNING SHOW/Sitcom Laughing - Sound Effect.mp3"
    "Johnny" "*laughs* Well, even futa nuns need to jerck off I guess."
    "Johnny" "Interesting that they chose 17%% tho..."

    scene ms19
    with dissolve
    "Johnny" "17 is the best number to deep into things, in my opinion.  hehe!"
    play sound "audio/MORNING SHOW/crowd-disappointment-reaction-352718.mp3"
    "Technicians" "{size=21}That bastard is going to get canceled... and so are we.{/size}"

    scene ms20
    play sound "audio/MORNING SHOW/crowd-shocked-reaction-352766.mp3"
    "Johnny" "Hey, I’m joking, of course!"

    scene ms21
    with vpunch
    play sound "audio/punch-6-166699.mp3"
    "Johnny" "Oh come on! We can’t laugh in this country anymore!"

    scene ms22
    with dissolve
    play sound "audio/MORNING SHOW/crowd-disappointment-reaction-352718.mp3"
    "Johnny" "Come on I’m jocking I don’t do 17 years old! Only 16! And once!"

    scene ms23
    with hpunch
    play sound "audio/MORNING SHOW/censor-beep-1-372459.mp3"
    "Johnny" "Oh f***! You gonna censor everything I f****** say now!?"

    $ slowdissolve = Dissolve(1.5)
    scene ms24 with slowdissolve
    "Johnny" "Alright, let’s move on to some real subject now!"
    play sound "audio/MORNING SHOW/crowd-cheer-and-applause-406644.mp3"
    "Johnny" "Piper Snake just won the prestigious Futa Performer of the Year award at the AVNs!"

    scene ms25
    with dissolve
    "Johnny" "Pretty big upset, considering every bookmaker had Lisa Foxx as the runaway favorite."
    "Johnny" "I’m guessing she didn’t take that too well..."
    "Johnny" "But I suppose you weren’t too stressed about the outcome, both Piper and Lisa are under contract with your studio."
    "Johnny" "You literally couldn’t lose."

    scene ms26
    with dissolve
    am "Lisa was ahead by a hair right up until the end."
    am "But Piper’s latest film completely shifted the votes. It was {i}extremely{/i} close."
    am "We’re incredibly lucky to have both of them."
    am "And behind them, we’ve got a whole wave of rookie futanari performers rising fast, all hoping to follow that same path."

    scene ms27
    with dissolve
    "Johnny" "But Piper and Lisa... they hate each other, right?"

    scene ms28
    with dissolve
    am "It’s a perfectly healthy kind of tension, pretty common between two Alpha futanari."
    am "They’re not going to love me saying this, but Lisa and Piper are actually very similar."
    am "That’s probably why they clash so hard."
    am "But deep down? I’m sure they respect each other."

    scene ms10
    with dissolve
    "Johnny" "Aww, that’s cute... I think I’ve got an idea to get them to make up."

    scene ms29
    with dissolve
    "Johnny" "A SCENE TOGETHER!!"
    "Johnny" "A SCENE WITH LISA FOXX AND PIPER SNAKE...{w} FUCKING A GIRL TOGETHER!"
    play sound "audio/MORNING SHOW/crowd-cheer-and-applause-406644.mp3"
    "Johnny" "WHAT DO YOU THINK, AUDIENCE?"

    scene ms30
    with dissolve
    "Johnny" "See? The public want it!"
    am "Hahaha! Okay, that’s a lot..."
    am "You’d need one heck of a girl to get them to do that... But never say never, Johnny!"

    scene ms12
    with dissolve
    "Johnny" "I put the idea out there! I’m sure those two could get along like sisters."
    "Johnny" "Two...Very sexy sisters..."
    "Johnny" "Speaking of family, I heard you have a daughter?"
    "Johnny" "What’s she like, and what does she think about her mom’s career?"

    scene ms31
    with dissolve
    am "My Jade is a sweet young futa with a heart of gold! She’s absolutely pure, everyone loves her."
    am "She’s studying at the Flagstaff High School, which is run by a good friend of mine."

    scene ms17
    with dissolve
    am "I try to keep my private and professional life as separate as possible so it won’t affect her."
    am "Being a young Afro-American futanari isn’t easy in this world, and I think it’s given her a strong character."

    scene ms13
    with dissolve
    stop music fadeout 1
    "Johnny" "Well, we can only wish her the same success as her wonderful mother!"

    scene ms29
    with dissolve
    play music "audio/MORNING SHOW/Bumper TV Talk Show Free Template.mp3"
    "Johnny" "And that’s all for today’s show. On that note, we wish all our viewers a fantastic and exciting day!"

    scene ms32
    with dissolve
    play sound "audio/MORNING SHOW/crowd-cheer-and-applause-406644.mp3"
    "Johnny" "{size=21}Amber... would it be possible to get Piper Snake’s number?{/size}"
    "Johnny" "{size=21}Purely so we can have her on the show, of course...{/size}"
    stop music

    scene black1
    $ renpy.pause(delay=0.1, hard=False)

    $ renpy.movie_cutscene("intro-news.webm")
    with fade
    play music "music/News Intro Music.mp3" fadein 1 volume 5

    scene ms33
    with dissolve
    "Journalist" "We hope you enjoyed this new episode of the Morning Show with our wonderful Johnny Fallow!"

    scene ms34
    with dissolve
    "Journalist" "The Pink Nova cult."
    "Journalist" "A name that might mean nothing to you now... but that could soon become impossible to ignore."
    "Journalist" "This movement is spreading fast, drawing in the vulnerable, the desperate, and anyone searching for meaning."
    "Journalist" "Our fearless reporter infiltrated the group for several days... and today, brings us a chilling firsthand statement from one of their followers."
    stop music fadeout 2
    "Journalist" "Let's take a look."

    scene ms35
    stop music fadeout 1
    with dissolve
    play music "music/VN soundtrack/wholesome_mystery.ogg" fadein 1
    "Cultist" "No, we don’t use the word {i}Futanari{/i} to describe our mistresses."
    "Cultist" "They are Goddesses, sent to Earth in flesh we are blessed to witness."
    "Cultist" "PinkNova has opened our eyes to their radiance."

    scene ms36
    with dissolve
    "Cultist" "They move among us like living myths… divine, irresistible... far beyond anything this blind world can comprehend."
    "Cultist" "They are our SUPREME MISTRESSES... and we must surrender ourselves—{i}body{/i} and soul—to their will."

    scene ms37
    with dissolve
    "Cultist" "We must taste their sacred cum... drink deeply of it... let it remake us in devotion and ecstasy."
    "Cultist" "And our women... our sisters... must carry their divine bloodline, so the world may be reborn in their glory."

    scene ms38
    with dissolve
    "Cultist 2" "Our asses are fertile fields, just waiting for one of our goddesses to graciously bless us with her... uh... divine semence! "
    "Cultist" "This is not a choice. It is our destiny to worship and obey them! And you will too!"

    scene black
    with dissolve
    $ renpy.pause(delay=0.5, hard=False)

    scene ms39
    with vpunch
    play sound "audio/MORNING SHOW/moving-mic-86965.mp3" volume 3
    "{i}*Mic shaking sound*{/i}"
    "Journalist" "Mike? What is happening right now?"

    scene ms40
    with dissolve
    "Mike" "I’m not coming back."
    "Mike" "After spending a few days with them, I found a profound spirituality... a meaning I never felt before in the sacred words of Pink Nova."
    "Journalist" "Mike—?!"

    scene ms41
    with hpunch
    "Mike" "My friends!"
    "Mike" "I’m leaving my job as a reporter to join you... to walk the path of devotion to the futa!"
    "Cultist" "Welcome, new brother!"
    stop music fadeout 1

    scene ms42
    with dissolve
    play music "music/News Intro Music.mp3" fadein 1 volume 5
    "Journalist" "Ahem..."
    "Journalist" "Absolutely terrifying."

    scene ms43
    with dissolve
    "Journalist" "Despite the recent arrest of their leader, PinkNova, the cult’s ideology continues to spread like a virus."
    "Journalist" "Fueling public unrest and provoking clashes between PinkNova followers and supporters of the Holy Brotherhood."

    scene r2-59
    with dissolve
    "Journalist" "This country is becoming more fractured than a femboy's asshole."

    scene r2-52
    with dissolve
    stop music fadeout 2
    c "Ok, time to go to work."

    scene r2-53
    with dissolve
    play sound "audio/papercrackle1-94430.mp3" volume 3
    $ renpy.pause(delay=100, hard=False)

    scene r2-54
    with dissolve
    play sound "audio/light-switch-81967.mp3" volume 2
    $ renpy.pause(delay=100, hard=False)

    scene r2-56
    with dissolve
    play sound "audio/door-close.mp3" volume 2
    $ renpy.pause(delay=100, hard=False)

    scene r2-55
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene r2-56
    with dissolve
    play sound "audio/door-knock.mp3"
    "{i}*Knock knock*{/i}"

    scene r2-56
    with dissolve
    "???" "Helloooo!"
    "???" "Is there someone here?"

    scene r2-55
    with dissolve
    play sound "audio/turning-key-in-the-door-lock.mp3" volume 2
    $ renpy.pause(delay=100, hard=False)

    scene r2-57
    with dissolve
    play sound "audio/dorm-door-opening-6038.mp3"
    $ renpy.pause(delay=100, hard=False)

    scene r2-58
    with dissolve
    viv "This is Viviane. I'm here to do my routine apartment inspection."

    scene r2-60
    with dissolve
    viv "No ones here, perfect."
    play music "music/VN soundtrack/mystery_music_2.ogg" fadein 1

    #SPY

    scene 1
    with fadehold
    play sound "audio/door-close.mp3"
    viv "Oui! That must be her room."

    scene 2
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene 3
    with dissolve
    viv "Oh?"

    scene 4
    with dissolve
    viv "{i}*chuckles*{/i} Looks like Cinderella left behind something other than her shoe this time."

    scene 5
    with dissolve
    viv "Hmm... I wonder..."

    scene 6
    with dissolve
    viv "Ah, {i}merde{/i}... how am I supposed to resist checking this out?"

    scene 7
    with dissolve
    play sound "audio/sniff-342585.mp3"
    viv "{i}*sniff*{/i} Ah..."
    viv "What a wonderful scent... oh... so good."

    scene 8
    with dissolve
    play sound "audio/sniff-342585.mp3"
    viv "Wait {i}*sniff*{/i}... hmm? {i}*sniff*{/i} That smell..."

    scene 9
    with dissolve
    viv "Oh yes... She’s ovulating."

    scene 10
    with dissolve
    viv "Heh... better not push my luck."
    viv "Let’s get back to work before someone catches me."

    scene black
    with dissolve
    viv "Alright, let’s put the cameras in place."

    scene 11
    with fadehold
    viv "Okay... Where could I put the last one?"

    scene 12
    with dissolve
    viv "Bingo!"

    scene 13
    with dissolve
    viv "Is it real? No, plastic plant, perfect. No risk of her watering it like that."
    viv "I won't leave them there too long, though. The move is risky."

    scene 14
    with dissolve
    viv "Let’s check this."

    scene 15
    with dissolve
    stop music fadeout 2
    viv "Perfect!"

    #STREET SHOP

    scene fnr1
    play music "music/amenocut.mp3" fadein 1
    with fadehold
    uk "You’re clearly a troubled young woman..."

    $ slowdissolve = Dissolve(1.5)
    scene fnr2 with slowdissolve
    uk "And believe me, that kind of turmoil doesn’t just disappear on its own."

    $ slowdissolve = Dissolve(1.5)
    scene fnr3 with slowdissolve
    uk "The Futanari Faith Church helps mature souls like yours find a more... profound meaning to their existence."
    stop music

    scene fnr4
    play sound "audio/record_scratch.mp3"
    with vpunch
    play music "audio/west_wolf_City_Ambience_With_Garbage_Truck.mp3" fadein 1
    "Girl" "Leave me alone!"
    "Girl" "You can’t even walk down the street anymore without being approached by a nun—this is unbearable!"

    scene fnr5
    with dissolve
    uk "Unbearable... and yet you’re listening to me."
    uk "You know, truly balanced women don’t react with that much anger."
    uk "They have nothing to hide... nothing to suppress."

    scene fnr6
    with dissolve
    "Girl" "You don’t know anything about me."
    uk "Oh, but I do."
    uk "I see constant tension in your body."

    scene fnr7
    with dissolve
    uk "Beneath that pretty little chest, your heart isn’t at peace."

    scene fnr8
    with dissolve
    uk "A frustration you can’t seem to satisfy."

    scene fnr9
    with dissolve
    uk "In our church, we learn that desire is not a weakness."
    uk "It’s a strength... as long as it’s guided by someone who knows how to channel it."

    scene fnr10
    with dissolve
    "Girl" "You’re sick..."
    stop music fadeout 1
    uk "Perhaps."

    scene fnr11
    play music "music/F-80 - Twister - Joakim's theme.ogg" fadein 2
    with dissolve
    uk "But tell me..."
    uk "Why does your breathing quicken when I get closer?"
    "Girl" "..."

    scene fnr12
    with dissolve
    uk "What? You can’t even speak anymore?"
    uk "It’s the Goddess urging you to listen to me."

    scene fnr13
    with dissolve
    "Girl" "Hmm... I–I don’t..."
    uk "I’m not asking anything of you right now."

    scene fnr14
    with dissolve
    uk "Neither faith, nor obedience."
    uk "Just to think about it."
    uk "About what it would feel like... to stop struggling alone."
    uk "Let our Goddess guide you."

    scene fnr15
    with dissolve
    uk "Rebellious souls like yours never come to the church by chance."
    uk "They come because we have exactly what they need... love."

    scene fnr16
    with dissolve
    uk "Here, take this."

    scene fnr17
    with dissolve
    "Girl" "..."

    scene fnr18
    with dissolve
    "Girl" "Tch... I’m a Satanist, you know, so your Goddess nonsense—you know what I think of it."

    scene fnr19
    with dissolve
    "Girl" "Hmmm."

    scene fnr20
    with dissolve
    "Girl" "But I {i}am{/i} a curious person..."
    uk "It’s good to be so open-minded. You won’t regret it... I promise."

    scene fnr21
    with dissolve
    stop music fadeout 2
    uk "{size=22}Choose white... not red—and I’m not talking about wine. {i}*chuckle*{/i}{/size}"
    "Girl" "{size=22}What?{/size}"
    uk "{size=22}You’ll get it.{/size}"
    l "Ah, I see the Futanari Faith Church is still recruiting."

    $ slowdissolve = Dissolve(1.5)
    scene fnr22 with slowdissolve
    l "I still have that card, actually... I should pay them a visit soon."
    l "I miss that nun... I don’t know what she did to me, but it was intense."

    scene sshop1
    with fadehold
    play music "music/F-80 - Twister - La Plage.ogg"
    $ renpy.pause(delay=100, hard=False)

    $ slowdissolve = Dissolve(1.5)
    scene sshop2 with slowdissolve
    l "It was a good idea to walk, it’s such a beautiful day."
    l "...And also because I’d rather avoid the subway for a while... Too dangerous."

    scene sshop3
    with dissolve
    l "Hm?"

    scene sshop4
    with dissolve
    l "What is that kid doing?"

    scene sshop5
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene sshop6
    with dissolve
    "Little Girl" "Just one... I’m starving..."

    scene sshop7
    with dissolve
    "Little Girl" "That one looks good."

    scene sshop8
    play sound "audio/suspens/horror-jump-scare-effect-4-250456.mp3"
    with vpunch
    fut "Hey, you!"
    "Little Girl" "AAHHHH!"

    scene sshop9
    with dissolve
    fut "Little fruit thief! Think you can fool me?"
    "Little Girl" "P-Please!"

    scene sshop10
    with dissolve
    "Little Girl" "I... I’m sorry!"
    "Little Girl" "My mom... she takes all the money for drugs... I haven’t eaten since yesterday!"

    scene sshop11
    with dissolve
    fut "And so what? Not my problem."
    fut "A thief once, a thief always. I’m calling the police."

    scene sshop12
    with hpunch
    l "Wait!"

    scene sshop13
    with dissolve
    l "Seriously? All this over an apple? You think it’s normal to humiliate a starving kid for that?"

    scene sshop14
    with dissolve
    fut "Huh? Mind your own business..."

    scene sshop15
    with dissolve
    "{i}The futa turns toward her, blatantly eyeing her from head to toe.{/i}"
    stop music fadeout 2
    "{i}Her gaze slides over Luna’s hips, her thighs, then lingers on her generous chest.{/i}"

    scene sshop16
    with dissolve
    play music "music/VN soundtrack/deadly_roulette.mp3" fadein 1
    fut "Oh...?"

    scene sshop17
    with dissolve
    l "(Oh my God... Just the way she looks at me gives me chills.)"

    scene sshop18
    with dissolve
    fut "Mmh... And you think you can protect her?"
    fut "If we’re not firm with kids like this, tomorrow she’ll be stealing more than just my apples."

    scene sshop19
    with dissolve
    fut "And the day after... she’ll end up a junkie like her dear mother."

    scene sshop20
    with dissolve
    l "Tch... You’re scum."
    l "I can’t understand how someone can be this stupid, honestly."

    scene sshop21
    with dissolve
    "{i}She pulls out her phone, keeping the little girl trapped in her grip... then slowly lifts her eyes toward Luna.{/i}"
    fut "Hey now, careful."
    fut "I'm already calling the police for this little delinquent..."
    fut "Do you want me to file a complaint against you too so they take you along with her?"

    scene sshop22
    with dissolve
    fut "Unless..."
    l "Unless what?"

    scene sshop23
    with dissolve
    fut "Unless you offer me something a lot more valuable than the price of an apple."

    scene sshop24
    with dissolve
    l "...What are you implying?"

    scene sshop25
    with dissolve
    "{i}She licks her lips perversely.{/i}"
    fut "Your pretty melons."

    scene sshop26
    with dissolve
    fut "Let me squeeze your chest... nice, firm, and juicy, just like my fruits."

    scene sshop27
    with dissolve
    fut "And maybe, in that case, I’ll forget about this little incident."

    scene sshop28
    with dissolve
    "{i}Luna’s eyes widen, shocked by the obscene proposal.{/i}"

    scene sshop29
    with dissolve
    "Little Girl" "Please... help me."

    scene sshop30
    with dissolve
    l "Ah..."
    "{i}She shoots a look of disgust at the futa and hesitates, weighing her options.{/i}"

    scene sshop31
    with dissolve
    stop music fadeout 1
    fut "So? What’ll it be?"
    play sound "audio/SOUND CHOICE/sound9.mp3" volume 8 loop

    label choix29:
        menu:
            "😈{font=font/BabySchoolItalic.ttf}{color=#9A0DB8} Tricked her {/color}{/font}😈":
                $ choix29 = 1
                jump choice29_tricked
            
            "❌{font=font/BabySchoolItalic.ttf}{color=#D10808} Refuse {/color}{/font}❌":
                $ choix29 = 2
                jump choice29_no

            "🍈{font=font/BabySchoolItalic.ttf}{color=#B8DE21} Accept {/color}{/font}🍈":
                $ choix29 = 3
                jump choice29_yes
    
    
    label choice29_tricked:
        play sound "audio/SOUND CHOICE/choicevalidate.mp3" volume 3
        scene la2-1
        with dissolve
        play music "music/VN soundtrack/deadly_roulette.mp3" fadein 1
        "{i}Luna raises an eyebrow, a small mocking smile tugging at her lips.{/i}"
        "{i}Instead of backing away from the futa’s indecent request, she slowly crosses her arms under her chest, accentuating her curves in the process.{/i}"
        l "Oh, I see what kind you are..."

        scene la2-2
        with dissolve
        l "A big, bossy merchant... yet you fall apart the moment you see a pair of breasts."
        l "Maybe a little fetish?"

        scene la2-3
        with dissolve
        fut "Ah..."
        "{i}The futa gulps, her gaze glued to Luna’s chest, growing more and more feverish.{/i}"
        fut "Oh hell... they’re perfect..."

        scene la2-4
        with dissolve
        l "You want a look? Then watch closely."
        "{i}With a deliberately slow motion, she slides down the top of her outfit, revealing her tits with theatrical flair.{/i}"

        scene la2-5
        with dissolve
        "{i}She leans forward slightly, as if inviting the merchant to let her eyes...or her hands... sink in.{/i}"
        l "But careful... if you touch, you commit all the way."

        scene la2-6
        with hpunch
        fut "Out of the way!"
        fut "Move kid. Let the grown-ups talk."
        fut "This nice ass just saved yours."

        scene la2-7
        with dissolve
        l "You really like these apples, huh?"

        scene la2-8
        with dissolve
        "Little Girl" "Hehehe, another one..."

        scene la2-9
        with dissolve
        fut "Finally... I’m gonna... touch them."

        scene la2-10
        with dissolve
        "{i}The futa, wide-eyed, trembles with excitement, unable to resist the provocation.{/i}"

        scene la2-11
        with dissolve
        "{i}Her breathing grows heavier, almost feral, as she reaches out a hungry hand toward the exposed breast.{/i}"
        "{i}But just as her fingers are about to brush Luna’s skin...{/i}"
        stop music

        scene la2-12
        with vpunch
        play sound "audio/record_scratch.mp3" volume 3
        l "Hey! What do you think you’re doing?!"
        "{i}Luna abruptly pulls her top back up and folds her arms across her chest with a predatory grin.{/i}"

        scene la2-13
        with dissolve
        play music "music/VN soundtrack/the_thing_is.mp3"
        fut "Huh? But—"

        scene la2-14
        with hpunch
        l "This futa just tried to yank my top off!! Anyone else see that?!"

        scene la2-15
        with dissolve
        "Little Girl" "Yes, ma’am! I saw everything! The pervy futa touched your boobs! Yep!"

        scene la2-16
        with dissolve
        "Passerby 1" "{size=22}You heard that... This merchant assaulted that girl...{/size}"
        "Passerby 2" "{size=22}Shameful. She’s at least twice her age.{/size}"
        "Passerby 3" "{size=22}Shouldn’t we call the police or something?{/size}"

        scene la2-17
        with dissolve
        l "Now that I’ve got witnesses, I could very well ask my stepmother... a viciously good lawyer... to file charges for sexual harassment."
        l "Got it?"
        "{i}A heavy silence falls.{/i}"
        "{i}The merchant steps back, offended but also shaken by Luna’s confidence.{/i}"
        "{i}The little girl, still newly freed, bursts into laughter.{/i}"

        scene la2-18
        with vpunch
        "Little Girl" "Serves you right, you pervy futa!"

        scene la2-19
        with dissolve
        fut "No, please... I don’t want to get canceled."
        fut "I’m paying three alimony checks every month!"

        scene la2-20
        with dissolve
        l "Good, then I’ll be nice... if you let her go without trouble. {i}*wink*{/i}"

        scene la2-21
        with dissolve
        l "I’ll settle for that as compensation."
        "{i}Amused, Luna throws one last look at the furious merchant, then bites into an apple from the stand without asking.{/i}"

        scene la2-22
        with dissolve
        "Little Girl" "Hahahah!"
        l "Come with me little one, I’ll buy you a donut."
        stop music fadeout 2

        jump choice29_done

    label choice29_no:
        play sound "audio/SOUND CHOICE/choicevalidate.mp3" volume 3
        scene lr-1
        with dissolve
        play music "music/VN soundtrack/deadly_roulette.mp3" fadein 1
        l "Hah! You seriously think I’m gonna give in to your lame little whim?"

        scene lr-2
        with dissolve
        l "My stepmother is a renowned lawyer..."
        l "...and trust me, if I so much as mention this to her, you’ll lose your little shop before you even get to pick up your phone."

        scene lr-3
        with dissolve
        fut "Ahem! Wait... uh... no need to go that far—"

        scene lr-4
        with dissolve
        "{i}The futa opens her mouth, caught off guard, hesitating for just a second.{/i}"
        "{i}That brief hesitation is all the little girl needs to react.{/i}"

        scene lr-5
        play sound "audio/punch-6.mp3" volume 2
        with vpunch
        "Little Girl" "Let me go!!"
        "{i}The merchant grunts in pain and loosens her grip.{/i}"

        scene lr-6
        with hpunch
        fut "ARRRGH!! GET BACK HERE, YOU LITTLE BRAT!!"
        play sound "audio/girl-laugh-149491.mp3"
        "Little Girl" "Hahahaha!"

        scene lr-7
        with dissolve
        play sound "audio/running-6358.mp3" volume 2
        "Little Girl" "Stupid futa!"

        scene lr-8
        with dissolve
        fut "Give that apple back, you damn thief!!"
        "{i}The merchant starts chasing after her, nearly tripping on her own heels.{/i}"

        scene lr-9
        with dissolve
        "{i}Luna watches them run off with an amused little smile.{/i}"

        scene lr-10
        with dissolve
        "{i}She turns toward the now-unattended stall, casually grabs an apple, and takes a juicy bite.{/i}"

        scene lr-11
        with dissolve
        l "Well done, kid."

        scene lr-12
        with dissolve
        l "Never miss a chance to satisfy your hunger. Never."
        stop music fadeout 2
    
        jump choice29_done

    label choice29_yes:
        play sound "audio/SOUND CHOICE/choicevalidate.mp3" volume 3
        scene sshop28
        with dissolve
        "{i}Luna sighed to herself, locking eyes with the little girl still stuck in the merchant’s arms.{/i}"
        play music "music/VN soundtrack/chill_wave.mp3" fadein 1 volume 0.6
        "{i}It wasn’t like this was the first time a futa had taken advantage of her... but hey, at least this time it was for a decent reason.{/i}"
        l "Ok... But let her go first."

        scene sshop21
        with dissolve
        fut "Good. I knew you were a smart one."

        scene sshop32
        with dissolve
        fut "I’m smart too, so I’ll take a quick photo of the child."

        scene sshop33
        with dissolve
        fut "If you decide not to honor the deal, I’ll give her description to the police."

        scene sshop23
        with dissolve
        fut "Given her mother, I’m sure social services are already following the case closely."

        scene la2-6
        with vpunch
        fut "Get lost, kid!"
        fut "This lovely lady and I are going to get to know each other better..."

        scene la2-3
        with dissolve
        fut "She has a new variety of apple for me to try."
        "{i}The futa smiles wickedly.{/i}"

        scene sshop34
        play sound "audio/running-6358.mp3" volume 2 
        with dissolve
        "Little Girl" "Thank you miss!!"
        stop sound fadeout 1

        scene sshop35
        with fade
        fut "Come on, this way."
        fut "We’ll be more comfortable in that alley — nobody ever goes there..."
        l "Huh? In there? Seriously?"
        fut "Don’t ask stupid questions. Just follow me."

        scene sshop36
        with dissolve
        fut "Come on, hurry up."
        fut "Nothing to be scared of... it’s not the gates of hell, I swear."
        stop music fadeout 2
        l "( Hmm... Damn, this seems kind of dangerous... Should I really go in there alone with her? )"
        play sound "audio/SOUND CHOICE/sound6.mp3" volume 10 loop

        label choix30:
            menu:
                "❌{font=font/BabySchoolItalic.ttf}{color=#F54927} Okay... hmm... I changed my mind. {/color}{/font}❌":
                    $ choix30 = 1
                    jump choice30_no
                
                "✅{font=font/BabySchoolItalic.ttf}{color=#28D408} Come on, it’s for a good cause... and a sexy futa MILF. {/color}{/font}✅":
                    $ choix30 = 2
                    jump choice30_yes
        
        label choice30_no:
            play sound "audio/SOUND CHOICE/choicevalidate.mp3" volume 3
            $ renpy.notify ("🦋🦋🦋")
            scene lr-13
            stop music
            with dissolve
            play music "music/VN soundtrack/deadly_roulette.mp3" fadein 1
            l "Yeah... uh, actually..."
            l "I changed my mind. No way I’m following you in there."

            scene lr-14
            with dissolve
            fut "What? But you agreed!"
            l "I know."
            fut "Don’t forget, I still have that picture of the kid."
            fut "I could just call the poli—"

            scene sshop26
            with dissolve
            l "If you’re that desperate to grab something, you can always go back to fondling your melons."
            l "At least they won’t complain."
            l "Wait a sec..."

            scene lr-15
            with dissolve
            l "Here."

            scene lr-16
            play sound "audio/papercrackle1-94430.mp3" volume 3
            with vpunch
            l "That should more than cover the price of one apple."
            l "Maybe even a bit of your dignity—if you can find it again."
            fut "Tch... You think you can talk to me like that?"
            l "Oh, I don’t think. I know."
            l "If you’re not happy, call my lawyer."

            scene lr-17
            with dissolve
            fut "Your lawyer?"
            l " Yeah. My stepmother."
            l "And trust me—she bites harder than you do."

            scene lr-10
            with dissolve
            "{i}(Luna leans over, grabs an apple from the stand, and takes a bite.{/i}"

            scene lr-11
            with dissolve
            l "Keep the change."

            scene lr-18
            with dissolve
            fut "What a bitch..."
            l "THANKS FOR THE COMPLIMENT!"
            stop music fadeout 2

            jump choice30_done
        
        label choice30_yes:
            play sound "audio/SOUND CHOICE/choicevalidate.mp3" volume 5
            $ renpy.notify ("🦋🦋🦋")
            scene sshop37
            with dissolve
            l "Fine... I’ll follow you in there."
            l "(God... I hope I won’t regret this. )"
            fut "Good girl."
            fut "I like a woman who keeps her word."

            scene la-5
            with fadehold
            play music "music/VN soundtrack/addicted.mp3" volume 0.6
            queue music "music/VN soundtrack/chill_wave.mp3" volume 0.6 fadein 1
            "{i}She drags her into a narrow alley behind the stall, hidden from prying eyes.{/i}"
            "{i}The noise of the street fades away, replaced by a heavy silence.{/i}"
            fut "There we go... nice and quiet."
            fut "Just you and me now."
            fut "Plenty of privacy for our... little arrangement, hmm?"
            "{i}The futa steps closer, her gaze slowly traveling along Luna’s body before stopping on her chest with an almost unhealthy level of obsession.{/i}"

            scene la-6
            with dissolve
            fut "Mmh... look at that."
            fut "Absolutely perfect."
            fut "Big, but just the right amount—without crossing into ridiculous."
            fut "How could I possibly resist... when you parade yourself around, swinging those right under my nose like you want to be hunted?"
            l "Oh come on... the way you talk, you’re making it sound like ending up here is somehow {i}my{/i} fault..."

            scene la-7
            with dissolve
            fut "It {i}is{/i} your fault."
            fut "You don’t stroll into a predator’s den looking this delicious and expect her not to take an interest."
            l "This disgusting alley is your “den”?"
            fut "Heh. Darling... when I’m around, {i}anywhere{/i} becomes my den."

            scene la-8
            with dissolve
            "{i}Acting as if Luna was already her property, she placed her hand on one of her boobs.{/i}"
            l "{size=20}Ah...{/size}"
            "{i}Before gently but firmly fondling it.{/i}"
            "{i}Her voice is low and velvety, dripping with heat.{/i}"
            fut "And you want to know what drives me crazy?"
            l "Any hole?"
            fut "Curves."
            fut "Soft, tempting shapes I can sink into... and take my time enjoying."
            fut "They’re my weakness... It turns me on so much."

            scene la-9
            with dissolve
            "{i}A slow, predatory smile spreads across her lips as she continue to grope Luna's boobs with a strong grip.{/i}"
            "{i}She studies every flicker in Luna’s expression, savoring the tension like a hunter tasting the air.{/i}"

            scene la-10
            with dissolve
            l "There. Happy now? You’ve groped me enough... can I leave?"
            fut "No."
            l "...Wh-What? What do you mean by no?"

            scene la-11
            with dissolve
            "{i}The merchant steps forward, her imposing presence pushing Luna back a little.{/i}"
            fut "This fabric is dulling the real thrill..."
            fut "Take that top off."
            l "(Holy shit... )"
            fut "Come on..."
            fut "Show them to me."
            fut "Bare your chest... and let me enjoy it."
            fut "You’d do that for me, wouldn’t you?"
            fut "Strip it all off. {i}Now.{/i}"

            scene black
            with dissolve
            fut "Don’t make me wait... I want to see every inch, every curve, just for me."
            with vpunch
            play sound "audio/clothesdrop.mp3" volume 5
            l "Oh my fucking god. Fine..."

            scene la-12
            with dissolve
            fut "Yes..."
            fut "Continue to be a good girl like that."
            fut "Let me see... and play with them a little for me."
            fut "I want to feel the anticipation build..."
            l "...Satisfied?"
            fut "More than satisfied."

            scene la-13
            with dissolve
            fut " You’d better remember who’s in control here."
            fut "Now... it's time to make contact."
            fut "Don’t worry—my hands have a way of making every moment unforgettable."
            fut "I’m sure you’ll enjoy this just as much as I will."

            scene la-14
            with dissolve
            "{i}Luna shudders, torn between anger and disgust, her lips pressed tightly together.{/i}"
            "{i}When the futa finally gets her grip, she laughs softly.{/i}"
            fut "Hehehe... I’ll make sure to {i}enjoy{/i} them."
            l "Aren’t you ashamed, blackmailing like this? You’re despicable."

            scene la-15
            with dissolve
            fut "I’m just an honest citizen..."
            fut "You’re the one who let the girl slip away… doesn’t that deserve a little favor from you?"
            fut "Well... I mean, maybe two {i}very generous{/i} favors."

            scene la-19
            with dissolve
            fut "I know what they say about futanari... but don’t see perversion in everything."
            fut "Look at these curves... you’re a true Venus."
            fut "I’m simply admiring a work of art."
            fut "Like going to the Louvre to gaze at the Mona Lisa."
            l "Ha! And with the Mona Lisa, do you also {i}lay hands{/i} on her, perhaps?"
            fut "Let’s just say... not all works of art are meant to be appreciated the same way."
            fut "Some require... a little more contact."
            fut "Perfect..."

            scene la-20
            with dissolve
            fut "And my dominant sense just happens to be touch."

            scene la-16
            with dissolve
            l "(...What an idiot.)"
            l "(Why is my heart racing like this?)"
            fut "I can feel it through your boobs, you know."
            fut "Your heartbeat... pounding right in your chest."
            fut "Don’t tell me that doesn’t excite you… even a little."
            l "Pff... not a chance."
            l "You’re just letting your fantasies run wild."
            l "(Damn it... why does this turn me on so much? )"
            l "(I have to admit... this goth bitch really knows how to touch. )"

            scene la-17
            with dissolve
            fut "Oh really? Not even a tiny bit?"
            l "N-No... not at all!"

            image bg_daz1 = Movie(play="grope.webm", loop=True)
            label grope:
                scene bg_daz1
                with dissolve
                fut "Hmmm... I see."
                fut "In that case, why don’t you explain it to me..."
                "{i}The Futa Merchant continues her little game, a wicked smile curling her lips, while Luna clenches her teeth, determined to reveal nothing...{/i}"
                jump grope_done

            label grope_done:
            scene la-18
            with dissolve
            "{i}Not a sigh, not a sound, nothing to stroke the ego of this overly confident Futanari.{/i}"
            l "Explain what...? W-What exactly?"
            fut "You can lie with your words... but your body doesn’t lie, my dear."

            scene la-21
            with vpunch
            fut "How is it that your nipples are so... HARD!?"
            fut "So hard they almost hurt my hands—like tiny spikes, hehe!"
            l "It's...the stimulation!"
            fut "Fascinating..."
            fut "You try to act proud, but your body... betrays you completely."

            scene la-22
            with dissolve
            fut "Oh, I could play with this chest all day..."
            l "Well I {i}don’t{/i} have all day! Are you done yet?!"
            l "I don't want to be late for school."

            image bg_daz5 = Movie(play="0002.webm", loop=True)
            label grope1:
                scene bg_daz5
                with dissolve
                fut "Such a good girl in every aspect, I'm so proud of you!"
                fut "I'm fondling a sexy busty schoolgirl boobs...Fuck I can't believe it."
                jump grope1_done

            label grope1_done:

            scene la-23
            with dissolve
            fut "Mmmh... Thanks for reminding me that arousing fact..."
            fut "Turn around."
            fut "I want to get a proper hold this time."
            l "Go to hell—this stops now."

            scene la-24
            with dissolve
            fut "Oh? Wanna be a bad girl now? heh."
            fut "Should I hand over the little one to the police, then?"
            l "Tss... Fine."

            scene la-25
            with dissolve
            fut "Good girl!"
            fut "See? Everything goes smoothly when you cooperate."

            scene la-26
            with fadehold
            "{i}The futanari moves behind Luna and clamps both hands firmly around her breasts, claiming them without hesitation. {/i}"
            "{i}A small, startled moan escapes Luna’s lips, yet she doesn’t pull away...{/i}"
            "{i}That hesitation is all the invitation the futa needs.{/i}"

            scene la-27
            with dissolve
            "{i}Her grip tightens, fingers digging in with deliberate pressure as she presses her body flush against Luna’s back, pinning her there.{/i}"

            scene la-28
            with dissolve
            "{i}Through the fabric, Luna can clearly feel the merchant’s cock twitching and throbbing against her.{/i}"

            scene la-29
            with dissolve
            fut "Screw stress balls. Yours work much better."
            fut "I can already feel the tension draining away."
            l "Are you sure about that?"
            "{i}Luna replies already breathlessly, aroused by the touch of this powerful Futa, holding her tightly.{/i}"

            scene la-28
            with dissolve
            l "Because I can feel something getting stiff behind me..."

            image bg_daz7 = Movie(play="0006.webm", loop=True)
            label grope5:
                scene bg_daz7
                with dissolve
                "{i}The futa doesn’t answer—far too absorbed in watching that beautiful chest yield and deform beneath her eager hands.{/i}"
                fut "I have to say, I'd like to thank the kid."
                jump grope5_done

            label grope5_done:

            scene la-30
            with dissolve
            fut "Without her, I wouldn't have been able to get my hands on {i}those{/i} apples."
            "{i}The pinching grip and commanding touch of the tall futanari hit Luna like a drug.{/i}"

            scene la-31
            with dissolve
            "{i}Her body betrays her completely—eyes rolling back as dopamine floods her senses, drowning out reason.{/i}"
            "{i}Nothing remains of Luna’s innocent composure.{/i}"

            scene la-32
            with dissolve
            "{i}That angelic restraint she clung to melts away, replaced by a flushed, breathless mask that tells the truth she won’t say aloud...{/i}"
            "{i}That she is a bitch... a bitch for the Futa to enjoy.{/i}"

            scene la-33
            with dissolve
            "{i}Luna’s knees weaken, her eyes glazing as her body betrays her inch by inch.{/i}"
            "{i}She begins to lose her balance and surrenders herself more and more with each passing second to the futa’s embrace.{/i}"
            "{i}After her mind, it is her entire body that submits to the dominant touch.{/i}"

            scene la-34
            with dissolve
            "{i}Every small sound she makes feels like a victory for the Futa Merchant, she lifts her gaze...and grins.{/i}"
            fut "Well?"
            fut "Still pretending this isn’t affecting you?"

            scene la-35
            with dissolve
            "{i}The face she presented until then cracks, revealing something far more honest beneath.{/i}"
            "{i}Not pleasure... submission, dawning against her will.{/i}"
            "{i}The sensation crawls through Luna slowly, irresistibly... like something sinking its hooks into her mind.{/i}"

            scene la-36
            with dissolve
            "{i}The Futanari knows, now, that Luna has already lost long before realizing it herself.{/i}"
            "{i}And that now she can suggest to Luna that they take things further, with a good chance of success...{/i}"

            scene la-37
            with dissolve
            fut "You know... before I ever sold fruit, I worked in a massage shop."
            l "(S-Stop... this isn’t normal.)"
            fut "That’s where a very skilled Chinese futanari taught me about certain… pressure points."
            l "(Why does every touch feel so... good...?)"

            scene la-30
            with dissolve
            fut "Little secrets most people never learn."
            l "(I can’t focus. My thoughts keep slipping away.)"

            scene la-32
            with dissolve
            fut "Hidden places that don’t just relax the body..."
            fut "They {i}open{/i} it."
            l "(My body feels hot... too hot...)"

            scene la-38
            with dissolve
            fut "I’ve been activating them one by one since earlier."
            fut "Slowly. Methodically."
            fut "Giving your body time to understand what’s happening... even if your mind refuses to."

            scene la-31
            with dissolve
            fut "Just relax..."
            l "(No... I shouldn’t feel this way.)"
            l "(I should pull away.)"
            l "(So why does it feel easier… to stay still?)"

            scene la-34
            with dissolve
            fut "Good... I can feel it now."
            fut "That slight hesitation in your breathing."

            scene la-39
            with dissolve
            fut "I know what you want..."
            fut "More, right?"
            l "Hm...?"
            fut "I want more too."

            scene la-40
            with dissolve
            fut "Hmmm, I love your taste... a real treat!"
            l "(Ah... I’m fucking melting holy shit.)"
            fut "That’s it... you don’t have to pretend with me."
            fut "You’re doing so well just listening."

            scene la-41
            with dissolve
            fut "I like seeing you like this... so open, so responsive."
            fut "And I like how honest your body is being."

            scene la-42
            with dissolve
            fut "(Damn, that’s a fertile ass... I’d want to put my seed in it.)"
            fut "You’re not doing anything wrong."
            fut "Actually, you're even doing a good deed."

            image bg_daz6 = Movie(play="0005.webm", loop=True)
            label panty:
                scene bg_daz6
                with dissolve
                fut "Let's check something."
                fut "Oh? I'm surprised a naughty girl like you didn't go out without panties."
                jump panty_done

            label panty_done:

            scene la-54
            with dissolve
            fut "So why don’t we take this a little further..."
            fut "Get on your knees... Let me take my cock out... And then suck it like the good girl you are."

            scene la-44
            with dissolve
            l "(Oh shit... That would be so good.)"
            l "(No—Luna, don’t suck this futa cock.)"

            scene la-43
            with dissolve
            l "(Don’t do it. Don’t do it—)"

            scene la-45
            with dissolve
            l "(...Why does her voice make it feel okay?)"
            stop music fadeout 2
            l "(Why does it feel... the right thing to do?)"
            play sound "audio/SOUND CHOICE/sound7.mp3" volume 8 loop

            label choix33:
                menu:
                    "⛔{font=font/BabySchoolItalic.ttf}{color=#F54927} No, I've already kept my end of the bargain. {/color}{/font}⛔":
                        $ choix33 = 1
                        jump choice33_no
                    
                    "👍{font=font/BabySchoolItalic.ttf}{color=#F2F609} Better to put her in a good mood... for the kid, of course. {/color}{/font}👍":
                        $ choix33 = 2 
                        jump choice33_yes
            
            label choice33_no:
                play sound "audio/SOUND CHOICE/choicevalidate.mp3" volume 3
                scene la-47
                play music "music/VN soundtrack/deadly_roulette.mp3" fadein 1
                with hpunch
                l "...We’re done."
                fut "Done?"
                l "You got what you asked for."

                scene la-48
                with dissolve
                fut "After all that...?"
                fut "(Damn it... she was right on the edge. I felt it.)"
                fut "You don’t have to run—"

                scene la-49
                l "Stop."
                l "I upheld my end of the deal."
                fut "Hmph..."
                fut "You’re really going to walk away now?"
                l "Yes."

                scene la-50
                with dissolve
                l "And now it’s your turn to respect the agreement."
                fut "...Tch."
                fut "Fine."
                fut "A deal’s a deal."

                scene la-51
                with dissolve
                l "Don’t make me regret trusting you."

                scene la-52
                with dissolve
                l "...Damn it."

                scene la-53
                with dissolve
                fut "I don’t think I’ve ever been this blue-balled in my life..."
                stop music fadeout 2

                jump choice33_done
            
            label choice33_yes:
                play sound "audio/SOUND CHOICE/choicevalidate.mp3" volume 3
                scene la-55
                play music "music/Once more with you.mp3" fadein 2 volume 0.6
                queue music "music/lost-world.mp3" fadein 1
                queue music "music/On My Way.mp3" fadein 1
                queue music "music/lost-world.mp3" fadein 1
                queue music "music/Once more with you.mp3" fadein 1
                queue music "music/lost-world.mp3" fadein 1
                queue music "music/On My Way.mp3" fadein 1
                queue music "music/lost-world.mp3" fadein 1
                queue music "music/On My Way.mp3" fadein 1
                queue music "music/lost-world.mp3" fadein 1
                queue music "music/Once more with you.mp3" fadein 1
                queue music "music/lost-world.mp3" fadein 1
                queue music "music/On My Way.mp3" fadein 1
                with vpunch
                l "...I’ll do it!!"
                l "I’ll suck your cock."
                "{i}All hesitation vanishes in an instant, replaced by a rush of eager excitement.{/i}"
                "{i}Before she can second-guess herself, Luna drop on her knees far too quickly, her body betraying just how badly she wants this.{/i}"

                scene la-56
                with dissolve
                l "I–I mean..."
                l "If it’s for the greater good..."
                l "Then I’ll... I’ll sacrifice myself."
                "{i}She meet the futa’s eyes as she says it, not even a little ashamed for being such easy...{/i}"

                scene la-57
                with dissolve
                fut "Hmm...such a good little girl you are..."
                "{i}Her voice is calm. Satisfied.{/i}"
                "{i}She already knows... this is her victory.{/i}"

                scene la-58
                with dissolve
                "{i}And the reward is kneeling right there before her...{/i}"
                "{i}Obedient, expectant, waiting quietly for her command, perfectly aware of who holds the reins now.{/i}"
                fut "Jeez... Look at this pretty face... On her knees."

                scene la-59
                with dissolve
                fut "Ready and waiting to take my cock..."
                fut "By the way how old are you?"
                l "18."

                scene la-60
                with dissolve
                fut "Ah yes..."
                fut "Barely legal...even better..."
                fut "But... Honestly..."

                scene la-61
                with dissolve
                fut "Even if you were a few months younger, I don't think I could have held back either."
                fut "You've clearly reached full maturity, what a beautiful plant you are!"
                
                scene la-62
                with dissolve
                l "(That’s ridiculous.)"
                l "(I shouldn’t care what she thinks.)"
                l "(But it still make me feel...{w=1} proud?)"

                scene la-57
                with dissolve
                fut "Now... I don’t want to seem like I’m rushing things."

                scene la-63
                with dissolve
                l "(Okay... I just need to get this over with quickly. A few minutes, and then I can get the hell out of—)"

                scene la-64
                with vpunch
                play sound "audio/clothesdrop.mp3" volume 5
                l "(...here.)"
                fut "But seeing you like this... it’s got me a little worked up."
                fut "I’m not sure I can stay patient much longer... unless you start making me feel good."

                scene la-65
                with dissolve
                l "(Shit, I think it’s gonna take a little more effort from my part...)"

                scene la-66
                with dissolve
                l "Okay... let’s get to {i}work{/i}."
                with hpunch
                fut "Wait a second."

                scene la-67
                with dissolve
                fut "Before we start, I want to take a picture of you… for my collection."
                l "W–What?! No way!"
                fut "Relax. It’s not like anyone will recognize you."

                scene la-68
                with dissolve
                fut "Your face will barely even be visible behind my huge cock!"
                fut "Beside, I don’t think you got the choice to decide, slut."

                $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
                play sound "audio/Camera flash sound effect.mp3"
                scene la-68 with flashbulb
                fut "Yeah... that’s a good one."
                l "You've got one of every girl you blackmail?"
                fut "No."
                fut "For every girl I fuck."
                fut "Maybe a little less of that grumpy look next time, but don’t worry, I’ll fix that soon enough."

                scene la-69
                with dissolve
                "{i}Right after the photo is taken, the futa rests her entire cock across Luna's face.{/i}"
                fut "You're making a perfect cockholder! Stay like that for a bit."
                "{i}She whispers slowly, dragging it out, obviously loving the dominant control she has.{/i}"
                fut "It feels heavy, right?"
                l "(She's right, I look like I've got a log on my head... It's hot as hell.)"

                scene la-70
                with dissolve
                fut "That’s the proper place of every good female... Under the cock of a powerful futa."
                fut "You look even better when you stop resisting... when you just {i}accept{/i} your place."

                scene la-71
                with dissolve
                fut "That’s it. Focus on me."
                l "..."
                l "(Damn... Those are the size of an apple.)"

                scene la-72
                with dissolve
                "{i}The shopkeeper doesn't fail to notice how much attention Luna pays to her balls.{/i}"
                fut "Feel them."
                fut "And not with your hands...Use your tongue."

                scene la-73
                with dissolve
                play sound "music/JustSuckingSounds.mp3" volume 3
                "{i}*lick* *lick*{/i}"
                fut "So?"
                fut "Do you like it?"
                l "Mmmh... it feels... so full..."
                fut "Yeah. No wonder."

                scene la-72
                with dissolve
                fut "That’s how futa balls supposed to feel...always full, always ready."
                fut "And you’ll help me with that."
                fut "Now don’t just sit there... keep going."

                image bg_daz = Movie(play="lickballs.webm", loop=True)
                label suckballs:
                    scene bg_daz
                    with dissolve
                    "{i}The older futa's balls are so heavy and massive that they barely move when Luna strongly licks them.{/i}"
                    fut "Ah...Shake that cream good."
                    jump suckballs_done
                
                label suckballs_done:
                scene la-74
                with dissolve
                l "(That smell... it’s kind of intoxicating…the smell of...sex.)"
                fut "Yeah, keep that up."

                scene la-75
                with dissolve
                fut "Ohh... you’ve got a surprisingly agile tongue. {i}*soft laugh*{/i}"
                fut "If only people could see you right now..."
                fut "Best damn two-scoop treat you’ll ever have."

                scene la-76
                with dissolve
                stop sound
                "{i}Luna pauses for a second, glancing up as if to check the result of her efforts.{/i}"
                fut "Don’t get cocky just yet."

                scene la-82
                with vpunch
                l "UGH...!"
                fut "Give my balls a closer look, okay ?"

                scene la-83
                with dissolve
                l "(What...is...this smell...)"
                l "Ugh...aah..."
                l "(It’s hot...and smelly...it’s driving me crazy...)"

                scene la-85
                with dissolve
                fut "(Hehe, she’s getting excited just by smelling it.)"

                scene la-84
                with dissolve
                fut "How about that? It’s thrilling to bury your face in my balls isn’t it?"
                l "Mmm..."
                l "(Big and weighty...)"
                l "(This is where...that futa sperm is made...)"
                l "(An intense dick smell from the sweaty base...It has a really...sexy tasty smell...)"
                l "(It makes me want to touch myself...)"

                scene la-85
                with dissolve
                fut "You’re so enraptured by it, huh?"
                fut "You reaaally love it, don’t you? You cute thing."

                scene la-86
                with dissolve
                fut "Lovingly sucking on my futa balls."
                fut "Don’t try to impress me... it won’t fit in your mouth, trust me."
                fut "I’ve tried with other sluts before..."
                l "(You shouldn’t have said that.)"
                l "(Now I have to prove you wrong.)"

                scene la-87
                with dissolve
                "{i}Taking it slowly, Luna gradually manages to fit the two massive balls into her mouth, pushing them all the way to the back of her throat...{/i}"
                "{i}Right to the point where her gag reflex kicks in, tears already starting to roll down her cheeks.{/i}"

                scene la-89
                with hpunch
                fut "What the h-hell... h-how?!"

                scene la-88
                with dissolve
                l "(Don’t try me.)"
                l "(I’m not like the others.)"

                scene la-76
                play sound "audio/mouthpop.mp3" volume 5
                with dissolve
                "{i}Luna releases the balls from her mouth with a wet popping sound, which is immediately followed by a pleased laugh from the futa looming above her.{/i}"
                fut "That’s a good start... but I want to see what you can really do."

                scene la-77
                with dissolve
                fut "Go ahead. You can proceed."
                "{i}Despite the commanding tone, a hint of sincere admiration emanated from her words.{/i}"
                fut "And I don’t want any teeth on it."
                fut "Mouth open wide."

                scene la-78
                with dissolve
                fut "Oh! Oh...O-Oh!"
                fut "Hmmm... Sweet lips."

                scene la-79
                with dissolve
                play sound "music/JustSuckingSounds.mp3" volume 3
                fut "What a nice piece you are... it’s getting hard to control myself."
                fut "I could just devour you in one bite."
                fut "I should probably stop by the church later... light a candle or two."

                scene la-80
                with dissolve
                fut "And thank the Futanari Goddess...for blessing me with such an incredible gift."
                "{i}Luna tried to play the proud girl, but as soon as the tip of the cock entered her mouth, she quickly flicked her tongue to begin the stimulation.{/i}"
                "{i}It seems that unconsciously, her body responds on its own, like a muscle reflex triggered by the simple contact of a cock.{/i}"

                scene la-81
                with dissolve
                "{i}Has she become a living sex toy destined for the simple pleasure of the futanari?{/i}"
                fut "Fuuck... where the hell did I just put my cock into..."
                fut "You’ve definitely done this before... you clearly know how to please us."

                scene la-57
                with dissolve
                fut "You’ve got no self-respect, do you?"

                scene la-90
                with dissolve
                fut "Sucking an older futa’s dick on a seedy street..."
                fut "On your knees in the dirtiest place, playing with your tongue like the most skilled whore."
                fut "While your parents are probably working their butts off to secure your future... you're here... at my feet."
                fut "Did you really do that to help that kid? Really?"

                scene la-91
                with dissolve
                $ renpy.pause(delay=1.5, hard=False)

                scene la-92
                with dissolve
                l "Mm..."

                scene la-94
                with dissolve
                fut "Because I think that if you’re there, on your knees on the dirty ground..."

                scene la-81
                with dissolve
                fut "Sucking my cock with such enthusiasm, giving me those little cocky glances that turn me on so much..."

                scene la-92
                with dissolve
                fut "Yeah, I think that if you’re there... It’s because you’re getting a hell of a kick out of it."

                scene la-91
                with dissolve
                $ renpy.pause(delay=1.5, hard=False)

                scene la-90
                with dissolve
                l "(It’s true.)"

                scene la-91
                with dissolve
                l "(This feeling of obedience is so addictive.)"

                scene la-92
                with dissolve
                l "(The deeper it goes, the more exciting it gets.)"

                scene la-93
                with dissolve
                fut "I can’t believe I’m getting a blowjob in an alley from a goddess like you."
                fut "While people are walking by just a few feet away from us right now..."
                fut "Hmm... it turns me on so much. It’s so exciting..."

                scene la-95
                with dissolve
                fut "But you know what would be even better?"
                l "Hmmm?"

                scene la-96
                fut "If they caught us."

                scene la-97
                with vpunch
                stop sound
                l "What the fuck—NO!!!"
                fut "Aww, come on... don’t tell me you’re shy now."

                scene la-79
                with dissolve
                fut "Then kiss it... like you’re in love with it."

                scene la-97
                with dissolve
                l "Fuck you."
                l "I’m not doing that."
                fut "Hm. Alright then."

                scene la-98
                fut "HEY EVERYB—"
                with vpunch
                l "OH MY GOD—SHUT UP!!!!"

                scene la-102
                with dissolve
                l "You’re the worst! Seriously."
                fut "So? Are you going to do it... or should I finish my sentence?"
                l "OKAY FINE!!! JESUS!!!"

                scene la-99
                with dissolve
                play sound "audio/lewd/kissing.mp3" volume 3
                l "Mwah..."
                fut "...That’s it?"
                fut "I said like you’re in love... not like your grandma pecking you on Christmas Eve."
                fut "Or is that really all you’ve got?"
                fut "Come on... you can do better than that."
                fut "Or do you need me to show you how?"

                scene la-100
                with dissolve
                play sound "music/JustSuckingSounds.mp3" volume 3
                "{i}The tone is clearly judgmental.{/i}"

                image bg_daz9 = Movie(play="0008.webm", loop=True)
                label anim1:
                    scene bg_daz9
                    with dissolve
                    "{i}Luna stiffens at that, then tries again, this time with more intent, more effort.{/i}"
                    fut "Hm... there it is."
                    fut "Pass your tongue all around it."
                    jump anim1_done

                label anim1_done:

                scene la-101
                with dissolve
                "{i}She’s now litterally french kissing the huge futanari cock in front of her, playing with her tongue and making small pleasure noises.{/i}"
                "{i}The futa watches closely.{/i}"
                fut "See?"
                stop sound
                fut "You {i}can{/i} do better..."

                scene la-103
                with dissolve
                $ renpy.pause(delay=1.2, hard=False)

                scene la-104
                play sound "audio/lewd/sex/fleshimpact1.mp3" volume 3
                with dissolve
                fut "When you actually try..."

                scene la-103
                with dissolve
                "{i}Once Luna is done, she takes her cock and starts tapping the girl’s face with it—{/i}"

                scene la-104
                play sound "audio/lewd/sex/fleshimpact1.mp3" volume 3
                with dissolve
                "{i}...a reward for a job well done in complete submission.{/i}"

                scene la-103
                with dissolve
                fut "Yes... that’s such a good pet."

                scene la-104
                play sound "audio/lewd/sex/fleshimpact3.mp3" volume 3
                with dissolve
                fut "I've got a big bone as a reward for a good pup like you. Do you want it?"

                scene la-103
                with dissolve
                l "Y-Yes!"
                fut "Good girl."

                scene la-104
                play sound "audio/lewd/sex/fleshimpact1.mp3" volume 3
                with dissolve
                fut "Don’t forget, we made a deal."

                scene la-105
                with dissolve
                fut "Now you’re my property."
                fut "I can do whatever I want, and you have to obey me."

                scene la-106
                play sound "audio/lewd/sex/fleshimpact1.mp3" volume 3
                with dissolve
                fut "Say it again."
                fut "Say that you’re my personal little slut."

                scene la-105
                with dissolve
                l "(Oh fuck...)"
                l "I’m your little slut, ma’am."

                scene la-106
                play sound "audio/lewd/sex/fleshimpact2.mp3" volume 3
                with hpunch
                fut "{i}*Moans softly*{/i} Yes... that’s right."
                fut "You’re mine."
                "{i}The futa’s grip tightens slightly, clearly more aroused by Luna’s obedience; the next slap lands a little harder than the others.{/i}"

                scene la-107
                with dissolve
                fut "Now, you gonna suck me real good and make me cum."
                fut "I’m not asking for much, am I? It’s a generous offer."
                "{i}A pause.{/i}"
                fut "Answer me."
                l "Y-Yes... you’re very generous!"

                scene la-114
                with dissolve
                "{i}She leans in slightly.{/i}"
                fut "Louder."
                fut "I want to hear you mean it."

                scene la-115
                with dissolve
                l "Y-Yes! You’re very generous!"
                fut "That’s better."
                "{i}A slow, satisfied smile appear on her face.{/i}"
                fut "I know."

                scene la-114
                with dissolve
                fut "I have many good qualities."

                scene la-101
                with dissolve
                play sound "music/JustSuckingSounds.mp3" volume 3
                fut "Show me yours."

                scene la-108
                with dissolve
                $ renpy.pause(delay=1.2, hard=False)

                scene la-109
                with dissolve
                $ renpy.pause(delay=1, hard=False)

                scene la-110
                with dissolve
                l "(I can feel every vein of this big cock...)"

                scene la-109
                with dissolve
                "{i}It slide between her lips and profaning her mouth, pre-cum coating Luna’s tongue with every back-and-forth movement.{/i}"

                scene la-108
                with dissolve
                fut "F-fuck... such a professional cocksucker."

                scene la-109
                with dissolve
                $ renpy.pause(delay=1.2, hard=False)

                scene la-110
                with dissolve
                $ renpy.pause(delay=1, hard=False)

                scene la-109
                with dissolve
                l "(I want to feel her cum slide in my throat...)"

                scene la-113
                with dissolve
                "{i}Luna’s fingers tighten a bit around the futa’s legs, her breathing getting uneven as she tries to keep a steady rhythm.{/i}"

                scene la-108
                with dissolve
                l "(Even if this futa is a piece of shit... I just want to worship her cock.)"

                scene la-109
                with dissolve
                fut "F-fuck...! {i}*moan*{/i}"

                scene la-110
                with dissolve
                $ renpy.pause(delay=1.2, hard=False)

                scene la-109
                with dissolve
                $ renpy.pause(delay=1, hard=False)

                scene la-108
                with dissolve
                fut "You really do want me to pop in that mouth, don’t you?"

                scene la-109
                with dissolve
                "{i}Her voice is at the peak of arousal.{/i}"

                scene la-111
                with dissolve
                $ renpy.pause(delay=1.2, hard=False)

                scene la-112
                with dissolve
                "{i}Viciously, the futa begins hitting her more and more vigorously, testing the limits of her throat.{/i}"

                scene la-111
                with dissolve
                $ renpy.pause(delay=0.5, hard=False)

                scene la-112
                with dissolve
                $ renpy.pause(delay=0.5, hard=False)

                scene la-111
                with dissolve
                $ renpy.pause(delay=0.5, hard=False)

                scene la-112
                with dissolve
                "{i}Her thrusts are now harder, faster, the fat head of her massive dick touching the back of her mouth every time.{/i}"

                scene la-111
                with dissolve
                l "(She’s clearly expecting something... and I think I know what it is...)"
                "{i}Luna close her eyes, trying to relax to prepare herself.{/i}"

                scene la-116
                with dissolve
                "{i}Then she start taking her cock deeper.{/i}"
                "{i}Thanks to the warm-up, the cock slides in, stretching her throat, with little resistance.{/i}"
                fut "Oh goddess!!"

                scene la-117
                play sound "audio/lewd/gag01.ogg"
                with dissolve
                fut "Ah fuck...yes... I knew you could take the hint."
                fut "Look at that... {i}*chuckle*{/i}"
                fut "Cock fully engaged... chin pressed right up against my balls..."
                fut "Can you feel them twitch?"
                fut "Second by second, they’re getting heavier... fuller..."

                scene la-118
                with dissolve
                "{i}She speak in a low, pleased voice.{/i}"
                fut "You did that."
                fut "Such a good job you’re doing right now..."

                scene la-119
                with dissolve
                "{i}Her cock is leaking heavily, precum mixing with Luna’s saliva.{/i}"
                "{i}The thick, viscous fluid slides down her throat, easing the way as it goes, allowing the futa’s cock to sink in even deeper.{/i}"

                scene la-120
                with dissolve
                "{i}The excess spills from her lips, running down her chin and over her chest...{/i}"
                "{i}It's brushing against her nipple and sending a sharper jolt of arousal through her body.{/i}"
                fut "I’ve remade a lot of slutty throats into willing fuckholes..."
                fut "But you..."

                scene la-121
                with dissolve
                fut "Oh, you... you’re already a completely broken bitch."
                l " (Ah... this feeling... yes—YESS!!)"

                scene la-122
                fut "Wait... why is your throat tightening like that?!"

                $ flashbulb = Fade(0.2, 0.0, 0.4, color="#fff")
                scene la-121 with flashbulb
                $ renpy.pause(delay=0.5, hard=False)

                $ flashbulb = Fade(0.2, 0.0, 0.4, color="#fff")
                scene la-121 with flashbulb
                $ renpy.pause(delay=0.5, hard=False)

                $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
                scene la-121 with flashbulb
                l "Holy...f-fuck!"
                "{i}Those rough thrusts drive Luna over the edge.{/i}"
                fut "You’re crushing my dick!!"

                $ flashbulb = Fade(0.2, 0.0, 0.4, color="#fff")
                scene la-123 with flashbulb
                play sound "audio/water-2-44681.mp3" volume 5
                $ renpy.pause(delay=1, hard=False)

                $ flashbulb = Fade(0.2, 0.0, 0.4, color="#fff")
                scene la-123 with flashbulb
                play sound "audio/water-2-44681.mp3" volume 5
                $ renpy.pause(delay=1, hard=False)

                $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
                scene la-123 with flashbulb
                play sound "audio/water-2-44681.mp3" volume 5
                "{i}The effects of Luna’s orgasm are made clear by the sound of her fluids hitting the floor with force, once, twice, three times...{/i}"
                "{i}Then, the powerful orgasm finally comes to an end, clouding Luna’s mind even further in a fog of pure ecstasy.{/i}"

                scene la-124
                with dissolve
                "{i}A small stream now slowly flows between her legs... creating a scene of pure lust.{/i}"
                fut "This water on the floor..."
                fut "Did... you..."
                fut "Did you come from that?!"
                with vpunch
                fut "Y-You actually came from having your throat fucked?!!"

                scene la-125
                with dissolve
                "{i}Luna looks up at her with a slightly ashamed, puppy-dog expression.{/i}"
                "{i}A slow, genuine impressed grin spreads across the futa’s face.{/i}"
                fut "Such a natural."

                scene la-126
                with dissolve
                fut "You know what we say among futanari about good blowjobs?"

                scene la-125
                with dissolve
                l "Mmf... what?"

                scene la-126
                with dissolve
                fut "Good girls deepthroat on their own."
                fut "You know what?"

                scene la-111
                with dissolve
                $ renpy.pause(delay=1, hard=False)

                scene la-112
                with dissolve
                $ renpy.pause(delay=1, hard=False)

                scene la-111
                with dissolve
                "{i}She pauses, then starts thrusting again, short, energetic movements.{/i}"

                scene la-111
                with dissolve
                $ renpy.pause(delay=0.5, hard=False)

                scene la-112
                with dissolve
                $ renpy.pause(delay=0.5, hard=False)

                scene la-111
                with dissolve
                $ renpy.pause(delay=0.5, hard=False)

                scene la-112
                with dissolve
                $ renpy.pause(delay=0.5, hard=False)

                scene la-127
                with dissolve
                fut "I’m going—ahhh... to cum too!"

                $ flashbulb = Fade(0.2, 0.0, 0.4, color="#fff")
                scene la-128 with flashbulb
                play sound "audio/lewd/moan1.mp3" volume 1
                $ renpy.pause(delay=0.5, hard=False)

                $ flashbulb = Fade(0.2, 0.0, 0.4, color="#fff")
                scene la-128 with flashbulb
                $ renpy.pause(delay=0.5, hard=False)

                $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
                scene la-128 with flashbulb
                "{i}Even though she was expecting it, Luna is still taken off guard by the force with which the futanari MILF ejaculates into her mouth.{/i}"
                
                $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
                scene la-129 with flashbulb
                play sound "audio/splattt-6295.mp3" volume 2
                "{i}It hits the back of her throat with such intensity that her gag reflex kicks in, keeping her from choking on the futanari’s thick semen.{/i}"
                fut "No, don’t close your eyes! Look at me!"

                $ flashbulb = Fade(0.2, 0.0, 0.8, color="#fff")
                scene la-130 with flashbulb
                play sound "audio/grunt01.ogg"
                fut "Yes... look me in the eyes when I—ahh... when I completely fill your mouth."

                scene la-131
                with dissolve
                $ renpy.pause(delay=0.5, hard=False)

                scene la-132
                with dissolve
                $ renpy.pause(delay=0.5, hard=False)

                scene la-131
                with dissolve
                $ renpy.pause(delay=0.5, hard=False)

                scene la-132
                with dissolve
                $ renpy.pause(delay=0.5, hard=False)

                scene la-131
                with dissolve
                "{i}The futa’s balls bounce up and down, releasing wave after wave with every contraction.{/i}"

                scene la-132
                with dissolve
                $ renpy.pause(delay=1, hard=False)

                scene la-131
                with dissolve
                $ renpy.pause(delay=0.5, hard=False)

                scene la-133
                with dissolve
                l "(It feels so hot in my mouth!)"
                "{i}It’s simply too much for her to handle; her cheeks tense as she struggles to keep it all in.{/i}"

                scene la-134
                with dissolve
                "{i}The creamy treat starts to drip along her chin, and she quickly tightens her grip, trying desperately to stop it from spilling out.{/i}"

                scene la-135
                with dissolve
                "{i}The futa lets out a satisfied chuckle, watching her closely.{/i}"
                fut "Careful... don’t waste my precious juice."

                scene la-137
                with dissolve
                "{i}Seeing that the futa’s orgasm is starting to fade, Luna begins to frantically suck on the tip.{/i}"

                image my_loop50:
                    "la-136" with dissolve
                    pause 1
                    "la-137" with dissolve
                    pause 1
                    repeat

                label myscene50:
                    show my_loop50 at center
                    with dissolve
                    "{i}She puts her whole heart into it, like a newborn feeding on its mother's milk.{/i}"
                    hide my_loop50
                
                scene la-127
                with vpunch
                fut "Wait—it’s sensitive... oooh shit, this is so FUCKING good!"
                fut "Keep doing that!"

                image my_loop51:
                    "la-136" with dissolve
                    pause 1
                    "la-137" with dissolve
                    pause 1
                    repeat

                label myscene51:
                    show my_loop51 at center
                    with dissolve
                    "{i}By doing this, she manages to prolonge the futa’s orgasm, drawing out even more from her.{/i}"
                    "{i}Until the last fucking drop of cum left has been extracted from this massive, veiny, futanari cock.{/i}"
                    fut "You’re truly taking e-everything from me!! You greedy little slut!"
                    hide my_loop51
                
                scene la-138
                with fade
                fut "Ah... ah... shit, you really wore me out, you know."
                fut "But you know what else good girls do?"

                scene la-139
                fut "They swallow it all."

                scene la-140
                with dissolve
                l "..."
                fut "Haha, you look like a cute little hamster."
                fut "What, are you stocking up for winter? You dirty little slut."

                scene la-141
                with dissolve
                l "(Well... looks like someone’s about to get exactly what she wants...)"

                scene la-142
                with vpunch
                play sound "audio/gulp.mp3" volume 3
                fut "{size=20}Oh... fuck, she’s starting to s-swallow...{/size}"
                fut "Keep looking at me... don’t you dare look away."

                scene la-143
                with dissolve
                fut "And swallow it. All of it."

                scene la-142
                with dissolve
                play sound "audio/gulp.mp3" volume 3
                "{i}Keeping her gaze locked on the futa’s eyes, she keep swallowing.{/i}"

                scene la-144
                with dissolve
                play sound "audio/gulp.mp3" volume 3
                "{i}The sound of each gulp echoes in the narrow alley.{/i}"
                "{i}It takes real effort, given the impressive amount filling her mouth.{/i}"

                scene la-143
                with dissolve
                "{i}The MILF watches with passion, her smile slowly widening with every swallow.{/i}"
                fut "That’s it... just like that."

                scene la-145
                with fade
                play sound "audio/lewd/sex/sigh_mid_005.ogg" volume 2
                fut "Ah!"
                fut "Look at you... doing exactly what you’re told."

                scene la-146
                with dissolve
                l "(Strong flavor and thick... my favorite.)"
                l "(Damn... this cum is so sweet, it actually tastes good... like candy.)"
                fut "Oh? Was that a smile I just caught on those luscious lips?"
                fut "You like the taste of my sperm... don’t you?"

                scene la-135
                with dissolve
                "{i}A smug grin spreads across her face.{/i}"
                fut "I eat a lot of fruit... not just because it’s my biggest sweet sin."

                scene la-147
                with dissolve
                fut "...But also because it makes my seed taste irresistible."

                scene la-148
                with dissolve
                l "{i}*pent*{/i} Ah...Ah..."
                fut "And seeing that look of surprise and delight on every girl who tastes it for the first time..."
                fut "...that’s what gives me that euphoric feeling of domination."
                "{i}She uses her fingers to scoop the sperm onto Luna's chin and feed it directly into the girl's mouth.{/i}"
                "{i}Luna goes along with it...glad to be able to enjoy a little more of the delicious mixture.{/i}"
                fut "Here...nutrition is very important for a growing young girl."

                scene la-149
                with fade
                play sound "audio/land2-43790.mp3" volume 3
                fut "Damn, you’re a fucking mess!"
                l "Ah..."

                scene la-150
                with dissolve
                fut "Well, the deal was more than honored!"
                fut "I guess you can go—"
                
                scene la-151
                with dissolve
                "{i}Luna suddenly starts crawling toward the futanari MILF on all fours, completely cock-drunk.{/i}"
                fut "Oh...?"
                fut "...Look at you."
                fut "Crawling over here all on your own."
                fut "What is it?"
                fut "You want some more?"

                scene la-152
                with dissolve
                fut "You know what... fuck it."
                fut "I can’t leave a desperate puppy like you in that kind of distress..."
                "{i}She starts to stroke her cock, which is already beginning to harden dangerously under the soft red fabric of her pants.{/i}"
                fut "I think I’m just gonna take you right here—"

                scene la-153
                stop music
                with hpunch
                play sound "audio/record_scratch.mp3"
                "???" "EXCUSE ME!!! I WOULD LIKE TO BUY SOME FRUIT, PLEASE!!!"

                scene la-154
                play music "music/VN soundtrack/deadly_roulette.mp3" fadein 1
                fut "...You’ve got to be kidding me."
                fut "Fuck..."

                scene la-151
                with dissolve
                fut "Sorry love, but business is business."
                fut "You more than respected your part of the deal."

                scene la-155
                with dissolve
                "{i}She glance back one last time before leaving the alley.{/i}"
                fut "Come see me if you need any fruit or vegetables in the future."
                fut "I’ll give you a {i}very{/i} good price on the cucumbers..."

                scene la-156
                with dissolve
                "{i}*door closing*{/i}"
                l "..."
                l "Phew, that was intense."

                scene la-157
                with dissolve
                l "I’ve got a lot of mixed feelings right now...but the important thing was saving the little girl... right?"
                l "Yes... I—I did a good thing..."
                stop music fadeout 2

                jump choice33_done
            
            label choice33_done:

            jump choice30_done
        
        label choice30_done:

        jump choice29_done
    
    label choice29_done:
    
    #SALLE DES PROFS

    scene tr1
    with fadehold
    play music "music/lets-fly-away.mp3" 
    queue music "music/One Cool minute.mp3" fadein 1
    "{color=#0fca18}{font=font/DS-DIGII.TTF}Flagstaff High School - teachers' rooms{/font}{/color}"

    scene tr2
    with dissolve
    e "So, how’s Sandy doing?"

    scene tr3
    with dissolve
    "Robert" "Good, good."
    "Robert" "Our wedding anniversary’s next week, seventeen beautiful years."

    scene tr4
    with dissolve
    e "That’s lovely, congratulation!"

    scene tr5
    with dissolve
    "Robert" "I just don’t know what to get her..."

    scene tr6
    with dissolve
    e "Well, the traditional gift for seventeen years is... furniture."
    "Robert" "Oh no."
    e "So? Any ideas?"

    scene tr7
    with dissolve
    "robert" "...Is a coffin considered furniture?"

    scene tr8
    with vpunch
    e "For Sandy?!"

    scene tr9
    with dissolve
    "Robert" "For my mother-in-law, of course."
    e "Ha! You’re terrible."
    "Robert" "No, I’m practical, Emma."

    scene tr6
    with dissolve
    e "How about an armoire?"
    "Robert" "Don’t think she’d fit in one of those."

    scene tr10
    with dissolve
    e "Ha-Ha-Ha!"
    "Robert" "Break’s over. Time to get back to those sweet, angelic..."

    scene tr11
    with dissolve
    "Robert" "... stupid, annoying brats."
    e "Good luck!"

    scene tr12
    with dissolve
    ar "Afternoon, Robert. Enjoy your break?"
    "Robert" "Hello, Mrs. Rodriguez."
    "Robert" "Never long enough. The break I’m waiting for is my retirement."

    scene tr13
    with dissolve
    "{i}Arianna nods politely to Emma — their greetings are curt and formal; the air between them is frosty.{/i}"
    e "Arianna."

    scene tr14
    with dissolve
    ar "Emma."
    e "Love the new hair."
    ar "Thank you."

    scene tr15
    with dissolve
    ar "So... what were you two talking about?"
    ar "Does Robert still hate teenagers as much as ever?"

    scene tr16
    with dissolve
    e "Yes, I’ve always wondered why he’s doing that job."

    scene tr17
    with dissolve
    ar "He’s exaggerating."
    ar "Some of them might actually turn out to have promising potential."
    ar "Speaking of which... how is our new recruit settling in? Miss Luna Scott."

    scene tr18
    with dissolve
    e "(Shit... That bitch already has her eye on her...)"

    if choix4 == 1:
            scene tr19
            with dissolve
            $ renpy.notify ("🦋🦋🦋")
            ar "Our admission interview was... very interesting."
            scene tr20
            with dissolve
            ar "This girl already has a big mouth... and expert oratory skills for her age."
            scene tr21
            with dissolve
            e "(What was that insinuation? Don't tell me something has already happened between those two... )"
        
    else:
        ar "Well..."
    
    scene tr19
    with dissolve
    ar "Don’t be too hard on her... I like this one."

    scene tr22
    with dissolve
    e "I like her too. I can already tell she has {i}above-average{/i} abilities."
    e "I truly believe that this brillant young girl is gifted."

    scene tr23
    with dissolve
    ar "(That bitch already has her eye on her... )"

    scene tr24
    with dissolve
    "{i}The break room suddenly feels like a battlefield, where two Futanari alphas are quietly testing the other’s resolve over the same prize.{/i}"

    scene tr25
    play sound "audio/suspens/impact-406635.mp3"
    $ renpy.pause(delay=1.5, hard=False)

    scene tr26
    play sound "audio/suspens/impact-406635.mp3"
    $ renpy.pause(delay=1.5, hard=False)

    scene tr27
    with dissolve
    ar "I’m glad to hear you think highly of her."
    ar "She’ll go far with the right... guidance."

    scene tr28
    with dissolve
    e "Guidance is important, indeed."
    e "But of course, finding the right kind of mentor is even more crucial."

    scene tr29
    with dissolve
    ar "Naturally."
    ar "And I make it a point to... {i}personally{/i} oversee the students I believe in."

    scene tr30
    with dissolve
    e "I’m sure Luna will benefit from a variety of influences."

    scene tr31
    with dissolve
    ar "{i}*tilts head*{/i} Provided by the right person... Who know what she's doing."

    scene tr32
    with vpunch
    "Robert" "Hey, I forgot my coffee! Can’t go back without it..."

    scene tr33
    with dissolve
    "Robert" "(Damn.)"

    scene tr34
    with dissolve
    "Robert" "...I feel like I just walked into a storm cloud."

    scene tr35
    with dissolve
    e "Just a light breeze."

    scene tr36
    with dissolve
    ar "Oh, nothing at all."
    ar "We were just discussing teaching methods."

    scene tr37
    with dissolve
    ar "Yes... our {i}different{/i} teaching methods."

    scene tr38
    with dissolve
    "Robert" "That’s great!"
    "Robert" "(Let’s get the fuck out of here.)"
    stop music fadeout 2

    #PHARMACIE

    scene pharma1
    with fadehold
    play music "music/crowd_talking.mp3"
    $ renpy.pause(delay=3, hard=False)

    scene pharma2
    with dissolve
    l "I should find a pharmacy here."

    scene pharma3
    with dissolve
    l "Bingo!"
    stop music fadeout 1

    scene pharma4
    with fade
    play sound "audio/door-store-entrance-bell-188054.mp3"
    l "Where’s the contraceptive section...?"

    scene pharma5
    with dissolve
    l "Ah, there it is!"

    scene pharma6
    with dissolve
    l "Hmm... I don’t get it. There are different types... “F/F”, “M/F”..."

    scene pharma7
    with dissolve
    l "What the hell does that mean?"

    $ slowdissolve = Dissolve(2.5)
    play music "music/VN soundtrack/shop_bop.mp3" fadein 1
    scene pharma8 with slowdissolve
    "Old Lady" "I’m really bloated! I’m sure it’s the medication you gave me!"
    "Old Lady" "It’s very uncomfortable! What can we do about it?"

    scene pharma9
    with dissolve
    ph "{i}*muttering*{/i} {size=21}Well... just fart a little, it’ll do you good...{/size}"

    scene pharma10
    with dissolve
    "old Lady" "Pardon? I didn’t hear that?"
    "Old Lady" "I'm old in case you haven't noticed, my ears aren't what they used to be."

    scene pharma11
    with dissolve
    ph "Sorry? Could you repeat that? I didn’t quite catch what you said."

    scene pharma13
    with dissolve
    "Old Lady" "Well, thanks to your prescription, I’m constipated! I haven’t been able to... today I just—"

    scene pharma12
    ph "Hold on, let me see what I can do for you, Mrs. Roberts. I’ll take a look."

    scene pharma14
    with dissolve
    ph "{i}*Sigh*{/i} {size=21}Phew...{/size}"

    scene pharma15
    with dissolve
    ph "{size=21}I should be in a lab pushing human progress forward, not stuck here serving grumpy old ladies.{/size}"

    scene pharma16
    with dissolve
    $ renpy.pause(delay=2, hard=False)

    scene pharma20
    with dissolve
    ph "Eeny, meeny, miny, moe..."

    scene pharma17
    with vpunch
    ph "Here you go, Mrs. Roberts. This can’t hurt!"

    scene pharma18
    with dissolve
    ph "Oh?"

    scene pharma19
    with dissolve
    ph "..."

    scene pharma21
    with dissolve
    ph "Now if you’ll excuse me, another customer needs my attention."

    scene pharma22
    with dissolve
    "Old Lady" "{size=23}Why did she give me condoms?{/size}"

    scene pharma23
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    $ slowdissolve = Dissolve(2.0)
    scene pharma24 with slowdissolve
    ph "Hello, young lady! Can I help you with something?"

    scene pharma25
    with dissolve
    l "Oh, hi!"
    l "Yes—I'm looking for birth control pills, but... I’m kind of lost with the labels here."
    l "What do these mean? “F/F” and “M/F”? I’ve never seen that before."

    scene pharma26
    with dissolve
    ph "Ah yes, it’s a common question."
    ph "“F/F” stands for Futa on Female, and “M/F” means Male on Female."

    scene pharma27
    with dissolve
    l "Wait... what?"

    scene pharma28
    with dissolve
    ph "I know, it throws people off."
    ph "The “F/F” pills are part of a new line we had to develop."
    ph "Turns out, a lot of women were getting pregnant even while taking the standard pills."
    l "Seriously? Were the pills defective?"
    ph "No, not defective."
    ph "Every single case involved sex with futanari partners."

    scene pharma29
    with dissolve
    ph "Our... reproductive strength has increased significantly in recent years."
    ph "Our sperm has become, well, more concentrated. Stronger. More resilient."
    l "That’s... oddly specific science."

    scene pharma30
    with dissolve
    ph "So, to adapt, pharmaceutical labs created an advanced formula, stronger hormones, more targeted mechanisms."
    ph "That’s what the “F/F” pills are for."
    ph "More effective in those... unique cases."

    scene pharma31
    with dissolve
    ph "So... do you need the M/F or the F/F formula?"

    scene pharma32
    with dissolve
    stop music fadeout 1
    l "..."

    scene pharma33
    play music "music/VN soundtrack/the_thing_is.mp3" fadein 1
    queue music "music/VN soundtrack/shop_bop.mp3" fadein 1
    queue music "music/Rest.mp3" fadein 1
    with dissolve
    l "{size=22}Um... F/F.{/size}"

    scene pharma34
    with dissolve
    "{i}The pharmacist watches her for a second with a wry, playful smile.{/i}"
    ph "Ah... I see."

    scene pharma35
    with dissolve
    ph "Alright then, follow me to the counter."

    scene pharma36
    with fade
    l "How much do I owe you?"

    scene pharma37
    with dissolve
    ph "How old are you?"

    scene pharma38
    with dissolve
    l "Eighteen. Why?"

    scene pharma39
    with dissolve
    ph "Then it’s free."
    l "Seriously?"

    scene pharma40
    with dissolve
    ph "Yep."
    ph "The city of Flagstaff has a policy, free contraception for anyone under twenty."
    ph "Too many unplanned pregnancies, too many young single moms..."
    ph "They finally did something about it."

    scene pharma41
    with dissolve
    l "Well, shoutout to the single moms who got me free pills!"

    scene pharma42
    with dissolve
    l "...Wow, that’s a terrible thing to say, isn’t it?"
    ph "{i}*laugh*{/i} A little."
    ph "But I’ll let it slide, since you said it with such charm."

    scene pharma43
    with dissolve
    "{i}Luna starts to turn away, box in hand... then hesitates and looks back at the pharmacist.{/i}"

    scene pharma44
    with dissolve
    l "Ahem... About what you said earlier... about the futa... and their sperm getting stronger..."
    l "Do you... think they might also, I don’t know... give off pheromones or something?"

    scene pharma45
    with dissolve
    l "It’s just that... I can’t seem to resist them. Like..."
    l "As if someone else were deciding my choices for me."
    l "Ugh, forget it, that sounds ridiculous."

    scene pharma46
    with dissolve
    ph "It’s not ridiculous."
    ph "Actually... it’s very real."

    scene pharma47
    with dissolve
    l "Wait—what? Seriously?"

    scene pharma46
    with dissolve
    ph "{i}*nod*{/i} Yes."
    ph "Though it's not fully understood yet, some futa individuals do produce pheromones that affect certain women on a subconscious level."

    scene pharma48
    with dissolve
    ph "Not all women react to them... but for those who do, well—"
    ph "It can be quite intense."

    scene pharma49
    with dissolve
    ph "The theory goes that futanari evolved to ensure strong, dominant offspring."
    ph "So over time, their pheromones adapted to target specific kinds of women..."
    ph "The kind who are biologically ideal for reproduction."

    scene pharma50
    with dissolve
    l "And... how do they know?"
    l "Like, how would a futa know which woman is... uh... interesting to... breed?"
    "{i}She knew the answer... But she couldn’t stop to ask the question...{/i}"

    scene pharma51
    with dissolve
    ph "Well... You know."
    ph "The classic signs of high fertility."

    scene pharma52
    with dissolve
    ph "Wide hips, for easier childbearing."

    scene pharma53
    with dissolve
    ph "Full breasts, to nourish strong babies..."

    scene pharma54
    with dissolve
    ph "And a big ass for... Well... You know why."

    scene pharma55
    with dissolve
    ph "{i}Her eyes flick briefly to Luna’s body.{/i}"
    ph "It’s primitive, sure... but logical."

    scene pharma56
    with dissolve
    ph "They don’t {i}know{/i} exactly."
    ph "It’s not conscious. It’s instinct, their body reacts."
    ph "And if the woman responds to the pheromones..."
    ph "That’s usually a pretty good sign."

    scene pharma57
    with dissolve
    ph "Honestly, I’m not surprised you’re sensitive to it."
    ph "I hope I’m not being inappropriate, but..."
    ph "You’re... {i}quite{/i} breedable."
    l "Ahem...Thanks?"

    scene pharma58
    with dissolve
    ph "My personal theory?"
    ph "Some of those girls—receptive types—they emit pheromones too."
    l "Really?"
    ph "Yes, to attract dominant futanari."
    stop music fadeout 1
    ph "To be chosen... instinctively."

    scene pharma59
    with dissolve
    play music "music/Once more with you.mp3" fadein 1
    "{i}She leans slightly over the counter.{/i}"
    ph "Hey..."
    ph "Can you feel mine right now?"

    scene pharma60
    with dissolve
    ph "Is your heart pounding so loud it echoes in your head like a drum?"

    scene pharma61
    with dissolve
    ph "Does it feel like there’s a heat rising from your bones, setting fire to every inch of your skin?"
    l "I... I don’t know."
    l "Maybe a little? Something like that, yeah..."
    stop music

    scene pharma62
    with hpunch
    play sound "audio/record_scratch.mp3" volume 3
    ph "A receptive one!"
    ph "This is perfect for my research!"

    scene pharma63
    with dissolve
    play music "music/VN soundtrack/shop_bop.mp3" fadein 1
    l "Wait—what research?!"
    l "I thought you were a pharmacist, not... Frankenstein!"

    scene pharma64
    with dissolve
    ph "Relax! I’m not strapping you to a lab table."

    scene pharma65
    with dissolve
    ph "But think about it—what if I could unlock the truth about my own kind?"
    ph "Find the chemical root of these instincts... This uncontrollable drive to breed."
    ph "If I could isolate it... I might be able to create a blocker."
    ph "A beta-blocker for lust, basically."
    ph "Help futa who want to live their lives without being driven by constant... urges."

    scene pharma66
    with dissolve
    ph "I’d be famous. A Nobel Prize for sure."

    scene pharma67
    with dissolve
    ph "Damn... You’re kinda crazy."

    scene pharma68
    with dissolve
    ph "Maybe. But you'd be credited as the first documented receptive subject."
    ph "You could be listed as my assistant on the research."
    ph "Can you imagine how that’d look on your résumé?"

    scene pharma69
    with dissolve
    ph "And the money? It’d be huge."

    scene pharma70
    with dissolve
    l " Let’s say I go along with this..."
    l "I’d be your test subject, right?"

    scene pharma71
    with dissolve
    ph "Receptive subject, yes!"
    ph "Biological responses, mood tracking, controlled exposure... all very safe and consensual."

    scene pharma72
    with dissolve
    stop music fadeout 1
    "{i}It’s starting to sink in, but she’s not totally sold yet.{/i}"
    play sound "audio/SOUND CHOICE/sound8.mp3" volume 8

    label choix31:
        menu:
            "❌{font=font/BabySchoolItalic.ttf}{color=#F54927} Refuse {/color}{/font}❌":
                $ choix31 = 1
                jump choice31_no
            
            "✅{font=font/BabySchoolItalic.ttf}{color=#BABD09} Accept {/color}{/font}✅":
                $ choix31 = 2
                jump choice31_yes
    
    label choice31_no:
        play sound "audio/SOUND CHOICE/choicevalidate.mp3" volume 3
        scene pharma81
        with dissolve
        play music "music/VN soundtrack/the_thing_is.mp3" fadein 1
        l "Yeah... Hard pass."

        scene pharma82
        with dissolve
        ph "...What? Why?"

        scene pharma83
        with dissolve
        l "Because ‘you’ll be famous’ can ends with me strapped to a table in some underground lab."
        l "And no offense, but you’ve got mad scientist vibes all over you."

        scene pharma84
        with dissolve
        ph "{i}*laugh*{/i} Mad scientist? Me?"

        scene pharma83
        with dissolve
        l "Yep. Plus, I already have a full-time job: staying out of trouble. Not looking to add ‘lab rat’ to my résumé."

        scene pharma85
        with dissolve
        l "Thanks for the science lesson, though."
        l "I’ll just stick to the basics, pills, not Nobel Prizes."
        ph "...Shame. You would’ve made history!"
        l "Yeah, but I prefer making home safe."
        l "Good luck finding your next ‘receptive subject,’ Doc Frankenstein."

        scene pharma86
        with dissolve
        ph "...Frankenstein was a doctor, not a pharmacist..."

        scene pharma87
        with vpunch
        "???" "Excuse me! Do you have something for hemorrhoids?"

        scene pharma88
        with dissolve
        ph "..."
        ph "Here... I’ll show you."
        stop music fadeout 2

        jump choice31_done
    
    label choice31_yes:
        play sound "audio/SOUND CHOICE/choicevalidate.mp3" volume 3
        scene pharma73
        with dissolve
        play music "music/VN soundtrack/shop_bop.mp3" fadein 1
        l "Alright, first condition: no needles without warning. I don’t do surprise injections."

        scene pharma74
        with dissolve
        ph "Fair."
        ph "No needles without notice. Got it."

        scene pharma75
        with dissolve
        l "Secondly, if I start having bizarre urges, or like, dreaming about stuffing feathers up my ass and building a nest, then you pull the plug immediately."

        scene pharma74
        with dissolve
        ph "Absolutely."
        ph "No ovulation obsessions, no building pillow forts. Promise."

        scene pharma76
        with dissolve
        l "And third... I’m not signing up to be anyone’s baby factory."
        l "No funny business, no “accidents,” got it?"

        scene pharma77
        with dissolve
        ph "Crystal clear."
        ph "Full control remains yours, always."
        ph "This is research, not... reproduction."

        scene pharma78
        with dissolve
        l "{i}*sigh*{/i}...Alright then."
        l "You’ve got yourself a test subject."
        ph "Incredible! You have no idea how valuable this could be."

        scene pharma79
        with dissolve
        l "Yeah, yeah."
        l "Just make sure “assistant” shows up in big bold letters when they hand you that Nobel."
        ph "Bold letters. Maybe even sparkles."

        scene pharma80
        with dissolve
        ph "I’m sure the two of us will go down in science history together..."
        stop music fadeout 2

        jump choice31_done
    
    label choice31_done:

    #COULOIR 0.4

    scene bsc1
    with fadehold
    play sound "audio/school-bell.mp3" volume 2
    play music "music/VN soundtrack/hustle.mp3" fadein 1
    $ renpy.pause(delay=100, hard=False)

    scene bsc2
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    scene bsc3
    with dissolve
    play sound "audio/running-14658.mp3" volume 2 fadeout 1
    l "Fuck! I’m totally late..."

    scene bsc4
    with dissolve
    l "I’ve probably already missed the first period."
    stop music fadeout 2

    scene black
    with dissolve
    play music "music/Yeah-Yeah-Yeahs-Spitting-Off-the-Edge-of-the-World-_feat.-Perfume-Genius.ogg" volume 0.6
    $ renpy.pause(delay=4.8, hard=False)

    scene end034
    with dissolve
    $ renpy.pause(delay=100, hard=False)

    #end 0.3.4

    
    return
