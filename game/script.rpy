# Last train home script

# Characters
define wa = Character("Walter", color='#2f792b')
define e = Character("Elena", color='#641868')
define s = Character("Sofia", color='#2c66ad')

# Images
image bg train_main = Movie(play="videos/train_bg_main.webm", loop=True)
image bg train_seat = Movie(play="videos/train_bg_seat.webm", loop=True)
image bg train_locked = Movie(play="videos/train_bg_locked.webm", loop=True)
image bg train_unlocked = Movie(play="videos/train_bg_unlocked.webm", loop=True)
image bg bad_ending = Movie(play="videos/bg_bad_ending.webm", loop=True)

# Helpers
define af = renpy.audio.filter # To modify audio
default day = 1
default max_days = 3
default action_points = 6
default morbidity = 0
default inventory = []
default passenger1 = "the man"
default passenger2 = "the woman"
default passenger3 = "the young woman"
default metSofia = False
default backExplored = False
default backUnlocked = False
default hint_1 = False
default w_saved = False
default w_final_convo = False
default ending = "Neutral"
default cw = 0
default ce = 0
default cs = 0
transform leftish:
    xalign 0.25
    yalign 1.0
transform rightish:
    xalign 0.75
    yalign 1.0

# The game starts here.
label start:

    $ renpy.music.set_audio_filter("music", af.Lowpass(440)) # Muffle background music
    play music "audio/music/bg_music.ogg" volume 0.5 fadein 2.0 # Start bg music

    # Use screen to show day
    show screen day_banner with Dissolve(0.6)
    pause 1.5
    hide screen day_banner with Dissolve(0.6)
    pause 1.0

    "A faint, rhythmic rumbling stirs you from your sleep. Brain still foggy, you can't exactly remember where you are or how you got there."
    "You slowly open your eyes."

    scene bg train_seat with Dissolve(2.5)

    # Return audio to normal
    $ renpy.music.set_audio_filter("music", None, replace=True, duration=2.0)
    $ renpy.music.set_volume(1.0, delay=2.0, channel="music")

    "Above you is a ceiling you don't recognize; the pale lights flicker once as you straighten your posture, noticing a slight cramp in your neck, you wonder how long you've been asleep for."
    "Somewhere nearby, a steady mechanical hum sparks a sense of recognition: a train."
    "The train's whistle roars all around you. Outside, a blizzard conceals the scenery, painting the windows white. Your memories feel strangely distant. You don't recall boarding the train or where you're supposed to be going."

    scene bg train_main with fade

    "You look around at the other passengers."

    # Enter characters
    show walter at leftish with easeinleft
    show elena at rightish with easeinright

    "An older man with a confused look in his eyes sits near the end of the wagon, while a middle aged woman sits calmly near him."
    "Besides them, the train appears to be completely empty."

    # Start gameplay loop
    jump day_hub

# Gameplay loop
label day_hub:
    $ action_points = 6 # How many actions per day
    show screen action_hud # Show screen with day and action points

    while action_points > 0: # Repeat until out of points
        scene bg train_seat with fade
        "You settle back in your seat."
        
        menu:
            "What will you do?"

            "Talk to [passenger1]": # Can only talk to walter twice per day
                if cw > 1 and day == 1:
                    call w_max_dialogue
                elif cw > 3 and day == 2:
                    call w_max_dialogue
                else:
                    $ action_points -= 1
                    call walter_dialogue

            "Talk to [passenger2]": # Only 2 available elena dialogues
                if ce > 1:
                    call e_max_dialogue
                else:
                    $ action_points -= 1
                    call elena_dialogue
            
            "Talk to [passenger3]" if metSofia: # Only 2 available sofia dialogues
                if cs > 1:
                    call s_max_dialogue
                else:
                    $ action_points -= 1
                    call sofia_dialogue

            "Explore the back of the train":
                if backExplored and metSofia: # Avoids repeated dialogue
                    scene bg train_unlocked with fade
                    "You make your way towards the back of the train once more. The wagon remains unlocked and everything inside appears just as you left it."
                else:
                    $ action_points -= 1
                    call explore_back

            "Look around your wagon":
                $ action_points -= 1
                call look_around

            "Go back to sleep": # Ends day early
                $ action_points = 0

    hide screen action_hud
    jump end_of_day

