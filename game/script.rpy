# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.
  



init:
    style say_dialogue:
        color "#002C66"

init:
    style centered_window:
        background "#0F0F0F60"
    style centered_text:
        color "#F5F0E8"
        size 40
 
#00A87F

init python:
    def text_beep_callback_Male(event, interact=True, **kwargs):
        if not interact:
            return
        if event == "show":
            renpy.music.play("audio/sfxblipmale.wav", channel="sound", loop=True)
        elif event in ("slow_done", "end"):
            renpy.music.stop(channel="sound")

init python:
    def text_beep_callback_Female(event, interact=True, **kwargs):
        if not interact:
            return
        if event == "show":
            renpy.music.play("audio/sfxblipfemale.wav", channel="sound", loop=True)
        elif event in ("slow_done", "end"):
            renpy.music.stop(channel="sound")            


transform shake_side:
    subpixel True

    xoffset 0
    yoffset 0

    linear 0.07 xoffset -20 yoffset 10
    linear 0.07 xoffset  20 yoffset -10
    linear 0.07 xoffset -16 yoffset 9
    linear 0.07 xoffset 16  yoffset -9
    linear 0.07 xoffset -12 yoffset 7
    linear 0.07 xoffset 12  yoffset -7
    linear 0.07 xoffset -8
    linear 0.07 xoffset 8
    linear 0.00 xoffset 0 yoffset 0

    # Return to the original position so Ash doesn't stay offset
    linear 0.04 xoffset 0


init python:
    
    import math
    class Shaker(object):
            anchors = {
                'top' : 0.0,
                'center' : 0.5,
                'bottom' : 1.0,
                'left'   : 0.0,
                'right'  : 1.0,
            }

            def __init__(self, start, child, dist):
                if start is None:
                    start = child.get_placement()
                #
                self.start = [ self.anchors.get(i, i) for i in start]  # central position
                self.dist = dist    # maximum distance, in pixels, from the starting point
                self.child = child
            def __call__(self, t, sizes):
                # Float to integer... turns floating point numbers to
                # integers
                def fti(x, r):
                    if x is None:
                        x = 0
                    if isinstance(x, float):
                        return int(x * r)
                    else:
                        return x
                xpos, ypos, xanchor, yanchor = [ fti(a, b) for a, b in zip(self.start, sizes) ]

                xpos = xpos - xanchor
                ypos = ypos - yanchor

                nx = xpos + (1.0-t) * self.dist * (renpy.random.random()*2-1)
                ny = ypos + (1.0-t) * self.dist * (renpy.random.random()*2-1)

                return (int(nx), int(ny), 0, 0)
    def _Shake(start, time, child=None, dist=100.0, **properties):
            
            move = Shaker(start, child, dist=dist)

            return renpy.display.layout.Motion(move,
                          time,
                          child,
                          add_sizes=True,
                          **properties)

    Shake = renpy.curry(_Shake)
    #

#

            # How to call function >  init:
 #  $ sshake = Shake((0, 0, 0, 0), 1.0, dist=15)
 
define sshake = Shaker((0.5, 1.0, 0.5, 1.0), 1.0, dist=15)

default Jessname = "???"
default Kname = "0_Null-z-003-7-53|r-B3"

define Ash = Character('Ash', color="#004B49", callback=text_beep_callback_Male, window_left_padding=170, show_side_image=Transform(Image("images/Named Male/Ash/ash smile.png"), crop=(250, 250, 650, 650), zoom=0.15, xalign=0.0, xoffset=70, yalign=1.0, yoffset=-175)) 
define Ex = Character('???', color="#5C0120", callback=text_beep_callback_Male, window_left_padding=170, show_side_image=Transform(Image("images/extra/ex smile1.png"), crop=(250, 250, 650, 650), zoom=0.15, xalign=0.0, xoffset=70, yalign=1.0, yoffset=-175)) 
define G1 = Character("[Jessname]", color="#00A86B", callback=text_beep_callback_Female, window_left_padding=170, show_side_image=Transform(Image("images/jess/jess pout.png"), crop=(195, 250, 650, 650), zoom=0.15, xalign=0.0, xoffset=70, yalign=1.0, yoffset=-175)) 
define Ms = Character('???', color="#00A86B", callback=text_beep_callback_Female, window_left_padding=170, show_side_image=Transform(Image("images/miho/Miho Winter Uniform/Miho smile.png"), crop=(700, 0, 800, 1400), zoom=0.07, xalign=0.0, xoffset=70, yalign=1.0, yoffset=-175)) 
define M1 = Character('Miho', color="#00A86B", callback=text_beep_callback_Female, window_left_padding=170, show_side_image=Transform(Image("images/miho/Miho Winter Uniform/Miho smile.png"), crop=(700, 0, 800, 1400), zoom=0.07, xalign=0.0, xoffset=70, yalign=1.0, yoffset=-175)) 
define SM = Character('Crowd', color="#F984EF", callback=text_beep_callback_Male)
define SW = Character('Crowd', color="#F984EF", callback=text_beep_callback_Female)
define both = Character("Miho & Jess")
#Redundant: #define J1 = Character( '???', color="#00A86B", callback=text_beep_callback_Female, window_left_padding=170, show_side_image=Transform(Image("images/jess/jess pout.png"), crop=(195, 250, 650, 650), zoom=0.15, xalign=0.0, xoffset=70, yalign=1.0, yoffset=-175)) 
#define J1 = Character( "[Jessname]", color="#00A86B", callback=text_beep_callback_Female, window_left_padding=170, show_side_image=Transform(Image("images/jess/jess pout.png"), crop=(195, 250, 650, 650), zoom=0.15, xalign=0.0, xoffset=70, yalign=1.0, yoffset=-175)) 
define k = Character("[Kname]", color="#00A86B", callback=text_beep_callback_Female, window_left_padding=170, show_side_image=Transform(Image("images/Kurogami Mochi/Kurogami Mochi/k normal.png"), crop=(50, 50, 500, 800), zoom=0.10, xalign=0.0, xoffset=70, yalign=1.0, yoffset=-175))

style say_side_image:
        xsize 400
        ysize 400

default AshHealth = 0
default AshFun = 0
default light = False
default feel = False
default catfed = False
default G1Affection = 0
default G1Trust = 0
default G1Respect = 0
default G1Fear = 0
default G1Friendship = 0
default G1Love = 0
default G1Suspicion = 0
default G1Disgust = 0
default G1Interest = 0

default M1Affection = 0
default M1Trust = 0
default M1Respect = 0
default M1Fear = 0
default M1Friendship = 0
default M1Love = 0
default M1Suspicion = 0
default M1Disgust = 0

image bg mcr: 
    "images/bg mcr.png"
    zoom 0.70 



image ash normal:
    "images/Named Male/Ash/ash normal.png"
    zoom 0.5

image ash surprised:
    "images/Named Male/Ash/ash surprised.png"
    zoom 0.5

image ash smile:
    "images/Named Male/Ash/ash smile.png"
    zoom 0.5

image ash smirk:
    "images/Named Male/Ash/ash smirk.png"
    zoom 0.5

image ash angry1:
    "images/Named Male/Ash/ash angry1.png"
    zoom 0.5

image ash confused:
    "images/Named Male/Ash/ash confused.png"
    zoom 0.5

image ash weirded:
    "images/Named Male/Ash/ash weirded.png"
    zoom 0.5

image ex surprised: 
    "images/extra/ex surprised.png"
    zoom 0.5


image ex angry: 
    "images/extra/ex angry.png"
    zoom 0.5


image ex angry2: 
    "images/extra/ex angry2.png"
    zoom 0.5


image ex laughnerv: 
    "images/extra/ex laughnerv.png"
    zoom 0.5


 
image jess angry: 
    "images/jess/jess angry.png"
    zoom 0.5


image jess pout: 
    "images/jess/jess pout.png"
    zoom 0.5


image jess shocked: 
    "images/jess/jess shocked.png"
    zoom 0.5

image jess sleepy: 
    "images/jess/jess sleepy.png"
    zoom 0.5

image jess normal: 
    "images/jess/jess normal.png"
    zoom 0.5

image jess sad:
    "images/jess/jess sad.png"
    zoom 0.5

image jess smile2:
    "images/jess/jess smile2.png"
    zoom 0.5

image jess smug:
    "images/jess/jess smug.png"
    zoom 0.5

image jess smile:
    "images/jess/jess smug.png"
    zoom 0.5


image miho smile:
    "images/miho/Miho Winter Uniform/Miho smile.png"
    zoom 0.18

image miho smileblush:
    "images/miho/Miho Winter Uniform/Miho smileblush.png"
    zoom 0.18

image miho frown:
    "images/miho/Miho Winter Uniform/Miho frown.png"
    zoom 0.18

image miho frownblush:
    "images/miho/Miho Winter Uniform/Miho frownblush.png"
    zoom 0.18

image miho open:
    "images/miho/Miho Winter Uniform/Miho open.png"
    zoom 0.18

image miho openblush:
    "images/miho/Miho Winter Uniform/Miho openblush.png"
    zoom 0.18

image k normal:
    "images/Kurogami Mochi/Kurogami Mochi/k normal.png"
    zoom 0.80

image k cry:
    "images/Kurogami Mochi/Kurogami Mochi/k cry.png"
    zoom 0.80

image k grin:
    "images/Kurogami Mochi/Kurogami Mochi/k grin.png"
    zoom 0.80

image k idk:
    "images/Kurogami Mochi/Kurogami Mochi/k idk.png"
    zoom 0.80

image k mouthleft:
    "images/Kurogami Mochi/Kurogami Mochi/k mouthleft.png"
    zoom 0.80

image k mouthmiddle:
    "images/Kurogami Mochi/Kurogami Mochi/k mouthmiddle.png"
    zoom 0.80

image k sad:
    "images/Kurogami Mochi/Kurogami Mochi/k sad.png"
    zoom 0.80

image k flustered:
    "images/Kurogami Mochi/Kurogami Mochi/k flustered.png"
    zoom 0.80

image k shut:
    "images/Kurogami Mochi/Kurogami Mochi/k shut.png"
    zoom 0.80

image k smile:
    "images/Kurogami Mochi/Kurogami Mochi/k smile.png"
    zoom 0.80

image k smileblush:
    "images/Kurogami Mochi/Kurogami Mochi/k smileblush.png"
    zoom 0.80

image k sus:
    "images/Kurogami Mochi/Kurogami Mochi/k sus.png"
    zoom 0.80

image k talk:
    "images/Kurogami Mochi/Kurogami Mochi/k talk.png"
    zoom 0.80

image k talkcry:
    "images/Kurogami Mochi/Kurogami Mochi/k talkcry.png"
    zoom 0.80

image k think:
    "images/Kurogami Mochi/Kurogami Mochi/k think.png"
    zoom 0.80

image k veye:
    "images/Kurogami Mochi/Kurogami Mochi/k veye.png"
    zoom 0.80

image k widesmile:
    "images/Kurogami Mochi/Kurogami Mochi/k widesmile.png"
    zoom 0.80

image k worry:
    "images/Kurogami Mochi/Kurogami Mochi/k worry.png"
    zoom 0.80

# The game starts here.

label start:
  scene bg day2 with fade
  
  play music "audio/ontama_piano2_shiroihana.mp3"

  "{w=1.5}{cps=24} \"Time waits for no one.\ " 
  extend "\n{cps=24} It doesn't matter what you could've or should've done.\" "

  "{cps=24}{w=0.5} \"The only thing that matters is what you have done,\ "
  extend "\n{cps=24} And what you do now, in the present moment.\" "

  play sound "Air1k.mp3"

  pause 0.75   
  "..."


  "{w=1}{cps=24}In movies and anime, they always speak about dreams & purpose."
  extend " What is my purpose? My dream?"

  "{w=1}{cps=24}I don't think I can remember anything significant about my life."
  extend "{w=1}{cps=24} After all, I've done nothing but waste my years. "

  "{w=1}{cps=24} The people around me seem so joyful,"
  extend "\n{cps=24} so full of vigor and youth, yet I can't even dare to face myself"
  extend "\n{cps=24} ...especially my past. "
 
  play sound "Air2M.mp3"
  "{w=1}{cps=18}Unfortunately, {/cps}{w=0.5}"
  extend "{cps=18}{w=2}We all have only one life to live.{/cps}" 
  pause 3
  stop music fadeout 2.0
  
  play sound "ShinkaEND.mp3"
  scene bg shinm with dissolve

  "{w=1}{cps=24}As I look back on things,{/cps}"
  extend "\n{w=1}{cps=24}I realize life hasn't been as bad as I made it out to be.{/cps}"
  
  "{w=1}{cps=24}but it's also true that it hasn't been as good as I wanted it to be either.{/cps}"

  "{w=1}{cps=24}Though I still wanted to live my life to the fullest.{/cps}"
  extend "\n{w=1}{cps=24}yet due to my circumstances I really couldn't.{/cps}"

  play sound "shinkadoor.mp3"

  "{w=1}{cps=24}I guess I just have to accept that for now,{/cps}"
  extend "\n{w=1}{cps=24}since my stop is here.{/cps}"

  "{w=1}{cps=24}Afterall,{/cps}"
  pause 1
  extend "\n{w=0.25}{cps=26}I don't want to be late to my own place.{/cps}"

  play sound "stmwalk.mp3" volume 2
  pause 1.5
  
  scene bg stm with fade

  show ash normal at left with dissolve
  play audio "audio/packstation.mp3" volume 0.3
  Ash "{w=1.5}{cps=20} How long has it been since I ever went outside?{/cps}"
  play audio "audio/MetalAlert.mp3" volume 1
  
  show ash surprised at left with dissolve

  Ash "{cps=20}!!!{/cps}" 
  
  play music "audio/1/papercup.mp3" 
   
  show ash smile at left with dissolve

  Ash "{cps=20}I can't believe it!{/cps}"
  extend "\n{cps=20}This place is even better than what I Imagined.{/cps}"

  show ash smirk:
    zoom 2

  Ash "{cps=24}Well, I'll make sure I won't waste this opportunity!{/cps}"
  extend "\n{cps=24}I'll do my best and rise to the top!{/cps}"  

  Ash "{cps=24}Then they'll see!{/cps}"

  show ash angry1 at left with fade

  Ash "{w=1}{cps=24}But first. I'll have to deal with day to day life.{/cps}"

  show ash surprised at left, shake_side
  play audio "audio/fall2.mp3"
  Ash "{cps=24}?!?!?!?!{/cps}" with Shake((0.5, 1.0, 0.5, 1.0), 1.0, dist=15)

  Ash "{w=1.5}{cps=24} what was that?{/cps}"

  pause 1.5 

  scene bg stm with dissolve

  # MultiCharacter Reference:
  #image ex surprised = "extra/ex surprised.png"
  #image ex angry = "extra/ex angry.png"
  #image ex angry2 = "extra/ex angry2.png"
  #image ex laughnerv = "extra/ex laughnerv.png"
 
  #image jess angry = "jess/jess angry.png"
  #image jess pout = "jess/jess pout.png"
  #image jess shocked = "jess/jess shocked.png"

  show jess angry:
      xpos 1.0 xanchor 1.0
      yalign 1.0 

  show ex surprised:
      xpos 0.7 xanchor 1.0
      yalign 1.0
  
  pause 0.75
   
  show ex angry:
      xpos 0.7 xanchor 1.0
      yalign 1.0
  
  pause 0.25

  show ex angry2:
      xpos 0.7 xanchor 1.0
      yalign 1.0
 
  play audio "Roxysen.mp3"

  Ex "{cps=33}WHY THE {b}####{/b} DID YOU PUNCH ME, YOU STUPID {b}##### !!!{/b}.{/cps}{w=1}{nw}"

  G1 "{w=1}{cps=27}Scum like you tend to harrass others,{/cps}{w=0.75}{nw}"
  extend "\n{cps=27}Then you dare ask why you get punished. How expectedly pitiful!{/cps}"

  # scene bg hnl
  # play audio "zeldaitem.mp3"
  # "Well, That's it for now folks! The demo is over!{nw}"
  # extend "\n{cps=27}Please feel free to rate us 5 stars and share with all your friends! Until we meet next time!{/cps}"

  Ex "{cps=33}THAT'S CRAZY FOR SOMEONE WHOSE GONNA GET HER LIGHTS KNOCKED OUT TO SAY!{/cps}"

  G1 "{cps=27}Sure, Go Ahead!"
  extend "\n{cps=27}I'd like to see you try!{cps=27}"

  Ex "{cps=33}YOU-{/cps}"

  SM "{cps=37}DUDE! YOU'RE GONNA REGRET PICKING A FIGHT WITH HER! SHE'S THE DAUGHTER OF A MEGACORPO.{/cps}" 
  SW "\n{cps=38} THAT'S THE LIKE THE YAKUZA WITH LEGAL PROTECTION YO!{/cps}" 
  SM "\n{cps=38} YEAH DUDE!, HER DAD'S GONNA KILL YOU!{/cps} "

  show ex surprised

  pause .5

  show ex laughnerv

  Ex "{cps=60}Really? I didn't know.{/cps}{w=0.5}{nw}"
  
  extend "{cps=99}\n Well, I gotta run byee, I'l fight you next time!!!{/cps}{nw}"
  extend "{cps=100}\n I'll fight you next time!!!{/cps}{nw}"

  play sound "Fullrun.mp3"

  hide ex laughnerv with moveoutleft

  pause 1.5

  stop sound fadeout 0.75 

  show jess pout

  pause 1

  G1 "{cps=27}Coward.{/cps}{nw}{w=1}"

  show ash weirded at left with dissolve

  Ash "{cps=24}Umm...{/cps}{w=1}"
  
  show ash surprised

  G1 "{cps=30}What.{w=1.0}{nw}{/cps}"
  extend "\n{cps=30}You here to pick a fight too?{/cps}{nw}{w=1.5}"
  
  show ash confused

  Ash "{cps=24}No! No! I just came here to see what all the commotion was about!{/cps}"

 #default G1Affection = 0
 #default G1Trust = 0
 #default G1Respect = 0
 #default G1Fear = 0
 #default G1Friendship = 0
 #default G1Love = 0
 #default G1Suspicion = 0
 #default G1Disgust = 0


label choices1:  
  G1 "{cps=44}Oh, I see.{/cps}"
  extend "\n{cps=44}You just happened to be in the right place at the right time, huh?{/cps}"
  extend "\n{cps=44}Do you take me for a fool?{/cps}"
menu: 
    "I think you misunderstood me. I really was just passing by.":
        jump choices1A
    "Woah, you're taking this a bit too far miss, I was curious and wanted to see what was going on.":
        jump choices1B
    "...":
        jump choices1C


label choices1A:

    $ G1Respect -= 1
    $ G1Trust += 1

    G1 "{cps=44}An idiot, just like everyone else.{/cps}"

    jump choices1common

label choices1B:
    $ G1Trust += 1
    $ G1Respect += 1

    G1 "{cps=44}I'll...{/cps}"
    extend "\n{cps=44}believe you for now.{/cps}"
    
    jump choices1common

label choices1C:
    $ G1Trust -= 1
    $ G1Respect -= 1

    G1 "{cps=44}Not so keen on conversation, huh?{/cps}"
    extend "\n{cps=44} I'll take that as a sign of your guilt.{/cps}"
    
    jump choices1common

label choices1common:

  if G1Trust == 1 and G1Respect == -1:
   G1 "{cps=44}It doesn't make much talking to someone like you.{/cps}{w=1.5}"
   jump result1common

  elif G1Trust == 1 and G1Respect == 1:
   $ feel = True 
   G1 "{cps=44}I have to go.{/cps}{nw}"
   extend "\n{cps=44}My time is too precious to waste on someone like you.{/cps}{w=1.5}"
   jump result1common

  else: 
   G1 "{cps=44}I hope we never cross paths ever again.{/cps}{w=1.5}"
   jump result1common

label result1common:
 pause 1.0
 G1 "{cps=44}Farewell, peasant!{/cps}"

 hide jess pout with dissolve
 hide ash weirded with dissolve

 show bg stm: 
    blur 25
 with dissolve

 
 centered "{color=#F5BD02}{outlinecolor=#000000}{cps=45}{b}She moves towards the road gracefully.{/b}{w=1}{size=45}{/cps}{/color}{outlinecolor=#000000}{nw}"
 
 play sound "audio/CarDoor.mp3" volume 1 

 pause 2

 play sound "audio/CarStart.mp3" volume 0.25 fadeout 1.5

 centered "{color=#F5BD02}{outlinecolor=#000000}{cps=45}{b}A nice car with mens in suits shows up and the girl gets in, driving away without a second glance.{/b}{w=1.5}{size=45}{/cps}{/color}{outlinecolor=#000000}{nw}"
 
 pause 1.5

 


 show bg stm:
   blur 0

 show ash confused at left with dissolve
 
 pause 1.5
 
 Ash "{cps=24}Well, that was certainly interesting.{/cps}"

 Ash "{cps=24}I should probably head to my new place now though.{/cps}"

 show ash weirded at left with dissolve

 hide ash confused with moveoutright

 Ash "{cps=24}I'm on my way.{/cps}"
 
 centered "{color=#000000}{outlinecolor=#000000}{cps=45}{b}An hour and half of walking later...{/b}{w=1.5}{size=45}{/cps}{/color}{outlinecolor=#000000}{nw}"

 scene bg apcm with fade

 show ash normal at left with moveinleft



 Ash "{cps=24}I guess this is the place where I'll be living for the time being.{/cps}"
 #add brawl sound effect
 play audio "audio/brawl.mp3" volume 1 
 play audio "audio/wilhem.mp3" volume 2

 
 Ash "{cps=24}I heard some weird voice.{/cps}{nw}{w=1}"
 extend "\n{cps=24}What even was that exactly?{/cps}{w=1}{nw}"
 extend "\n{cps=24}Sounded like some sort of brawl, then a squeak.{/cps}"

#add door sound effect


 pause 1.0

 Ash "{cps=25}I just hope the place is decent enough to live in.{/cps}{w=0.75}{nw}"
 extend "\n{cps=25}Well, I've dealt with worse before, but still would be nice.{/cps}"

 play sound "audio/Door.mp3" volume 1

 scene bg hem with dissolve

 show ash weirded at left with dissolve
 
 Ash "{cps=25}Judging from the corridor, this place seems decent enough.{/cps}{w=0.75}{nw}"
 extend "\n{cps=25}It's better than my old place, that's for sure.{/cps}"

 pause 1

 hide ash weireded at left with moveoutright 

 play sound "audio/Door.mp3" volume 1
 
 pause 1

 scene bg lrm with fade

 show ash surprised at left with moveinleft

 Ash "{cps=25}Woah, this place is even better than I could have imagined!{/cps}"

 Ash "{cps=25}But even considering the scholarship grant, isn't this place a bit too expensive for one person?{/cps}"

#add BoxesCrashing soundeffect
play sound "audio/BoxesCrash.mp3" volume 1


centered "{cps=25}The sound of boxes crashing frightens Ash. He moves forward to investigate..{/cps}"

Ash "{cps=25}What was that...{/cps}"

#add then girl appearing and crashing into Mc effect
play audio "audio/BodyFall.mp3" volume 1

play sound "audio/AnimeGirl.mp3" volume 0.25

centered "Something crashes into Ash."

Ash "{cps=20}I think I spoke too soon...{/cps}"

Ms "{cps=7}Owww....!?{/cps}" 

Ash "{cps=25}Excuse me, are you okay?{/cps}"

Ash "{cps=25}And I don't mean to be rude, but who are you and what are you doing here?{/cps}"

show bg lrm:
   blur 25
with fade


centered "{color=#000000}{outlinecolor=#000000}{cps=45}{b}The girl with brown hair laying on the floor, notices your presence, turns her head and looks towards you.{/b}{w=1.5}{size=45}{/cps}{/color}{outlinecolor=#000000}{nw}"
 

show bg lrm:
   blur 0
with fade

show miho smile:
      xpos 0.7 xanchor 1.0
      yalign 1
      yoffset 500




Ms "{cps=5}....Huh?{/cps}"

show miho frown at right with dissolve

Ms "{cps=55}AHHHHHH!{/cps}{nw}"
extend "\n{cps=55}IT'S A PERVERT!! HELP ME!!! GET AWAY FROM ME!!!!!{/cps}{nw}{w=1}"

Ash "{cps=90}WAIT A MINUTE! I'M NOT A PERVERT!{/cps}{nw}{w=1}"

Ms "{cps=98}YEAH! THAT'S EXACTLY WHAT A PERV WHO SNEAKS INTO THE WOMEN'S DORMS LIKE A CLICHE ANIME WOULD SAY!{/cps}{nw}{w=1.45}"

Ash "{cps=101}YOU'VE GOT TO BELIEVE ME! I JUST GOT ASSIGNED THIS APARTMENT FOR XY ACADEMY OF N-LEARNING{/cps}{nw}{w=1.45}"

Ms "{cps=70}HAH NICE TRY BUT-{/cps}{nw}{w=2}"
extend "\n{cps=79}Wait what.{/cps}{nw}{w=1}"

Ms "{cps=57}Did you just say\"XY Academy of N-Learning\"?{/cps}{nw}{w=1.5}"
extend "\n{cps=57}But that's where I go to.....{/cps}{nw}{w=1.5}"

Ash "{cps=57}Look Miss, there's clearly been some sort of confusion.{/cps}{nw}{w=1.5}"
extend "\n{cps=57}This is supposed to be the room alloted to me.{/cps}{nw}{w=1.5}"

Ms "{cps=57}but this is my apartment!{/cps}{nw}{w=1}"
extend "\n{cps=57}See! It says that right here on my admission guide letter and pamphlet!{/cps}{nw}{w=1}"

show ash confused at left with dissolve

Ash "{cps=57}huh...It does...{/cps}{nw}{w=1.5}"
extend "\n{cps=57}but...So does mine?{/cps}{nw}{w=1.5}"

show ash weirded at left with dissolve

Ms "{cps=57}Something... is off...{/cps}{nw}{w=1.5}"
extend "\n{cps=57}Yeah...{/cps}{nw}{w=1.5}"

Ash "{cps=77}Wait, Check the fine print!{/cps}{nw}{w=1.6}"

Ms "{cps=77}You're right....{/cps}{nw}{w=1.5}"
extend "\n{cps=77}Partially.{/cps}{nw}{w=1.5}"

Ms "{cps=57}This apartment has indeed been allotted to the both of us.{/cps}{nw}{w=1.5}"
extend "\n{cps=57}But only some of the rooms are ours. We're supposed to have 4 more roommates.{/cps}{nw}{w=1.5}"

Ash "{cps=47}That...makes a lot more sense.{/cps}{nw}{w=1.5}"

show ash normal at left with dissolve

Ms "{cps=37}I'm very sorry for the way I behaved.{/cps}{nw}{w=1.5}"
extend "\n{cps=77}I was just very surprised and frigtened.{/cps}{nw}{w=1.5}."

show ash smirk at left with dissolve

Ash "{cps=37}Jeez, Am I really that scary?{/cps}{nw}{w=1.5}"

Ms "{cps=101}NO, I DIDN'T REALLY MEAN THAT IN THAT WAY!{/cps}{nw}{w=1.5}"

show ash smile at left with dissolve

Ash "{cps=35}I'm just kidding. Calm down miss.{/cps}{w=1.5}"

Ash "{cps=33}Anyways, We may have skipped the formalities but...{/cps}{w=1.5}"

Ash "{cps=32}My name is Ash. It's nice to meet you.{/cps}{nw}{w=1}"
extend "\n{cps=31}And to whom do I own the pleasure of conversing with?{/cps}{w=1}"

Ms "{cps=30}That's such an old, but gentlemenly and sweet way of asking.{/cps}{nw}{w=1}"
extend "\n{cps=30}Is that how you talk to all women?{/cps}{w=1}"

Ash "{cps=37}Only to the one's I've scared the soul out of.{/cps}{nw}{w=1.5}"

Ms "{cps=33}Jeez, You're never going to let that one go, are you?{/cps}{nw}{w=1.5}"
extend "\n{cps=57}And here I was being considerate of Mr Potential Stalker or perv.{/cps}{nw}{w=2}"

Ash "{cps=4}HEEEEY!{/cps}"

show miho open at right with dissolve

Ms "{cps=35}Anyways! It's nice to meet you too Ash.{/cps}"

M1 "{cps=35}I'm Miho Haruno. Please take good care of me.{/cps}"

centered "{cps=65}TAKE GOOD CARE OF HER? WHAT IS SHE IMPLYING?{/cps}{w=1}{nw}"
extend "\n{cps=20}Oh, Yeah. This is Japan.{/cps}{nw}{w=1}"
extend "\n{cps=20}She probably means she wishes for me to work smoothly and have a good roommate to roomate relationship with her.{/cps}{nw}{w=1}"

Ash "{cps=35}I'll do m-my best, Miss Miho Haruno.{/cps}"

show miho openblush at right with dissolve

M1 "{cps=37}S-SAME HERE!!!{/cps}{nw}{w=0.5}"
extend "\n{cps=25}I'll be...counting on you.{/cps}{w=0.5}"

#centered "Insert the sound of a cat"

play audio "audio/Meow.mp3" volume 1
show ash surprised at left with dissolve
show miho frown at right with dissolve

Ash"{cps=30}Did you hear that?!{/cps}"

M1 "{cps=30}Yeah, It's what I was dealing with earlier.{/cps}"
extend "\n{cps=30}It came from under the boxes{/cps}"

#Meow sound plays again
play audio "audio/Purr.mp3" volume 1

"{cps=30}A little orange ball, or what seems to be the head of a cat pops out of the cardboard{/cps}"

show miho smileblush at right with dissolve

M1 "{cps=70}KITTTYYYYYY!!!!!!!!!!! AWWWW!!!{/cps}{w=0.5}{nw}"
extend "\n{cps=30}Ash, look!!! It's so small and so friggin cute!"


show ash confused at left with dissolve

Ash "{cps=30}Is that yours by chance?{/cps}"

M1 "{cps=30}No...{/cps}{w=0.75}{nw}"
extend "\n{cps=30}I spotted it, and I was trying to grab it when I tripped earlier.{/cps}"

show ash weirded at left with dissolve

Ash "{cps=30}I know you for like 5 minutes, but I already know that it's typical of you to trip and kill us both by accident.{/cps}"
extend "\n{cps=30}Just for the sake of, that thing.{/cps}"

M1 "{cps=30}Don't call it a thing! It's a Cat, It has feelings like us y'know!{/cps}"

