"""
staff_pitch_flashcards.py -- Script for training a musician pitches on staff.

NOTE: This is the standalone Python script that does NOT use pytrainpitch.

Usage:
* In Windows, if the sounddevice Python package is not installed, do:
  pip install sounddevice numpy 
* Change the set-up variables in the early lines of the script to configure the 
  program as desired for staff note flashcards.
* In Windows, in the directory containing the script, type:
  start python staff_pitch_flashcards.py

Changes to make:
* Add methods for randomness that ensure covering all of the pitches in blocks.
* Maybe add key signature to modify pitches represented on staff.
* Maybe add pitches for Tenor clef.
* Ideally, there would be images for each of the 37 position, not a verbal description.

Last update: 1/10/26 (George Chadderdon)
"""

# Configuration lines

# Set the clef.  Lets you pick a particular clef if random_clef == False.
# clef = 'Treble'
# clef = 'Bass'
clef = 'Alto'
# clef = 'Tenor'

# Set whether a random clef is chosen.  (If not, the configuration clef is used always.)
random_clef = True

# Possibly exclude lines of the staff to focus on more particular area practice.
ledger_lines_only = False
staff_lines_only = False

# Possibly include the octave number in the note display.
include_octave_number = True  

# Set whether the tone is played after the flashcard answer is given.
play_flashcard_tones = True   

# Imports
import random
import numpy as np
import sounddevice as sd

# Function for playing a tone (courtesy of Copilot) of a particular frequency, 
# duration, and volume.
def play_tone(frequency, duration, volume=0.5, sample_rate=44100):
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    tone = np.sin(frequency * t * 2 * np.pi)

    audio = tone * volume
    sd.play(audio, sample_rate)
    sd.wait()