# All available walter dialogue
label walter_dialogue:

    scene bg train_main with fade
    show walter at center with easeinleft

    if cw == 0: # First time talking to him
        $ passenger1 = "Walter" # Signal you know his name
        $ cw += 1 # Increase times talked to him

        "You approach the man by the end of a wagon, he seems to be staring at the continuous snowstorm outide the window." 
        "When he finally looks at you, he offers you a warm smile, yet you can see a hint of worry behind it."

        "???" "Well good morning, I see you're finally awake."

        menu:
            "Do you know where we are?":
                "He shakes his head, looking just as lost as you."
                "???" "Wish I could tell you, I haven't the faintest idea. Don't remember getting on this train, either, strange bussiness, ain't it?"
                wa "Name's Walter, by the way. Pleased to meet you."
                "He extends his hand and you shake it hesitantly, introducing yourself as well, it's nice knowing you're not alone in this."
            
            "I don't really want to be.":
                $ morbidity += 1 # Increase morbidity for bad ending
                "The man gives you an awkward smile, not knowing how to reply to your comment. A brief uncomfortable silence settles in."
                "???" "Ain't exactly the most pleasant way to start the morning, still might as well make the most of being awake."
                wa "Name's Walter, by the way. Pleased to meet you."
                "You give him your name and immediately return to your seat. You get the sense Walter is just as confused as you, and you have no idea how he can seem so optimistic about the whole situation."

    elif cw == 1:
        $ cw += 1

        "You decide to approach Walter again, he's still looking out the window, you notice his leg bouncing anxiously."

        menu:
            "Do you remember anything from before this?":
                wa "Funnily enough I remember working on the railway. Spent the better part of forty years driving trains, as a matter of fact." 
                wa "But if you're asking where I was before waking up here? Couldn't tell you. It's all a little hazy."
                "You nod, agreeing that you can't remember where you were either, and leave."

            "Are you okay?":
                "Walter looks at his restless leg, quickly placing a hand on it to stop it from bouncing."
                wa "Well would you look at that, didn't even realize I was doing that. Forty years driving trains and not once have I been this uncertain about a journey."
                wa "Don't you worry about me though, mighty kind of you to ask."
                "You decide to not push further."
    
    elif cw == 2:
        $ cw += 1
        $ w_final_convo = True # Signal you saw walter being paranoid for extra narration on neutral ending

        "You approach Walter. He's leaning forward in his seat, occasionally glancing towards the connecting door as if expecting someone to come through."
        "His hands are clasped tightly together, and his usual welcoming expression has been replaced by a look of concern." 
        "When he notices you, he quickly straightens himself."

        menu:
            "Is something bothering you?":
                wa "I reckon there's something truly wrong around here. I've been hearing things at night." 
                wa "Footsteps, doors opening... but every time I go and check, there's nobody there."
                "Walter looks towards the connecting door again and says nothing more, seemingly distracted by something you can't see." 
                "You decide to leave him to his thoughts."

            "Have you figured out anything about our destination?":
                wa "That's just it. I've been thinking about the route, and none of it makes sense." 
                wa "I've seen plenty of railways in my time, kid, but this... this ain't following any route I've ever known." 
                wa "I'm starting to think this train doesn't want us getting off."
                "Walter looks towards the connecting door again and says nothing more, seemingly distracted by something you can't see." 
                "You decide to leave him to his thoughts."
    
    elif cw == 3:
        $ cw += 1

        "You approach Walter, but something about him immediately catches your attention. He's no longer sitting comfortably in his seat. Instead, he's huddled near the window, repeatedly glancing towards the connecting door." 
        "His breathing is uneven, and his hands tremble slightly. As you get closer, he suddenly looks up at you."

        menu:
            "Walter?":
                wa "They're coming. I know they're coming. I've heard them walking outside the wagon, stopping right behind that door." 
                wa "I can't stay here. I need to get off this train. I need to get away before they find me."
                "He grips the edge of his seat and looks around frantically. You try calming him down but to no avail, wondering what could've happened to get him like this." 
                "After a few minutes, he appears to completely shut off. Defeated, you leave him alone, hoping it'll pass."

            "I know what's wrong Walter, just breathe." if hint_1: # Only show if talked with sofia enough to find hint
                "You explain to him what you learned, about this place slowly changing people and the disappearances." 
                "At first, it seems to make him even more paranoid, until you tell him about Sofia, who's been there a while and hasn't disappeared." 
                "You explain the best way to stay safe is to remain calm and hopeful."
                "He nods along your words, as his breathing evens out eventually. He still seems a bit nervous, but no longer in a panic state." 
                "You decide to sit with him for a while until he's mostly recovered."
                $ w_saved = True # Saved walter
   
    return

