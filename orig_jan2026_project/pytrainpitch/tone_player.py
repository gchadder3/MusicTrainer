"""
tone_player.py -- Module for playing a tone in Python.

Usage:
* You can run as a standalone this way:
  start python tone_player.py
  This will play a test octave, and then allow you to repeatedly try specific
  notes.
* You can import and use its functions from another script, for example:
  import tone_player as tp
  tp.test_octave(4, 1.0)
* In Windows, if the sounddevice Python package is not installed, do:
  pip install sounddevice numpy 

Changes to make:
* The lowest notes (G0 - B0) are virtually inaudible.
* Some of the pitches (e.g. G3) sound subtly off to my ears.

Last update: 1/11/26 (George Chadderdon)
"""

# Imports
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
    
def play_two_tones(frequency, frequency2, duration, volume=0.5, sample_rate=44100):
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    tone = np.sin(frequency * t * 2 * np.pi)
    t2 = np.linspace(0, duration, int(sample_rate * duration), False)
    tone2 = np.sin(frequency2 * t * 2 * np.pi)
    
    audio = (tone + tone2) / 2.0 * volume
    sd.play(audio, sample_rate)
    sd.wait()
    
def play_three_tones(frequency, frequency2, frequency3, duration, volume=0.5, sample_rate=44100):
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    tone = np.sin(frequency * t * 2 * np.pi)
    t2 = np.linspace(0, duration, int(sample_rate * duration), False)
    tone2 = np.sin(frequency2 * t * 2 * np.pi)
    t3 = np.linspace(0, duration, int(sample_rate * duration), False)
    tone3 = np.sin(frequency3 * t * 2 * np.pi)  
    
    audio = (tone + tone2 + tone3) / 3.0 * volume
    sd.play(audio, sample_rate)
    sd.wait()
    
def play_four_tones(frequency, frequency2, frequency3, frequency4, duration, volume=0.5, sample_rate=44100):
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    tone = np.sin(frequency * t * 2 * np.pi)
    t2 = np.linspace(0, duration, int(sample_rate * duration), False)
    tone2 = np.sin(frequency2 * t * 2 * np.pi)
    t3 = np.linspace(0, duration, int(sample_rate * duration), False)
    tone3 = np.sin(frequency3 * t * 2 * np.pi)  
    t4 = np.linspace(0, duration, int(sample_rate * duration), False)
    tone4 = np.sin(frequency4 * t * 2 * np.pi)
    
    audio = (tone + tone2 + tone3 + tone4) / 4.0 * volume
    sd.play(audio, sample_rate)
    sd.wait()
    