# Function for playing a musical note of a particular pitch and duration.    
def play_note(note_name, duration):
    # Frequencies to base notes on (use octave 4).
    C4_hz = 261.625565
    Csh4_hz = 277.182631
    D4_hz = 293.664768
    Dsh4_hz = 311.126984
    E4_hz = 329.627557
    F4_hz = 349.228231
    Fsh4_hz = 369.994423
    G4_hz = 391.995436
    Gsh4_hz = 415.304698
    A4_hz = 440.0
    Ash4_hz = 466.163762
    B4_hz = 493.883301
    
    match note_name:
        # Octave 0 
        case 'G0':
            play_tone(G4_hz / 16.0, duration)
        case 'G#0':
            play_tone(Gsh4_hz / 16.0, duration)
        case 'Ab0':
            play_tone(Gsh4_hz / 16.0, duration)    
        case 'A0':
            play_tone(A4_hz / 16.0, duration)
        case 'A#1':
            play_tone(Ash4_hz / 16.0, duration)
        case 'Bb0':
            play_tone(Ash4_hz / 16.0, duration)             
        case 'B0':
            play_tone(B4_hz / 16.0, duration)              

        # Octave 1            
        case 'C1':
            play_tone(C4_hz / 8.0, duration)
        case 'C#1':
            play_tone(Csh4_hz / 8.0, duration)
        case 'Db1':
            play_tone(Csh4_hz / 8.0, duration)            
        case 'D1':
            play_tone(D4_hz / 8.0, duration)
        case 'D#1':
            play_tone(Dsh4_hz / 8.0, duration)
        case 'Eb1':
            play_tone(Dsh4_hz / 8.0, duration)             
        case 'E1':
            play_tone(E4_hz / 8.0, duration)
        case 'F1':
            play_tone(F4_hz / 8.0, duration)
        case 'F#1':
            play_tone(Fsh4_hz / 8.0, duration)
        case 'Gb1':
            play_tone(Fsh4_hz / 8.0, duration)
        case 'G1':
            play_tone(G4_hz / 8.0, duration)
        case 'G#1':
            play_tone(Gsh4_hz / 8.0, duration)
        case 'Ab1':
            play_tone(Gsh4_hz / 8.0, duration)            
        case 'A1':
            play_tone(A4_hz / 8.0, duration)
        case 'A#1':
            play_tone(Ash4_hz / 8.0, duration)
        case 'Bb1':
            play_tone(Ash4_hz / 8.0, duration)             
        case 'B1':
            play_tone(B4_hz / 8.0, duration)            
            
        # Octave 2
        case 'C2':
            play_tone(C4_hz / 4.0, duration)
        case 'C#2':
            play_tone(Csh4_hz / 4.0, duration)
        case 'Db2':
            play_tone(Csh4_hz / 4.0, duration)            
        case 'D2':
            play_tone(D4_hz / 4.0, duration)
        case 'D#2':
            play_tone(Dsh4_hz / 4.0, duration)
        case 'Eb2':
            play_tone(Dsh4_hz / 4.0, duration)             
        case 'E2':
            play_tone(E4_hz / 4.0, duration)
        case 'F2':
            play_tone(F4_hz / 4.0, duration)
        case 'F#2':
            play_tone(Fsh4_hz / 4.0, duration)
        case 'Gb2':
            play_tone(Fsh4_hz / 4.0, duration)
        case 'G2':
            play_tone(G4_hz / 4.0, duration)
        case 'G#2':
            play_tone(Gsh4_hz / 4.0, duration)
        case 'Ab2':
            play_tone(Gsh4_hz / 4.0, duration)            
        case 'A2':
            play_tone(A4_hz / 4.0, duration)
        case 'A#2':
            play_tone(Ash4_hz / 4.0, duration)
        case 'Bb2':
            play_tone(Ash4_hz / 4.0, duration)             
        case 'B2':
            play_tone(B4_hz / 4.0, duration)
    
        # Octave 3
        case 'C3':
            play_tone(C4_hz / 2.0, duration)
        case 'C#3':
            play_tone(Csh4_hz / 2.0, duration)
        case 'Db3':
            play_tone(Csh4_hz / 2.0, duration)            
        case 'D3':
            play_tone(D4_hz / 2.0, duration)
        case 'D#3':
            play_tone(Dsh4_hz / 2.0, duration)
        case 'Eb3':
            play_tone(Dsh4_hz / 2.0, duration)             
        case 'E3':
            play_tone(E4_hz / 2.0, duration)
        case 'F3':
            play_tone(F4_hz / 2.0, duration)
        case 'F#3':
            play_tone(Fsh4_hz / 2.0, duration)
        case 'Gb3':
            play_tone(Fsh4_hz / 2.0, duration)
        case 'G3':
            play_tone(G4_hz / 2.0, duration)
        case 'G#3':
            play_tone(Gsh4_hz / 2.0, duration)
        case 'Ab3':
            play_tone(Gsh4_hz / 2.0, duration)            
        case 'A3':
            play_tone(A4_hz / 2.0, duration)
        case 'A#3':
            play_tone(Ash4_hz / 2.0, duration)
        case 'Bb3':
            play_tone(Ash4_hz / 2.0, duration)             
        case 'B3':
            play_tone(B4_hz / 2.0, duration)
            
        # Octave 4
        case 'C4':
            play_tone(C4_hz, duration)
        case 'C#4':
            play_tone(Csh4_hz, duration)
        case 'Db4':
            play_tone(Csh4_hz, duration)            
        case 'D4':
            play_tone(D4_hz, duration)
        case 'D#4':
            play_tone(Dsh4_hz, duration)
        case 'Eb4':
            play_tone(Dsh4_hz, duration)             
        case 'E4':
            play_tone(E4_hz, duration)
        case 'F4':
            play_tone(F4_hz, duration)
        case 'F#4':
            play_tone(Fsh4_hz, duration)
        case 'Gb4':
            play_tone(Fsh4_hz, duration)
        case 'G4':
            play_tone(G4_hz, duration)
        case 'G#4':
            play_tone(Gsh4_hz, duration)
        case 'Ab4':
            play_tone(Gsh4_hz, duration)            
        case 'A4':
            play_tone(A4_hz, duration)
        case 'A#4':
            play_tone(Ash4_hz, duration)
        case 'Bb4':
            play_tone(Ash4_hz, duration)             
        case 'B4':
            play_tone(B4_hz, duration)            
            
        # Octave 5
        case 'C5':
            play_tone(C4_hz * 2.0, duration, volume=0.2)
        case 'C#5':
            play_tone(Csh4_hz * 2.0, duration, volume=0.2)
        case 'Db5':
            play_tone(Csh4_hz * 2.0, duration, volume=0.2)            
        case 'D5':
            play_tone(D4_hz * 2.0, duration, volume=0.2)
        case 'D#5':
            play_tone(Dsh4_hz * 2.0, duration, volume=0.2)
        case 'Eb5':
            play_tone(Dsh4_hz * 2.0, duration, volume=0.2)             
        case 'E5':
            play_tone(E4_hz * 2.0, duration, volume=0.2)
        case 'F5':
            play_tone(F4_hz * 2.0, duration, volume=0.2)
        case 'F#5':
            play_tone(Fsh4_hz * 2.0, duration, volume=0.2)
        case 'Gb5':
            play_tone(Fsh4_hz * 2.0, duration, volume=0.2)
        case 'G5':
            play_tone(G4_hz * 2.0, duration, volume=0.2)
        case 'G#5':
            play_tone(Gsh4_hz * 2.0, duration, volume=0.2)
        case 'Ab5':
            play_tone(Gsh4_hz * 2.0, duration, volume=0.2)            
        case 'A5':
            play_tone(A4_hz * 2.0, duration, volume=0.2)
        case 'A#5':
            play_tone(Ash4_hz * 2.0, duration, volume=0.2)
        case 'Bb5':
            play_tone(Ash4_hz * 2.0, duration, volume=0.2)             
        case 'B5':
            play_tone(B4_hz * 2.0, duration, volume=0.2)
               
        # Octave 6
        case 'C6':
            play_tone(C4_hz * 4.0, duration, volume=0.2)
        case 'C#6':
            play_tone(Csh4_hz * 4.0, duration, volume=0.2)
        case 'Db6':
            play_tone(Csh4_hz * 4.0, duration, volume=0.2)            
        case 'D6':
            play_tone(D4_hz * 4.0, duration, volume=0.2)
        case 'D#6':
            play_tone(Dsh4_hz * 4.0, duration, volume=0.2)
        case 'Eb6':
            play_tone(Dsh4_hz * 4.0, duration, volume=0.2)             
        case 'E6':
            play_tone(E4_hz * 4.0, duration, volume=0.2)
        case 'F6':
            play_tone(F4_hz * 4.0, duration, volume=0.2)
        case 'F#6':
            play_tone(Fsh4_hz * 4.0, duration, volume=0.2)
        case 'Gb6':
            play_tone(Fsh4_hz * 4.0, duration, volume=0.2)
        case 'G6':
            play_tone(G4_hz * 4.0, duration, volume=0.2)
        case 'G#6':
            play_tone(Gsh4_hz * 4.0, duration, volume=0.2)
        case 'Ab6':
            play_tone(Gsh4_hz * 4.0, duration, volume=0.2)            
        case 'A6':
            play_tone(A4_hz * 4.0, duration, volume=0.2)
        case 'A#6':
            play_tone(Ash4_hz * 4.0, duration, volume=0.2)
        case 'Bb6':
            play_tone(Ash4_hz * 4.0, duration, volume=0.2)             
        case 'B6':
            play_tone(B4_hz * 4.0, duration, volume=0.2)            
            
        # Octave 7
        case 'C7':
            play_tone(C4_hz * 8.0, duration, volume=0.1)
        case 'C#7':
            play_tone(Csh4_hz * 8.0, duration, volume=0.1)
        case 'Db7':
            play_tone(Csh4_hz * 8.0, duration, volume=0.1)            
        case 'D7':
            play_tone(D4_hz * 8.0, duration, volume=0.1)
        case 'D#7':
            play_tone(Dsh4_hz * 8.0, duration, volume=0.1)
        case 'Eb7':
            play_tone(Dsh4_hz * 8.0, duration, volume=0.1)             
        case 'E7':
            play_tone(E4_hz * 8.0, duration, volume=0.1)
        case 'F7':
            play_tone(F4_hz * 8.0, duration, volume=0.1)
        case 'F#7':
            play_tone(Fsh4_hz * 8.0, duration, volume=0.1)
        case 'Gb7':
            play_tone(Fsh4_hz * 8.0, duration, volume=0.1)
        case 'G7':
            play_tone(G4_hz * 8.0, duration, volume=0.1)
        case 'G#7':
            play_tone(Gsh4_hz * 8.0, duration, volume=0.1)
        case 'Ab7':
            play_tone(Gsh4_hz * 8.0, duration, volume=0.1)            
        case 'A7':
            play_tone(A4_hz * 8.0, duration, volume=0.1)
        case 'A#7':
            play_tone(Ash4_hz * 8.0, duration, volume=0.1)
        case 'Bb7':
            play_tone(Ash4_hz * 8.0, duration, volume=0.1)             
        case 'B7':
            play_tone(B4_hz * 8.0, duration, volume=0.1) 
            
        # Octave 8
        case 'C8':
            play_tone(C4_hz * 16.0, duration, volume=0.1)            

