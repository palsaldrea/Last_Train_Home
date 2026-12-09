# Last train home script

# Characters
define e = Character("Elena")
define w = Character("Walter")
define s = Character("Sofia")
default player_name = "Sam"

# Images
image bg train_main = Movie(play="videos/train_bg_main.webm", loop=True)
image bg train_seat = Movie(play="videos/train_bg_seat.webm", loop=True)
image bg train_locked = Movie(play="videos/train_bg_locked.webm", loop=True)
image bg train_unlocked = Movie(play="videos/train_bg_unlocked.webm", loop=True)

# Helpers
define af = renpy.audio.filter
default day = 1
default action_points = 6
default dayDone = False
default metWalter = False
default metElena = False
default metSofia = False
default knowSofia = False
default backExplored = False
default backUnlocked = False
default frontExplored = False
transform leftish:
    xalign 0.25
    yalign 1.0
transform rightish:
    xalign 0.75
    yalign 1.0

# The game starts here.

label start:

    $ renpy.music.set_audio_filter("music", af.Lowpass(440))
    play music "audio/music/bg_music.ogg" volume 0.5 fadein 2.0

    "A faint, rhythmic rumbling stirs you from your sleep. Brain still foggy, you can't exactly remember where you are or how you got there."
    "You slowly open your eyes."

    scene bg train_seat with Dissolve(2.5)

    $ renpy.music.set_audio_filter("music", None, replace=True, duration=2.0)
    $ renpy.music.set_volume(1.0, delay=2.0, channel="music")

    "Above you is a ceiling you don't recognize; the pale lights flicker once as you straighten your posture, noticing a slight cramp in your neck, you wonder how long you've been asleep for."
    "Somewhere nearby, a steady mechanical hum sparks a sense of recognition: a train."
    "The train's whistle roars all around you. Outside, a blizzard conceals the scenery, painting the windows white. Your memories feel strangely distant. You don't recall boarding the train or where you're supposed to be going."
    "Then, you remember. Your name."
    $ player_name = renpy.input("What is your name?", length=20)
    $ player_name = player_name.strip()
    if not player_name:
        $ player_name = "Sam"

    scene bg train_main with dissolve

    "You look around at the other passengers."

    show walter at leftish with easeinleft
    show elena at rightish with easeinright

    "An older man with a confused look in his eyes sits near the end of the wagon, while a middle aged woman sits calmly near him."
    "Besides them, the train appears to be completely empty."

    # This ends the game.

    return