menu:
    "Crouch down to offer it a hand":
     jump choice2hand
    "Look around the apartment for Catfood":
     jump choice2food
    "Tell Miho that we can't keep it":
     jump choice2nokeep

label choice2hand:

    $ M1Affection += 1
    $ catfed = False

    show ash smile at left with dissolve

    Ash "{cps=30}Hey there, Little guy..or girl. Sorry for scaring you.{/cps}"

    play audio "audio/CatSniff.mp3"

    "{cps=30}The cat sniffs my fingers, and then rubs it's head against my open hand.{/cps}"
    
    M1 "{cps=30}It likes you, it seems...{/cps}{w=0.75}{nw}"
    extend "\n{cps=30}I'm a bit jealous...{/cps}"

    jump choice2common

label choice2food:

    $ M1Trust += 1
    $ catfed = True

    show ash normal at left with dissolve

    Ash "{cps=30}Give me a few seconds. There might be something in the kitchen.{/cps}"

    "{cps=30}Ash finds a few unopened cans of tuna in the cupboard. Looks like the people living here before left it behind.{/cps}"

    show miho open at right with dissolve
    
    play audio "audio/CatFood.mp3"
    
    pause 1
     
    centered "{cps=25}Ash opens the can of Catfood for the little cat.{/cps}"
 
    pause 1
    
    play audio "audio/CatEat.mp3"

    centered "{cps=25}The cat starts chowing down as if it's been hungry for years.{/cps}"
 
    pause 1

    M1 "{cps=30}Good thinking Ash!{/cps}{w=0.5}{nw}"
    extend "\n{cps=30}I've known {b}you{/b} for like five minutes, and you're already showing off.{/cps}"

    jump choice2common

label choice2nokeep:

    $ M1Affection -= 1
    $ catfed = False

    show  ash weirded at left with dissolve

    Ash "{cps=30}We don't even know if pets are allowed, what if someones allergic?{/cps}"

    show miho frownblush at right with dissolve

    play audio "audio/SM.mp3" volume 1 

    M1 "{cps=30}You're so cold...{/cps}{w=0.75}{nw}"
    extend "\n{cps=30}Look at those eyes!!!!{/cps}{nw}{w=1.15}"
    
    
    play audio "audio/Stop.mp3" volume 3
    Ash "{cps=30}I'm not saying we should get rid of it! More like ask for permission first.{/cps}"

    M1 "{cps=30}...fine.{/cps}"

    jump choice2common

label choice2common:
  #Temporary/Unrefined story after this part
  #Doorbell sfx plays
  #centered "#Doorbell sfx plays"
   play audio "audio/JPdoorbell.mp3" volume 1 

   centered "{cps=30}{b}Ding-Dong.{/b}{/cps}"

   show ash surprised at left with dissolve
   show miho frown at right with dissolve

   M1 "{cps=30}Another roommate maybe?{/cps}"

   Ash "{cps=30}Only one way to find out.{/cps}"

   scene bg hem with fade

   show ash normal at left with moveinleft

   pause 0.75

   #Door opening SFX
   #centered "Insert Door opening SFX"
    
   play audio "audio/door.mp3" volume 1 
    
   show jess pout:
    xpos 1.0 xanchor 1.0
    yalign 1.0
   with dissolve

   pause 1.0

   show ash surprised at left with dissolve

   Ash "{cps=30}It's....You.{/cps}"

   G1 "{cps=30}You....Peasant!{/cps}{w=1}{nw}"
   extend "\n{cps=30}Of all the realms I could've ended up with in this accursed city!{/cps}"

   Ash "{cps=30}You're the girl from the station!{/cps}"

   G1 "{cps=30}And you are the unsightly peasant from the station.{/cps}"
   extend "\n{cps=30}Were you seriously following me all the way here?{/cps}"
    
   show ash confused at left with dissolve

   Ash "{cps=30}I think you're the one who showed up at {i}my{/i} door{/cps}"
   
   show jess angry:
    xpos 1.0 xanchor 1.0
    yalign 1.0

   G1 "{cps=30}{i}Your{/i} door? What utter nonsense!{/cps}{w=0.5}{nw}"
   extend "\n{cps=30}This is apartment 4 of dormitory F&M of the haruno allotment, and I have it written in my letter!"
    
   #miho steps in, animate it in the future when I have money

   show miho openblush at center with moveinright

   M1 "{cps=30}Umm...the Haruno you mentioned, is me. So that means...{/cps}{w=0.75}{nw}"
   extend "\n{cps=30}we're roommates? Tadaa...{/cps}"

   Ash "{cps=30}And when you finish reading the fine print, my name is just after hers.{/cps}"

   show jess shocked:
     xpos 1.0 xanchor 1.0
     yalign 1.0

   G1 "{cps=30}Roommates{/cps}{w=1}{nw}"
   extend "\n{cps=30}with {i}him{/i}.{/cps}"

menu:
    "Welcome her Warmly and politely":
      jump choice3welcome
    "Tell her you won't be a nuisance or cause trouble":
      jump choice3trouble
    "Tease her about 'Farewell, peasant!'":
      jump choice3tease

label choice3welcome:

    $ G1Respect += 1
    $ G1Trust += 1

    show ash smile at left with dissolve

    Ash "{cps=30}Well, welcome home. Come in mi'lady, I'll help with your bags.{/cps}"

    show jess pout:
        xpos 1.0 xanchor 1.0
        yalign 1.0

    G1 "{cps=30}...I did not ask for your help.{/cps}{w=1}{nw}"
    extend "\n{cps=30}However I will not refuse such treatment. Consider it my appreciation of your manners.{/cps}"

    jump choice3common

label choice3trouble:

    $ G1Trust +=1
    $ G1Suspicion +=1

    show ash normal at left with dissolve

    Ash "{cps=30}Look, I don't want to cause you any harm, Nor do I harbour any ill thoughts towards you.{/cps}"
    extend "{cps=30}\nI'm just trying to focus on my own studies and life!{/cps}"
    
    show jess pout:
     xpos 1.0 xanchor 1.0
     yalign 1.0

    G1 "{cps=30}Hmph. I'll be the judge of that.{/cps}"

    jump choice3common

label choice3tease:

    $ G1Respect -= 1
    $ G1Disgust += 1
    $ M1Affection += 1
    # Secret feelings(It will change the game)

    show ash smirk at left with dissolve

    Ash "{cps=30}Farewell, peasant, huh? How is my liege stooping so low to live amoung commoners now?{/cps}"

    show miho smile at center with dissolve

    play audio "audio/Girlgiggle.mp3" volume 1 

    M1 "{cps=30}Pffft-{/cps}"

    show jess angry:
      xpos 1.0 xanchor 1.0
      yalign 1.0

    G1 "{cps=60}DON'T LAUGH!{/cps}"

    jump choice3common
    
label choice3common:

Ash "{cps=30}Anyways!"
extend "\n{cps=30}Let's try our best to get along, and I mean that for all of us.{/cps}"

Ash "{cps=30}Not just you and me Princess.{/cps}"
#add music
#make art or hire artists
#fix my sleep schedule
#Fix Miho PFP
#Fix dialogue boxing
#Fix the relationship tree system that you're gonna make since it will be buggy
#Reduce the file size when it gets big, we love to optimize

show jess angry

G1 "{cps=30}I'll won't end your existence as long as you don't interfere in my affairs.{/cps}"

show jess sleepy

G1 "{cps=30}I'm tired. I'm going to go sleep, where's my room?{/cps}"

show jess normal

M1 "{cps=30}Actually, We haven't checked out or settled on rooms yet.{/cps}"


show jess normal:
    xpos 1.0 xanchor 1.0
    yalign 1.0
with dissolve

show ash normal at left with dissolve
show miho smile at center with dissolve

pause 0.5

G1 "{cps=30}Rooms.{/cps}{w=0.5}{nw}"
extend "\n{cps=30}Fine. Let's settle this now so I can sleep.{/cps}"

Ash "{cps=25}There are six rooms in total.{/cps}{w=0.5}{nw}"
extend "\n{cps=25}Three of us, so that's three rooms spoken for.{/cps}{w=0.5}{nw}"
extend "\n{cps=25}That's at least one thing that works out easily.{/cps}"

M1 "{cps=27}Oooh, Can I have the one with windows that face the \"placeholder:Courtyard\"{/cps}{w=0.5}{nw}"
extend "\n{cps=27}I saw it when I was looking around the place, the one with tons of boxes.{/cps}"

G1 "{cps=27}The room at the end of the east hall is mine, got it?{/cps}{w=0.5}{nw}"
extend "\n{cps=27}I need the most distance possible from... that.{/cps}"

show ash weirded at left with dissolve

Ash "{cps=24}'That' being the room we're in right now, or 'that' being me?{/cps}"

G1 "{cps=27}Yes.{/cps}"

pause 0.5

show ash smirk at left with dissolve

Ash "{cps=24}Fair enough.{/cps}{w=0.5}{nw}"
extend "\n{cps=24}I'll take whichever one's left. Actually, Can I have the one besides any of you?{/cps}"

G1 "{cps=27}{b}HECK NO!{/b}{/cps}"
extend "\n{cps=27}{i}I {b}KNEW{/b} you were DISGUSTING.{/i}{/cps}"

Ash "{cps=24}No need to get angry, I was just asking.{/cps}"

G1 "{cps=27}I know JUST HOW {b}MUCH{/b} YOU WERE ASKING!{/cps}"

Ash "{cps=27}I just wanted the leftover room.{/cps}"

M1 "{cps=27}That one's right next to mine, Ash!{/cps}{w=0.5}{nw}"
extend "\n{cps=27}We'll be neighbors!{/cps}"

Ash "{cps=24}...Great.{/cps}"

M1 "{cps=55}HEY!{/cps}"

show ash smile at left with dissolve

Ash "{cps=24}I'm Kidding.{/cps}{w=0.5}{nw}"
extend "\n{cps=24}Mostly.{/cps}"

pause 0.75

#Note: Jess is less Tsun around cats
#Add Cat Meow 
play audio "audio/Meow.mp3" volume 1 


"{cps=24}The cat pads in from the hallway and sits in the middle  of the floor.{/cps}{w=0.5}{nw}"
extend "\n{cps=24}It looks at Jess.{/cps}{w=0.5}{nw}"
extend "\n{cps=24}Jess looks at it.{/cps}"

show jess sleepy:         
    xpos 1.0 xanchor 1.0
    yalign 1.0
with dissolve


pause 1.0

G1 "{cps=24}...{/cps}{w=1.5}{nw}"

pause 0.5

"{cps=24}She picks it up.{/cps}{w=0.5}{nw}"
extend "\n{cps=24}Just like that.{/cps}{w=0.5}{nw}"
extend "\n{cps=24}No announcement. No ceremony.{/cps}"

show ash confused at left with dissolve

Ash "{cps=24}Are you...{/cps}{w=0.5}{nw}"
extend "\n{cps=24}Are you keeping it?{/cps}"
    
G1 "{cps=24}I'm putting it somewhere warm so it stops making noise.{/cps}{w=0.75}{nw}"
extend "\n{cps=24}That is all.{/cps}"
  
show miho smileblush at center with dissolve 

M1 "{cps=27}She's keeping it.{/cps}"

G1 "{cps=27}I am {b}not{/b} keeping it.{/cps}" 

M1 "{cps=27}She's definitely keeping it.{/cps}"

G1 "{cps=24}I will erase your existence from this plain of perception.{/cps}"

#Note: In the future change her to have a scared expression #change

play audio "audio/JPdoorbell.mp3" volume 1 

M1 "{cps=55}UWAAAH. SO SCARY.{/cps}"

G1 "{cps=24}Well, Anyways. I'm going now.{/cps}"

menu:
    "Good Night.":
      jump choice4mono
    "...":
      jump choice4lonely
    "By the way, I...we didn't get your name." if catfed:
      jump choice4noticed


label choice4mono:
    
    G1 "{cps=24}...Goodnight creep{/cps}"
    jump choice4common

label choice4lonely:
    G1 "{cps=24}Everything...{/cps}"

    Ash "{cps=24}???{/cps}"
    jump choice4common

label choice4noticed:
    $ Jessname = "Jess"
    G1 "{cps=7}Jess.{/cps}{w=0.5}"
    extend "\n{cps=17}It's jess.{/cps}"
    jump choice4common 


label choice4common:
   
  centered "The quite eccentric girl started to walk away."
   
Ash "{cps=24}Wait. Let me carry you bags at least.{/cps}"

G1 "{cps=24}Fine...{/cps}"

M1 "{cps=24}{b}WOAH!{/b}{/cps}{w=0.5}"

M1 "{cps=24}I didn't say this before but the sheer number of your bags. Isn't it too much?{/cps}{w=0.5}{nw}"
extend "\n{cps=24}And they look heavy too.{/cps}"

G1 "{cps=24}That's...None of your your concern.{/cps}"

centered "They carry the bags to [G1]'s room, at least Ash does, Miho tries and [G1] doesn't bother. "
with dissolve

centered "She takes out a special looking scarlet key, and unlocks the room door."

M1 "{cps=24}Why do you have that?{/cps}"

G1 "{cps=24}Again. That's none of your concern.{/cps}"

centered "The two except [G1] are left stunned as they see the room."

centered "Ash and Miho both shout in unison."

centered "\"WHAT THE ####!\""

show bg rd

show ash surprised:
    xpos 0.0 xanchor 0.0
    yalign 1.0

show miho open:
    xpos 0.28 xanchor 0.0
    yalign 1.0

show jess sleepy:
    xpos 1.0 xanchor 1.0
    yalign 1.0
with dissolve

"...."

Ash "{cps=24}...Quick Question.{/cps}"

G1 "{cps=20}Yes?{/cps}"

Ash "{cps=55}How the HELL do you have this!{/cps}"

M1 "{cps=37}YEAH, The other rooms were empty.{/cps}"

G1 "{cps=24}I guess you can say that being someone of importance has it's merits.{/cps}"

Ash "{cps=55}WHAT'S THAT SUPPOSED TO MEAN. YOU GET THE BUFFET WHILE WE STARVE LIKE ABANDONED KITTENS BESIDES A OLD ARCADE ON A STREET THAT'S BESIDES THE LOCAL RIVER AT DUSK!{/cps}"

M1 "{cps=15}Wow.{/cps}{w=0.5}{nw}"
extend "\n{cps=10}That was {b}really{/b} specific...{/cps}"

Ash "{cps=55}THAT'S BESIDES THE POINT!{/CPS}"

M1 "{cps=5}Wait...{/cps}{w=0.5}{nw}"
extend "{cps=55}YEAH, HE'S RIGHT!{/cps}"

G1 "{cps=24}Hmph. It's not my fault that you are peasants.{/cps}"

M1 "{cps=24}Well, That's not-{/cps}" 

centered "Miho suddenly loses her breath and balance."

play audio "audio/fastwhoosh.mp3" volume 1

centered "Ash and [G1] run to catch her."
extend "\nThankfully, they manage to catch her."

#Koko

Ash "{cps=57}MIHO! ARE YOU O-{/cps}"

show jess shocked:
    xpos 1.0 xanchor 1.0
    yalign 1.0
with dissolve

G1 "{cps=77}MIHOOOOO!{/cps}"

play audio "audio/SCRM.mp3" volume 1

show jess sad:
    xpos 1.0 xanchor 1.0
    yalign 1.0
with dissolve

centered "-Her scream surprised even Ash-"

centered "-Miho slowly gains conciousness-"

M1 "{cps=17}No need to scream. I just fainted, that's all.{/cps}{w=0.5}{nw}"
extend "\n{cps=24}I'm just tired from travelling is all.{/cps}"

centered "They both look a bit reassured but still concerned."

G1 "{cps=24}I think you...you....{/cps}"

Ash "{cps=24}You should go and rest.{/cps}"

G1 "{cps=24}...yeah...{/cps}"

M1 "{cps=24}I'm heading to my room then, thanks you guys.{/cps}"

hide miho open at middle with moveoutleft

Ash "{cps=24}I hope she's okay.{/cps}"

show jess angry:
    xpos 1.0 xanchor 1.0
    yalign 1.0
with dissolve

G1 "{cps=24}WHY IS SCUM LIKE YOU IN MY ROOM IN THE FIRST PLACE!{/CPS}"

Ash "{cps=24}Huuuuh???{/cps}"

G1 "{cps=24}PERVERT! STALKER! GET OUT!{/cps}"

centered "Ash Had no choice but to retreat as he was being pelted by what one can only presume to be the most massive cases of luggage out of any female on the face of the planet."

Ash "{cps=24}That was...Chaotic. And tiring.{/cps}"
Ash "{cps=24}I should go setup my room.{/cps}"

centered "Ash promptly so runs to his room and tries his best to move in and make things \"{i}cozy{/i}\"."
 
scene bg mcr

show ash normal at left with dissolve

Ash "{cps=24}Well.{/cps}{w=0.5}{nw}"
extend "\n{cps=24}It's something at least.{/cps}"

show ash weirded at left with dissolve

Ash "{cps=24}I should definitely raise my standards.{/cps}"

"Insert Image of Ash laying on the bed"

Ash "{cps=24}This day was...kinda fun.{/cps}"
extend "{cps=24}\nOr is it that I'm messed up in the head?"

Ash "{cps=24}It's been so long since I've seen someone new, something so... refreshing.{/cps}"

Ash "{cps=24}So I often think to myself, If what I'm feeling is just obsolete or is it there for a reason?{/cps}"

Ash "{cps=24}Those girls seemed interesting. But, I didn't really feel any sort of excitement.{/cps}{w=0.5}{nw}"
extend "\n{cps=24}Isn't a teenage boy supposed to feel that way considering he's living next door{/cps}{w=0.5}{nw}"

Ash "{cps=24}or literally in the same space as 2 girls, even if they have their quirks?{/cps}"

Ash "{cps=24}Or is that just for {i}healthy{/i} teenage boys?{/cps}"

Ash "{cps=24}I thought that at least I would feel my heartrate rise.{/cps}"

Ash "{cps=24}But this...{/cps}{w=0.5}{nw}"
extend "\n{cps=24}feels like nothing at all.{/cps}"

Ash "{cps=24}I thought I was over that.{/cps}{w=0.5}{nw}"
extend "\n{cps=24}I guess I thought wrong.{/cps}"

Ash "{cps=24}It's a bit confusing. It's not like I don't like women.{/cps}"

Ash "{cps=24}Actually it's the contrary but I still don't get why everything isn't the same anymore.{/cps}{w=0.5}{nw}"
extend "\n{cps=24}It's like my mind, heart and soul are stuck in the past, while this body is moving around like an empty husk.{/cps}"

Ash "{cps=24}That's enough ruminating for now. As they say \"Time waits for none...b..yeah..none\"."

centered "Ash closed his eyes. To get a wink of sleep or try to."

centered "Just as his eyelids fill with the weight of lethargy, a small object strikes his terrace door, making a small ting sound."
centered "Ash jolts upright."

Ash "{cps=55}Who's there!{/cps}"

centered "Ash get up from the bed, and lays search to the source of sound when he spots a small shiny object in terrace through the sliding glass door."

Ash "{cps=55}I know this is supposed to be a high society or something but why do they have glass door of all things in a students dorm?{/cps}"

centered "As Ash moves towards the source of the sound, the shiny object, the sound of a knock on the door alerts him."

centered "As he regains his composure, the single knock turns to a relentless torment of knocks, one after the other rythmically."

centered "An overwhelming chill, and the feeling something crawling on Ash's back encompasses him."

centered "shaking but undetered, Ash reaches slowly towards the doorknob, glancing at the glass door at the periodically."

centered "Ash quickly grabs the door, and opens it to reveal..."

centered "A petite girl?"

show ash surprised:
      xpos 0.65 xanchor 1.0
      yalign 1
      yoffset 500

show k normal:
      xpos 0.25 xanchor 1.0
      yalign 1
      yoffset 700

k "{cps=37}Surprise...{/cps}"

Ash "{cps=37}Who are you?!!{/cps}"

show ash normal

show k sad

pause 1.25

show k talk

k "{cps=37}Who knows?!"

centered "How did she get in here?"
centered "Maybe she's a sibling of Miho or Jess?"
centered "I don't have a good feeling about this..."

k "{cps=37}Looks like you don't remember me huh?{/cps}"

Ash "{cps=37}I'm sorry but I've never met you."


menu:
    "...":
        jump one
    "I'll try to remember though! Just In Ca-":
        jump one
    "{b}REDACTED{/B}":
        jump one
    "Sorry.":
        jump tstft

label one:
 scene bg bld
 k "MY GIFT{nw}"
 pause 1.0
 play audio "flesh.mp3"
 play audio "scream.mp3"
 show k grin
 centered "Dead{nw}"
return
     
label tstft:
    "It's...Okay."
    jump common

label common:
 
k "{cps=37}You don't have to worry. I'm your new roommate.{/cps}{w=0.5}{nw}"
extend "\n{cps=37}I didn't know what how many people had already arrived, and I didn't know which rooms were occupied so I just knocked on one.{/cps}"

Ash "{cps=37}It might be a bit rude to say but you startled me.{/cps}"

k "{cps=37}Oh, did my little joke scare you that much?{/cps}"

Ash "{cps=37}More or less, I was starting to wonder if I had banged my head.{/cps}"

k "{cps=24}What's your name?{/cps}"

Ash "{cps=24}It's Ash.{/cps}"

show k smile

k "{cps=24}Mine is {b}REDACTED{/b}{/cps}"

Ash "{cps=24}I...didn't get that. Could you repeat it?{/cps}"

k "{cps=24}Oh, It's {b}REDACTED{/b}.{/cps}"

Ash "{cps=24}Let me clean my ears...{/cps}{w=0.5}{nw}"
extend "\n{cps=24}Now go ahead!{/cps}"

k "{cps=24}Jeez, you're really pushing it mister...but again it's Mio!{/cps}"

$ kname = "Mio"

Ash "{cps=24}Mio! Got it!{/cps}"

k "{cps=24}Now that you do...I'm gonna rest up.{/cps}"

centered "The girl walks up to the bed, and just dives in."
extend "\nWithout any concern or worry about who the bed belongs to."

centered "After Ash begged relentlessly she still wouldn't go, insisting he can just sleep on the the other half."
extend "\nTo which the cultured man declined, and left for the Gula- I mean the Sofa in the living room."

scene bg lrnl

Ash "{cps=24}Not even my first day and I'm getting caught up in trouble and confusion.{/cps}"
Ash "{cps=24}It's frustrating to not be able to comprehend things.{/cps}"
Ash "{cps=24}And am I really going crazy or did I really hear that weird buzz instead when she said her name the first few times?{/cps}"
Ash "{cps=24}It might just be my sleep deprivation kicking in.{/cps}"

scene bg lrnd

pause 1

centered "After the night passes"

pause 1

scene bg lrm


show ash normal at left
  
#Add normal clothing

#show jess smile2:
      #xpos 1.0 xanchor 1.0
      #yalign 1
      #yoffset 600

#show miho smile:
      #xpos 0.80 xanchor 1.0
      #yalign 1
      #yoffset 600



#Add Ash sleeping on the sofa

Ash "{cps=30}Uhmmm.{nw}{w=1}{/cps}"
Ash "{cps=30}Is it morning already?{/cps}"

centered "{cps=30}Ash glances at his watch, 6 am, a time he usually doesn't wake up at.{/cps}"

Ash "{cps=27}That's surprisingly early.{/cps}"

Ash "{cps=27}Is it coincidence or is my sleep cycle actually improving?{/cps}"
 
Ash "{cps=27}Perhaps that's it. A lot things can certainly change when you're not being called out hateful words and your existence being dismissed every second.{/cps}"

Ash "{cps=27}Maybe that isn't it. Maybe, just maybe, all of us have the ability to change for the better.{/cps}{nw}{w=1}"
extend "\n{cps=27}Even If we despise our circumstances or ourselves, or both.{/cps}"

Ash "{cps=27}Sometimes, just seeing my own weakness, my lacks of effort, makes me think otherwise.{/cps}{nw}{w=1}"
extend "\n{cps=27}It's because even when I try it's like the world is against me.{/cps}"

Ash "{cps=27}It feels like I'm just a hollow husk, without any childlike innocence and no personality, against all that I've known and all I've tried to avoid.{/cps}"

Ash "{cps=33}Or I'm just getting overly philosophical and wasting my time here.{/cps}"

show jess angry at right with moveinright 

G1 "{cps=33}Nope!{/cps}{nw}" 
extend "\n{cps=33}you {i}{b}are{/b}{/i} just an idiotic and crazy fool, but I'm glad you're at least aware of it.{/cps}"

Ash "{cps=33}Wait. You're awake?{/cps}{nw}{w=1}"
extend "\n{cps=33}I've been talking out loud?{/cps}{nw}{w=1}"
extend "\n{cps=33}And {b}HEYY!{/b}, I'm {i}not{/i} an Idiot or a crazy fool!{/cps}"


G1 "{cps=33}You sure look like an idiot to me!{/cps}"

Ash "{cps=33}I DO NOT!{/cps}"

G1 "{cps=27}Yes you do.{/cps}"

Ash "{cps=27}It's not worth it trying to explain it to someone like you anyways.{/cps}"

G1 "{cps=27}Excuse me? What does someone as low class as you know about basic logic or {i}ME?{/i}{/cps}"

menu:
    "More than necessary to make judgement I suppose.":
       jump choice5sharp
    "You really consider yourself high class. With that attitude?":
       jump choice5strike
    "Nothing much honestly.":
       jump choice5surprise

label choice5sharp:
     
    $G1Interest =+1
    $G1Respect =+1

    show jess shocked at right
    
    G1 "{cps=27}You are cocky you know that?{/cps}"
    
    G1 "{cps=27}Too cocky infact.{/cps}"

    jump choice5common

label choice5strike:
     
    $G1Disgust =+1
    $G1Respect =+1

    show jess shocked at right

    G1 "{cps=27}{b}WHA-{/b}{/cps}{nw}{w=1}"
    extend "\n{cps=27}{b}OF COURSE I DO!{/b}{/cps}"
   
    G1 "{cps=27}{b}The amount of disrespect you've shown is almost palpable, almost makes me surprised.{/b}{/cps}{nw}{w=1}"
    extend "\n{cps=27}{b}Almost{/b} is the key word here.{/cps}"

    jump choice5common

label choice5surprise:

    $G1Interest=+1
    $G1Affection=+1
  
    show jess shocked at right

    G1 "{cps=24}Do you have no pride? It's almost pitiful.{/cps}"
    
    G1 "{cps=24}Even though that's how someone like you should be.{/cps}"

    jump choice5common

label choice5common:
 
    show jess angry at right
    
    G1 "{cps=24}I shouldn't be conversing with someone so gloomy and pitiful anyways.{/cps}"

    G1 "{cps=24}I'm heading out.{/cps}"

    centered "She Added:"

    G1 "{cps=24}Don't follow me creep.{/cps}"

show jess angry at center with moveoutleft

hide jess angry with moveouttop

Ash "{cps=24}What's her problem?{/cps}"

Ash "{cps=24}And why does she think I'm a creep?{/cps}{nw}{w=1}"
extend "\n{cps=24}Do all women think of me that way or is that unique to her only?{/cps}"

M1 "{cps=24}It's only her. Don't worry I don't think you're a creep more like a weirdo.{/cps}"

show miho smile at right with moveinright:
      xpos 0.80 xanchor 1.0
      yalign 1
      yoffset 600


Ash "{cps=24}Wha-{/cps}{nw}{w=1}"
extend "\n{cps=27}You think I'm a weirdo? And when did you get here?{/cps}"

M1 "{cps=24}I guess just now? Since we're here together, living next door.{/cps}{nw}{w=1}"
extend "\n{cps=24}And Kinda.{/cps}"

Ash "{cps=24}I'm weird? What's so weird about me?{/cps}{nw}{w=1}"
extend "{cps=24}I mean really what is it?{/cps}"

M1 "{cps=24}I can't really say. It's just that the way you talk, or maybe your expressions?{/cps}"

M1 "{cps=24}It's honestly confusing. You look confused but understanding at the same time.{/cps}"

Ash "{cps=24}You mean my weirdness is incomprehensible?{/cps}"

M1 "{cps=24}Yeah! Take it as compliment.{/cps}"

Ash "{cps=24}I... don't want to.{/cps}"

show miho frownblush at right

M1 "{cps=24}It isn't the worst thing you can hear.{/cps}"

show miho smile at right

Ash "{cps=24}Is that my standards now? Not the worst thing.{/cps}"

M1 "{cps=24}Whispers: {i}I actually think you're kinda charming...{/i}{/cps}"

Ash "{cps=24}What?{/cps}"

M1 "{cps=39}WHAT?{/cps}"

centered "{cps=1}...{/cps}"

Ash "{cps=24}Anyways. Forgetting my {i}Weirdness{/i}.{/cps}"

show miho frownblush at right

M1 "{cps=24}I didn't mean to offend you...{/cps}"

Ash "{cps=24}Non taken.{/cps}"

M1 "{cps=24}Doesn't seem like it.{/cps}"

Ash "{cps=24}...{/cps}{nw}{w=1}"
extend "{cps=24}Forgetting my weirdness, this place is surprisingly cozy, this couch too.{/cps}"

show miho smile at right

M1 "{cps=24}Speaking of which, I've been meaning to ask, why have you been sleeping here?{/cps}{nw}{w=1}"
extend "\n{cps=24}Although it was cute, you were purring like a cat in your sleep. The cat was snuggling you too.{/cps}"

Ash "{cps=24}I was?{/cps}{nw}{w=1}"
extend "\n{cps=24}That's...embarrasing.{/cps}"

M1 "{cps=24}Don't avoid the question MCGee.{/cps}"

Ash "{cps=24}Oh, our new roommate decided to join us late at night, showed up at my door and took my bed.{/cps}"

M1 "{cps=24}That's strange... you're door has been wide open and I've seen no one except you and jess?{/cps}"

Ash "{cps=24}....maybe they left?{/cps}"

M1 "{cps=24}So early? What a weird guy.{/cps}"

Ash "{cps=24}Gal actually.{/cps}"

M1 "{cps=24}...They're a girl?..{/cps}"

Ash "{cps=24}Yeah why?{/cps}"

M1 "{cps=24}Nothing. Nothing. she didn't say anything weird to you, did she?{/cps}"

Ash "{cps=24}I don't want to be rude, but she was entirely...unique.{/cps}"

show miho smileblush at right

M1 "{cps=24}Uhmm...You do know a random girl entering a guys room in the middle of the night isn't normal?{/cps}"