def note_to_frequency(note_name):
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
            freq = G4_hz / 16.0
        case 'G#0':
            freq = Gsh4_hz / 16.0
        case 'Ab0':
            freq = Gsh4_hz / 16.0   
        case 'A0':
            freq = A4_hz / 16.0
        case 'A#1':
            freq = Ash4_hz / 16.0
        case 'Bb0':
            freq = Ash4_hz / 16.0             
        case 'B0':
            freq = B4_hz / 16.0             

        # Octave 1            
        case 'C1':
            freq = C4_hz / 8.0
        case 'C#1':
            freq = Csh4_hz / 8.0
        case 'Db1':
            freq = Csh4_hz / 8.0           
        case 'D1':
            freq = D4_hz / 8.0
        case 'D#1':
            freq = Dsh4_hz / 8.0
        case 'Eb1':
            freq = Dsh4_hz / 8.0             
        case 'E1':
            freq = E4_hz / 8.0
        case 'F1':
            freq = F4_hz / 8.0
        case 'F#1':
            freq = Fsh4_hz / 8.0
        case 'Gb1':
            freq = Fsh4_hz / 8.0
        case 'G1':
            freq = G4_hz / 8.0
        case 'G#1':
            freq = Gsh4_hz / 8.0
        case 'Ab1':
            freq = Gsh4_hz / 8.0            
        case 'A1':
            freq = A4_hz / 8.0
        case 'A#1':
            freq = Ash4_hz / 8.0
        case 'Bb1':
            freq = Ash4_hz / 8.0             
        case 'B1':
            freq = B4_hz / 8.0          
            
        # Octave 2
        case 'C2':
            freq = C4_hz / 4.0
        case 'C#2':
            freq = Csh4_hz / 4.0
        case 'Db2':
            freq = Csh4_hz / 4.0           
        case 'D2':
            freq = D4_hz / 4.0
        case 'D#2':
            freq = Dsh4_hz / 4.0
        case 'Eb2':
            freq = Dsh4_hz / 4.0          
        case 'E2':
            freq = E4_hz / 4.0
        case 'F2':
            freq = F4_hz / 4.0
        case 'F#2':
            freq = Fsh4_hz / 4.0
        case 'Gb2':
            freq = Fsh4_hz / 4.0
        case 'G2':
            freq = G4_hz / 4.0
        case 'G#2':
            freq = Gsh4_hz / 4.0
        case 'Ab2':
            freq = Gsh4_hz / 4.0       
        case 'A2':
            freq = A4_hz / 4.0
        case 'A#2':
            freq = Ash4_hz / 4.0
        case 'Bb2':
            freq = Ash4_hz / 4.0       
        case 'B2':
            freq = B4_hz / 4.0
    
        # Octave 3
        case 'C3':
            freq = C4_hz / 2.0
        case 'C#3':
            freq = Csh4_hz / 2.0
        case 'Db3':
            freq = Csh4_hz / 2.0           
        case 'D3':
            freq = D4_hz / 2.0
        case 'D#3':
            freq = Dsh4_hz / 2.0
        case 'Eb3':
            freq = Dsh4_hz / 2.0         
        case 'E3':
            freq = E4_hz / 2.0
        case 'F3':
            freq = F4_hz / 2.0
        case 'F#3':
            freq = Fsh4_hz / 2.0
        case 'Gb3':
            freq = Fsh4_hz / 2.0
        case 'G3':
            freq = G4_hz / 2.0   # This sounds slightly sharp. 
        case 'G#3':
            freq = Gsh4_hz / 2.0
        case 'Ab3':
            freq = Gsh4_hz / 2.0         
        case 'A3':
            freq = A4_hz / 2.0
        case 'A#3':
            freq = Ash4_hz / 2.0
        case 'Bb3':
            freq = Ash4_hz / 2.0          
        case 'B3':
            freq = B4_hz / 2.0
            
        # Octave 4
        case 'C4':
            freq = C4_hz
        case 'C#4':
            freq = Csh4_hz
        case 'Db4':
            freq = Csh4_hz           
        case 'D4':
            freq = D4_hz
        case 'D#4':
            freq = Dsh4_hz
        case 'Eb4':
            freq = Dsh4_hz           
        case 'E4':
            freq = E4_hz
        case 'F4':
            freq = F4_hz
        case 'F#4':
            freq = Fsh4_hz
        case 'Gb4':
            freq = Fsh4_hz
        case 'G4':
            freq = G4_hz
        case 'G#4':
            freq = Gsh4_hz
        case 'Ab4':
            freq = Gsh4_hz           
        case 'A4':
            freq = A4_hz
        case 'A#4':
            freq = Ash4_hz
        case 'Bb4':
            freq = Ash4_hz             
        case 'B4':
            freq = B4_hz          
            
        # Octave 5
        case 'C5':
            freq = C4_hz * 2.0
        case 'C#5':
            freq = Csh4_hz * 2.0
        case 'Db5':
            freq = Csh4_hz * 2.0          
        case 'D5':
            freq = D4_hz * 2.0
        case 'D#5':
            freq = Dsh4_hz * 2.0
        case 'Eb5':
            freq = Dsh4_hz * 2.0        
        case 'E5':
            freq = E4_hz * 2.0
        case 'F5':
            freq = F4_hz * 2.0
        case 'F#5':
            freq = Fsh4_hz * 2.0
        case 'Gb5':
            freq = Fsh4_hz * 2.0
        case 'G5':
            freq = G4_hz * 2.0
        case 'G#5':
            freq = Gsh4_hz * 2.0
        case 'Ab5':
            freq = Gsh4_hz * 2.0           
        case 'A5':
            freq = A4_hz * 2.0
        case 'A#5':
            freq = Ash4_hz * 2.0
        case 'Bb5':
            freq = Ash4_hz * 2.0            
        case 'B5':
            freq = B4_hz * 2.0
               
        # Octave 6
        case 'C6':
            freq = C4_hz * 4.0
        case 'C#6':
            freq = Csh4_hz * 4.0
        case 'Db6':
            freq = Csh4_hz * 4.0         
        case 'D6':
            freq = D4_hz * 4.0
        case 'D#6':
            freq = Dsh4_hz * 4.0
        case 'Eb6':
            freq = Dsh4_hz * 4.0          
        case 'E6':
            freq = E4_hz * 4.0
        case 'F6':
            freq = F4_hz * 4.0
        case 'F#6':
            freq = Fsh4_hz * 4.0
        case 'Gb6':
            freq = Fsh4_hz * 4.0
        case 'G6':
            freq = G4_hz * 4.0
        case 'G#6':
            freq = Gsh4_hz * 4.0
        case 'Ab6':
            freq = Gsh4_hz * 4.0        
        case 'A6':
            freq = A4_hz * 4.0
        case 'A#6':
            freq = Ash4_hz * 4.0
        case 'Bb6':
            freq = Ash4_hz * 4.0            
        case 'B6':
            freq = B4_hz * 4.0          
            
        # Octave 7
        case 'C7':
            freq = C4_hz * 8.0
        case 'C#7':
            freq = Csh4_hz * 8.0
        case 'Db7':
            freq = Csh4_hz * 8.0       
        case 'D7':
            freq = D4_hz * 8.0
        case 'D#7':
            freq = Dsh4_hz * 8.0
        case 'Eb7':
            freq = Dsh4_hz * 8.0            
        case 'E7':
            freq = E4_hz * 8.0
        case 'F7':
            freq = F4_hz * 8.0
        case 'F#7':
            freq = Fsh4_hz * 8.0
        case 'Gb7':
            freq = Fsh4_hz * 8.0
        case 'G7':
            freq = G4_hz * 8.0
        case 'G#7':
            freq = Gsh4_hz * 8.0
        case 'Ab7':
            freq = Gsh4_hz * 8.0           
        case 'A7':
            freq = A4_hz * 8.0
        case 'A#7':
            freq = Ash4_hz * 8.0
        case 'Bb7':
            freq = Ash4_hz * 8.0         
        case 'B7':
            freq = B4_hz * 8.0
            
        # Octave 8
        case 'C8':
            freq = C4_hz * 16.0

    return freq            
            