# Function playing a descending octave in C as a test, starting at
# the C at 1 octave higher than the octave to be tested (e.g. C5-C4).
def test_octave(octave_number, duration, show_notes=False, ascending=False, chromatic=False):
    if ascending:
        if chromatic:
            notes = ['C' + str(octave_number), 
                     'C#' + str(octave_number),
                     'D' + str(octave_number),
                     'D#' + str(octave_number),
                     'E' + str(octave_number),
                     'F' + str(octave_number),
                     'F#' + str(octave_number),
                     'G' + str(octave_number),
                     'G#' + str(octave_number),
                     'A' + str(octave_number),
                     'A#' + str(octave_number),
                     'B' + str(octave_number),
                     'C' + str(octave_number + 1)]
        else:
            notes = ['C' + str(octave_number), 
                     'D' + str(octave_number),
                     'E' + str(octave_number),
                     'F' + str(octave_number),
                     'G' + str(octave_number),
                     'A' + str(octave_number),
                     'B' + str(octave_number),
                     'C' + str(octave_number + 1)]
    else:  # descending...
        if chromatic:
            notes = ['C' + str(octave_number + 1), 
                     'B' + str(octave_number),
                     'Bb' + str(octave_number),
                     'A' + str(octave_number),
                     'Ab' + str(octave_number),
                     'G' + str(octave_number),
                     'Gb' + str(octave_number),
                     'F' + str(octave_number),
                     'E' + str(octave_number),
                     'Eb' + str(octave_number),
                     'D' + str(octave_number),
                     'Db' + str(octave_number),
                     'C' + str(octave_number)]
        else:
            notes = ['C' + str(octave_number + 1), 
                     'B' + str(octave_number),
                     'A' + str(octave_number),
                     'G' + str(octave_number),
                     'F' + str(octave_number),
                     'E' + str(octave_number),
                     'D' + str(octave_number),
                     'C' + str(octave_number)]        
                 
    # Play each of the notes in succession.
    for note in notes:
        if show_notes:
            print(note)
        play_note(note, duration)