Ash "{cps=24}Oh so that's what you were so hung up about. I'm well aware of that.{/cps}{nw}{w=1}"
extend "{cps=24}But she didn't mean anything like that, she was just...overwhelming.{/cps}"

M1 "{cps=24}I'm glad...{/cps}"

Ash "{cps=24}You are?{/cps}"

M1 "{cps=39}WHY WOULDN'T I BE?!{/cps}"

Ash "{cps=24}You know, maybe it's just my not so great perspective on girls my age but you're pretty weird as well.{/cps}"

M1 "{cps=24}In what way?{/cps}"

Ash "{cps=24}Sometimes you do and say things that can be misinterpreted.{/cps}{nw}{w=1}"
extend "\n{cps=24}But that's probably just me. I'm not great at reading people nowadays...{/cps}"

M1 "{cps=24}Hahahaha. You probably are. ahhaha.{/cps}"

Ash "{cps=24}Now it just feels like you're trying to confirm my suspicions.{/cps}"

M1 "{cps=24}Please don't...{/cps}"

Ash "{cps=24}Okay I won't.{/cps}"

M1 "{cps=24}Okay....Let's think about something else, what do you like to do?{/cps}"

menu:
    "Flirt with unsuspecting victims of mine.":
       jump choice6scare
    "Nothing.":
       jump choice6bore
    "Reading Novels, playing games, baking, and thinking unrealistic scenarios.":
       jump choice6nerd
    "Training, trying to do things no one has probably tried, and trying to live the way that makes me happiest.":
       jump choice6life
    "I don't really know. I like everything or most things.":
       jump choice6all
 
label choice6scare:
    $M1Fear=+1
    M1 "{cps=24}That's very funny...{/cps}"
    jump choice6common

label choice6bore:
    $M1Suspiscion=+1
    $M1Respect=+1
    M1 "{cps=24}oh...that's disappointing.{/cps}"
    jump choice6common

label choice6nerd:
    $M1Affection=+1
    $M1Love=+0.5
    $M1Respect=+0.25
    M1 "{cps=24}Woah, I like a lot of those things.{/cps}"
    jump choice6common

label choice6life:
    $ light = True  
    $M1Affection=+0.25
    $M1Respect=+0.5
    $M1Love=+0.25
    M1 "{cps=24}Isn't that the best way to live? Doing what you find fun!?{/cps}"
    jump choice6common

label choice6all:
    $M1Trust=+1
    $M1Affection=-1
    M1 "{cps=24}That's a problem that I've had before. Once though!{/cps}"
    jump choice6common

label choice6common:

M1 "{cps=24}Hmmn. I'm a big fan of novels, cooking and music!{/cps}"

Ash "{cps=24}Are you a fan of visual novels by chance?{/cps}"

M1 "{cps=24}Yeah, why?{/cps}"

Ash "{cps=24}Nothing, just giving someone a hint.{/cps}"

M1 "{cps=24}?{/cps}"

Ash "{cps=24}Well, I think I'm going to headout. Go on a walk.{/cps}"

M1 "{cps=24}Why so early?{/cps}"

Ash "{cps=24}It's my first time in japan, so I want to explore.{/cps}"

M1 "{cps=24}Wait, Can you stay?{/cps}"

Ash "{cps=24}...why?{/cps}"

M1 "{cps=24}Let's hangout a bit.{/cps}"

Ash "{cps=24}Uhmmm, Sure?{/cps}"

M1 "{cps=24}Come, Let's...sit together.{/cps}"

centered "{cps=77}IS THIS A ROMCOM, WHY IS THIS HAPPENING TO ME?{/CPS}"

centered "{cps=77}IS THIS GOODLUCK? IS THIS NOT MY BAD DAY?{/CPS}"

Ash "{cps=24}You mean...besides you on the sofa?{/cps}"

M1 "{cps=24}Yeah. What else could I mean?{/cps}{w=1}{nw}"
extend "\n{cps=24}Oh, do you maybe dislike me?{/cps}"

Ash "{cps=24}No! That's not it!{/cps}"

M1 "{cps=24}Are you maybe bad with girls?{/cps}"

Ash "{cps=24}...Yeah. It's just that I haven't interacted with girls my age since 6th grade.{/cps}"

M1 "{cps=24}Really?{/cps}"

Ash "{cps=24}Yeah. It's just that I've had bad experiences getting close to girls somewhat recently.{/cps}"

M1 "{cps=24}What happened?{/cps}"

Ash "{cps=24}I was called a creep and pervert unreasonably. Garnered the name R### King amoung the boys.{/cps}"

M1 "{cps=24}That's awful!{/cps}"

M1 "{cps=24}It's not true obviously! Right!? They framed you right?! I mean what about the girls? Did they support you?!{/cps}"

Ash "{cps=24}Why would they speak of an incident they caused? They were the ones who accused me of it.{/cps}"

M1 "{cps=24}That's unexpected, I thought the boys would be the ones since they mess around with eachother.{/cps}"

Ash "{cps=24}People can be as equally of deceiving no matter the circumstances.{/cps}"

Ash "{cps=24}Anyways, I don't want to talk about it.{/cps}"

M1 "{cps=24}I guess we can't sit together then...{/cps}"

Ash "{cps=24}No. I'm fine with that, it's just a bit awkward since being so close with the opposite sex isn't the norm where I'm from{/cps}"

M1 "{cps=24}You don't mind?{/cps}"

Ash "{cps=24}Don't take this as harrasment but no one would mind sitting next to a beautiful girl unless they're married.{/cps}"

M1 "{cps=37}So you think I'm beautiful?!{/cps}"

Ash "{cps=24}Compared to me most people are.{/cps}"

M1 "{cps=24}.......{/cps}"

Ash "{cps=24}But even then, you are indeed really beautiful compared to anyone I've ever seen.{/cps}"

M1 "{cps=24}...I don't know where you're from, but that'd be considered flirting here.{/cps}"

Ash "{cps=24}Facts are attempts at flirting now?{/cps}"

M1 "{cps=24}If you really think that way, then thanks, but don't use it on unsuspecting girls or you might get pepper sprayed.{/cps}"

Ash "{cps=24}Don't worry, I don't desire jailtime.{/cps}"

M1 "{cps=24}Well, are you going to sit or not?{/cps}"

Ash "{cps=24}Give me a second.{/cps}"

centered "{cps=24}Ash moves towards the sofa and sits besides the girl.{/cps}"

M1 "{cps=24}Not that close!!!{/cps}"

Ash "{cps=24}SORRY!{/cps}"

M1 "{cps=24}I'm just kidding!{/cps}"

M1 "{cps=24}Get closer! That's a bit far.{/cps}"

Ash "{cps=24}Really? Don't scare me like that.{/cps}"

M1 "{cps=24}Yeah, You don't really have a good sense of space do you?{/cps}"

Ash "{cps=24}I used to.{/cps}"

Ash "{cps=24}Is this close enough?{/cps}"

M1 "{cps=24}Yeah. It is.{/cps}"

Ash "{cps=24}There. Now what?{/cps}"

centered "{cps=24}She pulls out a tablet.{/cps}"

M1 "{cps=24}See these are all the novels I read.{/cps}"

Ash "{cps=24}Wow, that's surprising.{/cps}{nw}{w=1}"
extend "\n{cps=24}I see things like Mt, Cote, liar liar, railgun, 86, AD and bunny girl senpai?{/cps}{nw}{w=1}"
extend "\n{cps=24}All Lightnovels...You're...Surprisingly Cultured!{/cps}"

M1 "{cps=24}I'm surprised too! You know all of them!!!{/cps}"

Ash "{cps=24}Of course I do!{/cps}"

M1 "{cps=24}Yeah! Only a normie wouldn't!{/cps}"

Ash "{cps=24}Woah, you're a really hardcore weeb.{/cps}"

M1 "{cps=24}...{/cps}"

Ash "{cps=24}Don't worry, We'll be hardcore weebs together, I'm a hardcore otaku too.{/cps}"

M1 "{cps=24}Don't scare me like that, I thought I lost someone I could talk to.{/cps}"

Ash "{cps=24}Anyways. I know you know AD, that's the most suprising part. How do you even know that?{/cps}"

Ash "{cps=24}It's not exactly the kinda thing a girl would like.{/cps}"

M1 "{cps=24}I'm not just any girl am I?{/cps}"

Ash "{cps=24}If that's so, I want to know, do you know COAFK?{/cps}"

M1 "{cps=24}You mean with Stella, the mc and his sister?{/cps}"

Ash "{cps=24}Colour me impressed. Will you marry me?!!{/cps}"

M1 "{cps=24}{b}WHAAAAAAT?!!!!{/b}{/cps}"

Ash "{cps=24}Where would I find a woman this knowing of the arts?!!{/cps}"

M1 "{cps=24}WALMART! NO! I MEAN SERIOUSLY?!{/cps}"

Ash "{cps=24}Hahahah. Take it as a compliment but you knowing all this really made my day!{/cps}"

M1 "{cps=24}Don't say things like that as a joke! but thanks.{/cps}"

Ash "{cps=24}It's impossible for me to stop when expressing my unbridled joy.{/cps}"

M1 "{cps=24}It's impossible for me to use my brain when you say stuff like that.{/cps}"

Ash "{cps=24}Well, who's your favourite in COAFK?{/cps}"

M1 "{cps=24}The MC, actually, the whole squad, and the girl with glasses.{/cps}"

Ash "{cps=24}What about...the thigh scene?{/cps}"

M1 "{cps=24}It's my favourite....Is that bad?{/cps}"

Ash "{cps=24}I think {i}that's{/i} considered flirting.{/cps}"

Ash "{cps=24}The happiness I feel from someone who knows this. Is beyond words.{/cps}"

M1 "{cps=24}Well, I'm glad you think so!{/cps}{nw}{w=1}"
extend "\n{cps=24}And I'll keep in mind that you consider that flirting...{/cps}"

M1 "{cps=24}Anyways, I'm happy too.{/cps}"

M1 "{cps=24}Wanna watch some anime together?{/cps}"

Ash "{cps=24}Sure.{/cps}"

M1 "{cps=24}Let me get my blanket.{/cps}"

Ash "{cps=24}What are you going to do with it?{/cps}"

M1 "{cps=24}We'll share it.{/cps}"

Ash "{cps=24}We will?!{/cps}"

M1 "{cps=24}Yeah!{/cps}"

Ash "{cps=24}Well, I'm in. So how are we gonna do this?{/cps}"

M1  "{cps=24}I think this sofa can extend a bit.{/cps}"

Ash "{cps=24}is this position good? We're in the normal sofa sitting position.{/cps}"

M1 "{cps=24}No, You've got to and lay down like me.{/cps}"

Ash "{cps=24}But won't our legs get tangled that way?{/cps}"

M1 "{cps=24}They won't. Unless you want them to, You've just have to keep them to your side.{/cps}"

Ash "{cps=24}This is embarrasing...{/cps}"

M1 "{cps=24}It is, but I don't find it as much after knowing we have the same tastes.{/cps}"

M1 "{cps=24}I mean at least I can guarantee that even if you're a bit shy you're definitely not a creep.{/cps}"

Ash "{cps=24}Thanks, I guess.{/cps}"

Ash "{cps=24}Well, we are besides eachother now...{/cps}"

Ash "{cps=24}This feels a bit...{/cps}"

M1 "{cps=24}Intimate? I guess we're friends now.{/cps}"

Ash "{cps=24}I'm glad that our friendship is beyond boundaries.{/cps}"

M1 "{cps=24}You just said something really beautiful y'know.{/cps}"

Ash "{cps=24}Well, Should we watch SNS first?{/cps}"

M1 "{cps=24}Let's watch GS first!{/cps}"

Ash "{cps=24}Okay! GS first, then SNS, good?{/cps}"

M1 "{cps=24}Awesome!{/cps}"

centered "{cps=24}They started watching anime together!{/cps}"

centered "{cps=24}Slowly but surely they both fell asleep.{/cps}"

centered "{cps=24}After a few hours, Miho was the first to wake up.{/cps}"

scene bg lrd

M1 "{cps=24}What happened....Did I fall asleep?{/cps}"

M1 "{cps=24}Oh yeah, We were watching anime.{/cps}"

M1 "{cps=24}He's sleeping besides me, too close infact.{/cps}"

M1 "{cps=24}His head on my shoulder, looking towards me, with drool coming out his mouth. but judging his face...{/cps}"

M1 "{cps=24}He just looks so...innocent.{/cps}"

M1 "{cps=24}I thought he was funny but we have much in common too.{/cps}"

M1 "{cps=24}I think it's best if I just fall asleep again.{/cps}"

centered "{cps=24}Inside Ash's mind, and his dreams.{/cps}"

Ash "{cps=24}Why does?{/cps}"

Ash "{cps=24}what does?{/cps}"

Ash "{cps=24}For does?{/cps}"

Ash "{cps=24}Who does?{/cps}"

Ash "{cps=24}How?{/cps}"

Ash "{cps=24}water cold{/cps}"

Ash "{cps=24}Headhot?{/cps}"

Ash "{cps=24}Why?{/cps}"

Ash "{cps=24}Why do I feel so soft and warm?{/cps}"

Ash "{cps=24}It feels so relaxing anyways...{/cps}"

Ash "{cps=24}What's the point of living such a harsh life when you can just have fun?{/cps}"

Ash "{cps=24}You can just have fun and enjoy things to your fullest, can't you?{/cps}"

Ash "{cps=24}So what's the point of living so frugally in the modern world?{/cps}"

Ash "{cps=24}What's the point of not trying to live how you want even if you can't pay the price?{/cps}"

Ash "{cps=24}I can only decide if I see things through in life.{/cps}"

Ash "{cps=24}Speaking of which, where was I?{/cps}"

Ash "{cps=24}I was watching anime with Miho, wasn't I?{/cps}"

Ash "{cps=24}I Guess I fell asleep.{/cps}"

Ash "{cps=24}hmm...What's that sound?{/cps}"

play audio "audio/girlhum.mp3"

centered "{cps=24}Ash opens his eyes slowly but surely.{/cps}"

show jess shocked with dissolve:
      xpos 1.0 xanchor 1.0
      yalign 1
      yoffset 600

show miho frownblush with dissolve:
      xpos 0.80 xanchor 1.0
      yalign 1
      yoffset 650

G1 "{cps=24}Again...You were with \"{b}HIM!{/b}\" and sleeping cozy next to that {b}CREEEP!{/b}{/cps}"

M1 "{cps=24}NO- IT'S NOT LIKE THAT! AND HE ISN'T A CREEP!{/cps}"

Ash "{cps=24}Uh....{/cps}"

Ash "{cps=24}What's going on...{/cps}"

show jess smug with dissolve:
      xpos 1.0 xanchor 1.0
      yalign 1
      yoffset 600

show miho smileblush with dissolve:
      xpos 0.80 xanchor 1.0
      yalign 1
      yoffset 650

G1 "{cps=24}I was confronting Little miss Hussy around here for being all lovey dovey with an idiot like you!{/cps}{w=1}{nw}"
extend "\n{cps=24}Which a girl like her shouldn't! You've defiled her mind I'm sure of it.{/cps}"

M1 "{cps=37}Calling me a Hussy?! That's going too far, you old dimwit smooth brained floozy!{/cps}"

G1 "{cps=44}YOU! YOU! YOU DARE YOU PEASANT IDIOT GIRL. INEPT, ILLOGICAL, IRRATIONAL, UNDESIRED {b}B####!{/b}{/cps}"

M1 "{cps=44}YOUUU!!!!!!!{/cps}"

Ash "{cps=33}....PLEASE DON'T FIGHT!{/cps}"

M1 "{cps=55}OH NO! IT'S ON!{/cps}"

G1 "{cps=55}IT'S ON!{/cps}"

Ash "{cps=55}NO-{/cps}"

centered "{cps=55}Jess & Miho:{b}WHY SHOULD WE MISTER!!{/b}{/cps}"

Ash "{cps=24}First things first. It wasn't anything like that. We just watched anime together and fell asleep.{/cps}{w=1}{nw}"
extend "\n{cps=37}{b}I'M NOT A CREEP, NOT A PERVERT NOR WEIRD. YOU TWO SHOULD ACT MORE IKE YOU AGE!{/b}{/cps}"

G1 "{cps=45}I'M A LADY OF HIGH STATUS WHY SHOULD I LI-{/cps}"

Ash "{cps=45}BECAUSE LADY, PRINCESS, ROYAL WHATEVER!!! YOU SHOULD ACT DIGNIFIED REGARDLESS, ESPECIALLY SINCE YOU'RE WHATEVER YOU SAY!{/cps}"

G1 "{cps=24}...Yeah, as creepy as you are. You're right.{/cps}"

G1 "{cps=24}I'm sorry Miho. I shouldn't have said that.{/cps}"

M1 "{cps=24}Yes...I'm sorry too. I've said some pretty awful things.{/cps}"

G1 "{cps=24}It's fine, We'll consider it even.{/cps}"

show jess smug with dissolve:
      xpos 1.0 xanchor 1.0
      yalign 1
      yoffset 600

centered "{cps=2}...{/cps}"

Ash "{cps=24}Woah...That Actually worked?!{/cps}"

G1 "{cps=24}Of course It did! I'm not barbaric or unreasonable?{/cps}"

M1 "{cps=24}Yeah. That's just plain rude.{/cps}"

Ash "{cps=24}I didn't mean it that way!{/cps}"

M1 "{cps=24}I know!{/cps}"

G1 "{cps=24}Anyways. Where you two really not doing something suspicious?{/cps}"

Ash "{cps=24}let me put into your terms. Why would a peasant like me try to see a few minutes of comfort when he can not be creep,{/cps}{w=1}{nw}"
extend "\n{cps=24}and revel in the company of a maiden such as yourself for weeks, months or years on end?{/cps}"

G1 "{cps=24}...For scum you surprisingly make a logical point that only scum like you would think of.{/cps}"

M1 "{cps=24}I think you're just making it worse Ash..{/cps}"

Ash "{cps=24}I think I'm clarifying.{/cps}"

M1 "{cps=24}She doesn't seem to think so.{/cps}"

G1 "{cps=24}I seem to think so.{/cps}"

Ash "{cps=24}Take that Miho!{/cps}"

G1  "{cps=24}Don't think me agreeing with you is good!{/cps}"

Ash "{cps=24}Considering you addressed me with \"Creep\" constantly before,{/cps}{w=1}{nw}"
extend "{cps=24}I consider this a huge win!{/cps}"

M1 "{cps=24}Somehow I feel that's just intune with your personality as always.{/cps}"

centered "{cps=14}{b}...I see you, and I hear you. In this reality, you musn't only make choices for yourself, but depending on your choices...{/b}{/cps}"
extend "{cps=14}You must also choose the fate of others......That is all.{/cps}"

menu:
    "Jess: I think so too surprisingly.": 
        jump choice7wow
    "Jess: How do you know that much about him already?" if feel == True:
        jump choice7win
    "Jess: It isn't." if light == True:
        jump choice7none

label choice7wow:

    Ash "{cps=24}You really do?{/cps}"

    show jess smile with dissolve:
      xpos 1.0 xanchor 1.0
      yalign 1
      yoffset 600

    G1 "{cps=24}I do. Even I have to admit it.{/cps}"

    show jess smile2 with dissolve:
      xpos 1.0 xanchor 1.0
      yalign 1
      yoffset 600

    jump choice7common
    
label choice7win:
    
    M1 "{cps=24}Just spend a minute with him to get to know him!{/cps}"

    G1 "{cps=24}With him?{/cps}{w=1}{nw}"
    extend "\n{cps=34}alone?!{/cps}{w=1}{nw}"
    extend "\n{cps=55}NEVER!{/cps}{w=1}"

    M1 "{cps=24}I never specified that you'd have to be {b}alone{/b} with him.{/cps}"
    
    G1 "{cps=57}{b}WHA-{/b}{/cps}"
    extend "\n{cps=37}{b}JUST FORGET IT{/b}{/cps}"  
    
    jump choice7common

label choice7none:
    
    M1 "{cps=24}Really? But it is!{/cps}"
      
    G1 "{cps=24}It isn't if you see things as close as I do.{/cps}"

    M1 "{cps=24}I don't think so.{/cps}{w=1}{nw}"
    extend "\n{cps=24}If you really spent time with him you'd see.{/cps}"

    G1 "{cps=14}But.{/cps}{w=1}{nw}"
    extend "\n{cps=12}That just isn't true. Is it peasant?{/cps}"

    Ash "{cps=2}...Y-{/cps}"

    G1 "{cps=45}Either way, It doesn't matter.{/cps}"

    jump choice7common

label choice7common:

Ash "{cps=24}I know that you might not like me much.{/cps}{w=1}{nw}"
extend "\n{cps=24}But I want to maintain a good relationship with you and Miho.{/cps}{w=1}{nw}"
extend "\n{cps=24}That's an invaluable truth of my conviction as both a man,{/cps}{w=1}{nw}"
extend "\n{cps=24}And as someone who stands before you.{/cps}{w=1}"

M1 "{cps=24}I want to say that I feel the same.{/cps}{w=1}{nw}"
extend "\n{cps=24}Except that I'm not a man{/cps}."

G1 "{cps=24}As a Man you say, huh.{/cps}"

show jess sleepy with dissolve:
      xpos 1.0 xanchor 1.0
      yalign 1
      yoffset 600

G1 "{cps=24}It doesn't matter anyway.{/cps}"

show jess normal with dissolve:
      xpos 1.0 xanchor 1.0
      yalign 1
      yoffset 600

Ash "{cps=24}I guess that's a No.{/cps}"

G1 "{cps=24}No.{/cps}"

Ash "{cps=30}.........{/cps}"

M1 "{cps=27}Don't be down Ash, Sh-{/cps}"

show jess smug with dissolve:
      xpos 1.0 xanchor 1.0
      yalign 1
      yoffset 600

G1 "{cps=24}{b}NO.{/b}{/cps}{w=3}{nw}"
extend "\n{cps=24}{b}It's a resounding Yes.{/b}{/cps}"

M1 "{cps=24}THAT'S UNEXPECTED!{/cps}"

Ash "{cps=24}It's unexpected. Or is it Jess?{/cps}"

G1 "{cps=24}You're as sharp as I thought.{/cps}"

Ash "{cps=24}Same goes for you princess.{/cps}"

M1 "{cps=24}I feel more chemistry than even you thought I had with him!{/cps}{nw}{w=1}"
extend "\n{cps=24}Are you sure two aren't a thing?{/cps}"

centered "{cps=55}Both scream in unison: {b}{i}ABSOLUTELY NOT!{/i}{/b}{/cps}"

centered "{cps=1}...{/cps}"

Ash "{cps=24}Still it's pretty annoying, that \"peasant\" talk of yours.{/cps}"

G1 "{cps=24}I'll try my best to improve. From now on you're a commoner.{/cps}"

M1 "{cps=24}That...Isn't really better now is it?{/cps}"

G1 "{cps=24}It's what I can do at most.{/cps}"

Ash "{cps=24}It's good enough for me.{/cps}"

M1 "{cps=24}Well, that's great and all. But now that you two are friends?{/cps}{w=1}{nw}"
extend "\n{cps=24}I have to say that I'm getting bored.{/cps}"

G1 "{cps=24}Now that you talk about it, it was certainly getting frustratingly boring bantering with the peasant.{/cps}"

M1 "{cps=24}If you guys also want to get to know eachother. I have a great idea!{/cps}"

G1 "{cps=24}What is it? I hope it isn't something stupid.{/cps}"

Ash "{cps=24}Yeah, I'm curious too.{/cps}"

M1 "{cps=24}How about we watch a movie together?{/cps}"

G1 "{cps=24}That's actually not a bad idea.{/cps}"

M1 "{cps=24}I know right!{/cps}"

G1 "{cps=24}What genre?{/cps}"

M1 "{cps=24}Let me check my anime list.{/cps}"

G1 "{cps=24}...{b}WE'RE GONNA WATCH AN ANIME MOVIE?{/b}{/cps}"

M1 "{cps=24}Yes?{/cps}"

G1 "{cps=24}I DON'T WATCH ANIME!!! A PERSON LIKE ME NEVER WOULD.{/cps}"

Ash "{cps=24}?{/cps}{w=1}{nw}"
extend "\n{cps=24}How about this? Give it a chance, If you don't like it. We'll never do it again.{/cps}"

G1 "{cps=24}That's fine by me.{/cps}"

Ash "{cps=24}Miho!{/cps}"

M1 "{cps=24}Yeah?!{/cps}"

Ash "{cps=24}Choose a good one!{/cps}"

M1 "{cps=24}AYE AYE SIR! (Anyone who understood this reference please send me a marriage proposal.){/cps}"

centered "{cps=24}After sometime, Miho chooses a movie and they all sit down together. Ash brings some popcorn.{/cps}"

Ash "{cps=24}Here you go.{/cps}"

G1 "{cps=24}Where did you get buttered and sweetened popcorn from?{/cps}"

Ash "{cps=24}Oh that's quite simple. I made it. And take some lemonade too.{/cps}"

M1 "{cps=24}You know how to cook? That's a surprisingly good skill that guys don't usually have.{/cps}"

G1  "{cps=24}It's simple but that was unexpected for someone like you.{/cps}"

Ash "{cps=24}I think you should be saying \"less talking more eating.\" Followed by, let's start already.{/cps}"

G1 "{cps=2}...{/cps}{w=1}{nw}"
extend "\n{cps=24}Less talking more eating. Let's start already!{/cps}"

show ash smirk with dissolve

Ash "{cps=37}Now you're talking!{/cps}"

M1 "{cps=37}Yay!{/cps}"

centered "{cps=24}They all 3 watch the movie and continue on for 30 mins.{/cps}"

G1 "{cps=24}This has surprisingly been...awesome.{/cps}"

M1 "{cps=24}I'm so happy you liked it.{/cps}"

Ash "{cps=24}I think she's on ourside.{/cps}"

M1 "{cps=24}Yeah!{/cps}"

G1 "{cps=24}On your side? You think so? Well, that isn't the case.{/cps}"

G1 "{cps=24}But. I know this. That I'm starting to like your entertainment a lot more.{/cps}"

Ash "{cps=24}That's fine by me! It's my greatest achievement yet!{/cps}"

M1 "{cps=24}What's your favourite part?{/cps}"

Ash "{cps=24}I like it when they reunite!{/cps}"

G1 "{cps=24}I loved it when they exchanged letters. It wasn't romantic, it was heartwretching.{/cps}"

G1 "{cps=24}The way they cared about eachother! Constantly, whether afar, driven to war, or in times of isolated peace.{/cps}"

G1 "{cps=24}That's the meaning of love. To love is to do your best for the other person, and nothing can top that.{/cps}"

Ash "{cps=24}Wow, didn't expect you to be a romanticist?{/cps}{w=1}{nw}"
extend "\n{cps=25}Though, I'm really the same.{/cps}"
extend "\n{cps=24}I'd consider it even more than that. Love is without limits.{/cps}"

M1 "{cps=24}As they say beauty of affection is beyond words.{/cps}"

centered "{cps=24}They continued talking on and on for an hour or so.{/cps}"

Ash "{cps=24}That was a really good movie.{/cps}"

G1 "{cps=24}It was quite a surprise. It was good even with the comedy.{/cps}"

M1 "{cps=24}I'm glad you guys liked it! It was my first time watching this too.{/cps}"

G1 "{cps=24}So what are watching next?{/cps}"

Ash "{cps=24}You want to watch another one?{/cps}"

M1 "{cps=24}Me too!{/cps}"

Ash "{cps=24}If that's what you guys want.{/cps}"

Ash "{cps=24}Let me just go for a quick bathroom break.{/cps}"

scene bg lrd

centered "{cps=24}He went out to the bathroom. And freshend up.{/cps}"

centered "{cps=24}Ash thinks to himself:{/cps}"

centered "{cps=24}\"It's been fun hanging out and watching movies with them.\"{/cps}"

centered "{cps=24}\"It seems a common interest is what allows us all to be friendly, especially with Jess.\"{/cps}"

centered "{cps=24}\"It's fun but it's getting boring.\"{/cps}"

centered "{cps=24}\"I should probably get back, although for some reason I feel uneasy.\"{/cps}"

scene bg lrnl

show ash normal at right with dissolve

Ash "{cps=24}I'm back!{/cps}"

Ash "{cps=24}It seems like they started without me.{/cps}{w=1}{nw}"
extend "\n{cps=24}And it seems they fell asleep.{/cps}"

Ash "{cps=24}Well, it was definitely getting late.{/cps}"

centered "{cps=24}Ash grabbed the blanket, tidied it up and put it over them.{/cps}"

centered "{cps=24}Ash then grabs Miho's tablet, turns it off and lays it on the side.{/cps}"

centered "{cps=24}Ash then moves toward his bedroom.{/cps}"

scene bg mcr

centered "{cps=24}Well, like always it seems, I'm alone once again.{/cps}"

centered "{cps=24}It's a bit saddening being away from someone you can talk to.{/cps}"

"{cps=24}And sadness always reminds me of guilt.{/cps}"

"{cps=24}Which reminds me...of that one time I got scammed as a student. I remember just how angry dad was with me.{/cps}"

"{cps=24}And how much he despised my existence.{/cps}"

"{cps=24}I always tried my best to get along with him, make him happy, and be like a \"normal\" dad and son.{/cps}"

"{cps=24}It didn't take me long to realize, but I was just denying it...That dad...never wanted me.{/cps}"

"{cps=24}It's not that my mother or sister were any different. My head still aches for a reason.{/cps}"

"{cps=24}I'm not saying a country like this place, japan, is perfect.{/cps}"

"{cps=24}But...It'd be a lot easier for a person to run away, and live on their own.{/cps}"

"{cps=24}The luxury of such places isn't a guarantee in security.{/cps}"

"{cps=24}It's more of a chance to fight back, it's a guarantee of more opportunities.{/cps}"

"{cps=24}People tend to assume those who haven't succeeded have failed.{/cps}"

"{cps=24}People tend to assume that people's lack of success is attributed to their own ignorance & idiocy.{/cps}"

"{cps=24}But they never look back, and see.{/cps}"

"{cps=24}That not everyone has been dealt the same cards.{/cps}"

"{cps=24}And that's an undeniable truth that people don't want to accept.{/cps}"

"{cps=24}Or even worse, they don't care.{/cps}"

"{cps=24}There's great pain in life that some won't ever receive.{/cps}"

"{cps=24}And there's great joy that some won't ever comprehend.{/cps}"

"{cps=24}I just hope that joy is something I could comprehend.{/cps}"

"{cps=24}Will I ever be able to?{/cps}"