# Function for playing a musical note of a particular pitch and duration.    
def play_note(note_name, duration):
    # Get the frequency.
    freq = note_to_frequency(note_name)
    
    match note_name:
        # Octave 0 
        case 'G0':
            play_tone(freq, duration, volume=0.8)
        case 'G#0':
            play_tone(freq, duration, volume=0.8)
        case 'Ab0':
            play_tone(freq, duration, volume=0.8)    
        case 'A0':
            play_tone(freq, duration, volume=0.8)
        case 'A#1':
            play_tone(freq, duration, volume=0.8)
        case 'Bb0':
            play_tone(freq, duration, volume=0.8)             
        case 'B0':
            play_tone(freq, duration, volume=0.8)              

        # Octave 1            
        case 'C1':
            play_tone(freq, duration, volume=0.8)
        case 'C#1':
            play_tone(freq, duration, volume=0.8)
        case 'Db1':
            play_tone(freq, duration, volume=0.8)            
        case 'D1':
            play_tone(freq, duration, volume=0.8)
        case 'D#1':
            play_tone(freq, duration, volume=0.8)
        case 'Eb1':
            play_tone(freq, duration, volume=0.8)             
        case 'E1':
            play_tone(freq, duration, volume=0.8)
        case 'F1':
            play_tone(freq, duration, volume=0.8)
        case 'F#1':
            play_tone(freq, duration, volume=0.7)
        case 'Gb1':
            play_tone(freq, duration, volume=0.7)
        case 'G1':
            play_tone(freq, duration, volume=0.7)
        case 'G#1':
            play_tone(freq, duration, volume=0.7)
        case 'Ab1':
            play_tone(freq, duration, volume=0.7)            
        case 'A1':
            play_tone(freq, duration, volume=0.7)
        case 'A#1':
            play_tone(freq, duration, volume=0.7)
        case 'Bb1':
            play_tone(freq, duration, volume=0.7)             
        case 'B1':
            play_tone(freq, duration, volume=0.7)            
            
        # Octave 2
        case 'C2':
            play_tone(freq, duration)
        case 'C#2':
            play_tone(freq, duration)
        case 'Db2':
            play_tone(freq, duration)            
        case 'D2':
            play_tone(freq, duration)
        case 'D#2':
            play_tone(freq, duration)
        case 'Eb2':
            play_tone(freq, duration)             
        case 'E2':
            play_tone(freq, duration)
        case 'F2':
            play_tone(freq, duration)
        case 'F#2':
            play_tone(freq, duration)
        case 'Gb2':
            play_tone(freq, duration)
        case 'G2':
            play_tone(freq, duration)
        case 'G#2':
            play_tone(freq, duration)
        case 'Ab2':
            play_tone(freq, duration)            
        case 'A2':
            play_tone(freq, duration)
        case 'A#2':
            play_tone(freq, duration)
        case 'Bb2':
            play_tone(freq, duration)             
        case 'B2':
            play_tone(freq, duration)
    
        # Octave 3
        case 'C3':
            play_tone(freq, duration)
        case 'C#3':
            play_tone(freq, duration)
        case 'Db3':
            play_tone(freq, duration)            
        case 'D3':
            play_tone(freq, duration)
        case 'D#3':
            play_tone(freq, duration)
        case 'Eb3':
            play_tone(freq, duration)             
        case 'E3':
            play_tone(freq, duration)
        case 'F3':
            play_tone(freq, duration)
        case 'F#3':
            play_tone(freq, duration)
        case 'Gb3':
            play_tone(freq, duration)
        case 'G3':
            play_tone(freq, duration)   # This sounds slightly sharp. 
        case 'G#3':
            play_tone(freq, duration)
        case 'Ab3':
            play_tone(freq, duration)            
        case 'A3':
            play_tone(freq, duration)
        case 'A#3':
            play_tone(freq, duration)
        case 'Bb3':
            play_tone(freq, duration)             
        case 'B3':
            play_tone(freq, duration)
            
        # Octave 4
        case 'C4':
            play_tone(freq, duration)
        case 'C#4':
            play_tone(freq, duration)
        case 'Db4':
            play_tone(freq, duration)            
        case 'D4':
            play_tone(freq, duration)
        case 'D#4':
            play_tone(freq, duration)
        case 'Eb4':
            play_tone(freq, duration)             
        case 'E4':
            play_tone(freq, duration)
        case 'F4':
            play_tone(freq, duration)
        case 'F#4':
            play_tone(freq, duration)
        case 'Gb4':
            play_tone(freq, duration)
        case 'G4':
            play_tone(freq, duration)
        case 'G#4':
            play_tone(freq, duration)
        case 'Ab4':
            play_tone(freq, duration)            
        case 'A4':
            play_tone(freq, duration)
        case 'A#4':
            play_tone(freq, duration)
        case 'Bb4':
            play_tone(freq, duration)             
        case 'B4':
            play_tone(freq, duration)            
            
        # Octave 5
        case 'C5':
            play_tone(freq, duration, volume=0.2)
        case 'C#5':
            play_tone(freq, duration, volume=0.2)
        case 'Db5':
            play_tone(freq, duration, volume=0.2)            
        case 'D5':
            play_tone(freq, duration, volume=0.2)
        case 'D#5':
            play_tone(freq, duration, volume=0.2)
        case 'Eb5':
            play_tone(freq, duration, volume=0.2)             
        case 'E5':
            play_tone(freq, duration, volume=0.2)
        case 'F5':
            play_tone(freq, duration, volume=0.2)
        case 'F#5':
            play_tone(freq, duration, volume=0.2)
        case 'Gb5':
            play_tone(freq, duration, volume=0.2)
        case 'G5':
            play_tone(freq, duration, volume=0.2)
        case 'G#5':
            play_tone(freq, duration, volume=0.2)
        case 'Ab5':
            play_tone(freq, duration, volume=0.2)            
        case 'A5':
            play_tone(freq, duration, volume=0.2)
        case 'A#5':
            play_tone(freq, duration, volume=0.2)
        case 'Bb5':
            play_tone(freq, duration, volume=0.2)             
        case 'B5':
            play_tone(freq, duration, volume=0.2)
               
        # Octave 6
        case 'C6':
            play_tone(freq, duration, volume=0.2)
        case 'C#6':
            play_tone(freq, duration, volume=0.2)
        case 'Db6':
            play_tone(freq, duration, volume=0.2)            
        case 'D6':
            play_tone(freq, duration, volume=0.2)
        case 'D#6':
            play_tone(freq, duration, volume=0.2)
        case 'Eb6':
            play_tone(freq, duration, volume=0.2)             
        case 'E6':
            play_tone(freq, duration, volume=0.2)
        case 'F6':
            play_tone(freq, duration, volume=0.2)
        case 'F#6':
            play_tone(freq, duration, volume=0.2)
        case 'Gb6':
            play_tone(freq, duration, volume=0.2)
        case 'G6':
            play_tone(freq, duration, volume=0.2)
        case 'G#6':
            play_tone(freq, duration, volume=0.2)
        case 'Ab6':
            play_tone(freq, duration, volume=0.2)            
        case 'A6':
            play_tone(freq, duration, volume=0.2)
        case 'A#6':
            play_tone(freq, duration, volume=0.2)
        case 'Bb6':
            play_tone(freq, duration, volume=0.2)             
        case 'B6':
            play_tone(freq, duration, volume=0.2)            
            
        # Octave 7
        case 'C7':
            play_tone(freq, duration, volume=0.1)
        case 'C#7':
            play_tone(freq, duration, volume=0.1)
        case 'Db7':
            play_tone(freq, duration, volume=0.1)            
        case 'D7':
            play_tone(freq, duration, volume=0.1)
        case 'D#7':
            play_tone(freq, duration, volume=0.1)
        case 'Eb7':
            play_tone(freq, duration, volume=0.1)             
        case 'E7':
            play_tone(freq, duration, volume=0.1)
        case 'F7':
            play_tone(freq, duration, volume=0.1)
        case 'F#7':
            play_tone(freq, duration, volume=0.1)
        case 'Gb7':
            play_tone(freq, duration, volume=0.1)
        case 'G7':
            play_tone(freq, duration, volume=0.1)
        case 'G#7':
            play_tone(freq, duration, volume=0.1)
        case 'Ab7':
            play_tone(freq, duration, volume=0.1)            
        case 'A7':
            play_tone(freq, duration, volume=0.1)
        case 'A#7':
            play_tone(freq, duration, volume=0.1)
        case 'Bb7':
            play_tone(freq, duration, volume=0.1)             
        case 'B7':
            play_tone(freq, duration, volume=0.1) 
            
        # Octave 8
        case 'C8':
            play_tone(freq, duration, volume=0.1) 
            
