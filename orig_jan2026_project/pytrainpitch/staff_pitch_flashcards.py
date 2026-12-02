"""
staff_pitch_flashcards.py -- Script for training a musician pitches on staff.

NOTE: This is the pytrainpitch version, not the standalone script.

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
import tone_player as tp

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
#    tp.test_octave(4, 1.0)   
    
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
                tp.play_note(correct_note, 1.0)
        else:
            go_again = False