# All available elena dialogue
label elena_dialogue:
    
    scene bg train_main with fade
    show elena at center with easeinleft

    if ce == 0:
        $ passenger2 = "Elena" # Update elena's name
        $ ce += 1 # Increase times talked

        "You decide to approach the woman who is looking at you expectantly with a calm smile, almost as if she already knew you were planning on talking to her." 
        "She moves aside so you can take a seat next to her, which you cautiously do."

        "???" "Good morning. I was beginning to wonder when someone would come by."

        menu:
            "Do you know where we are?":
                "???" "I'm afraid not, no idea where we might be going either. Though I suppose the destination isn't often the most important part."
                e "My name's Elena, it's very nice to meet you."
                "She smiles, you find her mindset extremely odd given the situation, yet you still give her your name." 
                "It is a little reassuring knowing someone in this train doesn't look alarmed."

            "You seem rather calm.":
                "She sighs, a faint smile not leaving her face."
                "???" "I suppose I've had some time to think. There are things I remember from before this moring, I believe there's a reason I'm here... I just haven't quite figured it out yet."
                e "It's nice knowing I'm not in this alone, my name's Elena."
                "You tell her your name, wondering what she could possibly mean by her words, does she know things you don't? You try your hardest, but can't seem to recall anything."
    
    elif ce == 1:
        $ ce += 1

        "You decide to approach Elena again, she seems as composed as before. Once again, she smiles when she sees you."

        menu:
            "What do you remember?":
                e "It's a little hard to explain, I remember being somewhere familiar... the feeling, more than anything. After that, my mind goes blank."
                e "It's strange, the memories don't frighten me as much as they probably should, I feel rather comforted here."
                "You note that she doesn't remember getting on this train either, and think it rather weird she is not the least bit worried."

            "Do you think we'll get home?":
                e "I would like to think so. There must be a reason my memories of home stayed with me, I believe we're meant to return eventually."
                e "Every journey has an end, even if you can't see it from where you're standing."
                "You find her words rather cryptic, but decide not to dwell on it."

    return

# All available sofia dialogue
label sofia_dialogue:

    scene bg train_unlocked with fade
    show sofia at center with easeinleft

    if cs == 0:
        $ passenger3 = "Sofia" # Update sofia name
        $ cs += 1 # Increase times talked

        "You go to approach the young woman at the back of the train. She notices you almost immediately, watching you cautiously as you come closer."
        "She doesn't seem particularly welcoming, but she doesn't ask you to leave either."

        "???" "Can I help you?"

        menu:
            "Have you noticed anything strange about this train?":
                "???" "Strange is putting it mildly. I have been here longer than the rest, and every time new people arrive, it never takes long before they start vanishing." 
                s "I'm Sofia, you'd be better off not trusting everything you see here."
                "Her words leave you with more questions than answers. You decide not to press her further and make your way back to your seat, worried about her words." 
                "How long has this been going on, and what did she mean by disappearing?"

            "How long have you been here?":
                "???" "Longer than I can remember. I used to count the days, then I started counting the people who disappeared instead."
                s "Funny thing is, I still look exactly the same. I'm Sofia, can't say it's particularly nice to meet you."
                "You get the feeling there's more to her story than she's willing to share. Deciding not to push your luck, you leave her to herself."

    elif cs == 1:
        $ cs +=1

        "You find Sofia sitting in her usual seat, quietly writing in a journal. She pauses when she notices you approaching."

        menu:
            "Tell me more about the disappearances":
                s "Not much to tell, people slowly stop making sense or losing hope, and then one morning they're just gone." 
                s "If you know of someone acting strange, don't expect to see them much longer."
                "You make note of her warning, feeling a little uneasy. It sounds like it has happened to many people before."
                $ hint_1 = True # Discovered hint about disappearances to save walter

            "I think I'll be the first to disappear":
                $ morbidity += 2 # Increase morbidity from bad choice
                "Sofia quickly shots her gaze up at you, giving you a stern look as if saying your comment wasn't funny. Not that you were trying to be."
                s "Don't say that."
                "She stares at you for a few more seconds, not saying anything."

    return

# Display after reaching max amount of dialogue for characters
label w_max_dialogue:

    scene bg train_main with fade
    show walter at center with easeinleft

    "Walter seems to be lost in thought, best to leave him alone."

    return
label e_max_dialogue:

    scene bg train_main with fade
    show elena at center with easeinleft

    "Elena has closed her eyes, looks like she's trying to sleep."

    return
label s_max_dialogue:

    scene bg train_unlocked with fade
    show sofia at center with easeinleft

    "You try to approach Sofia once more, but she ignores you."

    return