menu:
    "I will.":
        jump choice8believe
    "I won't.":
        jump choice8sad
    "Maybe.":
        jump choice8perhaps

label choice8believe:
    
    jump choice8common

label choice8sad:

    jump choice8common

label choice8perhaps:

    jump choice8common


label choice8common:

"{cps=24}I'd like to believe anyways.{/cps}"

"{cps=24}Because that's what makes me, me.{/cps}"

"{cps=24}I believe.{/cps}"

"{cps=3}I...{/cps}"

"{cps=24}Try to...{/cps}"

"{cps=24}Does it matter? I'm still gonna be a loser if I don't feel alive.{/cps}"

"{cps=24}Just believing isn't enough. Just living isn't enough.{/cps}"

"{cps=24}Living and believing is. That's why I've been praying, praying hard.{/cps}"

"{cps=24}But sometimes I think.{/cps}"

"{cps=24}Maybe. Just maybe. If I forget the world.{/cps}"

"{cps=24}And live my way, I'll start to live and feel alive.{/cps}"

"{cps=24}But I'm not a prodigy. I had my chances but I'm not as young anymore.{/cps}"

"{cps=24}Nor am I rich. I literally can't afford to make mistakes.{/cps}"

"{cps=24}but to think of it. There's millions more on this planet like me.{/cps}"

"{cps=24}In the same situation, or close enough.{/cps}"

"{cps=24}So what can I do? to be different?{/cps}"

"{cps=24}Maybe I should go back to my roots. My Old Self.{/cps}"

"{cps=24}That worked out great.{/cps}"

"{cps=24}but that was when I was a child.{/cps}"

"{cps=24}But...Adolescents and Adults...are often more stupid.{/cps}"

"{cps=24}Adulthood isn't just age, is it.{/cps}"

"{cps=24}The difference between them is, an adult lives to survive, and a child survives to live.{/cps}"

"{cps=24}At least for myself. I have only felt more dumber as I've aged.{/cps}"

"{cps=24}Children will always have something adults never will, and something they try to put down.{/cps}"

"{cps=24}Imagination, curiosity, and unrestricted joy.{/cps}"

"{cps=24}Well forgetting all the philosophy and mopping around.{/cps}"

"{cps=24}I really was a genius, wasn't I?{/cps}"

"{cps=24}Or did I really just like learning?{/cps}"

"{cps=24}I know it's the latter, but still, 3 languages & a half languages at 3 is pretty impressive.{/cps}"

"{cps=24}Speaking of childhood...What's up with Jess?{/cps}"

"{cps=24}She doesn't seem like a bad person. She might be from a reserved family.{/cps}"

"{cps=24}Or she might be from a rich family.{/cps}"

"{cps=24}She might even be a rich princess or the daughter of the president.{/cps}"

"{cps=24}Either way I'm not Keon Lennedy, or Kiyate Ayasaha so It'll be difficult getting along with her.{/cps}"

"{cps=24}Miho is a nice girl, even if a bit eccentric. She could help me with Jess.{/cps}"

"{cps=24}But that still wouldn't fix our awkward relationship.{/cps}"

"{cps=24}Maybe We could have a gaming session together?{/cps}"

"{cps=24}No, I don't have a console.{/cps}"

"{cps=24}Maybe we could visit an arcade together?{/cps}"

"{cps=24}No. I haven't been to one myself in japan. And I don't want to encounter any shady dudes.{/cps}"

"{cps=24}Plus she probably wouldn't like a place like that.{/cps}"

"{cps=24}OH! WHAT ABOUT A RESTAURANT?{/cps}"

"{cps=24}Wait. I'm broke.{/cps}"

"{cps=24}And she'd think I'm inviting her on a date, and I don't want to lose my manhood just yet.{/cps}"

"{cps=24}I don't know. I don't understand girls my age.{/cps}"

"{cps=24}I still have time to think.{/cps}"

"{cps=24}......{/cps}"

"{cps=24}But again...what can I do exactly?{/cps}"

"{cps=24}...{/cps}"

"{cps=24}Maybe...{/cps}{w=1}{nw}"
extend "\n{cps=24}I should spend time showing her something related to me.{/cps}"

"{cps=24}Yeah, Two birds with one stone..{/cps}"

"{cps=24}I'll entertain her and show her who I really am at the same time.{/cps}"

"{cps=24}At the same time, I remember someone told me \"Be Anyone but Yourself.\"{/cps}"

"{cps=24}I've been doing what others do for a while now.{/cps}"

"{cps=24}So It's only fair if listen to my stupid heart again....{/cps}{w=1}{nw}"
"\n{cps=24}Just once more...{/cps}"

"{cps=24}Then again.{/cps}{w=1}{nw}"
extend "\n{cps=24}What kind of man am I?{/cps}"

"{cps=24}That's the question everybody except me seems to know.{/cps}"

"{cps=24}I think I used to know too...{/cps}"
extend "{cps=24}...used to.{/cps}"

"{cps=24}Can I really present myself when I don't recognize the present me?{/cps}"

centered "{cps=24}Ash looks into the mirror{/cps}"

centered "{cps=24}He sees a canvas of distorted figure.{/cps}"

centered "{cps=24}It turns into a sharper image{/cps}"

centered "{cps=24}Getting sharper, and sharper still...{/cps}"  

centered "{cps=24}Until it resembles a person{/cps}"

centered "{cps=24}As soon as Ash sees it, he feels something...{/cps}"

centered "{cps=24}Nothingness...{/cps}"

centered "{cps=24}Then....... a sudden urge to vomit.{/cps}"

"..."

Ash "{cps=24}I...don't think...{/cps}{w=1}{nw}"

Ash "\n{cps=24}...I want to know...myself.{/cps}"

Ash "{cps=24}It's weird...{/cps}"

Ash "{cps=24}I want to know but at the same time...I don't.{/cps}"

Ash "{cps=24}I guess...I'll be someone else for now.{/cps}"

Ash "{cps=24}I'll try to better...{/cps}"

Ash "{cps=24}How about someone witty, observant and charming?{/cps}"

Ash "{cps=24}The first two I can manage, the latter will make me look like a dumbass creep.{/cps}"

Ash "{cps=24}That's all I can try. It's not like I can act like a gym bro or a spoiled brat.{/cps}"

Ash "{cps=24}Huh...It's All I Can Try!{/cps}"

Ash "{cps=24}I think I know what I can do.{/cps}"

Ash "{cps=24}But it's gonna take a lot of preparation.{/cps}"

Ash "{cps=24}Ash's Mind:{/cps}"


menu: 
    "You miss one hundred percent of the shots you don't take.":
        jump choice9nomiss
    "Time's ticken, better to get some rest early.":
        jump choice9regrets

label choice9nomiss:

 $ AshFun += 1

 Ash "{cps=24}I'm going to do it anyway.{/cps}"

 Ash "{cps=24}It's still 6:30 pm.{/cps}"

 Ash "{cps=24}Better get to work.{/cps}"

 jump choice9common

label choice9regrets:

 $ AshHealth += 1 

 Ash "{cps=24}It's early but considering I have really big eyebags...{/cps}"

 Ash "{cps=24}Yeah...I should sleep.{/cps}"

 Ash "{cps=24}...but...I want to improve my relationship with her.{/cps}"

 Ash "{cps=24}That's why...I should...do my best even if it get's me sleepy later.{/cps}"

 jump choice9common

label choice9common:
 
  Ash "{cps=24}I'll do as much as I can.{/cps}"
 
  Ash "{cps=24}Let's see what we're cookin with.{/cps}"
 
  Ash "{cps=24}Hmm. Some paprika, a bit of vinegar, cheese, eggs and yeast.{/cps}"

  Ash "{cps=24}A bit of this and a bit of that.{/cps}"

  Ash "{cps=24}I think I'll need some more cream too.{/cps}"

  centered "{cps=24}Several Hours Later...{/cps}"
  
  Ash "{cps=24}It's finally done....{/cps}"

  Ash "{cps=24}Kinda.{/cps}"

  Ash "{cps=24}It's eleven already, I should sleep.{/cps}"

  Ash "{cps=24}Time to hit the hay.{/cps}"

scene bg mcr

centered "{cps=24}Ash moves to his room.{/cps}"

centered "{cps=24}As soon as he spots it, he plops onto the bed Unconcernedly.{/cps}"

#Add bed plop sound

centered "{cps=24}It's as if he doesn't have a care in the world of what else goes on.{/cps}"

"{cps=24}Good night, Ash.{/cps}"

#Enter Paradigm shift

scene bg lrm

image jess sleepy:
    "images/jess/jess sleepy.png"
    zoom 0.4

show jess sleepy with dissolve:
   xpos 0.11 xanchor 0
   yalign 0
   yoffset 622

show miho frown with dissolve:
   xpos 1 xanchor 0
   yoffset 650

G1 "{cps=24}Mhhmm....{/cps}"

M1 "{cps=24}Mhmnhmhmh.....{/cps}"

G1 "{cps=24}wh-...{/cps}"

G1 "{cps=24}how long have we been asleep for?{/cps}"

M1 "{cps=24}hhmhm-{/cps}{w=1.5}{nw}"
extend "\n{cps=24}........Uh?{/cps}{w=1.5}{nw}"
extend "\n{cps=24}We might have slept through the whole night.{/cps}"

G1 "{cps=24}It's hard to remember but we were watching movies right?{/cps}"

M1 "{cps=24}Where did Ash go?{/cps}"

G1 "{cps=24}How would I know?{/cps}"

M1 "{cps=24}Maybe he went back after seeing us asleep.{/cps}"

G1 "{cps=24}What makes you think that?{/cps}{w=1}{nw}"
extend "\n{cps=24}And don't just ignore my question!{/cps}"

M1 "{cps=24}Maybe the fact that someone tucked us in with extra blankets?{/cps}"

G1 "{cps=24}Yeah I knew that! Of Course! That's obvious!{/cps}"

M1 "{cps=24}Or the fact that someone closed and put my tablet down to the sidetable.{/cps}"

G1 "{cps=24}I knew that!{/cps}"

M1 "{cps=24}Oh did you now?{/cps}"

G1 "{cps=34}Y-{/cps}"

M1 "{cps=27}Do you hear something smelling really good?{/cps}"

G1 "{cps=24}Now that you speak of it...Yeah? It smells quite nice actually.{/cps}"

G1 "{cps=24}We should get up, and check it out.{/cps}"

centered "{cps=-24}As they get up from the sofa. They get their answer almost immediately.{/cps}"

centered "{cps=24}They spot a familiar figure in the kitchen with an apron on.{/cps}"

"{cps=24}Whispers: Hey. Let's catch him off guard.{/cps}"

"Whisper Do we have to?"

"Whispers Do you not know how to have fun when the opportunity is right frickin there?!"

"{cps=24}WHATCHA COOKIN?{/cps}"

"{cps=24}AHHHHHHH!!!{/cps}"

centered "{cps=24}The boy falls over in surprise. And hits his head on the counter, mere inches from a knife.{/cps}"

M1 "{cps=24}SORRY!{/cps}!"

G1 "{cps=24}I KNEW THIS WOULD BE A BAD IDEA!{/cps}"

Ash "{cps=24}I for one, didn't think it was that bad.{/cps}"

Ash "{cps=24}Just don't do it while we're in the midst of sharp cutlery or tools.{/cps}"

M1 "{cps=24}Got it!{/cps}"

G1 "{cps=24}What were you even doing?{/cps}"

centered "{cps=24}He moves towards the oven and opens it up,{/cps}"

centered "{cps=24}Grabbing whatever was inside and putting it aside on the countertop.{/cps}" 

show ash normal

Ash "{cps=24}I didn't know what I could do to make a good impression on you.{/cps}"

Ash "{cps=24}So I decided to cook something, to show my gratitude,{/cps}{w=1}{nw}"
extend "\n{cps=24}and as a gesture to say that I hope we'll get along.{/cps}"

Ash "{cps=24}I've heard women like sweet things, I don't mean to generalize but please enjoy.{/cps}"

Ash "{cps=24}I've tried whipping up some fancy things you'd like too, lemon poset, crembrule, cheese cream chocolate pancakes, pasta alla putanesca, carrot cake... and a few more.{/cps}"

show jess shocked

G1 "{cps=24}That's unexpected, but...why cook of all things?{/cps}"

Ash "{cps=24}I realized that taking you to most restaurants would be a fail since you probably have chefs and all, plus, you'd hate it if we were spotted together.{/cps}"

G1 "{cps=24}Damn right! I would be.{/cps}"

Ash "{cps=24}And I don't know any other places around these parks, let alone places and things you'd like.{/cps}"

M1 "{cps=24}Me neither.{/cps}"

Ash "{cps=24}So I decided that the best decision was, to at least have you wake up to a cheerful morning.{/cps}{w=1}{nw}"
extend "\n{cps=24}I mean...Food is something we all need right?{/cps}"

show jess angry

G1 "{cps=24}I got that but that wasn't what I was asking.{/cps}"

Ash "{cps=24}Then what did you?{/cps}"

G1 "{cps=24}I was asking why you felt the need to do something for me in the first place?{/cps}"

Ash "{cps=24}To ensure our roommate relationship sails smoothly from now on?{/cps}"

show jess shocked

G1 "{cps=2}...{/cps}"

show jess pout

G1 "{cps=24}Look here. You and I, have our differences. But...{/cps}{nw}{w=1}"
extend "\n{cps=24}Even if I don't like you. AT ALL.{/cps}"


Ash "{cps=37}Ouch!{/cps}"

G1 "{cps=24}That doesn't mean you have to do anything special for me to get along with you as a roommate.{/cps}"

centered "{cps=24}She views Ash's face and droppy eyebags.{/cps}"

G1 "{cps=24}Especially if it worsens your health. Just look at those eyebags.{/cps}"

Ash "{cps=24}Oh These?! I'm just anemic that's why.{/cps}"

show jess angry

G1 "{cps=24}Must I repeat myself?{/cps}"

Ash "{cps=24}N-No! Ma'am.{/cps}"
#Actually ash angry1 = ash sad
show ash angry1

show jess smug

G1 "{cps=24}But...I must say. That I am indeed a huge fan of sweets, pastries and confections of all kinds.{/cps}"

show jess smile2

show ash smile

G1 "{cps=24}So I'll be sure to savour every single and last bite. Be Grateful.{/cps}"

Ash "{cps=24}I am.{/cps}"

centered "{cps=24}Jess reaches out into a cake, and puts her finger in her mouth to savour the taste of the cream.{/cps}"

#Jess reaches out into a cake, and puts her finger in her mouth to savour the taste. <--- Add animation

Ash "{cps=24}...I know that I mentioned maintaining a good roommate relationship, and you said I didn't have to do anything but...{/cps}"

G1 "{cps=24}Hmmn?{/cps}"

Ash "{cps=24}I want to be more than just roommates!{/cps}"
#CHANGE TO JESS BLUSHING LATER
show jess shocked

centered "{cps=24}Jess starts coughing and choking...{/cps}"

G1 "{cps=24}AKH-AH.....AH...YOU WHAT?!{/cps}"

Ash "{cps=24}I want to us to be friends too.{/cps}"

G1 "{cps=24}IDIOT! YOU COULD'VE LED WITH THAT.{/cps}"

Ash "{cps=24}Huh? Did I say something wrong?{/cps}"

centered "{cps=24}Narrator: As You can see, Our MC has a Case of the thick skulled, smooth brain, denser than antimatter anime MC trope.{/cps}"
extend "\n{cps=24}And before you ask, Yes, I'm allowed to break the fourth wall. I'm coded into this crap afterall.{/cps}"

centered "{cps=24}It's kinda like a crappier 9-5, this one goes on 24/7 as long as the game is run.{/cps}" 
extend "\n{cps=24}You know how many if and loop statements I have to manage?{/cps}"

centered "{cps=24}Welp! I gotta go or the creator is gonna dump more work on me. Au revoir!{/cps}"

G1 "{cps=24}Yeah! You did you idiot!{/cps}"

#Add effects and switch engine after exams 

Ash "{cps=24}What did I do?{/cps}"

M1 "{cps=24}When are you two putting a ring on it?{/cps}"

G1 "{cps=24}{b}WE'RE NOT!!!{/b}{/cps}"

M1 "{cps=24}You two just seem so close, even ignoring poor old me!{/cps}"

G1 "{cps=24}Does this seem like flirting to you?!{/cps}"

M1 "{cps=24}I don't know, you do seem like a descendent of the tsun-tsun tribe.{/cps}"

G1 "{cps=24}W-Wha?-{/cps}"

M1 "{cps=24}Haah...You have much to learn Jess.{/cps}"

G1 "{cps=24}I don't think I want to!{/cps}"

Ash "{cps=24}Oh. I think I realized why you were so flushed.{/cps}"

Ash "{cps=24}Don't worry, I don't dare to think that way about prettier girls then me.{/cps}"
extend "\n{cps=24}Which is a lot of them.{/cps}"

G1 "{cps=24}Whisper: You're an idiot.{/cps}"

M1 "{cps=24}You say something, Jess?{/cps}"

G1 "{cps=24} AH- NO! NOTHING. {/cps}"

M1 "{cps=24}Wait, so you do think that way about girls uglier than you?{/cps}"

Ash "{cps=24}Not really. Just wanted to say that I wasn't insinuating anything else.{/cps}"

M1 "{cps=24}CRYING EMOJI.{/cps}"

G1 "{cps=24}Saying \"Crying emoji\" outloud won't help your case.{/cps}"

G1 "{cps=24}And You! I don't know if you're on the spectrum or your plain stupid but are you saying you're gay?{/cps}"

Ash "{cps=24}NO- WHAT MADE YOU THINK THAT!{/cps}"

G1 "{cps=24}Stupid, Got it.{/cps}"

G1 "{cps=24}It was the whole, don't like any women thing.{/cps}"

Ash "{cps=24}I didn't say that! AND BY THAT LOGIC, I'D BE ANTI-WOMEN.{/cps}"

show jess smug

G1 "{cps=24}Considering the amibiguous way you talk,{/cps}" 
extend "\n{cps=24}I wouldn't be surprised if you were anti-brains.{/cps}{w=1}{nw}"
extend "\n{cps=24}Because you don't seem to use yours.{/cps}{w=1}{nw}"
extend "\n{cps=24}Oh sorry! I should be more considerate since you might NOT have ANY.{/cps}"

Ash "{cps=24}Woah there! MISTRESS! You're being unnecessarily aggressive today!{/cps}"

Ash "{cps=24}Wouldn't want my liege want to drink a cup of blood, freshly squeezed out of the new shipment of slaves?{w=1}{nw}{/cps}"
extend "\n{cps=24}Or perhaps you'd fancy causing poverty and starvation in the lives of millions and egging them on to EAT CAKE as usual?{/cps}"

G1 "{cps=24}Hey! That one's historically inaccurate.{/cps}"

M1 "{cps=24}You're fine with insults but not historical inaccuracies?{/cps}{w=1}{nw}"
extend "\n{cps=24}And You call him the weird one.{/cps}"

Ash "{cps=24}Yeah, Like choose a side.{/cps}"

M1 "{cps=24}Real.{/cps}"

Ash "{cps=24}Why do you talk like a chronically online dude Miho?{/cps}"

M1 "{cps=24}I don't know. Something about an extra chromosome.{/cps}"

centered "{cps=2}...{/cps}"

M1 "{cps=24}Just kidding!{/cps}"

G1 "{cps=24}Joking aside. We all have our own quirks, so it's not that strange for me to view things differently.{/cps}"

Ash "{cps=24}And Insults aside, I hope to be a good friend.{/cps}"

centered "{cps=24}He puts his right hand forward.{/cps}"

centered "{cps=24}She just stares at it silently.{/cps}"

G1 "{cps=24}I'm not going to shake your hand, but I do consider you one for now. An Acquaintance.{/cps}" 

Ash "{cps=24}Is that all?{/cps}"

G1 "{cps=24}It's the first step to camaraderie and friendship, is it not?{/cps}"

Ash "{cps=24}Is it?{/cps}"

G1 "{cps=24}It is, and don't get on my nerves now.{/cps}"

Ash "{cps=24}Well. If you say so. I'll take any chance I get.{/cps}"

M1 "{cps=24}Way to go Playboy! You've cleared her first flag!{/cps}"

Ash "{cps=24}Please don't say it like that.{/cps}"

M1 "{cps=24}You guys-mhmhn-should-mhmhnh-jump in and eat too. It's delish!{/cps}"

Ash "{cps=24}I see you're enjoying the creampuffs, and pancakes.{/cps}"

G1 "{cps=24}I almost forget. Let's eat before it gets cold.{/cps}"

centered "{cps=24}Ash feels relieved when she says that, his hard work won't go to waste afterall.{/cps}"

centered "{cps=24}Suddenly, Ash feels a hand grab and pull his.{/cps}"

centered "{cps=24}Soft, smooth, fluffy and delicate. Like a bubble that might pop just by his breathe.{/cps}"

centered "{cps=24}He had always been told his hands were womenly, but touching these ones, made him immediately reconsider those statements.{/cps}"

centered "{cps=24}It was Jess, pulling his hand along with her to the chair.{/cps}"

#show ash blushing with a shocked expression here. 

G1 "{cps=24}I mean {b}YOU{/b}, YOU IDIOT! You've worked so hard, might as well eat as much as you can.{/cps}"

centered "{cps=24}Despite them fighting mere moments before, the look on her face, a smile purer than innocence enamored him.{/cps}"

centered "{cps=24}Even after sitting down on the chair, he remained in a trance trying to realize what just happened to him.{/cps}"

centered "{cps=5}{b}BADUMP!{/b}{/cps}"

centered "{cps=24}{b}BA-DUMP!{/b}{/cps}"

centered "{cps=24}{b}BAAAA-DUMP!{/b}{/cps}"

centered "{cps=34}Ash?{/cps}"

centered "{cps=36}ASH?!{/cps}"

centered "{cps=55}AAAAASSSSSSSSSSSSSSHHHHHHHHHH!!!!!!!!!!{/cps}"

Ash "{cps=24}Wh-What?{/cps}"

M1 "{cps=24}Did you fall asleep or something? Jess and I've been screaming out for like a minute straight.{/cps}"

Ash "{cps=24}Sorry! I was lost in thought! What did you two want to say?{/cps}"

both "{cps=24}The Food tastes Great!{/cps}" 

Ash "{cps=24}Glad to know you guys liked it.{/cps}"

#Eventually Add both of their pictures to Both'
#Add borders to the profile picture box, and clean it up
#Add new Bg Music

M1 "{cps=24}You were really out of it y'know.{/cps}"

M1 "{cps=24}I guess everyone gets sleepy once in a while, just some more than others.{/cps}"

G1 "{cps=24}Isn't that obvious? sleep is a necessity.{/cps}"

G1 "{cps=24}Of course he's going to fall asleep after sleeping so late, if he even slept at all.{/cps}"

M1 "{cps=24}Just fall asleep after you finish eating, okay?{/cps}"

Ash "{cps=24}Got it.{/cps}"

G1 "{cps=24}The food is good, but you've made too much of it.{/cps}"

G1 "{cps=24}We're gonna have to refrigerate most of it.{/cps}"

Ash "{cps=24}Most of them are things that are meant to be frozen or cooled fortunately.{/cps}"

Ash "{cps=24}So let's focus on the things that aren't. Like the Pasta Alla Putanesca.{/cps}"

M1 "{cps=24}My first having it but it tastes delicious.{/cps}"

G1 "{cps=24}It's good, missing a bit of garnish on top, but otherwise it's spot on.{/cps}"

G1 "{cps=24}Do you make it regularly?{/cps}"

Ash "{cps=24}Actually, It's my first time.{/cps}"

G1 "{cps=24}...It's quite good for a first timer.{/cps}"

G1 "{cps=24}I'm a big fan of the sauce personally, so it makes happy that you didn't ruin the best part.{/cps}"

Ash "{cps=24}Then it's good that I want all in on the sauce.{/cps}"

default catname = "the cat"
default walkplan = "none"

label breakfast_afterMath:

centered "{cps=24}Several plates, and conversations later...{/cps}"

show ash normal at left with dissolve
show miho openblush at center with dissolve
show jess smile2:
    xpos 1.0 xanchor 1.0
    yalign 1.0
with dissolve

M1 "{cps=24}I think I've ascended.{/cps}{w=0.75}{nw}"
extend "\n{cps=24}Tell my family I died doing what I loved: eating pancakes.{/cps}"

G1 "{cps=24}You're exaggerating. Don't dramatize things.{/cps}"

M1 "{cps=24}Says the girl who had {b}four{/b} creme brulees.{/cps}"

show jess pout:
    xpos 1.0 xanchor 1.0
    yalign 1.0

G1 "{cps=24}Three. And a half.{/cps}{w=0.75}{nw}"
extend "\n{cps=24}The half does not count. I was testing the structure of it.{/cps}"

show ash weirded at left with dissolve

Ash "{cps=24}Testing the structure huh?{/cps}"

G1 "{cps=24}Quality assurance. Someone had to make sure your work was safe for consumption.{/cps}"

Ash "{cps=24}I'm going to pretend that was a compliment and carry it with me forever.{/cps}"

G1 "{cps=24}Pretend whatever you like. It will not make it one.{/cps}"

centered "{cps=24}Ash starts stacking plates. Jess, to everyone's surprise, picks up a dish towel.{/cps}"

show ash confused at left with dissolve

Ash "{cps=24}You're...helping?{/cps}"

G1 "{cps=24}Do not misunderstand. Leaving a commoner alone with fine porcelain is how plates become evidence.{/cps}"

Ash "{cps=24}Evidence of what?{/cps}"

G1 "{cps=24}Crimes against tableware.{/cps}"

M1 "{cps=24}Real.{/cps}"

Ash "{cps=24}Don't encourage her.{/cps}"

play audio "audio/Meow.mp3" volume 1

centered "{cps=24}A little orange ball of trouble trots out of the hallway.{/cps}"

if catfed:
    centered "{cps=24}It ignores Jess completely, climbs up Ash's sleeve, and settles on his shoulder like it pays rent there.{/cps}"

    show jess angry:
        xpos 1.0 xanchor 1.0
        yalign 1.0

    G1 "{cps=24}...Traitor.{/cps}"

    show ash smirk at left with dissolve

    Ash "{cps=24}It remembers who opened the tuna.{/cps}"

    M1 "{cps=24}So bribery works on cats {i}and{/i} on Jess. Noted.{/cps}"

    G1 "{cps=24}I {b}beg{/b} your pardon?{/cps}" 
    
else:

    centered "{cps=24}It flops directly onto Jess's foot and refuses to move.{/cps}"

    show jess sleepy:
     xpos 1.0 xanchor 1.0
     yalign 1.0

    G1 "{cps=24}...{/cps}{w=1}{nw}"
    extend "\n{cps=24}I cannot walk. I have been taken hostage.{/cps}"

    M1 "{cps=24}You could just move your foot.{/cps}"

    G1 "{cps=24}That would be cruel.{/cps}"

M1 "{cps=24}She's keeping it.{/cps}"

show ash normal at left with dissolve

Ash "{cps=24}Before anyone gets attached, we need permission. The academy, landlord, or whoever signs these things.{/cps}"

show jess pout:
    xpos 1.0 xanchor 1.0
    yalign 1.0

G1 "{cps=24}I will handle it.{/cps}"

M1 "{cps=24}...Handle it how?{/cps}"

G1 "{cps=24}Do not ask questions you do not wish to know the answers to.{/cps}"

M1 "{cps=24}She's going to buy the building, isn't she.{/cps}"

G1 "{cps=24}Don't be absurd. I would only buy the floor.{/cps}{w=0.75}{nw}"
extend "\n{cps=24}...Possibly the east wing.{/cps}"

Ash "{cps=24}And just like that, my rent is her pocket change.{/cps}"

M1 "{cps=24}We can't keep calling it 'the cat'! It needs a name!{/cps}"

G1 "{cps=24}It is not ours to name.{/cps}"

M1 "{cps=24}She's keeping it.{/cps}"

G1 "{cps=44}{b}I AM NOT-{/b}{/cps}"

menu:
    "Mochi.":
        jump choice10mochi
    "Tuna.":
        jump choice10tuna
    "Sir Whiskers the Third":
        jump choice10sir
    "Let Jess decide.":
        jump choice10jess

label choice10mochi:

    $ catname = "Mochi"
    $ M1Affection += 1

show miho smileblush at center with dissolve

M1 "{cps=44}MOCHI! It's round, it's orange, it's soft! It's perfect!{/cps}"

Ash "{cps=24}It's also the one thing in this apartment I'd consider eating, so I'm already invested.{/cps}"

G1 "{cps=24}...Acceptable.{/cps}"

jump choice10common

label choice10tuna:

    $ catname = "Tuna"
    $ G1Interest += 1

    G1 "{cps=24}You named it after its bribe.{/cps}"

    Ash "{cps=24}It's honest branding.{/cps}"

    show jess smug:
        xpos 1.0 xanchor 1.0
        yalign 1.0

    G1 "{cps=24}Unrefined. But accurate. I'll allow it.{/cps}"

jump choice10common

label choice10sir:
 
    $ catname = "Sir Whsikers III"
    $ G1Respect += 1

    show jess shocked:
        xpos 1.0 xanchor 1.0
        yalign 1.0

    G1 "{cps=24}...Third?{/cps}"

    Ash "{cps=24}The first two didn't make it.{/cps}"

    M1 "{cps=24}That's not dark, it's lore.{/cps}"

    show jess smile2:
        xpos 1.0 xanchor 1.0
        yalign 1.0
  
    G1 "{cps=24}A title. Finally, someone in this household understands decorum.{/cps}"

    jump choice10common

label choice10jess:

    $ catname = "Pudding"
    $ G1Trust += 1
    $ G1Affection += 1

    show jess sleepy:
        xpos 1.0 xanchor 1.0
        yalign 1.0
    
    G1 "{cps=24}...{/cps}{w=1}{nw}"
    extend "\n{cps=24}Pudding.{/cps}"

    M1 "{cps=24}She had it ready. She had the name {b}READY{/b}.{/cps}"

    show jess angry:
        xpos 1.0 xanchor 1.0
        yalign 1.0

    G1 "{cps=24}I DID NOT!{/cps}"

    jump choice10common

label choice10common:

    centered "{cps=24}Narrator: Before you ask, no, the cat is not a love interest. Yet{/cps}"
    extend "\n{cps=24}I just wanted to clear that up before the comment section catches fire.{/cps}"

show ash confused at left with dissolve

Ash "{cps=24}Okay, one more thing. where's our fourth roommate?{/cps}"