def welcome():
    print('Welcome to the Staff Pitch Flashcards Program')
    print()
    print('The purpose of this program is to train a musician to remember the notes at')
    print('any position on the staff in a chosen (or random) clef, including above and ')
    print('below the staff all of the way to 7 ledger lines.')
    print()
    print('When you see a flashcard, you should try to visualize the position on a')
    print('staff and make a determination of what the note is.  After you move to the')
    print('next flashcard, it will give the correct note of the previous flashcard before')
    print('presenting the new one.  (As a bonus, you might want to try to imagine in your')
    print('mind\'s ear the flashcard note on piano and then play the note on an ')
    print('instrument to verify your imagined pitch is equal to the instrument one, or')
    print('compare with the pitch the program plays when the flashcard answer is given.)')
    print()
    
if __name__ == '__main__':
#    test_octave(0, 1.0)   
    
    # Welcome and instructions.
    welcome()
    
    # Start it so that we do the first flashcard.
    go_again = True
    
    # While we want to do another flashcard...
    while go_again:
        # Randomly set a clef (if random selection turned on).
        if random_clef:
            the_int = random.randint(1, 2)
            if the_int == 1:
                clef = 'Treble'
            else:
                clef = 'Bass'
                
        # Default to unknown "correct note".
        correct_note = '??'
    
        # Randomly choose a line or space from the staff.
        if ledger_lines_only:
            the_int = random.randint(1, 28)
        elif staff_lines_only:
            the_int = random.randint(1, 9) + 28
        else:
            the_int = random.randint(1, 37)
            
        # Find the correct note and print the flashcard description
        # for the randomly selected note.
        match the_int:
            case 1:
                print('1st Space Above Staff', end='')
                if clef == 'Treble':
                    correct_note = 'G5'
                elif clef == 'Bass':
                    correct_note = 'B3'
                elif clef == 'Alto':
                    correct_note = 'A4'                     
            case 2:
                print('1st Line Above Staff', end='')
                if clef == 'Treble':
                    correct_note = 'A5'
                elif clef == 'Bass':
                    correct_note = 'C4'
                elif clef == 'Alto':
                    correct_note = 'B4'                    
            case 3:
                print('Above 1st Line Above Staff', end='')
                if clef == 'Treble':
                    correct_note = 'B5'
                elif clef == 'Bass':
                    correct_note = 'D4' 
                elif clef == 'Alto':
                    correct_note = 'C5'
            case 4:
                print('2nd Line Above Staff', end='')
                if clef == 'Treble':
                    correct_note = 'C6'
                elif clef == 'Bass':
                    correct_note = 'E4'
                elif clef == 'Alto':
                    correct_note = 'D5'                    
            case 5:
                print('Above 2nd Line Above Staff', end='')
                if clef == 'Treble':
                    correct_note = 'D6'
                elif clef == 'Bass':
                    correct_note = 'F4'
                elif clef == 'Alto':
                    correct_note = 'E5'                    
            case 6:
                print('3rd Line Above Staff', end='')
                if clef == 'Treble':
                    correct_note = 'E6'
                elif clef == 'Bass':
                    correct_note = 'G4'
                elif clef == 'Alto':
                    correct_note = 'F5'                    
            case 7:
                print('Above 3rd Line Above Staff', end='')
                if clef == 'Treble':
                    correct_note = 'F6'
                elif clef == 'Bass':
                    correct_note = 'A4'
                elif clef == 'Alto':
                    correct_note = 'G5'                    
            case 8:
                print('4th Line Above Staff', end='')
                if clef == 'Treble':
                    correct_note = 'G6'
                elif clef == 'Bass':
                    correct_note = 'B4'
                elif clef == 'Alto':
                    correct_note = 'A5'                     
            case 9:
                print('Above 4th Line Above Staff', end='')
                if clef == 'Treble':
                    correct_note = 'A6'
                elif clef == 'Bass':
                    correct_note = 'C5' 
                elif clef == 'Alto':
                    correct_note = 'B5'                     
            case 10:
                print('5th Line Above Staff', end='')
                if clef == 'Treble':
                    correct_note = 'B6'
                elif clef == 'Bass':
                    correct_note = 'D5' 
                elif clef == 'Alto':
                    correct_note = 'C6'                     
            case 11:
                print('Above 5th Line Above Staff', end='')
                if clef == 'Treble':
                    correct_note = 'C7'
                elif clef == 'Bass':
                    correct_note = 'E5' 
                elif clef == 'Alto':
                    correct_note = 'D6'                     
            case 12:
                print('6th Line Above Staff', end='')
                if clef == 'Treble':
                    correct_note = 'D7'
                elif clef == 'Bass':
                    correct_note = 'F5' 
                elif clef == 'Alto':
                    correct_note = 'E6'                     
            case 13:
                print('Above 6th Line Above Staff', end='') 
                if clef == 'Treble':
                    correct_note = 'E7'
                elif clef == 'Bass':
                    correct_note = 'G5' 
                elif clef == 'Alto':
                    correct_note = 'F6'                     
            case 14:
                print('7th Line Above Staff', end='')
                if clef == 'Treble':
                    correct_note = 'F7'
                elif clef == 'Bass':
                    correct_note = 'A5'
                elif clef == 'Alto':
                    correct_note = 'G6'                     
            case 15:
                print('1st Space Below Staff', end='')
                if clef == 'Treble':
                    correct_note = 'D4'
                elif clef == 'Bass':
                    correct_note = 'F2' 
                elif clef == 'Alto':
                    correct_note = 'E3'                     
            case 16:
                print('1st Line Below Staff', end='')
                if clef == 'Treble':
                    correct_note = 'C4'
                elif clef == 'Bass':
                    correct_note = 'E2' 
                elif clef == 'Alto':
                    correct_note = 'D3'                     
            case 17:
                print('Below 1st Line Below Staff', end='')
                if clef == 'Treble':
                    correct_note = 'B3'
                elif clef == 'Bass':
                    correct_note = 'D2'
                elif clef == 'Alto':
                    correct_note = 'C3'                     
            case 18:
                print('2nd Line Below Staff', end='')
                if clef == 'Treble':
                    correct_note = 'A3'
                elif clef == 'Bass':
                    correct_note = 'C2' 
                elif clef == 'Alto':
                    correct_note = 'B2'                     
            case 19:
                print('Below 2nd Line Below Staff', end='')
                if clef == 'Treble':
                    correct_note = 'G3'
                elif clef == 'Bass':
                    correct_note = 'B1' 
                elif clef == 'Alto':
                    correct_note = 'A2'                     
            case 20:
                print('3rd Line Below Staff', end='')
                if clef == 'Treble':
                    correct_note = 'F3'
                elif clef == 'Bass':
                    correct_note = 'A1' 
                elif clef == 'Alto':
                    correct_note = 'G2'                     
            case 21:
                print('Below 3rd Line Below Staff', end='')
                if clef == 'Treble':
                    correct_note = 'E3'
                elif clef == 'Bass':
                    correct_note = 'G1' 
                elif clef == 'Alto':
                    correct_note = 'F2'                     
            case 22:
                print('4th Line Below Staff', end='')
                if clef == 'Treble':
                    correct_note = 'D3'
                elif clef == 'Bass':
                    correct_note = 'F1' 
                elif clef == 'Alto':
                    correct_note = 'E2'                     
            case 23:
                print('Below 4th Line Below Staff', end='')
                if clef == 'Treble':
                    correct_note = 'C3'
                elif clef == 'Bass':
                    correct_note = 'E1' 
                elif clef == 'Alto':
                    correct_note = 'D2'                     
            case 24:
                print('5th Line Below Staff', end='')
                if clef == 'Treble':
                    correct_note = 'B2'
                elif clef == 'Bass':
                    correct_note = 'D1' 
                elif clef == 'Alto':
                    correct_note = 'C2'                     
            case 25:
                print('Below 5th Line Below Staff', end='')
                if clef == 'Treble':
                    correct_note = 'A2'
                elif clef == 'Bass':
                    correct_note = 'C1'  
                elif clef == 'Alto':
                    correct_note = 'B1'                     
            case 26:
                print('6th Line Below Staff', end='')
                if clef == 'Treble':
                    correct_note = 'G2'
                elif clef == 'Bass':
                    correct_note = 'B0' 
                elif clef == 'Alto':
                    correct_note = 'A1'                     
            case 27:
                print('Below 6th Line Below Staff', end='')
                if clef == 'Treble':
                    correct_note = 'F2'
                elif clef == 'Bass':
                    correct_note = 'A0' 
                elif clef == 'Alto':
                    correct_note = 'G1'                     
            case 28:
                print('7th Line Below Staff', end='')
                if clef == 'Treble':
                    correct_note = 'E2'
                elif clef == 'Bass':
                    correct_note = 'G0' 
                elif clef == 'Alto':
                    correct_note = 'F1' 
            case 29:
                print('Lower Line On Staff', end='')
                if clef == 'Treble':
                    correct_note = 'E4'
                elif clef == 'Bass':
                    correct_note = 'G2'
                elif clef == 'Alto':
                    correct_note = 'F3'                    
            case 30:
                print('Lower Space On Staff', end='')
                if clef == 'Treble':
                    correct_note = 'F4'
                elif clef == 'Bass':
                    correct_note = 'A2'   
                elif clef == 'Alto':
                    correct_note = 'G3'                    
            case 31:
                print('Lower Line From Middle Of Staff', end='')
                if clef == 'Treble':
                    correct_note = 'G4'
                elif clef == 'Bass':
                    correct_note = 'B2' 
                elif clef == 'Alto':
                    correct_note = 'A3'                    
            case 32:
                print('Lower Space From Middle Of Staff', end='')
                if clef == 'Treble':
                    correct_note = 'A4'
                elif clef == 'Bass':
                    correct_note = 'C3'
                elif clef == 'Alto':
                    correct_note = 'B3'                    
            case 33:
                print('Middle Line On Staff', end='')
                if clef == 'Treble':
                    correct_note = 'B4'
                elif clef == 'Bass':
                    correct_note = 'D3'
                elif clef == 'Alto':
                    correct_note = 'C4'                    
            case 34:
                print('Upper Space From Middle Of Staff', end='')
                if clef == 'Treble':
                    correct_note = 'C5'
                elif clef == 'Bass':
                    correct_note = 'E3'
                elif clef == 'Alto':
                    correct_note = 'D4'                    
            case 35:
                print('Upper Line From Middle Of Staff', end='')
                if clef == 'Treble':
                    correct_note = 'D5'
                elif clef == 'Bass':
                    correct_note = 'F3'
                elif clef == 'Alto':
                    correct_note = 'E4'                     
            case 36:
                print('Upper Space On Staff', end='')
                if clef == 'Treble':
                    correct_note = 'E5'
                elif clef == 'Bass':
                    correct_note = 'G3'
                elif clef == 'Alto':
                    correct_note = 'F4'                     
            case 37:
                print('Upper Line On Staff', end='')
                if clef == 'Treble':
                    correct_note = 'F5'
                elif clef == 'Bass':
                    correct_note = 'A3'
                elif clef == 'Alto':
                    correct_note = 'G4'
               
        # Display the clef for the end of the flashcard line.
        print(',', end=' ')
        print(clef, end=' ')
        print('Clef')
        
        # Give prompt to go to next card (or q for quit).
        prompt = input('  Next card? (q to quit, anything else to continue) ')
        if prompt != 'q':
            go_again = True
            print('The correct last note was... ', end='')
            if include_octave_number:
                print(correct_note)
            else:
                print(correct_note[0])
            print()
            
            # Play the correct note.
            if play_flashcard_tones:
                play_note(correct_note, 1.0)
        else:
            go_again = False