# Explore back of train
label explore_back:

    scene bg train_locked with fade

    if not backExplored: # First time explored
        # If have time, make new bg audio and make it quiet
        $ backExplored = True # Signal player has explored back

        "You make your way towards the back of the train, passing through the connecting doors between wagons. Unlike the others, this carriage is noticeably quieter." 
        "At the very end, you find a single wagon with its door firmly locked."
    
    elif backExplored and not backUnlocked: # Explored but not unlocked
        "You make your way towards the back of the train once more, stopping in front of the locked wagon."

    elif backUnlocked and not metSofia: # Unlocked but not gone inside
        "You stand once again at the entrance of the now unlocked door."

    if "key" in inventory: # Check for key to unlock door
        $ backUnlocked = True # Signal back is unlocked

        "You notice the small keyhole beneath the handle. Remembering the key in your inventory, you take it out and carefully slide it into the lock." 
        "It turns with a soft click, and the door creaks open."

        menu:
            "What will you do?"

            "Go inside" if action_points > 0:

                scene bg train_unlocked with fade
                $ action_points -= 1

                "You hesitate for a moment before stepping inside. The wagon is dimly lit, with only a few faint lights illuminating the rows of empty seats." 
                "The air feels unusually still compared to the rest of the train."

                show sofia at center with easeinleft

                "As you look around, you notice someone sitting near the far end of the carriage. A young woman, sitting quietly by the window." 
                "She doesn't seem to have noticed you yet, her attention fixed on the scenery outside."
                $ metSofia = True # Signal player met sofia

            "Return to your seat":
                "You peer inside, but the dimly lit wagon offers little reason to venture further." 
                "Deciding to leave it for another time, you close the door and go back."

    else: # If not have key
        "You try the handle, but it doesn't budge. A small keyhole sits just beneath it." 
        "Whatever is inside, you'll need to find a key before you can get in."
    
    return

# Look around your wagon
label look_around:

    scene bg train_main with fade

    "You decide to take a closer look around your wagon. Most of the seats are empty, and a few pieces of unattended luggage have been left behind."
    "It's strange that nobody seems to have come back for them. Perhaps there's something worth investigating."

    menu:
        "Look between the seats":
            if "key" not in inventory: # Add key to inventory if haven't found before
                "You carefully inspect the gaps between the seats, moving aside a few scraps of paper and dust, when something metallic catches your eye." 
                "Reaching down, you retrieve a small, worn key. You're not sure what it belongs to, but it might come in handy."
                $ inventory.append("key")
            else:
                "You check between the seats once more, not finding anything new."

        "Look inside abandoned luggage":
            if "journal" not in inventory: # Add journal to inventory if haven't found before
                "You approach one of the unattended suitcases and carefully open it. Inside, among a few scattered belongings, you find a small journal." 
                "You take the journal with you, wondering who it might belong to."
                $ inventory.append("journal")
            else:
                "You check the luggage again, not finding anything new."
    return

# Display at end of each day
label end_of_day:

    # Muffle music
    $ renpy.music.set_audio_filter("music", af.Lowpass(440))
    $ renpy.music.set_volume(0.5, delay=2.0, channel="music")

    scene black with Dissolve(2.5)

    "You lean back into your seat. The steady rumbling of the train and its gentle rocking soon begin to lull you to sleep."
    "Whatever this place is, perhaps you'll find some answers tomorrow. You close your eyes and drift off."
    $ day += 1 # Increase day counter

    if day == 2:
        jump day_2
    elif day == 3:
        jump do_endings # Endings happen on day 3

# Start day 2
label day_2:

    # Display day banner
    window hide dissolve
    show screen day_banner with Dissolve(0.6)
    pause 1.5
    hide screen day_banner with Dissolve(0.6)
    pause 1.5
    window show dissolve

    "A gentle swaying motion gradually pulls you out of your sleep. The occasional rattle of the train's wheels provides a familiar background noise as you slowly regain consciousness." 
    
    scene bg train_seat with Dissolve(2.5)

    # Return music to normal
    $ renpy.music.set_audio_filter("music", None, replace=True, duration=2.0)
    $ renpy.music.set_volume(1.0, delay=2.0, channel="music")

    "You rub your eyes and sit up, taking a moment to gather your thoughts."
    "For a brief second, you wonder where you might have ended up this time, but a quick glance around puts those worries to rest."
    "You stretch your arms and look towards the window. The landscape remains hidden behind the thick snowfall, with little indication of how far the train has travelled or how much time has passed."

    # Start gameplay loop
    jump day_hub