M1 "{cps=24}Your 'late-night girl'? You still insist she's real?{/cps}"

Ash "{cps=24}She's real! Short, dark hair, kicked me out my own bed!{/cps}"

show jess normal:
    xpos 1.0 xanchor 1.0
    yalign 1.0

G1 "{cps=24}I passed your room on my way out that morning.{/cps}{w=0.75}{nw}"
extend "\n{cps=24}Door wide open. Bed empty. Nobody in it.{/cps}"

Ash "{cps=24}...Then where did she go?{/cps}"

G1 "{cps=24}That is a question for you, not for me.{/cps}"

hide miho openblush with dissolve
hide jess normal with dissolve

scene bg mcr with fade

show ash weirded at left with dissolve

centered "FlashBack"

centered "{cps=24}Ash opens the door to his room.{/cps}"

centered "{cps=24}The blanket is folded in a perfect square. Hospital-corner perfect.{/cps}"
extend "\n{cps=24}Nothing like the girl who divided onto it headfirst.{/cps}"

Ash "{cps=24}That's...weird.{/cps}"

centered "{cps=24}The pillow is still faintly warm.{/cps}"

#add soft glass-tap sfx here
play audio "audio/CatSniff.mp3" volume 1

centered "{cps=24}Something glints on the terrace, right where it did that night.{/cps}"

show ash normal at left with dissolve

Ash "{cps=24}I completely forgot about that thing.{/cps}"

centered "{cps=24}Ash slides the glass door open and crouches down.{/cps}"

centered "{cps=24}It's a small silver tag, tarnished and cracked down one side.{/cps}"
extend "\n{cps=24}Something is engraved across it in tiny, careful letters.{/cps}"

centered "{cps=24}{b}0_Null-z-003{/b}{/cps}"

show ash confused at left with dissolve

Ash "{cps=24}...Where have I seen that?{/cps}"

Ash "{cps=24}No. I haven't. I'm just tired.{/cps}"

centered "{cps=24}He pockets it anyway.{/cps}"

centered "FlashBack End"

play audio "audio/JPdoorbell.mp3" volume 1

centered "{cps=30}{b}Ding-Dong.{/b}{/cps}"

scene bg lrm with fade

show ash surprised at left with dissolve
show miho frown at center with dissolve
show jess normal:
    xpos 1.0 xanchor 1.0
    yalign 1.0
with dissolve

M1 "{cps=24}Nobody's there.{/cps}{w=0.75}{nw}"
extend "\n{cps=24}There's just an envelope on the floor.{/cps}"

centered "{cps=24}{b}NOTICE TO RESIDENTS: HARUNO ALLOTMENT, DORMITORY F&M, APARTMENT-4{/b}{/cps}"
extend "\n{cps=24}Orientation at XY Academy of N-Learning, on Tuesday, 08:00.{/cps}"
extend "\n{cps=24}Attendance is mandatory. Residents are encouraged to arrive together.{/cps}"

show jess angry:
    xpos 1.0 xanchor 1.0
    yalign 1.0
    
G1 "{cps=24}Haruno Allotment.{/cps}{w=0.75}{nw}"
extend "\n{cps=24}Why is it always referenced under your name?{/cps}"

show miho openblush at center with dissolve

M1 "{cps=44}IT'S A VERY COMMON NAME! LIKE SMITH! OR TANAKA!{/cps}"

G1 "{cps=24}It is not.{/cps}"

M1 "{cps=24}MOVING ON!{/cps}"

Ash "{cps=24}...{/cps}{w=0.75}{nw}"
extend "\n{cps=24}Okay, I'm choosing not to touch that one today.{/cps}"

G1 "{cps=24}Wise.{/cps}"

Ash "{cps=24}So. The day after tomorrow. How do we go?{/cps}"

menu:
    "Walk together. All three of us.":
        jump choice11together
    "Walk a few steps behind so she doesn't feel crowded.":
        jump choice11space 
    "Go early with Miho and let Jess catch up.":
        jump choice11early

label choice11together:

    $ walkplan = "together"
    $ G1Respect += 1
    $ M1Trust += 1

    G1 "{cps=24}Together. In public. Where people can see me with...{/cps}{w=0.5}{nw}"
    extend "\n{cps=24}{i}you{/i}.{/cps}"

    M1 "{cps=24}It's a short walk!{/cps}"

    G1 "{cps=24}...Fine. But three meters apart.{/cps}"

    Ash "{cps=24}Three meters?{/cps}"

    G1 "{cps=24}Two and a half. Final offer.{/cps}"

    jump choice11common

label choice11space:
 
    $ walkplan = "behind"
    $ G1Trust += 1
    $ G1Affection += 1
    $ G1Suspicion -= 1

    show jess shocked:
        xpos 1.0 xanchor 1.0
        yalign 1.0

    G1 "{cps=24}Nothing. Do not make a habit of it.{/cps}"

    jump choice11common
    
label choice11early:

    $ walkplan = "early"
    $ M1Affection += 1
    $ G1Interest += 1
    $ G1Disgust += 1

    M1 "{cps=44}Yes! Konbini pastries on the way!{/cps}"

    show jess angry:
        xpos 1.0 xanchor 1.0
        yalign 1.0

    G1 "{cps=24}Early. With {i}her{/i}. To do what, exactly?{/cps}"

    M1 "{cps=24}Pastries...?{/cps}"

    G1 "{cps=24}I am coming. Early. I was always going to be early.{/cps}"

    Ash "{cps=24}I don't remember inviting you.{/cps}"

    G1 "{cps=24}It was implied!{/cps}"

    jump choice11common

label choice11common:

    scene bg mcr with fade

    #add soft night music here

    centered "{cps=24}Night falls. The apartment finally goes quiet.{/cps}"

    show ash normal at left with dissolve

    Ash "{cps=24}I can't sleep.{/cps}"

    centered "{cps=24}Ash slides open the terrace door and steps out into the cool air.{/cps}"
 
    Ash "{cps=24}It's strange. Last week I had nobody to talk to.{/cps}"
    extend "\n{cps=24}Now there are two girls who {i}insult{/i} me, and somehow that's an upgrade.{/cps}"

    play audio "audio/Door.mp3" volume 0.5
 
    show jess sleepy:
        xpos 1.0 xanchor 1.0
        yalign 1.0
    with dissolve

    G1 "{cps=24}If you are going to talk to yourself, at least do it quietly.{/cps}"

    show ash surprised at left with dissolve

    Ash "{cps=24}You're awake?{/cps}"

    G1 "{cps=24}I cannot sleep in unfamiliar rooms.{/cps}"

    Ash "{cps=24}...Neither can I.{/cps}"

    centered "{cps=24}She steps onto the terrace, holding [catname] against her chest like it weighs nothing and means everything.{/cps}"

    show jess smile2:
        xpos 1.0 xanchor 1.0
        yalign 1.0

    G1 "{cps=24}[catname] has decided that I am a bed.{/cps}"

    Ash "{cps=24}It has good taste.{/cps}"

    G1 "{cps=24}Do not flatter me. It is unbecoming.{/cps}"

    centered "{cps=24}They stand there for a while, in the kind of silence that doesn't need filling.{/cps}"   
 
    G1 "{cps=24}You cooked for a girl who called you a creep.{/cps}"

    Ash "{cps=24}In my defense, you did call me a peasant first.{/cps}"

    G1 "{cps=24}That is not a defense. That's just logical.{/cps}"

    show ash smile at left with dissolve

    Ash "{cps=24}Fair.{/cps}"

    G1 "{cps=24}Everyone who has ever smiled at me wanted something. A name. An introduction. My Father.{/cps}"

    G1 "{cps=24}You wanted nothing but to not be shouted at.{/cps}"

    Ash "{cps=24}That's still a want.{/cps}"

    show jess sleepy:
        xpos 1.0 xanchor 1.0
        yalign 1.0

    G1 "{cps=24}...A modest one. I can live with it.{/cps}"

    G1 "{cps=24}You make it very difficult to dislike you efficiently.{/cps}"

    Ash "{cps=24}I'm sorry. I'll try to be more hateable.{/cps}"

    G1 "{cps=24}See that you do.{/cps}"

    centered "{cps=24}She almost laughs. Almost. It's quieter than a breath.{/cps}"

    #add heartbeat sfx

    centered "{cps=5}{b}BADUMP.{/b}{/cps}"

    Ash "{cps=24}...{/cps}{w=0.75}{nw}"
    extend "\n{cps=24}So it wasn't nothing afterall.{/cps}"

    G1 "{cps=24}Hm?{/cps}"

    Ash "{cps=24}Nothing! Talking to myself again!{/cps}"

    show jess normal:
        xpos 1.0 xanchor 1.0
        yalign 1.0

    G1 "{cps=24}I will pretend I did not hear that.{/cps}"

    G1 "{cps=24}Goodnight, commoner.{/cps}"

    centered "{cps=24}She turns back toward the door. Then stops.{/cps}"

    show jess smile2:
        xpos 1.0 xanchor 1.0
        yalign 1.0

    G1 "{cps=24}...Ash.{/cps}"

    $ G1Affection += 1

    hide jess smile2 with dissolve

    show ash surprised at left with dissolve

    Ash "{cps=24}She said my name.{/cps}"

    Ash "{cps=24}She actually said my name.{/cps}"

    centered "{cps=24}He stands there a long time, grinning at the dark like an idiot.{/cps}"

    show ash normal at left with dissolve

    Ash "{cps=24}Okay. That's enough for one day.{/cps}"

    centered "{cps=24}He reaches into his pocket and turns the little silver tag over in his fingers.{/cps}"

    play audio "audio/fastwhoosh.mp3" volume 1

    centered "{cps=24}Something buzzes. Low, like static through a wall.{/cps}"

    Ash "{cps=55}Who's there?!{/cps}" with Shake((0.5, 1.0, 0.5, 1.0), 1.0, dist=15)

    $ Kname = "M#o"
    pause 0.5
    $ Kname = "Mio"

    show k smile:
        xpos 0.75 xanchor 1.0
        yalign 1
        yoffset 700
    with dissolve

    k "{cps=24}You kept it.{/cps}" 
    
    show ash surprised at left with dissolve

    Ash "{cps=37}You...!{/cps}"

    show k talk:
        xpos 0.75 xanchor 1.0
        yalign 1
        yoffset 700
  
    k "{cps=24}Good. keep it close. Don't lose it. {i}again{/i}.{/cps}"

    Ash "{cps=24}...Again?{/cps}"

    hide k talk with dissolve

    scene black with dissolve

    centered "{cps=24}To be continued...{/cps}"

    # ---- placeholder backgrounds ----
image bg train     = Solid("#4a5568")
image bg harbor    = Solid("#3b6a8f")
image bg oldtown   = Solid("#8a6a4f")
image bg arcade    = Solid("#b07a8c")
image bg seawall   = Solid("#d9895a")
image bg stairwell = Solid("#2d3238")

# ---- character positions ----
transform jess_pos:
    xpos 1.0 xanchor 1.0
    yalign 1.0

transform miho_pos:
    xpos 0.5 xanchor 0.5
    yalign 1.0

transform k_left:
    xpos 0.28 xanchor 1.0
    yalign 1
    yoffset 700

transform k_right:
    xpos 0.72 xanchor 1.0
    yalign 1
    yoffset 700

default toldmiho = False
default pillsecret = False


# =====================================================================
#  CHAPTER 1  -  "Apartment 4"  - Is this format good? Idk.
# =====================================================================

label tuesday_morning:

    pause 1.0

    centered "{cps=24}{b}Tuesday. 6:40 AM.{/b}{/cps}"

    scene bg mcr with fade

    show ash weirded at left with dissolve

    Ash "{cps=24}...Huh.{/cps}{w=0.75}{nw}"
    extend "\n{cps=24}I'm on the bed. When did I get on the bed?{/cps}"

    play audio "audio/Purr.mp3" volume 0.6

    centered "{cps=24}Something small, warm and orange is curled up on his chest.{/cps}"

    Ash "{cps=24}[catname]. You wouldn't happen to know if last night was a dream, would you?{/cps}"

    centered "{cps=24}The cat yawns. It's the closest thing to an answer he is going to get.{/cps}"

    centered "{cps=24}Ash opens his hand. The silver tag is still there.{/cps}"
    extend "\n{cps=24}But the engraving has gone smooth. Warm. Like it was never written on.{/cps}"

    show ash confused at left with dissolve

    Ash "{cps=24}Okay. Sleep deprivation. Anemia. Possibly mild poisoning from my own pasta.{/cps}"

    Ash "{cps=24}All completely reasonable explanations. I accept them without further questions.{/cps}"

    play audio "audio/Door.mp3" volume 1

    M1 "{cps=55}ASH! WAKE UP! WE'RE GOING TO MISS THE 7:30 TRAIN AND JESS HAS STARTED THE TAPPING!{/cps}"

    G1 "{cps=44}I am not tapping. I am {i}standing{/i} with {i}rhythm{/i}.{/cps}"

    Ash "{cps=24}Right. The correction slip. Orientation got pushed to Friday, and Miho declared the gap a national holiday.{/cps}"
    extend "\n{cps=24}I'd forgotten I agreed to that.{/cps}"

    show ash smirk at left with dissolve

    Ash "{cps=24}Coming!{/cps}"

    scene bg stm with fade

# ---- the walk to the station, depends on choice11 answer ----
    if walkplan == "together":

        show ash normal at left with dissolve
        show jess normal at jess_pos with dissolve
        show miho smile at miho_pos with dissolve

        M1 "{cps=24}Okay, but why are you walking three meters ahead of us?{/cps}"

        G1 "{cps=24}Two and a half. We agreed. I am maintaining the treaty.{/cps}"

        Ash "{cps=24}Does the treaty cover me stepping on a crack in the pavement and shifting the distance by two centimeters?{/cps}"

        show jess angry at jess_pos

        G1 "{cps=24}Do not test my borders, commoner.{/cps}"

        M1 "{cps=24}You two are the most exhausting couple I've ever met.{/cps}"

        G1 "{cps=24}{b}WE'RE NOT-{/b}{/cps}"

        Ash "{cps=55}{b}-A COUPLE!{/b}{/cps}"

        centered "{cps=24}Miho wheezes with laughter the entire way down the street.{/cps}"

    elif walkplan == "behind":

        show ash normal at left with dissolve
        show jess normal at jess_pos with dissolve

        Ash "{cps=24}Okay. Quietly. Respectfully. Several steps behind.{/cps}"

        centered "{cps=24}Jess glances back over her shoulder. Just once.{/cps}"

        show jess pout at jess_pos

        centered "{cps=24}Then again, thirty seconds later.{/cps}"

        centered "{cps=24}And again.{/cps}"

        Ash "{cps=24}Is something wrong?{/cps}"

        G1 "{cps=24}I am merely checking my six. It has nothing to do with you.{/cps}"

        Ash "{cps=24}You're checking your six every thirty seconds?{/cps}"

        G1 "{cps=24}It is a sensible security protocol!{/cps}"

        $ G1Affection += 1

    else:

        scene bg apcm with fade

        show ash smile at left with dissolve
        show miho openblush at miho_pos with dissolve

        M1 "{cps=24}Konbini melon bread! The first rule of a day out is to have melon bread!{/cps}"

        Ash "{cps=24}I like this rule.{/cps}"

        show jess smug at jess_pos with dissolve

        G1 "{cps=24}What a coincidence. I too happened to be passing by the konbini this early.{/cps}"

        show miho smileblush at miho_pos

        M1 "{cps=24}You were literally behind us the entire walk.{/cps}"

        show jess angry at jess_pos

        G1 "{cps=24}I was {i}independently{/i} early!{/cps}"

        centered "{cps=24}Miho hands her a cream bun. Jess takes it with the dignity of a head of state accepting a treaty.{/cps}"

        $ G1Interest += 1

        scene bg stm with fade

    # ---- the station (everyone rejoins here) ----
    show ash normal at left with dissolve
    show miho smile at miho_pos with dissolve
    show jess normal at jess_pos with dissolve

    M1 "{cps=30}Final check! Tickets, snacks, and absolutely zero responsibilities until Friday!{/cps}"
    extend "\n{cps=30}We've lived here for days and all we've seen of this city is cardboard boxes!{/cps}"

    Ash "{cps=30}Honestly? It's my first time in Japan, and so far I've seen two train stations and a hallway. I'm in.{/cps}"

    Ash "{cps=30}Fair warning, though. My budget is instant ramen.{/cps}"

    M1 "{cps=30}Everything on my list is free! Or, like, three hundred yen!{/cps}"

    G1 "{cps=30}I am here strictly to supervise. Someone must ensure you two do not wander into the sea.{/cps}"

    show miho smileblush at miho_pos with dissolve

    M1 "{cps=30}Is that why you're holding the flyer for the shopping arcade?{/cps}"

    show jess angry at jess_pos with dissolve

    G1 "{cps=30}This is a napkin.{/cps}"

    Ash "{cps=30}It has a map on it.{/cps}"

    G1 "{cps=30}It is a napkin {i}with a map on it{/i}.{/cps}"

    centered "{cps=24}Two men in dark suits stand beside the ticket gates, watching the morning crowd.{/cps}"

    show jess shocked at jess_pos with dissolve

    G1 "{cps=24}...Do not look at them. Keep walking. They are doubtless my father's.{/cps}"

    centered "{cps=24}The men bow. Not to Jess.{/cps}"

    show miho frown at miho_pos with dissolve

    centered "{cps=24}They bow toward Miho.{/cps}"

    show ash confused at left with dissolve

    Ash "{cps=24}...Wait a second.{/cps}"

    show jess angry at jess_pos with dissolve

    G1 "{cps=24}What is the meaning of this? Are those your father's men?{/cps}"

    show miho openblush at miho_pos with dissolve

    M1 "{cps=44}I—I have no idea who they are! Maybe they bowed at the wrong person?!{/cps}"

    centered "{cps=24}One of the men steps forward, holding a velvet-lined clipboard, and speaks in a voice too quiet for the crowd to hear.{/cps}"

    SM "{cps=24}Good morning, Young Mistress. The East Wing lease transfer has been finalized, per your instructions.{/cps}"

    show ash surprised at left with dissolve
    show jess shocked at jess_pos with dissolve

    Ash "{cps=24}\"Young Mistress\"?!{/cps}"

    G1 "{cps=24}EAST WING LEASE TRANSFER?!{/cps}{w=0.75}{nw}"
    extend "\n{cps=24}I said {i}I{/i} would handle the cat! I had a plan!{/cps}"

    show miho frownblush at miho_pos with dissolve

    M1 "{cps=35}I didn't {i}buy{/i} it! My family just... manages the Allotment! Technically!{/cps}"
    extend "\n{cps=35}The East Wing is the only wing that allows pets, and I couldn't let them kick [catname] out!{/cps}"

    show ash smirk at left with dissolve

    Ash "{cps=24}Haruno Allotment. Dormitory F&M. Apartment 4.{/cps}{w=0.75}{nw}"
    extend "\n{cps=24}'A very common name, like Smith or Tanaka,' huh?{/cps}"

    Ash "{cps=24}So Jess threatened to buy the east wing, and Miho just... owns it.{/cps}"

    G1 "{cps=24}I was speaking {i}hypothetically{/i}!{/cps}"

    M1 "{cps=24}Can we please not do this in the middle of a train station at rush hour?!{/cps}"

    G1 "{cps=24}...{/cps}{w=0.75}{nw}"
    extend "\n{cps=24}You. And I. Will have a very long conversation tonight.{/cps}"

    M1 "{cps=24}Yes ma'am...{/cps}"

    play audio "audio/JPdoorbell.mp3" volume 1

    centered "{cps=24}A chime echoes through the concourse. The 7:30 is pulling in.{/cps}"

    # ---- the train: Mio shows up ----
    scene bg train with fade

    show ash normal at left with dissolve
    show miho frown at miho_pos with dissolve
    show jess pout at jess_pos with dissolve

    Ash "{cps=24}Well, on the bright side, nobody's calling me a creep today.{/cps}{w=0.75}{nw}"
    extend "\n{cps=24}Mostly because the two heiresses flanking me are drawing all the attention.{/cps}"

    G1 "{cps=24}Lower your voice, commoner. You are drawing attention.{/cps}"

    M1 "{cps=24}Look, there's an empty row of four by the window!{/cps}"

    centered "{cps=24}They slide into the seats as the doors hiss shut.{/cps}"

    centered "{cps=24}The seat beside Ash was empty a second ago. It isn't now.{/cps}"

    play audio "audio/fastwhoosh.mp3" volume 0.5

    show k smile at k_left with dissolve

    k "{cps=24}Morning, Ash.{/cps}"

    show ash surprised at left with Shake((0.5, 1.0, 0.5, 1.0), 0.6, dist=12)

    Ash "{cps=55}M-MIO?!{/cps}"

    show jess angry at jess_pos with dissolve
    show miho open at miho_pos with dissolve

    G1 "{cps=24}You said she was real. I assumed you were sleep-deprived.{/cps}"
    extend "\n{cps=24}Who {i}is{/i} that, and why is she wearing a key to our front door?!{/cps}"

    M1 "{cps=24}Wait... short dark hair... that's the girl you were talking about?!{/cps}"

    Ash "{cps=37}I told you! Short, dark hair, kicked me out of my own bed!{/cps}"

    show k talk at k_left

    k "{cps=24}I told you I was your new roommate. Nobody ever believes me on the first day.{/cps}"

    centered "{cps=24}She leans closer to Ash—so close the faint static hum returns in his ears.{/cps}"

    show k grin at k_left

    k "{cps=24}By the way... you still haven't checked the back of the tag.{/cps}"

    Ash "{cps=24}What?{/cps}"

    k "{cps=24}Shh. The announcement is starting.{/cps}"

    centered "{cps=24}A recorded voice chimes through the carriage, drowning out whatever Mio might say next.{/cps}"

    menu:
        "Slip your hand into your pocket and feel the back of the silver tag":
            jump choice12tag
        "Introduce Mio to Miho and Jess properly before Jess explodes":
            jump choice12intro
        "Ask Mio point-blank how she got on this train":
            jump choice12ask

label choice12tag:

    $ pillsecret = True

    centered "{cps=24}Under cover of the announcement, Ash's thumb brushes the underside of the tag.{/cps}"
    extend "\n{cps=24}Where it was smooth an hour ago, sharp, fresh grooves bite into his skin.{/cps}"

    Ash "{cps=20}(...'Sub-Level 02. Slot 04.' This building has a basement?){/cps}"

    show k smile at k_left

    k "{cps=24}Found it.{/cps}"

    jump choice12common

label choice12intro:

    $ G1Trust += 1
    $ M1Trust += 1

    Ash "{cps=24}Jess, Miho—this is Mio. Mio, this is Jess and Miho. See? Real. Walking, talking, key-wearing.{/cps}"

    G1 "{cps=24}You said a girl stole your bed and vanished. You did not say she carried a {i}key{/i}.{/cps}"

    show k widesmile at k_left

    k "{cps=24}He snores softly, too. Like a broken kettle.{/cps}"

    M1 "{cps=24}...How does she know that?!{/cps}"

    show ash weirded at left with dissolve

    Ash "{cps=24}...Wait. Last night I was standing on the terrace. Who put me on the bed?{/cps}"

    show k smile at k_left

    k "{cps=24}Ask the cat.{/cps}"

    jump choice12common

label choice12ask:

    $ G1Interest += 1

    Ash "{cps=24}How did you get on this train? You weren't at the apartment this morning.{/cps}"

    show k idk at k_left

    k "{cps=24}I took a shortcut.{/cps}"

    Ash "{cps=24}From where?{/cps}"

    show k veye at k_left

    k "{cps=24}Somewhere you've already been, Ash. You just haven't remembered the floor plan yet.{/cps}"

    jump choice12common

label choice12common:

    show ash weirded at left with dissolve

    G1 "{cps=24}The Allotment's letter said our placements were 'selected by compatibility algorithm.'{/cps}"

    Ash "{cps=24}Compatibility algorithm?{/cps}"

    G1 "{cps=24}If an algorithm paired me with a commoner, a clumsy heiress, and a ghost...{/cps}"

    M1 "{cps=24}Hey, I'm right here!{/cps}"

    show k smile at k_left

    k "{cps=24}Then the algorithm is working perfectly.{/cps}"

    centered "{cps=24}Ash realizes the thing in his chest, the one he'd written off as an empty husk, is still very much beating.{/cps}"
    extend "\n{cps=24}Terrified. And wide awake.{/cps}"

    scene black with fade

    centered "{cps=24}End of Chapter 1 — \"Apartment 4\"{/cps}"


# =====================================================================
#  CHAPTER 2  -  "Three Wishes"
# =====================================================================

label chapter2_start:

    centered "{cps=24}{b}Chapter 2 — \"Three Wishes\"{/b}{/cps}"

    scene bg harbor with fade

    show ash normal at left with dissolve
    show miho smile at miho_pos with dissolve
    show jess normal at jess_pos with dissolve

    centered "{cps=24}The train spits them out into the harbor district: salt air, gull noise, and a sky the color of a faded postcard.{/cps}"

    show miho open at miho_pos with dissolve

    M1 "{cps=30}Okay! Ground rules for the Great Day Out!{/cps}"
    extend "\n{cps=30}Rule one: nobody opens the map unless we are truly, honestly lost.{/cps}"

    Ash "{cps=30}That's a terrible rule.{/cps}"

    show miho smileblush at miho_pos with dissolve

    M1 "{cps=30}It's the best rule! I want to {i}explore{/i}. Back alleys, hidden stairs, the lighthouse, that shrine everyone says you can't find twice!{/cps}"
    extend "\n{cps=30}I want to find something that isn't in a brochure. Just once.{/cps}"

    show jess pout at jess_pos with dissolve

    G1 "{cps=30}I have a single errand. Only one. It is entirely logistical.{/cps}"

    show ash smirk at left with dissolve

    Ash "{cps=30}Does the errand involve the napkin that is definitely a napkin?{/cps}"

    show jess angry at jess_pos with dissolve

    G1 "{cps=30}I require appropriate {i}attire{/i}! Everything I own was selected by my father's stylists!{/cps}"
    extend "\n{cps=30}I am not— it is not— {w=0.5}I would simply like to {i}choose{/i} something. For once.{/cps}"

    show miho smile at miho_pos with dissolve

    M1 "{cps=30}Aww.{/cps}"

    G1 "{cps=30}Do not 'aww' me!{/cps}"

    show ash normal at left with dissolve

    centered "{cps=24}Mio hasn't joined the planning. She stands at the railing, one hand pressed to her temple, watching the water as if it might speak first.{/cps}"

    show k sad at k_right with dissolve

    Ash "{cps=24}Mio? You've barely said a word since the train.{/cps}"

    k "{cps=24}Sorry. It's loud in here.{/cps}"

    Ash "{cps=24}...Here? It's a harbor. It's mostly seagulls.{/cps}"

    show k talk at k_right

    k "{cps=24}Not out there. {i}In{/i} here.{/cps}"
    extend "\n{cps=24}Names, rooms, staircases. They haven't sat still since last night.{/cps}"

    show k smile at k_right

    k "{cps=24}I don't need a destination. I just need somewhere the wind is louder than my head.{/cps}"
    extend "\n{cps=24}Ignore me. Go be tourists.{/cps}"

    Ash "{cps=20}(She says it lightly. She doesn't mean it lightly.){/cps}"

    Ash "{cps=24}Okay. Tourists first. But nobody gets left behind today.{/cps}"

    show miho openblush at miho_pos with dissolve

    M1 "{cps=44}Deal!{/cps}"

    show jess pout at jess_pos with dissolve

    G1 "{cps=24}...Acceptable.{/cps}"

    # ---------------- Stop 1: the old town (Miho wants to explore) ----------------

    scene bg oldtown with fade

    show ash normal at left with dissolve
    show miho smile at miho_pos with dissolve
    show jess pout at jess_pos with dissolve

    centered "{cps=24}Forty minutes later the old town has swallowed them whole: crooked stairs, laundry lines, and alleys that all look exactly like the last one.{/cps}"

    G1 "{cps=30}We have passed that vending machine three times.{/cps}"

    M1 "{cps=30}That means it's a landmark! We're not lost, we're {i}orienting{/i}!{/cps}"

    centered "{cps=24}The lane forks. Narrow, unmarked stairs climb to the left. A wider alley drops to the right.{/cps}"

    menu:
        "Back Miho's hunch and take the unmarked stairs":
            jump choice13hunch
        "Pull out the map and suggest a proper route":
            jump choice13map
        "Ask Mio, who keeps glancing at the stairs":
            jump choice13mio

label choice13hunch:

    $ M1Affection += 1
    $ M1Trust += 1

    show ash smile at left with dissolve

    Ash "{cps=24}Left. The stairs look like the kind of thing you can't find twice.{/cps}"

    show miho openblush at miho_pos with dissolve

    M1 "{cps=44}Yes! Thank you! Someone finally understands the rules!{/cps}"

    show jess angry at jess_pos with dissolve

    G1 "{cps=24}Your rules lack basic structural integrity.{/cps}"

    jump choice13common

label choice13map:

    $ G1Respect += 1
    $ M1Affection -= 1

    show ash normal at left with dissolve

    Ash "{cps=24}Sorry, Miho. One look at the map. Just to get us pointed the right way.{/cps}"

    show miho frown at miho_pos with dissolve

    M1 "{cps=24}That's cheating...{/cps}"

    show jess smug at jess_pos with dissolve

    G1 "{cps=24}Finally. Someone with a working sense of direction.{/cps}"

    centered "{cps=24}The map points them to the unmarked stairs anyway. Miho does not let anyone forget it.{/cps}"

    jump choice13common

label choice13mio:

    $ G1Suspicion += 1
    $ pillsecret = True

    show k normal at k_right with dissolve

    Ash "{cps=24}Mio. You keep looking at the stairs.{/cps}"

    show k veye at k_right

    k "{cps=24}Left. Past the fish stall, then up. There's a shrine at the top.{/cps}"

    show ash weirded at left with dissolve

    Ash "{cps=24}You've been here before?{/cps}"

    show k sad at k_right

    k "{cps=24}Not me. ...Somebody.{/cps}"

    show jess angry at jess_pos with dissolve

    G1 "{cps=24}That is not a reassuring answer.{/cps}"

    jump choice13common

