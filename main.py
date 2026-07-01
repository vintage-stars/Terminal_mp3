


#--NOTE: this is only for WINDOWS--#
import os
import time
import pygame
import msvcrt  
import pyfiglet
from pyfiglet import figlet_format

#______________________________________________
#setup for MP3 player & TERMINAL
#----------------------------------------------
pygame.mixer.init()
pygame.mixer.music.set_volume(0.7)

def clear():  #wipes off the terminal screen
    os.system("cls" if os.name == "nt" else "clear")

#______________________________________________
#----GLOBAL VARIABLES----
#----------------------------------------------
WIDTH = 34
frame = 0
selected_song = 0
is_playing = False
last_input_time = time.time()
intro_text = figlet_format("Terminal MP3", font = "slant")

#______________________________________________
#----SONGS LIST----
#----------------------------------------------
songs = [
    {"file": "C:/Users/oreo/Documents/terminal-mp3/songs/Blondie-Current Joys.mp3", "name": "Blondie"},
    {"file": "C:/Users/oreo/Documents/terminal-mp3/songs/Coffee Breath.mp3", "name": "Coffee Breath"},
    {"file": "C:/Users/oreo/Documents/terminal-mp3/songs/Iris-The goo goo dolls.mp3", "name": "Iris"},
    {"file": "C:/Users/oreo/Documents/terminal-mp3/songs/no surprises-Radiohead.mp3", "name": "No Surprises"},
]

#______________________________________________
#----LOADING SCREEN FUNCTION----
#----------------------------------------------
Terminal_intro_page_print = """
  ______                    _             __   __  _______ _____
 /_  __/__  _________ ___  (_)___  ____ _/ /  /  |/  / __ \__  /
  / / / _ \/ ___/ __ `__ \/ / __ \/ __ `/ /  / /|_/ / /_/ //_ <
 / / /  __/ /  / / / / / / / / / / /_/ / /  / /  / / ____/__/ /
/_/  \___/_/  /_/ /_/ /_/_/_/ /_/\__,_/_/  /_/  /_/_/   /____/



welcome!!

meowwww...Loading music pet...

"""
def intro_screen():
    clear()
    print(intro_text + "\n")
    time.sleep(0.8) 
    print("welcome!!\n")
    time.sleep(0.8)
    print("meowwww...Loading music pet...\n")
    time.sleep(0.5)

def loading_screen():  
    #there was a clear() here
    time.sleep(0.4)
    hearts = ["♡", "♡", "♡", "♡"]
    time.sleep(0.5)
    print("LOADING:\n")
    time.sleep(0.5)

    for i in range(len(hearts)):
        hearts[i] = "♥"
        line = " * ".join(hearts)
        print(line)
        time.sleep(0.8)
        print(Terminal_intro_page_print)
        print("LOADING:\n")
    
    # Print the final full hearts line before moving on
    print(" * ".join(hearts))
    print("\n-REBOOTING-\n")
    time.sleep(0.8)
    print("--might take exactly 8 secondss--")
    time.sleep(0.1)


#______________________________________________
#----TERMINAL CAT----
#----------------------------------------------
ASCII_PET = [ 
    """
    (\⑅(\\
  ՞⸝⸝'ᜊ'⸝⸝՞)
    """,
    """
    (\-(\\
  ՞⸝'O_O'⸝՞)
    """,
    """
    (\⑅(\ ♡ ♫
  ՞⸝⸝'♥'⸝⸝՞)
    """
]

#______________________________________________
#----DEFINITIONS----
#----------------------------------------------
def play_song(song_path):

    if os.path.exists(song_path):
        pygame.mixer.music.load(song_path)
        pygame.mixer.music.play()
    else:
        print(f"Missing file: {song_path}")
        time.sleep(1)

def stop_song():
    pygame.mixer.music.stop()

#______________________________________________
#----MP3 LAYOUT STRUCTURE---- (might be a tad bit messy)
#----------------------------------------------
def draw_panels(pet_text, selected=0, is_playing=False):
    # inside draw_panels, animate MUSIC_BAR based on frame
    MUSIC_BAR = ["  ↻ ◁ || ▷ ↺", "  ↺ ▷ || ◁ ↻"]  # alternate every frame
    Heart_Bar = [ " ♥ ♡ ♥ ♡ ♥ ♡ ♥ ♡ ♥ ♡ ♥ ♡ ♥ ♡ ♥ ♡ ", " ♡ ♥ ♡ ♥ ♡ ♥ ♡ ♥ ♡ ♥ ♡ ♥ ♡ ♥ ♡ ♥ "]
    bar = MUSIC_BAR[frame % len(MUSIC_BAR)]
    heart = Heart_Bar[frame % len(Heart_Bar)]
    pet_lines = pet_text.splitlines()
    left = ["  ", "  ⋆˚࿔ PET 𝜗𝜚˚⋆", " ", bar, " ", heart, " "] + pet_lines + ["vibing"]

    right = ["  ", "  ⋆˚࿔ MUSIC 𝜗𝜚˚⋆", ""]
    for i, song in enumerate(songs):
        if i == selected:
            prefix = "▶" if is_playing else ">"
        else:
            prefix = " "
        right.append(f"{prefix} {song['name']}")

    # pad both sides
    max_lines = max(len(left), len(right))
    left += [""] * (max_lines - len(left))
    right += [""] * (max_lines - len(right))

    print("+" + "-"*WIDTH + "+" + "-"*WIDTH + "+")
    for l, r in zip(left, right):
        print(
            "|" + l[:WIDTH].ljust(WIDTH) +
            "|" + r[:WIDTH].ljust(WIDTH) + "|"
        )
    print("+" + "-"*WIDTH + "+" + "-"*WIDTH + "+")

#________________________________________________________________________
#-------------------------------------------------------------------------
#_____TERMINAL LOOPING AND SETUP_____[FINALLY]___________________________
#-------------------------------------------------------------------------

intro_screen()
loading_screen()


while True:

    should_redraw = False

    if msvcrt.kbhit():
        key = msvcrt.getch().decode("utf-8").lower()
        last_input_time = time.time() 
        should_redraw = True

        if key == "w":
            selected_song = (selected_song - 1) % len(songs)
            is_playing = False

        elif key == "s":
            selected_song = (selected_song + 1) % len(songs)
            is_playing = False

        elif key == "p":
            if not is_playing:
                play_song(songs[selected_song]["file"])
                is_playing = True
            else:
                stop_song()
                is_playing = False

        elif key == "q":
            break

    elif time.time() - last_input_time >= 20:
        should_redraw = True
        last_input_time = time.time() #reset timer thingy

    if not should_redraw:
        time.sleep(0.05) 
        continue

    clear()
    draw_panels(
        ASCII_PET[frame % len(ASCII_PET)],
        selected_song,
        is_playing
    )
    frame += 1
    time.sleep(0.1)