# This ends the game.
label do_endings:

    if morbidity > 2: # Bad ending if morbidity high
        $ ending = "Bad"

        # Display day banner
        window hide dissolve
        show screen day_banner with Dissolve(0.6)
        pause 1.5
        hide screen day_banner with Dissolve(0.6)
        pause 1.5
        scene bg bad_ending with Dissolve(2.5)
        play music "audio/music/bg_music.ogg" volume 0.5 fadein 2.0
        window show dissolve

        "A strange sensation pulls you from your sleep. The familiar rumbling of the train seems unusually distant, and the wagon is almost completely silent. Something feels terribly wrong." 
        "Your hands look strange. They're faint, almost transparent, as though you're looking through a reflection in a window."
        "Confused, you reach towards your arm, but your fingers seem to pass through it. A sudden wave of panic washes over you. You try calling for help, but your voice barely makes a sound." 
        "Your thoughts begin to scatter, and memories that once seemed so important become increasingly difficult to recall."
        "The passengers. The conversations. The strange things you've witnessed aboard this train. You remember all of it, but somehow, it no longer feels like it belongs to you." 
        "You look towards the other seats, hoping someone will notice, but there's nobody around."
        "Your body grows lighter as the darkness begins to creep into the edges of your vision. You try to hold on to something, anything, but even your own name starts to feel unfamiliar."
        "For a brief moment, you wonder whether anyone will remember you."
        "Then, everything goes quiet."

        # Display ending banner
        window hide dissolve
        scene black with Dissolve(2.5)
        show screen ending_banner with Dissolve(0.6)
        pause 1.5
        hide screen day_banner with Dissolve(0.6)

    elif w_saved: # Good ending if saved walter
        $ ending = "Good"

        window hide dissolve
        show screen day_banner with Dissolve(0.6)
        pause 1.5
        hide screen day_banner with Dissolve(0.6)
        pause 1.5
        scene bg train_seat with Dissolve(2.5)
        window show dissolve
        $ renpy.music.set_audio_filter("music", None, replace=True, duration=2.0)
        $ renpy.music.set_volume(1.0, delay=2.0, channel="music")

        "The gentle rocking of the train gradually wakes you from your sleep. You slowly open your eyes, adjusting to the pale light above you." 
        "For a moment, you lie still, recalling the events of yesterday. Walter's frightened expression and his desperate warnings about the train come to mind."

        scene bg train_main with fade

        "You sit up and look around the wagon. Everything seems relatively normal. The familiar seats, the flickering lights, the endless snowfall outside."

        show walter at center with easeinleft

        "Your eyes wander towards Walter's usual seat, and to your relief, he's still there. He notices you looking and gives you a small, somewhat tired smile."
        "It's a strange feeling, knowing that something you did might have made a difference. For once, nobody seems to have disappeared overnight. Still, plenty of questions remain unanswered." 

        hide walter with easeoutleft

        "The train continues along its endless journey, and you have no idea how much longer you'll be aboard."
        "Perhaps today you'll finally find another clue about where this train is taking you."

        window hide dissolve
        scene black with Dissolve(2.5)
        show screen ending_banner with Dissolve(0.6)
        pause 1.5
        hide screen day_banner with Dissolve(0.6)
    
    else:
        # Neutral ending
        window hide dissolve
        show screen day_banner with Dissolve(0.6)
        pause 1.5
        hide screen day_banner with Dissolve(0.6)
        pause 1.5
        scene bg train_seat with Dissolve(2.5)
        window show dissolve
        $ renpy.music.set_audio_filter("music", None, replace=True, duration=2.0)
        $ renpy.music.set_volume(1.0, delay=2.0, channel="music")

        "The familiar rumbling of the train slowly brings you out of your sleep. You open your eyes and take a moment to gather your thoughts, still feeling somewhat tired from the previous day." 
        "The pale lights above you flicker softly as you sit up and look around the wagon."

        scene bg train_main with fade

        "Everything seems just as you left it, but something catches your attention, [passenger1]'s usual seat is empty. You glance around, expecting to find him somewhere nearby, but there's no sign of him." 
        "His belongings are still in place, and the smell of death lingers in the air."

        if w_final_convo:
            "A strange uneasiness settles over you as yesterday's conversation comes rushing back. You remember how frightened he seemed, how convinced he was that something terrible was going to happen." 
            "You can't help but wonder whether his fears were justified after all."

        "You look towards the other passengers, but nobody seems particularly surprised by his absence. The train continues moving as though nothing has happened." 
        "A passenger has disappeared, and you find yourself wondering how many more will meet the same fate before this journey ends."

        window hide dissolve
        scene black with Dissolve(2.5)
        show screen ending_banner with Dissolve(0.6)
        pause 1.5
        hide screen day_banner with Dissolve(0.6)

    return