# Function for playing two musical notes of a particular pitches for a duration.    
def play_two_notes(note_name, note_name2, duration):
    # Get the frequencies.
    freq = note_to_frequency(note_name)  
    freq2 = note_to_frequency(note_name2)
    
    # Play the notes.
    play_two_tones(freq, freq2, duration) 
    
# Function for playing three musical notes of a particular pitches for a duration.    
def play_three_notes(note_name, note_name2, note_name3, duration):
    # Get the frequencies.
    freq = note_to_frequency(note_name)  
    freq2 = note_to_frequency(note_name2)
    freq3 = note_to_frequency(note_name3)
    
    # Play the notes.
    play_three_tones(freq, freq2, freq3, duration) 
    
# Function for playing four musical notes of a particular pitches for a duration.    
def play_four_notes(note_name, note_name2, note_name3, note_name4, duration):
    # Get the frequencies.
    freq = note_to_frequency(note_name)  
    freq2 = note_to_frequency(note_name2)
    freq3 = note_to_frequency(note_name3)
    freq4 = note_to_frequency(note_name4)
    
    # Play the notes.
    play_four_tones(freq, freq2, freq3, freq4, duration) 
    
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
    
if __name__ == '__main__':
    do_pretests = False
    
    if do_pretests:
        # Test C4 + G4 (perfect 5th at C)
        print('C4 + G4')
        play_two_notes('C4', 'G4', 2.0)
        
        # Test C4 + Eb4 + G4 (C minor triad)
        print('C4 minor triad')
        play_three_notes('C4', 'Eb4', 'G4', 2.0)
        
        # Test C4 + Eb4 + Gb A (C diminished 7th chord)
        print('C4 diminished 7th chord')
        play_four_notes('C4', 'Eb4', 'Gb4', 'A4', 2.0)
        
        # Test octave 4, descending
        print('Testing the 4 octave...')
        test_octave(4, 1.0, show_notes=True, ascending=False, chromatic=False)

    # Start it so that we do the pitch.
    another_pitch = True    
    
    # While we want to do another pitch...
    while another_pitch:    
        # Give prompt to go to next card (or q for quit).
        prompt = input('Play what pitch (e.g. \'E3\', q to quit)? ')
        if prompt != 'q':
            another_pitch = True
            play_note(prompt, 1.0)
        else:
            another_pitch = False