label choice13common:

    scene bg harbor with fade

    show ash normal at left with dissolve
    show miho smile at miho_pos with dissolve
    show jess normal at jess_pos with dissolve

    centered "{cps=24}The stairs end at a small weathered shrine, and beyond it the whole harbor opens up: cranes, ferries, and a thousand rooftops stepping down to the water.{/cps}"

    show miho openblush at miho_pos with dissolve

    M1 "{cps=30}We found it. We actually found it.{/cps}"

    show miho smileblush at miho_pos with dissolve

    M1 "{cps=30}I've never gotten lost on purpose before, you know.{/cps}"
    extend "\n{cps=30}Everywhere I go, someone's already been there first to make sure it's safe.{/cps}"

    Ash "{cps=30}Then today it's all yours. Nobody checked this one.{/cps}"

    show ash smile at left with dissolve

    Ash "{cps=24}Also, first week in Japan, and I'm standing on a mountain shrine. I felt something just now. Don't tell the others.{/cps}"

    show jess pout at jess_pos with dissolve

    G1 "{cps=30}...It is an acceptable view.{/cps}"

    show k smile at k_right with dissolve

    k "{cps=24}It's a little quieter up here.{/cps}"

    # ---------------- Stop 2: the arcade (Jess wants clothes) ----------------

    scene bg arcade with fade

    play audio "audio/packstation.mp3" volume 0.3

    show ash normal at left with dissolve
    show miho smile at miho_pos with dissolve
    show jess normal at jess_pos with dissolve

    centered "{cps=24}The shopping arcade is a long tunnel of striped awnings and shop-bell chimes.{/cps}"

    G1 "{cps=30}Stay behind me. Touch nothing. Look at nothing. I am conducting reconnaissance.{/cps}"

    Ash "{cps=30}Reconnaissance.{/cps}"

    M1 "{cps=30}She's walked past the same boutique window four times.{/cps}"

    G1 "{cps=30}I am studying their window {i}display{/i}!{/cps}"

    SW "{cps=37}Is that her? The one from the news?{/cps}"

    SM "{cps=37}Dude, her dad owns half the harbor district.{/cps}"

    show jess shocked at jess_pos with dissolve

    G1 "{cps=24}...Do not look at them. Keep walking.{/cps}"

    Ash "{cps=24}Are you okay?{/cps}"

    G1 "{cps=24}I am {b}fine{/b}.{/cps}"

    centered "{cps=24}Her hands are not fine. They've closed around the napkin until it's a ball.{/cps}"

    menu:
        "Step in front of her and crack a joke to cover for her":
            jump choice14joke
        "Steer her down a quiet side lane to a little secondhand shop":
            jump choice14lane
        "Tell the whisperers to mind their own business":
            jump choice14confront

label choice14joke:

    $ G1Affection += 1

    show ash smirk at left with dissolve

    Ash "{cps=24}Ignore them. Obviously they mean me. 'The one from the news.' Local man survives own pasta.{/cps}"

    show jess pout at jess_pos with dissolve

    G1 "{cps=24}...That was an atrocious joke.{/cps}"

    show jess smug at jess_pos with dissolve

    G1 "{cps=24}Do not tell it again. Come. There is a shop at the end.{/cps}"

    jump choice14common

label choice14lane:

    $ G1Trust += 1
    $ G1Interest += 1

    show ash normal at left with dissolve

    Ash "{cps=24}There's a side lane. Fewer windows, fewer people, and a tiny shop with a bell on the door.{/cps}"

    show jess pout at jess_pos with dissolve

    G1 "{cps=24}...Lead the way. Quickly.{/cps}"

    jump choice14common

label choice14confront:

    $ G1Respect += 1
    $ M1Affection += 1

    show ash smirk at left with dissolve

    Ash "{cps=24}Hey. It's a shopping arcade, not a zoo.{/cps}"

    SW "{cps=37}S-sorry!{/cps}"

    show miho openblush at miho_pos with dissolve

    M1 "{cps=44}Ash, that was so cool!{/cps}"

    show jess angry at jess_pos with dissolve

    G1 "{cps=24}I did not request a bodyguard.{/cps}"

    show jess pout at jess_pos with dissolve

    G1 "{cps=24}...The whisper volume has dropped considerably, however. Acceptable.{/cps}"

    jump choice14common

label choice14common:

    centered "{cps=24}The little shop at the end of the lane smells of old cotton and sea air. Nobody inside looks twice at her.{/cps}"

    show jess pout at jess_pos with dissolve

    centered "{cps=24}Jess stands in front of one rack for a very long time, one hand hovering over a plain navy jacket with a single mismatched button.{/cps}"

    show miho frown at miho_pos with dissolve

    M1 "{cps=24}You brought, like, nine suitcases. And you're out of clothes?{/cps}"

    G1 "{cps=24}Nine suitcases of garments approved by a committee.{/cps}"
    extend "\n{cps=24}I own a hundred and twelve blouses. Not one of them was a decision.{/cps}"

    show ash smile at left with dissolve

    Ash "{cps=24}That one's good. The button's a little wrong. In a good way.{/cps}"

    G1 "{cps=24}It is... merely adequate.{/cps}"

    show miho smileblush at miho_pos with dissolve

    M1 "{cps=24}She's smiling.{/cps}"

    G1 "{cps=24}I am {i}not{/i}.{/cps}"

    centered "{cps=24}She pays in coins and says nothing about how carefully she counts them.{/cps}"

    show miho open at miho_pos with dissolve

    M1 "{cps=24}Oh! Can I get four of these sea-glass charms? One each.{/cps}"

    Ash "{cps=24}Four?{/cps}"

    M1 "{cps=24}Four for now. The other two can have theirs when they show up. Six rooms, remember?{/cps}"

    M1 "{cps=24}And Mio hasn't decided to stay yet, but she will. She just doesn't know it.{/cps}"

    # ---------------- Stop 3: the seawall (Mio needs quiet) ----------------

    scene bg seawall with fade

    show ash normal at left with dissolve
    show miho smile at miho_pos with dissolve
    show jess smug at jess_pos with dissolve

    centered "{cps=24}By late afternoon the light has turned to copper and the crowds thin out along the breakwater.{/cps}"

    centered "{cps=24}Jess has worn the new jacket out of the shop. She pretends not to notice anyone noticing.{/cps}"

    show k sad at k_right with dissolve

    centered "{cps=24}Mio slows. Then she stops in the middle of the path, fingers pressed hard against her temple.{/cps}"

    Ash "{cps=24}Mio?{/cps}"

    k "{cps=24}Sorry. It got loud again.{/cps}"

    show jess normal at jess_pos with dissolve

    G1 "{cps=24}Go. We will hold the bags.{/cps}"

    show miho frownblush at miho_pos with dissolve

    M1 "{cps=24}We'll be at the vending machine. Take as long as you need.{/cps}"

    hide jess with dissolve
    hide miho with dissolve

    centered "{cps=24}Mio walks out to the very end of the breakwater, where there's nothing in front of her but sea. Ash follows.{/cps}"

    menu:
        "Sit beside her and say nothing":
            jump choice15silent
        "Ask her what it sounds like in there":
            jump choice15ask
        "Tell her to be louder than it. Shout at the sea together":
            jump choice15shout

label choice15silent:

    $ M1Trust += 1
    $ G1Respect += 1

    centered "{cps=24}Ash sits. The waves do the talking. A long time passes before either of them moves.{/cps}"

    show k smile at k_right

    k "{cps=24}...Thank you for not asking.{/cps}"

    jump choice15common

label choice15ask:

    $ pillsecret = True
    $ M1Trust += 1

    show ash normal at left with dissolve

    Ash "{cps=24}What does it sound like in there?{/cps}"

    show k veye at k_right

    k "{cps=24}Like a building full of doors, all slamming at once.{/cps}"
    extend "\n{cps=24}Slot one. Slot two. Slot three. And then a gap, where my number should be.{/cps}"

    Ash "{cps=20}(Slot. She said slot.){/cps}"

    jump choice15common

label choice15shout:

    $ M1Affection += 1
    $ G1Affection += 1

    show ash smirk at left with dissolve

    Ash "{cps=24}Then be louder than it. Come on. Out to sea. Nobody will mind.{/cps}"

    show ash surprised at left with Shake((0.5, 1.0, 0.5, 1.0), 0.6, dist=12)

    Ash "{cps=55}{b}AAAAAAAAAAAAAAAAH!{/b}{/cps}"

    show k flustered at k_right

    k "{cps=24}...That was awful.{/cps}"

    show k talk at k_right

    k "{cps=55}{b}IT'S TOO LOUD IN HERE!{/b}{/cps}"

    show jess shocked at jess_pos with dissolve

    G1 "{cps=55}WHAT ARE YOU TWO DOING?!{/cps}"

    show miho openblush at miho_pos with dissolve

    M1 "{cps=55}ASH IS SCREAMING AT THE OCEAN!{/cps}"

    show k widesmile at k_right

    centered "{cps=24}And for the first time all day, Mio laughs.{/cps}"

    hide jess with dissolve
    hide miho with dissolve

    jump choice15common

label choice15common:

    show ash normal at left with dissolve

    centered "{cps=24}When they come back, Miho is holding out a little bag.{/cps}"

    show miho smile at miho_pos with dissolve
    show jess normal at jess_pos with dissolve

    M1 "{cps=24}Four charms. One each. Mio, hold still!{/cps}"

    centered "{cps=24}Miho ties a piece of sea glass onto the ribbon around Mio's key.{/cps}"

    show k flustered at k_right

    k "{cps=24}...You're the first ones who ever took me out the front door.{/cps}"

    show jess smug at jess_pos with dissolve

    G1 "{cps=24}Do not make a spectacle of it. The sun is going down. We are going home.{/cps}"

    show k smile at k_right

    k "{cps=24}Take me upstairs this time. The top floor, not the fourth landing.{/cps}"

    Ash "{cps=24}All of us. Home.{/cps}"

    scene black with fade

    centered "{cps=24}End of Chapter 2 — \"Three Wishes\"{/cps}"


# =====================================================================
#  CHAPTER 3  -  "Sub-Level 02"
# =====================================================================

label chapter3_start:

    centered "{cps=24}{b}Chapter 3 — \"Sub-Level 02\"{/b}{/cps}"

    play audio "audio/Door.mp3" volume 1

    scene bg lrnl with fade

    show ash normal at left with moveinleft
    show miho smile at miho_pos with moveinright
    show jess normal at jess_pos with dissolve

    centered "{cps=24}They get home after dark, arms full of bags, feet aching, and for once nobody is arguing.{/cps}"

    show jess angry at jess_pos with dissolve

    G1 "{cps=24}Do not mention the jacket.{/cps}"

    M1 "{cps=24}I didn't say anything!{/cps}"

    G1 "{cps=24}You were about to.{/cps}"

    show ash smile at left with dissolve

    Ash "{cps=24}Nobody say anything. But... today was good.{/cps}"

    show jess pout at jess_pos with dissolve

    G1 "{cps=24}...It was adequate.{/cps}"

    show miho smileblush at miho_pos with dissolve

    M1 "{cps=24}She said adequate. That's a five-star review.{/cps}"

    show miho open at miho_pos with dissolve

    M1 "{cps=24}Oh! Before I forget. The lease folder from this morning. I was too embarrassed to open it on the train.{/cps}"

    show k normal at k_right with dissolve

    k "{cps=24}Hold the cover page up to the light. Look under the seal.{/cps}"

    show miho frownblush at miho_pos with dissolve

    M1 "{cps=24}...It says {i}Annex-04{/i}. But my notice says Dormitory F&M, Apartment 4!{/cps}"

    show k veye at k_right

    k "{cps=24}And check the velvet pocket.{/cps}"

    centered "{cps=24}Miho slides two fingers into the folder's velvet pocket and pulls out a small brass stamp, its crest worn smooth.{/cps}"

    M1 "{cps=24}...I thought this was a paperweight.{/cps}"

    show jess angry at jess_pos with dissolve

    G1 "{cps=24}Preposterous. A student dormitory does not hide facilities behind—{/cps}"

    play audio "audio/MetalAlert.mp3" volume 0.7

    centered "{cps=24}A dull, metallic thud echoes from the end of the corridor—followed by a faint, rhythmic scraping.{/cps}"

    show ash surprised at left with dissolve
    show miho frown at miho_pos with dissolve
    show jess shocked at jess_pos with dissolve

    Ash "{cps=24}...Did you hear that?{/cps}"

    G1 "{cps=24}That was not a normal maintenance sound.{/cps}"

    scene bg hem with fade

    show ash normal at left with dissolve
    show miho frown at miho_pos with dissolve
    show jess normal at jess_pos with dissolve

    play audio "audio/Meow.mp3" volume 1

    centered "{cps=24}[catname] backs away from the fire door at the end of the corridor, fur puffed up, tail swishing low.{/cps}"

    centered "{cps=24}A folded slip of paper slides out from under the door. Slowly. As if someone is pushing it.{/cps}"

    show ash weirded at left with dissolve

    Ash "{cps=24}'Fourth landing. Bring all three. Before Friday.'{/cps}"

    show k sad at k_right with dissolve

    k "{cps=24}...That's my handwriting.{/cps}"

    Ash "{cps=24}When did you write it?{/cps}"

    k "{cps=24}I don't remember writing it.{/cps}"

    show miho open at miho_pos with dissolve

    M1 "{cps=24}Friday is orientation. That's three days away.{/cps}"

    show jess angry at jess_pos with dissolve

    G1 "{cps=24}Then whoever wrote this wants us downstairs before the Allotment's staff arrive.{/cps}"
    extend "\n{cps=24}This 'Annex-04' business is starting to feel less like a clerical error and more like a trap.{/cps}"

    M1 "{cps=24}A trap?! No way! My dad wouldn't put us in a haunted or sketchy place!{/cps}"
    extend "\n{cps=24}...Would he?{/cps}"

    show ash normal at left with dissolve

    Ash "{cps=24}Well, whatever's going on, we're all stuck in the same apartment.{/cps}"
    extend "\n{cps=24}Might as well face it together instead of panicking in separate rooms.{/cps}"

    show jess pout at jess_pos with dissolve

    G1 "{cps=24}Hmph. Bold words from a commoner.{/cps}"
    extend "\n{cps=24}...Fine. Fourth landing. Together.{/cps}"

    # ---------------- the door ----------------

    centered "{cps=24}The fire door at the end of the corridor has been painted shut since the day they moved in.{/cps}"
    extend "\n{cps=24}Tonight, the paint has cracked cleanly along the seam.{/cps}"

    centered "{cps=24}Set into the steel are three locks that were never there this morning.{/cps}"
    extend "\n{cps=24}A narrow silver slot. A scarlet keyhole. And a round brass plate, pressed with a crest.{/cps}"

    show ash surprised at left with dissolve

    Ash "{cps=24}That slot is exactly the shape of my tag.{/cps}"

    show jess shocked at jess_pos with dissolve

    G1 "{cps=24}...That keyhole is my father's design. He fits it to every door he owns.{/cps}"

    show miho openblush at miho_pos with dissolve

    M1 "{cps=24}And that plate is the Haruno crest. Same as the stamp.{/cps}"

    show k sad at k_right

    k "{cps=24}One lock for each of you. It won't open for just one.{/cps}"
    extend "\n{cps=24}That's why the note said all three. I just can't remember why I wrote it.{/cps}"

    menu:
        "Slide the silver tag into the slot first":
            jump choice16tag
        "Ask Jess to turn her key first. It's her father's lock":
            jump choice16key
        "Ask Miho to press the signet first. It's her family's crest":
            jump choice16seal

label choice16tag:

    $ pillsecret = True
    $ G1Suspicion += 1

    show ash weirded at left with dissolve

    centered "{cps=24}Ash pulls the silver tag from his pocket. It's warm. It hums faintly against his palm.{/cps}"

    k "{cps=24}Careful. It remembers who holds it.{/cps}"

    show jess angry at jess_pos with dissolve

    G1 "{cps=24}You are on very familiar terms with a doorknob, a ghost, and a piece of jewelry. I find that concerning.{/cps}"

    centered "{cps=24}The tag slides into the slot like it was always meant to be there.{/cps}"

    jump choice16common

label choice16key:

    $ G1Trust += 1
    $ G1Interest += 1

    show ash normal at left with dissolve

    Ash "{cps=24}Jess. Yours first. It's your key. I'd rather you open a door than have one opened for you.{/cps}"

    show jess shocked at jess_pos with dissolve

    G1 "{cps=24}...{/cps}{w=0.75}{nw}"
    extend "\n{cps=24}Do not say things like that in front of Miho.{/cps}"

    centered "{cps=24}She pulls the scarlet key from under her collar. Her hand shakes only a little as she turns it.{/cps}"

    jump choice16common

label choice16seal:

    $ M1Trust += 1
    $ M1Affection += 1

    show ash smile at left with dissolve

    Ash "{cps=24}Miho. It's your family's crest. You should be the one to press it.{/cps}"

    show miho frownblush at miho_pos with dissolve

    M1 "{cps=24}What if my dad's name is on the other side?{/cps}"

    Ash "{cps=24}Then we'll read it together.{/cps}"

    show miho smileblush at miho_pos with dissolve

    centered "{cps=24}Miho presses the brass stamp to the plate. The crest glows faintly, as if it recognized her.{/cps}"

    jump choice16common

label choice16common:

    play audio "audio/MetalAlert.mp3" volume 0.5

    centered "{cps=24}One after another, the three locks release with a heavy mechanical clunk.{/cps}"

    centered "{cps=24}The fire door swings inward on a stairwell that falls away into the dark.{/cps}"

    show k smile at k_right

    k "{cps=24}Together. That's the only way it was ever going to open.{/cps}"

    jump chapter3_descent

# (old Sub-Level 02 / Proctor section removed; story continues in the part below)

label demo_end:

    centered "DEMO END"

"Temporary Credits: https://mochikuro.itch.io/visual-novel-character-sprite-p01 For Mio"
"https://sutemo.itch.io/ for Both Ash and jess"
"https://noranekogames.itch.io/ for Miho"
"So a big thanks to Mochikuro, Sutemo, and Noranekogames for making this possible."
"Mia rosaldo(BlueRoseSonata) https://bluerosesonata.itch.io/free-blood-splatter-cgsfx for blood effects"
"For BG assets https://min-chi.mateal.jp/category/fm/bg_c/ was my bestfriend, for sounds https://soundeffect-lab.info/sound/machine/machine2.html, andlast but not least for music https://ontama-m.com/ongaku_soudai.html"
"All assets used are either copyright free, have a lenient creativecommons license that allows for commercial use, or a fairuse policy"



return

#add soundeffects
#add music
#Fix timings and issues
#add fluid changing expressions, might have to change engines at that point 
#change variables into one single block, so I don't have to make seperate references each time
#fix bugs regarding pfp windows
#explore and use plugins for effects?
#Add blood and gore, lot's of it!!!!!!!!!!!!!!!!!!! for MIO!!!!!!!!!!!!!
#Make things more spicy and surprising.


# =====================================================================
#  CONTINUATION: chapter 3 ending, chapters 4 and 5, effects, journal
# =====================================================================

default wish_door = True
default wish_name = False
default wish_remember = False
default lantern_choice = "none"
default stall_choice = "none"
default tag_bond = 0

# ---------------------------------------------------------------------
#  HELPERS
# ---------------------------------------------------------------------
init python:
    import math

    def bump(stat, amt=1, who=None):
        # change a relationship stat and show a small toast
        setattr(renpy.store, stat, getattr(renpy.store, stat) + amt)
        if who:
            renpy.notify(who + " will remember that.")

    config.overlay_screens.append("quick_hud")

define povA = Character(None, what_color="#cfe3ff", what_italic=True, what_outlines=[(2, "#000000", 0, 0)], window_background=Solid("#0b0f18e0"))
define povJ = Character(None, what_color="#f5d78a", what_italic=True, what_outlines=[(2, "#000000", 0, 0)], window_background=Solid("#0b0f18e0"))
define povM = Character(None, what_color="#ffc2dd", what_italic=True, what_outlines=[(2, "#000000", 0, 0)], window_background=Solid("#0b0f18e0"))
define povK = Character(None, what_color="#e8dcc8", what_italic=True, what_outlines=[(2, "#000000", 0, 0)], window_background=Solid("#0b0f18e0"))

define whiteflash = Fade(.1, 0.0, .8, color="#ffffff")
define warmflash = Fade(.1, 0.0, 1.0, color="#ffd9a0")
define slowfade = Fade(1.0, .6, 1.0)

# ---------------------------------------------------------------------
#  IMAGES AND PARTICLES
# ---------------------------------------------------------------------
image fx_glow = "images/fx/glow.png"
image ray_fx = Transform("images/fx/ray.png", alpha=.4)

image bg lantern = Transform("images/fx/bg_lantern.png", xysize=(config.screen_width, config.screen_height))
image bg roof = Transform("images/fx/bg_roof.png", xysize=(config.screen_width, config.screen_height))
image bg festival = Transform("images/fx/bg_festival.png", xysize=(config.screen_width, config.screen_height))

image snow_fx = SnowBlossom("images/fx/dot.png", count=70, border=40, xspeed=(-25, 25), yspeed=(70, 150), start=0, fast=True)
image dust_fx = SnowBlossom(Transform("images/fx/dot.png", zoom=.5, alpha=.5), count=25, border=40, xspeed=(-6, 6), yspeed=(4, 14), start=0, fast=True)
image bokeh_fx = SnowBlossom(Transform("images/fx/glow.png", zoom=.35, alpha=.3), count=18, border=100, xspeed=(-10, 10), yspeed=(-22, -8), start=0, fast=True)
image lantern_fx = SnowBlossom(Transform("images/fx/glow.png", zoom=.22, matrixcolor=TintMatrix("#ffa94d")), count=16, border=120, xspeed=(-8, 8), yspeed=(-70, -30), start=0, fast=True)

# ---------------------------------------------------------------------
#  TRANSFORMS
# ---------------------------------------------------------------------
transform soft_in:
    on show:
        alpha 0.0
        ease .8 alpha 1.0
    on hide:
        ease .6 alpha 0.0

transform bar_top(h):
    on show:
        yoffset -h
        ease .7 yoffset 0
    on hide:
        ease .5 yoffset -h

transform bar_bot(h):
    on show:
        yoffset h
        ease .7 yoffset 0
    on hide:
        ease .5 yoffset h

transform card_in(d=0.0):
    alpha 0.0 yoffset 24
    pause d
    ease .8 alpha 1.0 yoffset 0

transform line_grow:
    xzoom 0.0
    pause 1.0
    ease .8 xzoom 1.0

transform ray_sway:
    xpos .65 alpha .25
    ease 5.0 alpha .5
    ease 5.0 alpha .25
    repeat

# whole-scene camera moves (use with the camera statement)
transform heartbeat:
    align (.5, .5)
    zoom 1.0
    ease .12 zoom 1.035
    ease .18 zoom 1.0
    pause .10
    ease .10 zoom 1.025
    ease .40 zoom 1.0
    pause .6
    repeat

transform cam_push:
    align (.5, .5)
    zoom 1.0
    ease 8.0 zoom 1.10

transform cam_drift:
    align (.5, .5)
    zoom 1.05
    xoffset -25
    linear 14 xoffset 25
    linear 14 xoffset -25
    repeat

transform cam_reset:
    align (.5, .5)
    ease 1.0 zoom 1.0 blur 0 xoffset 0 matrixcolor SaturationMatrix(1.0)*TintMatrix("#ffffff")

# POV looks: each one is a camera "mood" for that character's thoughts
transform cam_pov_ash:
    align (.5, .5)
    zoom 1.0 blur 0 matrixcolor SaturationMatrix(1.0)*TintMatrix("#ffffff")
    ease 1.2 zoom 1.08 blur 4 matrixcolor SaturationMatrix(.6)*TintMatrix("#d6e2ff")

transform cam_pov_jess:
    align (.5, .5)
    zoom 1.0 blur 0 matrixcolor SaturationMatrix(1.0)*TintMatrix("#ffffff")
    ease 1.2 zoom 1.06 blur 2 matrixcolor SaturationMatrix(.85)*TintMatrix("#ffe8b8")

transform cam_pov_miho:
    align (.5, .5)
    zoom 1.0 blur 0 matrixcolor SaturationMatrix(1.0)*TintMatrix("#ffffff")
    ease 1.2 zoom 1.05 blur 3 matrixcolor SaturationMatrix(1.1)*TintMatrix("#ffd6e8")

transform cam_pov_mio:
    align (.5, .5)
    zoom 1.0 blur 0 matrixcolor SaturationMatrix(1.0)*TintMatrix("#ffffff")
    ease 1.5 zoom 1.04 blur 3 matrixcolor SaturationMatrix(.15)*TintMatrix("#e8dcc8")

transform cam_color_return:
    align (.5, .5)
    zoom 1.04 blur 3 matrixcolor SaturationMatrix(.15)*TintMatrix("#e8dcc8")
    ease 3.0 zoom 1.0 blur 0 matrixcolor SaturationMatrix(1.0)*TintMatrix("#ffffff")

transform cam_dawn:
    align (.5, .5)
    zoom 1.03 matrixcolor SaturationMatrix(1.0)*TintMatrix("#ffffff")
    ease 3.0 zoom 1.0 matrixcolor SaturationMatrix(1.05)*TintMatrix("#ffe2c0")

# sprite effects (alpha only, so they stack with k_right, jess_pos, etc.)
transform ghostly:
    alpha .85
    ease 2.2 alpha .6
    ease 2.2 alpha .85
    repeat

transform ghost_fade:
    ease 7.0 alpha .2

transform ghost_return:
    alpha .2
    ease 2.5 alpha 1.0

transform hop:
    ease .12 yoffset -26
    ease .12 yoffset 0

# glow bursts and fireworks
transform bloom(x=.5, y=.5, z=4.0, t=1.2):
    xpos x ypos y anchor (.5, .5)
    alpha 0.0 zoom .2
    parallel:
        ease .2 alpha .9
        ease t alpha 0.0
    parallel:
        ease (t + .2) zoom z

transform spark(x, y, dx, dy, col, t=1.5):
    xpos x ypos y anchor (.5, .5)
    xoffset 0 yoffset 0
    alpha 0.0 zoom .10
    matrixcolor TintMatrix(col)
    parallel:
        ease .12 alpha 1.0
        ease t alpha 0.0
    parallel:
        ease t xoffset dx yoffset (dy + 70)

label firework(x=.5, y=.3, col="#ffd27a"):
    python:
        for i in range(16):
            a = math.pi * 2 * i / 16.0
            renpy.show("fw%d" % i, what=Image("images/fx/glow.png"),
                at_list=[spark(x, y, int(math.cos(a) * 240), int(math.sin(a) * 240), col)], zorder=60)
    show fx_glow as fwcore at bloom(x, y, 5.0, 0.9)
    return

# ---------------------------------------------------------------------
#  SCREENS
# ---------------------------------------------------------------------
screen vignette(a=.6):
    zorder 90
    add Transform("images/fx/vignette.png", xysize=(config.screen_width, config.screen_height), alpha=a) at soft_in

screen letterbox(h=110):
    zorder 95
    frame:
        background Solid("#000000")
        xfill True
        ysize h
        yalign 0.0
        padding (0, 0)
        at bar_top(h)
    frame:
        background Solid("#000000")
        xfill True
        ysize h
        yalign 1.0
        padding (0, 0)
        at bar_bot(h)

screen phone_msg(sender, body):
    zorder 80
    frame at soft_in:
        background Solid("#101820ee")
        padding (28, 22)
        align (.5, .3)
        xsize 760
        vbox:
            spacing 8
            text sender size 26 color "#8fb8ff"
            text body size 34 color "#ffffff"

screen chapter_card(num, title):
    zorder 100
    modal True
    add Solid("#000000e6")
    key "dismiss" action Return()
    vbox:
        align (.5, .5)
        spacing 18
        text "CHAPTER [num]" size 28 color "#f5bd02" xalign .5 at card_in(.2)
        text "[title]" size 64 color "#f5f0e8" xalign .5 at card_in(.8)
        add Solid("#f5bd02") xsize 240 ysize 3 xalign .5 at line_grow
    timer 4.0 action Return()

label chapter_card(num, title):
    $ renpy.force_autosave(take_screenshot=False)
    scene black with fade
    call screen chapter_card(num, title)
    return

# quality of life: Journal (press J or click the corner button)
screen quick_hud():
    zorder 50
    key "j" action ShowMenu("journal")
    textbutton "Journal (J)":
        align (.99, .01)
        text_size 22
        text_color "#ffffff90"
        text_hover_color "#f5bd02"
        action ShowMenu("journal")

screen stat_row(lbl, val, col="#00A86B"):
    hbox:
        spacing 14
        text lbl size 24 xsize 160 color "#dddddd"
        bar:
            value StaticValue(min(max(val, 0), 6), 6)
            xsize 260
            ysize 14
            yalign .5
            left_bar Solid(col)
            right_bar Solid("#ffffff30")
            thumb None

screen journal():
    tag menu
    modal True
    zorder 120
    add Solid("#000000e0")
    key "game_menu" action Return()
    frame:
        align (.5, .5)
        background Solid("#14161cf5")
        padding (48, 36)
        vbox:
            spacing 24
            text "Journal" size 48 color "#f5bd02"
            hbox:
                spacing 90
                vbox:
                    spacing 8
                    text "Jess" size 32 color "#00A86B"
                    use stat_row("Affection", G1Affection)
                    use stat_row("Trust", G1Trust)
                    use stat_row("Respect", G1Respect)
                    use stat_row("Interest", G1Interest)
                vbox:
                    spacing 8
                    text "Miho" size 32 color "#ff9ccf"
                    use stat_row("Affection", M1Affection, "#ff9ccf")
                    use stat_row("Trust", M1Trust, "#ff9ccf")
                    use stat_row("Respect", M1Respect, "#ff9ccf")
            vbox:
                spacing 6
                text "Mio's three wishes" size 32 color "#e8dcc8"
                text ("1. Go out the front door and see the sea" + (" - granted" if wish_door else "")) size 24 color "#dddddd"
                text ("2. Hear someone say my name and mean it" + (" - granted" if wish_name else "")) size 24 color "#dddddd"
                text ("3. Stay for Lantern Night with people who will remember me" + (" - granted" if wish_remember else "")) size 24 color "#dddddd"
            textbutton "Close" action Return() text_size 28 text_hover_color "#f5bd02"


