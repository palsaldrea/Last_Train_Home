# Last train home script

# Characters

define e = Character("Eileen")
image bg train_main = Movie(play="videos/train_bg_main.webm", loop=True)

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    play music "audio/music/bg_music.ogg" fadein 1.0
    scene bg train_main

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show eileen happy

    # These display lines of dialogue.

    e "Testing."

    e "Once you add a story, pictures, and music, you can release it to the world!"

    # This ends the game.

    return