# =====================================================================
#  CHAPTER 3 (rewrite of the ending) - "The Fourth Landing"
# =====================================================================
label chapter3_descent:

    $ Kname = "Mio"
    play audio "audio/Door.mp3" volume 0.8

    scene bg stairwell with slowfade
    show dust_fx zorder 20
    camera at cam_push

    show ash normal at left with dissolve
    show miho frown at miho_pos with dissolve
    show jess normal at jess_pos with dissolve

    centered "The stairs don't fall away into darkness. They curl down into amber light, as if someone is lighting paper lanterns one at a time, just ahead of their feet."

    M1 "Okay. Okay okay okay. Is anyone else's heart doing a drum solo?"
    G1 "Mine is performing a measured, dignified march."
    Ash "You're strangling the banister."
    G1 "That is the building shaking."

    show k smile at k_right with dissolve

    k "It isn't afraid of you. It's been waiting a long time."

    scene bg lantern with warmflash
    show bokeh_fx zorder 15
    show ray_fx at ray_sway
    camera at cam_reset

    show ash surprised at left with dissolve
    show miho openblush at miho_pos with dissolve
    show jess shocked at jess_pos with dissolve

    centered "At the bottom the stairs open into a low, round room that looks like the inside of a lantern. Hundreds of paper tags hang from strings overhead, turning slowly in a draft that isn't there."

    centered "Six brass hooks run along the far wall, numbered in faded paint. Three already hold a silver tag. They were not there a moment ago."

    show fx_glow as hk1 at bloom(.22, .5, 2.2, 2.4)
    pause .4
    show fx_glow as hk2 at bloom(.40, .5, 2.2, 2.4)
    pause .4
    show fx_glow as hk3 at bloom(.58, .5, 2.2, 2.4)
    pause .8

    Ash "That one says my name. Spelled right, even."
    M1 "Mine has a tiny cat engraved in the corner! {i}Who told them about the cat?!{/i}"
    G1 "Mine is spelled correctly. I find that deeply suspicious."

    show jess smile2 at jess_pos with dissolve

    G1 "...The engraving is rather well done."

    show ash normal at left with dissolve

    Ash "Hooks four, five and six are empty."

    show k sad at k_right with dissolve

    k "Four was always mine."

    centered "Ash takes the silver tag from his pocket. Mio looks at it the way people look at a door they once walked out of."

    k "If I hang it up, I might not get to be this. Out there. Walking around with you."

    menu:
        "Hold out the tag. \"You pick when.\"":
            $ tag_bond += 1
            $ bump("M1Trust", 1, "Miho")
            Ash "We've got three days and nowhere to be. You pick when."
            k "...That's the nicest thing anyone has said to a doorknob."
        "Put your hand over hers and hang it up together":
            $ tag_bond += 2
            $ bump("G1Affection", 1, "Jess")
            centered "Ash closes his hand around hers. It is cold, and then it isn't."
            show jess shocked at jess_pos with dissolve
            G1 "I am looking at the ceiling. The ceiling is very interesting."
        "Say nothing and let her decide":
            $ tag_bond += 1
            $ bump("G1Respect", 1, "Jess")
            centered "The room waits. Even the hanging tags stop turning."

    show k smile at k_right with dissolve

    centered "Mio hangs the tag on the fourth hook."

    show fx_glow as hk4 at bloom(.76, .5, 6.0, 1.8)
    with whiteflash
    show k smile at k_right, ghost_return

    centered "The whole room exhales. Every paper tag shivers at once, like leaves."

    show miho smileblush at miho_pos with dissolve

    M1 "Mio. You're {i}glowing{/i}."

    show k flustered at k_right with dissolve

    k "I'm {i}embarrassed{/i}. It's different. Probably."

    # ---- the wish book ----
    centered "Under the hooks, a tin box. Inside, a thick stack of notebooks tied with string, passed from tenant to tenant."

    show miho open at miho_pos with dissolve

    M1 "'Room 2: the radiator clanks. We named it Gerald.' 'Room 1: whoever lives in 3 snores like a kettle.'"

    show k widesmile at k_right with dissolve

    k "I wrote that one. Somebody else said it first, though. Somebody always says it first."

    show ash weirded at left with dissolve

    Ash "...Wait, I {i}do{/i} snore like a kettle."
    G1 "Confirmed. I have heard it through two walls."

    centered "The last page is in Mio's handwriting, and the ink is darker than the rest."

    centered "{i}1. Go out the front door and see the sea with someone.{/i}"
    extend "\n{i}2. Hear someone say my name and mean it.{/i}"
    extend "\n{i}3. Stay for Lantern Night with people who will remember me in the morning.{/i}"

    show miho frownblush at miho_pos with dissolve

    M1 "...The first one's already crossed out."

    show k smile at k_right with dissolve

    k "You took me to the harbor. I counted the waves. There were four hundred and eleven."

    show jess normal at jess_pos with dissolve

    G1 "Three wishes. A modest, achievable ledger."
    G1 "Do not mistake this for sympathy."

    centered "She is mistaking it for sympathy. Her eyes are suspiciously bright."

    show ash normal at left with dissolve

    Ash "Mio. What are you? You don't have to answer."

    show k sad at k_right with dissolve
    camera at cam_pov_mio

    k "I don't know. I remember Room 4. I remember every group that moved in. They stayed a few weeks and then they left, and every time one of them left, a little more of me went with them."

    k "I think... I'm what a building remembers when it gets very lonely."

    camera at cam_reset

    show miho frownblush at miho_pos with dissolve
    centered "Miho crosses the room and hugs her. Mio goes stiff, then wide-eyed. The hug is solid. It's {i}warm{/i}."

    show jess angry at jess_pos with dissolve

    G1 "I am not crying. Ladies compose themselves."
    G1 "I am composing myself {i}vigorously{/i}."

    menu:
        "\"It's not a haunting. It's a roommate problem.\"":
            $ bump("M1Affection", 1, "Miho")
            show k widesmile at k_right with dissolve
            k "...That is the best possible way to put it."
        "\"Then you're not leaving. Not before we say so.\"":
            $ bump("G1Interest", 1, "Jess")
            show jess shocked at jess_pos with dissolve
            G1 "He said {i}we{/i}. He included me in a {i}we{/i}."
        "Pass her the handkerchief you were saving":
            $ bump("M1Trust", 1, "Miho")
            show k flustered at k_right with dissolve
            k "...I don't remember the last time somebody lent me anything."

    # ---- the orientation retcon, no school anywhere ----
    show miho open at miho_pos with dissolve

    M1 "Okay, but the envelope! 'Orientation at the Academy, Tuesday, 8 AM.' And the correction slip that moved it to Friday!"

    show k talk at k_right with dissolve

    k "I wrote those. I'm sorry. I wanted you downstairs before Friday, and 'orientation' was the only word I knew that makes people show up."

    show jess smug at jess_pos with dissolve

    G1 "Fraud. Elegant, but fraud."

    k "The Academy is real. It's just asleep until April. Nobody has class this winter."

    show ash smirk at left with dissolve

    Ash "So we're not going to school at all."
    M1 "A national holiday!"
    G1 "A merciful bureaucracy."

    show k smile at k_right with dissolve

    k "Friday is Lantern Night. The Allotment has held it every winter since before I was here. Everyone writes a wish on a lantern and sends it up from the harbor steps."

    k "That's wish three. I want to stay for it. If I disappear in the morning, I'd at least like it to be after I've seen it."

    show ash normal at left with dissolve

    Ash "You're not disappearing."
    k "You can't promise that."
    Ash "I can promise to be loud about it."

    camera at cam_drift
    centered "They stand under the turning tags, four people and a cat that has followed them down the stairs, and nobody says out loud that it already feels like home."

    camera at cam_reset
    hide dust_fx
    hide bokeh_fx
    jump chapter4_start


# =====================================================================
#  CHAPTER 4 - "Three Days of Paper"
# =====================================================================
label chapter4_start:

    call chapter_card(4, "Three Days of Paper")

    scene bg lrm with fade
    show bokeh_fx zorder 15
    show ash normal at left with dissolve
    show miho openblush at miho_pos with dissolve
    show jess angry at jess_pos with dissolve

    M1 "Wednesday! Day one of the Great Lantern Initiative! I have paper. I have glue. I have a {i}spreadsheet{/i}."
    G1 "I will not fold paper like a child."
    M1 "It's a sacred tradition."
    G1 "...Is it?"
    M1 "Extremely."
    G1 "...Hand me the cream-colored sheets."

    show jess smug at jess_pos with dissolve
    centered "Ten minutes later Jess has folded eleven flawless cranes and is critiquing everyone else's edges."

    show k smile at k_right with dissolve

    centered "Mio sits cross-legged on the rug, holding a pencil as if it might break. Nobody has ever asked her what she'd draw."

    menu:
        "Sit with Mio and help her design her lantern":
            $ lantern_choice = "mio"
            $ tag_bond += 1
            show ash smile at left with dissolve
            Ash "No rules. Just draw whatever you were never allowed to."
            show k widesmile at k_right with dissolve
            k "...A door. A very big door, standing open."
        "Help Jess make her crane lantern perfect":
            $ lantern_choice = "jess"
            $ bump("G1Affection", 1, "Jess")
            show jess shocked at jess_pos with dissolve
            G1 "Your fold is crooked."
            Ash "Then show me the right one."
            G1 "...Give me your hands. No, {i}those{/i} fingers. There."
        "Help Miho with her giant lantern that cannot possibly fit through the door":
            $ lantern_choice = "miho"
            $ bump("M1Affection", 1, "Miho")
            show miho smileblush at miho_pos with dissolve
            M1 "It's one meter wide. The door is only eighty centimeters."
            Ash "We could always take the window."
            M1 "That's why you're my favorite."

    centered "Wednesday. Afternoon. Glue everywhere. The cat has become part of a lantern and refuses to be removed."

    # ---------- Miho's POV ----------
    scene bg lrd with slowfade
    show bokeh_fx zorder 15
    camera at cam_pov_miho
    show screen letterbox

    povM "Every door I've ever walked through had been opened by somebody else first."
    povM "Today someone handed me a pot of glue and said, 'Don't ask the staff.'"
    povM "I keep touching the little piece of sea glass on my bag strap, like checking a pulse."
    povM "Friday is two days away. I know I'm supposed to be afraid of what comes after it."
    povM "But the Allotment has my name on every paper in that building, and this is the first time it has ever felt like it's mine {i}on purpose{/i}."
    povM "I want a boring, ordinary, glue-covered life here. I want to be bad at folding things, next to people who are bad at it too."

    hide screen letterbox
    camera at cam_reset
    hide bokeh_fx

    # ---------- Jess's POV ----------
    scene bg lrnd with slowfade
    camera at cam_pov_jess
    show screen vignette(.5)

    povJ "Eleven cranes. One hundred and twelve blouses. One jacket with a wrong button."
    povJ "I count things when I am frightened. It is a family habit."

    show screen phone_msg("Father", "Report. Daily. Your location and company.")
    pause 2.0
    povJ "Twenty-two days I have answered that message in a single word: 'Fine.'"
    hide screen phone_msg

    povJ "I type 'Fine.' I delete it. I type again."

    show screen phone_msg("Jess", "I am folding paper and eating pastries. I have chosen my own jacket. Do not send men.")
    pause 2.5
    hide screen phone_msg

    povJ "...Sent."
    povJ "My hands are shaking. Nothing has ever felt this large and this small at the same time."

    play audio "audio/Meow.mp3" volume .5

    povJ "[catname] has followed me into the hall. Fine. I will allow it a role as witness."
    povJ "There is a door at the end of the corridor with a light underneath it. A commoner's door."
    povJ "I fold one last crane, the crooked one, and leave it on his doormat. It is not a gift. It is a... clerical receipt."

    hide screen vignette
    camera at cam_reset

    # ---------- Thursday on the roof, Ash's POV ----------
    scene bg roof with slowfade
    show snow_fx zorder 20
    camera at cam_pov_ash
    show screen vignette(.55)

    centered "Thursday. 5:40 PM. The roof."

    povA "Somewhere around the second flight of stairs, I noticed that I had stopped counting the hours until the day ended."
    povA "A kettle snore, a crooked paper crane, a girl who laughs like she's trying not to."
    povA "I am not sure when I stopped being a husk. I only know that something in here is {i}loud{/i} now."

    hide screen vignette
    camera at cam_reset

    show ash normal at left with dissolve
    show jess normal at jess_pos with dissolve

    centered "A string of dead paper-lanterns sags across the water tank. Ash on a ladder, Jess holding the ladder, with the posture of someone holding a diplomatic summit."

    G1 "Your knot is wrong."
    Ash "It's a knot. It holds the string."
    G1 "It holds it {i}poorly{/i}. Give me the end."

    show jess smug at jess_pos with dissolve

    centered "Snow drifts down, soft as ash. Jess ties the knot, flawlessly, one-handed."

    G1 "Why do you have such bags under your eyes? And do not say anemia again."

    menu:
        "Tell her the true version. A short one.":
            $ bump("G1Trust", 1, "Jess")
            $ bump("G1Affection", 1)
            Ash "I spent a long time feeling like a spare part. The kind of person things happen around, not to."
            show jess sad at jess_pos with dissolve
            G1 "...Spare parts do not cook thirty-one desserts."
            G1 "Spare parts also do not make me say things like that out loud. I take it back."
            Ash "You can't."
            G1 "I {i}can{/i}. I will, later."
        "Deflect. \"Bad mattress. Great scenery.\"":
            $ bump("G1Interest", 1, "Jess")
            show jess pout at jess_pos with dissolve
            G1 "...You will tell me eventually. I am very patient."
            Ash "That sounds like a threat."
            G1 "It is a {i}promise{/i}. Learn the difference."

    centered "She plugs in the cord. For a second nothing happens. Then, one bulb at a time, the whole rooftop catches fire with soft gold light."

    show fx_glow as r1 at bloom(.2, .3, 3.0, 2.5)
    show fx_glow as r2 at bloom(.5, .25, 3.0, 2.5)
    show fx_glow as r3 at bloom(.8, .3, 3.0, 2.5)
    with whiteflash

    show jess smile2 at jess_pos with dissolve

    centered "Jess smiles. Not the smug one. The small one she's been hiding."

    camera at heartbeat
    show screen vignette(.4)
    centered "{b}BADUMP.{/b}"
    centered "{b}BA-DUMP.{/b}"

    Ash "(Okay. That's... enough of that. Down, heart. Down.)"

    show jess normal at jess_pos with dissolve

    G1 "You have gone pale."
    Ash "Snow."
    G1 "It is {i}snow{/i}, commoner. It does not make people pale."

    hide screen vignette
    camera at cam_reset
    hide snow_fx

    # ---------- Thursday night: the name ----------
    scene bg lantern with slowfade
    show ray_fx at ray_sway
    show ash normal at left with dissolve
    show miho smile at miho_pos with dissolve
    show jess normal at jess_pos with dissolve
    show k sad at k_right with dissolve

    centered "Thursday night. All four of them in front of hook four, and the silver tag with no engraving left but an old, rubbed-out scrawl."

    k "I tried for a hundred years to remember what it said. I think it was a name. I think it was {i}mine{/i}. But names get lost when nobody says them."

    show jess pout at jess_pos with dissolve

    G1 "Then the answer is obvious. You choose a new one."

    show k idk at k_right with dissolve

    k "I already did. 'Mio.' I picked it a long time ago, but nobody ever used it."

    show miho openblush at miho_pos with dissolve

    M1 "I'll hold the sea glass! It's the right size for a nameplate!"

    centered "Ash cuts the letters with the tip of a pocket knife, slowly. Jess steadies the tag. Miho presses the sea glass to the corner. And Mio says it herself, once, quietly."

    k "Mio."

    $ wish_name = True
    $ renpy.notify("Wish 2 granted: her name.")
    show fx_glow as nm at bloom(.76, .5, 7.0, 2.0)
    with warmflash

    show k widesmile at k_right with dissolve

    k "I heard it. I heard four people say it, and mean it."

    centered "The tag hums, the lantern room brightens, and a very large cat walks into the middle of the floor and falls asleep as if it had paid rent for it."

    camera at cam_push
    centered "One more day. One more wish."
    camera at cam_reset
    hide ray_fx
    jump chapter5_start


# =====================================================================
#  CHAPTER 5 - "Lantern Night"
# =====================================================================
label chapter5_start:

    call chapter_card(5, "Lantern Night")

    scene bg apcm with fade
    show snow_fx zorder 20
    show ash smile at left with dissolve
    show miho smileblush at miho_pos with dissolve
    show jess smug at jess_pos with dissolve

    centered "Friday. Snow in the streets, paper lanterns in the windows. Everyone is wearing too many layers."

    show jess pout at jess_pos with dissolve

    G1 "My father's men are at the station again. And Miho's."

    centered "Two clusters of dark suits stand a respectful distance away, trying very hard to look like bushes."

    menu:
        "Walk up and ask them to wait at the far end of the harbor":
            $ bump("G1Respect", 1, "Jess")
            $ bump("M1Trust", 1, "Miho")
            Ash "Gentlemen. Tonight we'd like to be underwhelmingly unsupervised. You may watch from the pier."
            centered "The men look at Jess. Jess looks at the horizon with great composure and says nothing, which is a yes."
        "Let the girls decide what to do":
            $ bump("G1Interest", 1, "Jess")
            $ bump("M1Affection", 1, "Miho")
            show miho open at miho_pos with dissolve
            M1 "We're going to be {i}really{/i} fast. See you at the finish line!"

    centered "In the end the suits keep to the pier, and for the first time all week, nobody is watching them walk."

    show k smile at k_right, ghostly with dissolve

    k "Is it okay if I hold someone's sleeve? The edges feel thin tonight."
    show ash normal at left with dissolve
    Ash "Mine. It's the one with the pocket for the tag."

    # ---------- the festival ----------
    scene bg festival with slowfade
    show snow_fx zorder 20
    show bokeh_fx zorder 15
    camera at cam_drift

    centered "The harbor steps are a river of lanterns, stalls, steam and laughter. Every roof is ringed with string lights. The sea beyond it is a black mirror."

    show ash smile at left with dissolve
    show miho openblush at miho_pos, hop with dissolve
    show jess normal at jess_pos with dissolve

    M1 "Three hundred yen! Everything on my list is three hundred yen!"

    menu:
        "Takoyaki stall with Miho":
            $ stall_choice = "miho"
            $ bump("M1Affection", 1, "Miho")
            M1 "Blow on it! Blow on it! They are {i}lava{/i}!"
            show miho smileblush at miho_pos with dissolve
            M1 "...Best three hundred yen of my life."
        "Goldfish scooping with Jess":
            $ stall_choice = "jess"
            $ bump("G1Affection", 1, "Jess")
            show jess angry at jess_pos with dissolve
            G1 "The paper is defective."
            Ash "It's the same paper everyone else gets."
            show jess smile2 at jess_pos with dissolve
            G1 "...I have won a goldfish. I name it Treaty."
        "Hot amazake with Mio on a quiet bench":
            $ stall_choice = "mio"
            $ tag_bond += 1
            show k widesmile at k_right with dissolve
            k "It's warm. I'd forgotten warm could be a {i}taste{/i}."
            Ash "It's a taste and also a feeling."
            k "...Write that down. I want to remember it."

    # ---------- Mio's POV ----------
    scene bg festival with slowfade
    camera at cam_pov_mio
    show screen vignette(.65)

    povK "The sound is wrong. Everything is wrapped in cotton, even the bells."
    povK "I can see my hand, and the lanterns through it."
    povK "A hundred winters I watched this festival from a window with no one beside me. I never learned what it smelled like. Oil, sugar, snow. Four people arguing happily about a fish."
    povK "I won't tell them. If I say it out loud, it becomes true, and tonight I would like to be selfish."

    camera at cam_color_return
    show ash normal at left with dissolve
    centered "A warm hand takes hers. Ash doesn't say anything. The colors flood back in as if someone has turned up the sun."
    hide screen vignette
    camera at cam_reset

    # ---------- writing wishes ----------
    scene bg festival with slowfade
    show bokeh_fx zorder 15
    show ash normal at left with dissolve
    show miho smile at miho_pos with dissolve
    show jess normal at jess_pos with dissolve
    show k smile at k_right, ghostly with dissolve

    centered "At the harbor steps, a volunteer hands each of them a blank paper lantern and a brush."

    centered "Four lanterns. Four people. The brush scratches in four different rhythms, and nobody looks at anybody else's."

    menu:
        "Peek at Mio's lantern":
            $ bump("M1Trust", -1)
            centered "Ash glances over. It says one word, over and over, in tiny letters: 'Mio. Mio. Mio.' He looks away, ears burning, and feels like a thief."
        "Keep your eyes on your own lantern":
            $ bump("G1Respect", 1, "Jess")
            centered "Ash covers his own lantern with his arm and writes one short line. He doesn't read anyone else's."

    # ---------- the release ----------
    scene bg festival with whiteflash
    show lantern_fx zorder 20
    show snow_fx zorder 21
    camera at cam_push

    show ash normal at left with dissolve
    show miho openblush at miho_pos with dissolve
    show jess smile2 at jess_pos with dissolve
    show k smile at k_right, ghost_fade with dissolve

    centered "At the stroke of nine the first lanterns lift off the water, then ten, then hundreds, a slow golden tide pouring up into the night."

    call firework(.3, .25, "#ffd27a")
    pause .6
    call firework(.7, .2, "#ff9ccf")
    pause .6

    M1 "They're going {i}up{/i}! Ash, they're all going up!"

    centered "Mio's hand, in Ash's, is lighter than it was a minute ago. He can see the lantern light through her fingers."

    camera at heartbeat
    centered "{b}BADUMP. BADUMP. BADUMP.{/b}"

    Ash "Mio."

    show k sad at k_right with dissolve

    k "It's fine. It's fine. It's {i}wish three{/i}. It's supposed to be like this."

    show jess shocked at jess_pos with dissolve

    G1 "That is {i}not{/i} how this works. I will not accept this ending."

    show miho frownblush at miho_pos with dissolve

    M1 "Stay. Stay stay stay. {i}Please{/i} stay."

    show k widesmile at k_right with dissolve

    k "You three are the best roommates I ever had. I want you to know that. I counted."

    camera at cam_reset

    Ash "Hook four. If you're a building's memory, then hook four is {i}home{/i}, and homes keep what's theirs."

    centered "Ash reaches into his pocket, takes out the silver tag, and does the thing the whole three days have been leading toward: he doesn't hold it. He {i}says her name{/i}."

    Ash "Mio. You live in Apartment 4."

    show jess angry at jess_pos with dissolve
    G1 "Mio. You owe me a tea set. I haven't bought it yet."
    show miho openblush at miho_pos with dissolve
    M1 "Mio! You promised to teach me how to fold a crane!"

    $ wish_remember = True
    $ renpy.notify("Wish 3 granted: remembered.")

    call firework(.5, .18, "#ffffff")
    call firework(.25, .3, "#9fd8ff")
    call firework(.78, .28, "#ffd27a")

    hide k
    show fx_glow as final at bloom(.72, .5, 10.0, 3.0)
    with whiteflash

    centered "For a moment there is nothing but white, and the sound of the harbor singing."

    centered "When the light fades, she is gone."

    show ash surprised at left with dissolve
    show miho frownblush at miho_pos with dissolve
    show jess shocked at jess_pos with dissolve

    centered "The three of them stand with their hands still out, holding the shape of her hand."

    show jess sad at jess_pos with dissolve

    G1 "...She said four hundred and eleven waves."
    M1 "She was counting."
    Ash "...Yeah."

    centered "Nobody speaks. Above the harbor, one lantern, a little smaller than the others, goes up alone."

    camera at cam_drift
    pause 2.0
    camera at cam_reset
    hide lantern_fx
    hide snow_fx
    hide bokeh_fx

    # ---------- dawn ----------
    scene bg lrm with slowfade
    camera at cam_dawn
    show ray_fx at ray_sway
    show dust_fx zorder 20

    centered "Saturday. 6:10 AM. The living room is grey and quiet."

    show ash weirded at left with dissolve

    Ash "(She said she wouldn't be gone.)"
    Ash "(She said 'if.' She said 'if I disappear.' That's not the same as 'when.')"

    play audio "audio/Meow.mp3" volume .8

    centered "[catname] is standing in the doorway, tail up, and has clearly been awake for hours."

    centered "It trots down the hall and stops in front of the fire door. The door is open."

    scene bg lantern with warmflash
    show ray_fx at ray_sway
    show ash surprised at left with dissolve

    centered "Hook four holds the silver tag, glowing like a coal. Under the old scrawl, the new letters are very clear."
    extend "\n{b}MIO{/b}"
    extend "\n{i}and in smaller, wobblier letters:{/i} {b}stay.{/b}"

    show k smile at k_right, ghost_return with dissolve

    k "I {i}told{/i} you the tag would be loud about it."

    show ash smile at left with dissolve

    Ash "Mio!"
    k "Don't shout! I'm... very fresh and new. And a little sore. It turns out being remembered is {i}tiring{/i}."

    k "I can go as far as the harbor. The tag has to stay on its hook. And at night I'll flicker sometimes. Is that okay?"

    Ash "That's a pretty generous contract."

    show jess angry at jess_pos with dissolve
    show miho smile at miho_pos with dissolve
    show jess smile2 at jess_pos with dissolve

    centered "Jess and Miho arrive two seconds later. They had both been listening at the top of the stairs for an hour."

    G1 "I was merely passing."
    M1 "She brought blankets. She brought {i}three{/i}."
    G1 "...Spares."

    centered "Mio laughs. It is a real laugh, the kind that needs air to come out of."

    # ---------- last beat, different depending on who got closest ----------
    $ jess_score = G1Affection + G1Trust + G1Interest
    $ miho_score = M1Affection + M1Trust

    scene bg lrm with slowfade
    show ash smile at left with dissolve
    show k smile at k_right with dissolve

    if jess_score >= miho_score:
        show jess smile2 at jess_pos with dissolve
        show miho smile at miho_pos with dissolve
        centered "On the sofa, a girl who calls everyone a commoner falls asleep against Ash's shoulder at nine in the morning and says, very quietly, 'Ash.' The word is a full sentence."
    else:
        show jess normal at jess_pos with dissolve
        show miho smileblush at miho_pos with dissolve
        centered "On the sofa, a girl who has never been allowed to be ordinary leans her head on Ash's shoulder and says, 'This is the most normal day of my life.' She doesn't want it to end."

    play audio "audio/JPdoorbell.mp3" volume 1
    centered "{b}Ding-Dong.{/b}"

    show miho open at miho_pos with dissolve

    M1 "Two envelopes! One for hook five. One for hook six."

    show jess shocked at jess_pos with dissolve

    G1 "More commoners."
    Ash "More roommates."
    k "More {i}noise{/i}."
    G1 "...I'll make a tea set for them too."

    camera at cam_push
    centered "Apartment 4. Six hooks. Four of them warm."

    camera at cam_reset
    jump chapter6_start


# =====================================================================
#  CHAPTER 6: Prices to pay for Perfection
# =====================================================================

# =====================================================================
#  chapter6.rpy  -  "Prices to pay for Perfection"
#  Ash is quiet, sleepy and melancholy. His roommates build a blanket
#  fort and warm him up. Put it in game/ next to script.rpy.
# =====================================================================

default fort_seat = "none"
default let_them_in = False

# ---------------------------------------------------------------------
#  LOOKS
# ---------------------------------------------------------------------
transform lid_top:
    yoffset -200
    ease 2.5 yoffset 0
    block:
        pause 3.5
        ease .12 yoffset 260
        ease .32 yoffset 0
        pause 2.2
        ease 1.6 yoffset 90
        pause 1.0
        ease 1.4 yoffset 0
        repeat

transform lid_bot:
    yoffset 200
    ease 2.5 yoffset 0
    block:
        pause 3.5
        ease .12 yoffset -260
        ease .32 yoffset 0
        pause 2.2
        ease 1.6 yoffset -90
        pause 1.0
        ease 1.4 yoffset 0
        repeat

# soft, feathered eyelids. A bigger lvl = a deeper squint.
screen sleepy_eyes(lvl=.17):
    zorder 88
    $ lid_h = int(config.screen_height * lvl * 1.6)
    add Transform("images/fx/lid_top.png", xysize=(config.screen_width, lid_h)) yalign 0.0 at lid_top
    add Transform("images/fx/lid_bot.png", xysize=(config.screen_width, lid_h)) yalign 1.0 at lid_bot

# a hazy, breathing glow, like light smearing through tired eyes
transform bloom_breathe:
    alpha .04
    ease 3.0 alpha .16
    ease 3.0 alpha .04
    repeat

screen drowsy_bloom():
    zorder 40
    add Transform("images/fx/glow.png", xysize=(int(config.screen_width*1.3), int(config.screen_height*1.3)), matrixcolor=TintMatrix("#cfdcff")) align (.5, .3) at bloom_breathe

# cold, dark and bluish: Ash's favourite places
transform cam_cold:
    align (.5, .5)
    zoom 1.0 blur 0 matrixcolor SaturationMatrix(1.0)*TintMatrix("#ffffff")
    ease 2.0 zoom 1.03 blur 2 matrixcolor SaturationMatrix(.45)*BrightnessMatrix(-.18)*TintMatrix("#c9d6f0")
    block:
        ease 3.0 blur 4
        ease 3.0 blur 1.5
        repeat

# the same shot, a little warmer
transform cam_cool:
    align (.5, .5)
    ease 2.0 zoom 1.02 blur 1 matrixcolor SaturationMatrix(.8)*BrightnessMatrix(-.05)*TintMatrix("#f1e9e0")
    block:
        ease 3.5 blur 3
        ease 3.5 blur 1
        repeat

transform cam_warm:
    align (.5, .5)
    ease 3.0 zoom 1.0 blur 0 matrixcolor SaturationMatrix(1.1)*BrightnessMatrix(.03)*TintMatrix("#ffe6c4")

transform cam_stare:
    align (.5, .5)
    zoom 1.0 blur 0 matrixcolor SaturationMatrix(1.0)
    ease 1.0 matrixcolor SaturationMatrix(.1)*TintMatrix("#d8dde6")
    ease 4.0 zoom 1.7 align (.18, .32)

transform cam_stare_out:
    align (.18, .32) zoom 1.7
    ease .6 zoom 1.0 align (.5, .5) matrixcolor SaturationMatrix(1.0)*TintMatrix("#ffffff")

transform ash_droop:
    ease 3.0 yoffset 14

transform ash_nod:
    ease 1.2 yoffset 24 rotate 2
    ease .2 yoffset 0 rotate 0

transform flicker_k:
    alpha 1.0
    linear .08 alpha .35
    linear .08 alpha .9
    linear .06 alpha .25
    linear .30 alpha 1.0

transform blush_pulse:
    alpha .0
    ease .5 alpha .35
    ease .9 alpha .0

screen blush_flash():
    zorder 70
    add Solid("#ff9ccf") at blush_pulse

screen fort_lights(a=1.0):
    zorder 30
    add Transform("images/fx/glow.png", zoom=.9, alpha=.25*a, matrixcolor=TintMatrix("#ffcf8a")) xpos .08 ypos .02
    add Transform("images/fx/glow.png", zoom=.9, alpha=.25*a, matrixcolor=TintMatrix("#ffb27a")) xpos .35 ypos .0
    add Transform("images/fx/glow.png", zoom=.9, alpha=.25*a, matrixcolor=TintMatrix("#ffd9a0")) xpos .62 ypos .03
    add Transform("images/fx/glow.png", zoom=.9, alpha=.25*a, matrixcolor=TintMatrix("#ffc08a")) xpos .85 ypos .0


# =====================================================================
#  CHAPTER 6
# =====================================================================
label chapter6_start:

    scene black with fade
    pause .6
    centered "{cps=24}{b}Chapter 6 — \"Prices to pay for Perfection.\"{/b}{/cps}"
    $ renpy.force_autosave(take_screenshot=False)

    # ---------------- Ash's room: dark, cold, quiet ----------------
    scene bg lrd with slowfade
    camera at cam_cold
    show screen sleepy_eyes
    show screen drowsy_bloom
    show screen vignette(.7)

    centered "Saturday. 3:40 PM. The curtains are shut and the window is open a crack."

    show ash normal at left, ash_droop with dissolve

    povA "Cold air, no lights. It's the only temperature that lets me think."
    povA "Warm rooms are loud. Warm rooms want something back from you."
    povA "In the dark nobody can see how long I've been looking at the same spot on the wall."

    centered "A knock. Soft, rhythmic, a little too enthusiastic to be quiet."

    show miho openblush at miho_pos with dissolve
    M1 "Ash? Ash! It's me! I have snacks, and I'm not going away!"

    menu:
        "Open the door a little":
            $ let_them_in = True
            $ bump("M1Trust", 1, "Miho")
            show ash normal at left
            Ash "Hey."
            show miho frownblush at miho_pos with dissolve
            M1 "Your room's freezing. And so dark! Are you a vampire?"
            Ash "Just tired."
            M1 "You've been 'just tired' for a week."
            Ash "It's a long tired."
            M1 "...Okay. I brought you a rice ball. I'll leave it right here and walk away slowly."
        "\"Can we talk later? I'm sleeping.\"":
            $ bump("G1Respect", 1, "Jess")
            Ash "Later. I'm sleeping."
            show miho frown at miho_pos with dissolve
            M1 "...Okay! Okay. I'll leave it on the floor. Eat it though!"
            centered "Her footsteps go away, and come back. And go away again. She is very bad at leaving."

    hide miho with dissolve
    povA "She meant it kindly. They always do."
    povA "I smile at the door after it closes. In case the wood can see."

    # ---------------- Sunday breakfast: zoning out ----------------
    scene bg lrm with slowfade
    hide screen vignette
    camera at cam_cool
    show screen sleepy_eyes(.14)
    show screen drowsy_bloom
    show dust_fx zorder 20

    show ash normal at left, ash_droop with dissolve
    show miho openblush at miho_pos with dissolve
    show jess normal at jess_pos with dissolve
    show k smile at k_right with dissolve

    M1 "...and then the goose in the radiator said 'honk', and I said 'excuse me', and the whole building laughed!"
    G1 "That was not a goose. That was a pipe."
    M1 "A pipe with a SOUL."

    centered "Everyone laughs. Ash is looking at his tea. The tea is looking back."

    camera at cam_stare
    show screen sleepy_eyes(.36)
    show screen vignette(.8)

    centered "{cps=12}...{/cps}"
    pause 3.0

    camera at cam_stare_out
    hide screen vignette
    show screen sleepy_eyes(.14)

    G1 "Ash."
    Ash "...Hm?"
    G1 "The goose. We have moved on to a different subject. You were nowhere."
    Ash "Sorry. I zoned out."
    show miho smile at miho_pos
    M1 "You zone out like a cat looks at a wall. It's very cute!"

    show ash normal at left, ash_nod
    pause 1.5
    show jess shocked at jess_pos with dissolve
    G1 "...Is he asleep?"
    show miho frownblush at miho_pos
    M1 "He's asleep. At breakfast. With his eyes open!"
    show k flustered at k_right
    k "That's a technical achievement."

    show ash normal at left
    Ash "I'm up. I'm up."
    G1 "You have been 'up' for six minutes."
    centered "Jess drapes a blanket over his shoulders without ceremony, the way you'd cover a lamp."
    G1 "Do not read into this. It is a draft."

    # ---------------- the stairwell ----------------
    scene bg stairwell with slowfade
    camera at cam_cold
    show screen sleepy_eyes(.2)
    show screen vignette(.8)

    povA "The stairwell landing between three and four. No windows. The concrete is cold even through my sleeves."
    povA "No one comes here. No one asks me to be anything here."
    show ash normal at left with dissolve
    povA "I think I could sit here until the building forgets me. I don't mean anything dramatic by it. I just like the quiet."

    show k normal at k_right, flicker_k with dissolve
    k "Hi."
    Ash "Hey. Are you inspecting me?"
    k "Yes. For an hour. I'm very thorough."
    show k sad at k_right with dissolve
    k "You looked far away. The kind of far that is not in the building."

    Ash "I'm fine. I'm just... mellow today."
    k "Mm. Okay."
    k "...I'm going to tell the others."
    Ash "Mio."
    k "Not what you said. Only that you're sleepy, and that you like cold places, and that you look sad. That's all I'm telling them."
    Ash "That's all of it."
    k "I know. It's enough to start a plan."

    hide k with dissolve

    # ---------------- the council ----------------
    scene bg lrnd with slowfade
    camera at cam_cool
    hide screen sleepy_eyes
    hide screen vignette

    show miho open at miho_pos with dissolve
    show jess angry at jess_pos with dissolve
    show k smile at k_right with dissolve

    centered "Saturday night. 11:50 PM. Emergency meeting at the kitchen table, whispering loudly."

    M1 "Okay. Operation Warm Up. Objective: Ash has to smile for real!"
    G1 "I have prepared a seven-point proposal."
    M1 "We are doing the fort."
    G1 "...The fort is not item one."
    M1 "The fort is items one through seven!"
    k "I'll handle the lights. I'm basically a fuse box."
    G1 "...Fine. But there are conditions. The fort must be structurally sound. Nobody mentions it afterward. And no one touches the cream-colored blankets."
    M1 "She's already attached to the fort!"
    G1 "I am attached to the {i}blankets{/i}!"

    show jess pout at jess_pos with dissolve
    G1 "...He is looking at ceilings too much. Someone should lie next to him until he stops."
    show miho smile at miho_pos with dissolve
    M1 "Okay. Wow. You really care about him."
    show jess shocked at jess_pos with dissolve
    G1 "I said it as a {i}structural recommendation{/i}!"

    # ---------------- building the fort ----------------
    scene bg lrm with slowfade
    camera at cam_warm
    show screen fort_lights(.6)
    show bokeh_fx zorder 15

    centered "Sunday. 8:50 PM. The living room has been turned inside out: chairs on their sides, five blankets, three lamps, and the string of rooftop bulbs from the other night."

    show miho openblush at miho_pos with dissolve
    show jess normal at jess_pos with dissolve

    M1 "Ta-da! The Apartment 4 Fortress of Maximum Coziness!"
    G1 "It has a ridge pole. It is acceptable."

    centered "Mio dims the building's own lights, one by one, until only the string lights remain, a small golden sky inside a blanket roof."

    # ---------------- Ash arrives ----------------
    show ash normal at left with dissolve

    centered "Ash stands at the doorway, in the same grey sweater he has worn for three days."

    Ash "...What is this?"
    G1 "Mandatory attendance. That is all you need to know."
    M1 "It's a fort! You get in! Then you stay!"
    Ash "I was going to go to bed."
    show k widesmile at k_right with dissolve
    k "Bed is a fort with worse lighting."

    menu:
        "Crawl in":
            $ bump("M1Affection", 1, "Miho")
            centered "He ducks under the blanket flap. It smells like laundry detergent and hot chocolate."
        "Hesitate at the door":
            $ bump("G1Interest", 1, "Jess")
            show jess smug at jess_pos with dissolve
            G1 "Commoner. I will not ask twice."
            centered "She asks twice. And once more, quieter. He crawls in."

    # ---------------- squished and embarrassed ----------------
    scene bg lrm
    camera at cam_warm
    show screen fort_lights(1.0)
    show ash normal at left
    show miho smileblush at miho_pos
    show jess pout at jess_pos

    centered "Four people, five blankets, one sofa cushion pile built for two. There is no way for anyone to sit without touching someone."

    menu:
        "Sit between Jess and Miho":
            $ fort_seat = "middle"
            $ bump("G1Affection", 1, "Jess")
            $ bump("M1Affection", 1, "Miho")
            M1 "Your shoulder is so warm! Why are you so warm?!"
            G1 "I am not leaning. The cushions are simply sloped."
            M1 "She's leaning!"
            G1 "I AM NOT."
            show screen blush_flash
            pause .8
            hide screen blush_flash
        "Next to Jess, who pretends not to mind":
            $ fort_seat = "jess"
            $ bump("G1Affection", 2, "Jess")
            show jess smile2 at jess_pos with dissolve
            G1 "...Our elbows are touching."
            Ash "Do you want me to move?"
            G1 "...Do not be absurd. It is a {i}structural{/i} necessity."
            show screen blush_flash
            pause .8
            hide screen blush_flash
        "Next to Miho, who is already blushing":
            $ fort_seat = "miho"
            $ bump("M1Affection", 2, "Miho")
            M1 "Your sweater smells like... soap! That's a compliment! It's very much a compliment!"
            show jess pout at jess_pos with dissolve
            G1 "Do not listen to her. It smells like cold."
            Ash "...It does?"
            G1 "...It's a compliment too. In a sense."
            show screen blush_flash
            pause .8
            hide screen blush_flash

    k "Rule of the fort: nobody leaves until somebody says something embarrassing!"
    G1 "I have no embarrassing things."
    M1 "She carries a notebook of terrible poems."
    G1 "THEY ARE NOT TERRIBLE."
    M1 "She calls it 'the dark ledger of the heart.'"
    G1 "...Who told you that."
    k "I live in the walls."

    centered "The talk gets sillier. Jess is shouting. Miho is wheezing. Mio is flickering with laughter."

    # ---------------- Ash drifts off, and they keep him ----------------
    show screen sleepy_eyes(.18)
    camera at cam_cool
    show ash normal at left, ash_droop

    centered "He's smiling a little, in the way you smile at a window when something nice is going on behind it."

    camera at cam_stare
    show screen sleepy_eyes(.36)
    show screen vignette(.7)
    centered "{cps=12}...{/cps}"
    pause 2.6

    show miho frownblush at miho_pos with dissolve
    centered "Miho's hand comes into frame and taps the tip of his nose, twice."

    M1 "Boop."
    camera at cam_stare_out
    hide screen vignette

    show screen sleepy_eyes(.12)
    Ash "...What was that?"
    M1 "It's a nose-boop. It means 'come back.' It's the law of the fort."
    Ash "That's not a law."
    show jess smug at jess_pos with dissolve
    G1 "It is now. I have ratified it."

    show ash smile at left with dissolve
    centered "Something in his face gives, very slightly, like ice at the edge of a puddle."

    Ash "...I don't know what's wrong with me lately. I don't have a reason. I just keep... going quiet."
    show miho frownblush at miho_pos
    show jess normal at jess_pos
    show k normal at k_right

    M1 "That's okay. You don't need a reason to be in a fort."
    G1 "The fort accepts all moods. It is a very tolerant structure."
    k "And if you go quiet, we'll just be quiet next to you. Rule of the walls."

    centered "Nobody asks him to explain. Nobody tells him to cheer up. The string lights breathe, one bulb at a time, and the room gets warmer than it has any right to be."

    show screen blush_flash
    pause .6
    hide screen blush_flash

    show ash smile at left
    Ash "...Thanks."
    G1 "You are welcome. Nobody mention it."
    M1 "I'm going to mention it constantly."

    centered "And then Miho does an impression of the goose in the radiator, and Jess says it is inaccurate and does a better one, and Ash laughs."
    centered "A real laugh. The first one in so long that it surprises even him."

    show k widesmile at k_right, flicker_k
    k "He LAUGHED. I'm putting that in the wish-book!"

    # ---------------- falling asleep warm ----------------
    camera at cam_warm
    show screen sleepy_eyes(.1)
    pause 1.0

    centered "Midnight. The jokes have turned to murmurs. Someone's head is on someone's shoulder."

    show ash normal at left, ash_nod
    centered "Ash is the first one asleep. Not in the cold, not in the dark, but warm, in the middle of the pile, with one hand holding a blanket corner like it might leave."

    show jess normal at jess_pos
    G1 "...Do not make a sound."
    show miho smileblush at miho_pos
    M1 "(whispering) I'm not. I'm the quietest."
    k "(whispering) You are literally the loudest person in the building."
    M1 "(whispering) And yet."

    povA "(...It's still there. The quiet thing. I can feel it, sitting somewhere under my ribs.)"
    povA "(But it's warmer in here.)"

    camera at cam_reset
    hide screen sleepy_eyes
    hide screen fort_lights
    hide screen drowsy_bloom
    hide bokeh_fx
    hide dust_fx

    jump chapter7_start


# =====================================================================
#  CHAPTER 7: Girl Code
# =====================================================================

# =====================================================================
#  chapter7.rpy  -  "Girl Code"
#  Whispered secrets, Ash understanding none of them.
# =====================================================================

default girlcode_score = 0

# ---------------------------------------------------------------------
#  LOOKS
# ---------------------------------------------------------------------
transform cam_gossip:
    align (.5, .5)
    zoom 1.0 blur 0 matrixcolor SaturationMatrix(1.0)*TintMatrix("#ffffff")
    ease 1.5 zoom 1.03 matrixcolor SaturationMatrix(1.2)*TintMatrix("#ffe3f0")

# Ash is out of the loop: the picture goes soft and dull around him
transform cam_clueless:
    align (.5, .5)
    ease .8 zoom 1.04 blur 2 matrixcolor SaturationMatrix(.6)*TintMatrix("#e6ebf5")

transform qmark_bounce:
    alpha 0.0 yoffset 20 zoom .6
    ease .25 alpha 1.0 yoffset -10 zoom 1.1
    ease .15 yoffset 0 zoom 1.0
    pause .9
    ease .4 alpha 0.0 yoffset -26

transform pop_in:
    alpha 0.0 zoom .6
    ease .25 alpha 1.0 zoom 1.08
    ease .15 zoom 1.0

transform shimmer:
    alpha .55
    ease 1.4 alpha 1.0
    ease 1.4 alpha .55
    repeat

image sparkle_fx = SnowBlossom(Transform("images/fx/glow.png", zoom=.16, matrixcolor=TintMatrix("#ffb3d9")), count=22, border=80, xspeed=(-12, 12), yspeed=(-30, -8), start=0, fast=True)

screen qmark(x=.25, y=.22):
    zorder 75
    text "?" size 110 color "#ffffff" outlines [(4, "#3a4466", 0, 0)] xpos x ypos y at qmark_bounce

screen whisper_card(who, body):
    zorder 80
    frame at pop_in:
        align (.5, .26)
        background Solid("#ffd6e8f2")
        padding (30, 22)
        xsize 760
        vbox:
            spacing 8
            text who size 22 color "#a0407a"
            text "{i}[body]{/i}" size 32 color "#5a2040"
            text "*whisper whisper*" size 18 color "#c070a0" xalign 1.0

screen secret_banner(txt):
    zorder 82
    frame at pop_in:
        align (.5, .1)
        background Solid("#2a1a3acc")
        padding (26, 14)
        text "[txt]" size 30 color "#ffd6e8" at shimmer


# =====================================================================
#  CHAPTER 7
# =====================================================================
label chapter7_start:

    scene black with fade
    pause .6
    centered "{cps=24}{b}Chapter 7 — \"Girl Code.\"{/b}{/cps}"
    $ renpy.force_autosave(take_screenshot=False)

    scene bg lrnd with slowfade
    camera at cam_gossip
    show sparkle_fx zorder 15
    show screen drowsy_bloom

    centered "Wednesday. 10:15 PM. The living room has become a sleepover, and the rule is 'no boys.'"

    show miho openblush at miho_pos with dissolve
    show jess normal at jess_pos with dissolve
    show k smile at k_right with dissolve

    M1 "Okay. Okay okay okay. Girl night. Rules: pillows, snacks, and secrets."
    G1 "Secrets must remain in this room. If one escapes, I will know."
    k "I'm the room. I'll know before you."
    G1 "...Fair."

    show ash normal at left, ash_droop with dissolve

    centered "At that very moment the 'no boys' rule walks in, carrying tea, in a grey hoodie, half-asleep."

    show miho frown at miho_pos with dissolve
    M1 "Ash! Girl night!"
    Ash "...Oh. Sorry. I'll go."
    show jess pout at jess_pos with dissolve
    G1 "...He may stay in the corner. There is a draft that way."
    M1 "He's the safest boy in the world! He won't understand anything!"
    Ash "Understand what?"
    k "Exactly."

    centered "Ash settles on the floor beside the radiator, in the dim corner, with his tea. The girls pile up on the sofa."

    # ---------------- Round 1: crush codenames ----------------
    show screen secret_banner("ROUND 1 — CRUSH CODENAMES")
    pause 2.0
    hide screen secret_banner

    M1 "I'll start. There's someone I'd call... 'Mr. Umbrella.'"
    show screen qmark(.12, .2)
    Ash "...Mr. Umbrella?"
    M1 "No clues! Clues are how secrets die!"
    Ash "Is that a guy from the market?"
    show miho smileblush at miho_pos with dissolve
    M1 "Maybe! Maybe not! Maybe he's from a train! Maybe he's from a dream!"
    Ash "He sounds hard to find."
    hide screen qmark
    show jess smug at jess_pos with dissolve
    G1 "That is the point of a codename."

    show screen whisper_card("Jess", "Mine is 'the Lighthouse.' I shall say nothing further.")
    pause 2.8
    hide screen whisper_card

    Ash "A lighthouse? Like... a tall guy?"
    G1 "It is a CODE. If it could be solved by height, it would be a poor one."
    Ash "Sorry."
    show miho openblush at miho_pos
    M1 "Is it someone from your old school? Is it the man at the tea stall? Blink once!"
    show jess pout at jess_pos
    G1 "I am never blinking again."
    show k widesmile at k_right with dissolve
    k "I know who it is."
    G1 "You will take it into the walls with you."

    menu:
        "Guess the codenames out loud":
            $ girlcode_score += 1
            Ash "Okay, okay. 'Mr. Umbrella' is the guy at the bakery. 'The Lighthouse' is... the plumber?"
            show jess angry at jess_pos with dissolve
            G1 "THE PLUMBER."
            M1 "We are NOT confirming or denying the plumber!"
            centered "The girls fall over each other, wheezing. Ash has no idea what he said."
        "Sip your tea and nod wisely":
            $ girlcode_score += 0
            centered "Ash nods in a way that suggests he has solved something. He has not."

    # ---------------- Round 2: embarrassing secrets ----------------
    show screen secret_banner("ROUND 2 — THINGS WE'LL NEVER ADMIT")
    pause 2.0
    hide screen secret_banner

    show jess pout at jess_pos
    G1 "I write... poems. In a ledger. They are about weather. Entirely."
    M1 "There's one about a lighthouse."
    G1 "That is a METEOROLOGICAL METAPHOR."
    Ash "Weather's a good topic. I liked the one about curtains."
    show jess shocked at jess_pos with dissolve
    G1 "WHO TOLD YOU ABOUT THE CURTAIN POEM?!"
    M1 "I did, at the fort! Remember?!"
    Ash "It was very moving."
    show jess smile2 at jess_pos with dissolve
    G1 "...Thank you. That is the first honest review I have received."

    show miho open at miho_pos with dissolve
    M1 "Mine's gross! I kept the sea glass. And I sleep with it under my pillow. And sometimes I talk to it."
    show k flustered at k_right
    k "I'm the one who heard you talking to it."
    M1 "MIO!"
    k "You said 'good night, little glass.'"
    show ash normal at left
    Ash "That makes sense. Glass is a good thing to keep."
    show jess normal at jess_pos
    G1 "(He has accepted it. Extraordinary.)"

    show k sad at k_right with dissolve
    k "My turn. When everybody's out, I turn all the lights on. One at a time. So it sounds like somebody's home."
    show miho frownblush at miho_pos
    show jess sad at jess_pos
    Ash "...We'll try to be home more."
    k "You'd better."
    centered "Miho leans on Mio's shoulder. Jess pretends to have something in her eye."

    # ---------------- Round 3: truth or dare ----------------
    show screen secret_banner("ROUND 3 — TRUTH OR DARE")
    pause 2.0
    hide screen secret_banner

    camera at cam_clueless
    M1 "Ash! You get a dare!"
    Ash "...I thought this was girl night."
    M1 "It's the dare of destiny. Rule: say the nicest thing someone did for you this week."
    show screen qmark(.12, .2)
    Ash "...Okay. Someone put a blanket on me at breakfast and said it was a draft."
    hide screen qmark
    show jess shocked at jess_pos with dissolve
    show miho smileblush at miho_pos
    G1 "...It {i}was{/i} a draft."
    Ash "And somebody left a rice ball outside my door. And someone left a thermos on the stairs, still warm."
    M1 "That's so nice! Whoever it was deserves a medal. Hypothetically!"
    G1 "A small one."
    k "With a ribbon."
    Ash "...Yeah. I do."

    centered "He says it so simply that the room goes quiet. Nobody has a joke ready."

    camera at cam_gossip
    show screen blush_flash
    pause .8
    hide screen blush_flash

    G1 "...Do not thank us. We were merely doing infrastructure."
    k "(whispering) That's the closest she's gotten to 'I care.'"
    G1 "I HEARD THAT."

    # ---------------- the end: drowsy and warm ----------------
    scene bg lrnd
    camera at cam_warm
    show screen fort_lights(.7)
    show screen sleepy_eyes(.18)

    show ash normal at left, ash_droop
    show miho smile at miho_pos
    show jess normal at jess_pos
    show k smile at k_right

    centered "Midnight. The talk goes low and slow. The sparkle fades. Someone is whispering about lip balm that tastes like cherry."

    Ash "I don't understand half of what you're saying."
    M1 "That's the best part!"
    Ash "But I like hearing it. It makes the room sound full."

    show jess smile2 at jess_pos with dissolve
    G1 "...It is a very good room for it."

    camera at cam_stare
    hide screen sleepy_eyes
    show screen sleepy_eyes(.36)
    show screen vignette(.7)
    centered "{cps=12}...{/cps}"
    pause 2.2
    camera at cam_stare_out
    hide screen vignette
    show screen sleepy_eyes(.14)

    show miho frownblush at miho_pos
    centered "He's out again, head tipped against the radiator. This time nobody laughs. Miho slides a pillow behind his head, and Jess lowers her voice by two notches without being asked."

    show jess normal at jess_pos
    M1 "(whispering) So are you ever going to tell us who the Lighthouse is?"
    G1 "(whispering) When you tell me who the Umbrella is."
    M1 "(whispering) Never."
    G1 "(whispering) Then we are at peace."
    k "(whispering) I'm writing 'stalemate' in the wish-book."
    G1 "(whispering) You will do no such thing."
    k "(whispering) Too late."

    povA "(...I only caught the sound of it. Soft, like snow on a window. I don't know what they're saying.)"
    povA "(It's a nice sound to fall asleep to.)"

    camera at cam_reset
    hide screen sleepy_eyes
    hide screen fort_lights
    hide screen drowsy_bloom
    hide sparkle_fx

    scene black with slowfade
    jump chapter8_start

# =====================================================================
#  CHAPTER 8: A Day Out (Followed)
#  Ash tries an arcade and a manga cafe. Mio is definitely not following him.
# =====================================================================

default tail_suspicion = 0

image bg mangacafe = Solid("#5a4636")

label chapter8_start:

    call chapter_card(8, "A Day Out (Followed)")

    scene bg lrm with fade
    camera at cam_reset
    show ash normal at left with dissolve

    centered "Thursday. 9:00 AM. Ash has his coat on and a dog-eared manga volume in his bag. A page near the middle is folded down."

    Ash "I'm going out."
    show k smile at k_right with dissolve
    k "Where?"
    Ash "An arcade. Then a manga cafe. Like in chapter twelve."
    show k talk at k_right
    k "Have you ever been to either?"
    Ash "...I've read about them a lot."
    show k smile at k_right
    k "Alone?"
    Ash "Alone. In case I do it wrong."
    k "Of course. Have a very normal and unobserved day."
    Ash "...Okay?"

    hide ash with dissolve
    show k think at k_right with dissolve

    povK "(He's been quiet all week. Laughing once doesn't mean it's gone.)"
    povK "(I'm not spying. I'm a building, going for a walk, in the same direction.)"

    show k grin at k_right
    povK "(I'll need a disguise.)"
    centered "She takes Jess's sunglasses and Miho's knitted hat with the enormous pom-pom. She is now the most noticeable person in the city."

    # ---------------- Stop 1: the arcade ----------------
    scene bg arcade with fade
    camera at cam_warm
    show ash surprised at left with dissolve

    centered "The doors slide open and the noise hits him all at once. Drums, coins, jingles, somebody yelling at a racing seat."

    Ash "(It's so loud. The panels never looked this loud.)"
    show ash smile at left with dissolve
    Ash "(...It's great.)"

    show k sus at k_right with dissolve
    povK "(Target is bowing to the change machine. Target thinks it's staff.)"

    centered "He tries the rhythm drums, the way the hero does in volume three. The hero gets a perfect combo. Ash gets 'TRY AGAIN' in very large letters."

    menu:
        "Mio hides behind a racing seat":
            $ tail_suspicion += 1
            show k flustered at k_right, hop
            centered "The racing seat hides most of her. It does not hide the pom-pom."
            show ash confused at left
            Ash "(Is that car wearing Miho's hat?)"
        "Mio turns invisible for a moment":
            show k shut at k_right, flicker_k
            centered "She fades out. The sunglasses and the hat stay exactly where they are."
            $ tail_suspicion += 2
            show ash weirded at left
            Ash "...It's the lights. Probably."

    show ash normal at left
    centered "Then he stops at a claw machine. Inside is a small, lopsided plush ghost with stitched eyes."
    show k think at k_right
    Ash "...You look like someone I know."
    show k flustered at k_right
    povK "(I am NOT lopsided.)"

    centered "He misses. He misses again. On the fifth try the ghost drops into the chute."
    show ash smile at left with dissolve
    Ash "Ha! Got you!"
    show k widesmile at k_right
    k "YOU GOT IT!"
    show ash surprised at left, shake_side
    Ash "..."
    show k shut at k_right
    k "...said a stranger. A stranger with no connection to you."

    if tail_suspicion >= 2:
        show ash smirk at left
        Ash "The stranger's been behind me since the drums."
    else:
        show ash smirk at left
        Ash "The stranger has Miho's hat."

    # ---------------- Stop 2: the manga cafe ----------------
    scene bg mangacafe with fade
    camera at cam_cool
    show ash smile at left with dissolve
    show k smile at k_right with dissolve

    centered "Since she's been caught, the stranger is allowed to come. They get a booth with a low table, one lamp and two blankets."

    Ash "Free drink bar. Shelves to the ceiling. A tiny blanket. It's all real."
    show k grin at k_right
    k "You're whispering."
    Ash "You're supposed to. Volume seven."

    centered "He mixes melon soda with coffee, because a character did it once. He takes one sip and sits very still."
    show ash weirded at left
    Ash "...He lied to me."

    show ash normal at left
    centered "He orders the curry, carries back a stack of nine books, and reads. Mio reads hers upside down for twenty minutes before anyone mentions it."
    show ash smile at left
    Ash "I used to think places like this were just for people in the story."
    show k smile at k_right
    k "And now?"
    Ash "Now my legs are asleep. So I think I'm really here."

    # ---------------- Stop 3: the seawall    scene bg seawall with slowfade
    camera at cam_cool
    show ash normal at left with dissolve
    show k worry at k_right with dissolve

    centered "They sit on the seawall with two cans of hot cocoa. The sunglasses are in Mio's lap."

    k "Are you angry?"
    Ash "No. Why'd you follow me?"
    show k sad at k_right
    k "Because people who go quiet and go out alone... sometimes they come back a little less. I watched it happen in Room 4."
    centered "Ash turns the can around in his hands. The water slaps the stones twice before he answers."
    show ash normal at left, ash_droop
    Ash "I've wanted to go for ages. Today I just didn't want to sit still with it."
    k "With the quiet thing?"
    Ash "Yeah."

    menu:
        "\"You can tell me to go home.\"":
            show k worry at k_right
            k "You can tell me to go home. I'll only be a little dramatic about it."
            show ash smile at left
            Ash "Stay. You're already here."
        "\"Next time, just take me with you.\"":
            show k smile at k_right
            k "Next time, take me. I don't have to talk. I can carry your books."
            Ash "You'd read the endings first."
            show k grin at k_right
            k "Quietly, though."

    show k smile at k_right
    k "And maybe tell the others. Or someone at a clinic, whose job is quiet things. I can walk you there."
    centered "He doesn't say yes right away."
    show ash normal at left
    Ash "...Maybe. If you don't wear the hat."
    k "No promises about the hat."

    show ash smile at left
    Ash "Here. This was for you, anyway."
    show k smileblush at k_right with dissolve
    centered "He sets the lopsided ghost in her hands. She holds it carefully, the way she once held a pencil."
    k "...Nobody's ever brought me something back from outside."
    Ash "Well. You were outside."
    k "Shut up. I'm having a moment."

    # ---------------- home ----------------
    scene bg lrm with fade
    camera at cam_warm
    show ash normal at left with dissolve
    show jess angry at jess_pos with dissolve
    show miho open at miho_pos with dissolve
    show k smile at k_right with dissolve

    G1 "Where. Are. My sunglasses."
    M1 "And my hat! And why is there a ghost?!"
    k "Classified."
    Ash "We went to an arcade. And a manga cafe."
    show miho openblush at miho_pos
    M1 "Your FIRST time?! Without us?!"
    Ash "You can come next time. Just don't get the melon coffee."

    povA "(It didn't go away. But I didn't have to carry it around by myself all day.)"

    camera at cam_reset
    scene black with slowfade
    centered "{cps=24}To be continued...{/cps}"
    jump demo_end

