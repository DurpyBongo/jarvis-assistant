# =============================================================================
# JARVIS ASSISTANT - PHASE 2: Voice Synthesis
# =============================================================================
# What this file does:
#   - Imports the AI brain we built in Phase 1 (chat_with_jarvis function)
#   - Initialises an offline text-to-speech engine (pyttsx3)
#   - Wraps every AI response in a speak() function so Jarvis talks out loud
#   - Replaces the print-only loop with a print+speak loop
#
# What changed from Phase 1:
#   - Added speak() function
#   - Every Jarvis response now calls speak() in addition to print()
#   - Voice properties (rate, volume, voice gender) are configurable
#
# How to run:
#   python phases/phase2_voice.py
# =============================================================================

import sys
import pyttsx3  # Offline text-to-speech library - works with no internet

# --- IMPORTANT ---
# We import our Phase 1 brain directly instead of rewriting it.
# This is a core software engineering principle called DRY:
# "Don't Repeat Yourself." We built the AI logic once; now we reuse it.
# Python looks for phase1_core inside the phases/ folder automatically
# because both files live in the same directory.
sys.path.insert(0, 'phases')        # Tell Python to look in the phases folder
from phase1_core import chat_with_jarvis, MODEL_NAME  # Grab what we need


# =============================================================================
# SPEECH ENGINE SETUP
# =============================================================================

def initialise_voice_engine():
    """
    Creates and configures the text-to-speech engine.
    
    pyttsx3 works by talking directly to your operating system's
    built-in speech synthesiser:
      - Windows: uses SAPI5 (Microsoft Speech API)
      - Mac:     uses NSSpeechSynthesizer  
      - Linux:   uses eSpeak
    
    All of these are fully offline - no internet required.
    
    Returns:
        engine: A configured pyttsx3 engine object ready to speak.
    """
    
    # Initialise the engine - this wakes up your OS speech system
    engine = pyttsx3.init()
    
    # --- CONFIGURE SPEECH RATE ---
    # Default is around 200 words per minute which sounds robotic and rushed.
    # 165 is closer to natural human speech pace.
    # Lower number = slower speech. Try values between 140-180.
    engine.setProperty('rate', 165)
    
    # --- CONFIGURE VOLUME ---
    # Range is 0.0 (silent) to 1.0 (maximum volume)
    engine.setProperty('volume', 1.0)
    
    # --- CONFIGURE VOICE ---
    # Your system has multiple voices installed. We'll try to pick a 
    # deeper, more "Jarvis-like" voice automatically.
    voices = engine.getProperty('voices')
    
    # voices[0] is typically a male voice on Windows
    # voices[1] is typically a female voice on Windows
    # We'll print all available voices so you can see your options
    print("\n[VOICE SYSTEM] Available voices on your system:")
    for i, voice in enumerate(voices):
        # voice.name gives the human-readable name like "Microsoft David"
        print(f"  [{i}] {voice.name}")
    
    # Select voice index 0 by default (usually male on Windows = more Jarvis-like)
    # You can change this number after seeing what voices print above
    selected_voice_index = 0
    engine.setProperty('voice', voices[selected_voice_index].id)
    print(f"[VOICE SYSTEM] Selected: {voices[selected_voice_index].name}\n")
    
    return engine


# =============================================================================
# SPEAK FUNCTION
# =============================================================================

def speak(engine, text):
    """
    Converts a string of text into audible speech through your speakers.
    
    Parameters:
        engine: The pyttsx3 engine object created by initialise_voice_engine()
        text (str): The text to read aloud.
    
    How it works:
        engine.say()     - Queues the text for speaking (doesn't speak yet)
        engine.runAndWait() - Processes the queue and blocks until done speaking
    
    We use runAndWait() (blocking mode) so the program pauses while Jarvis
    speaks and doesn't accept new input until the sentence is finished.
    This feels more natural than having text scroll while audio plays.
    """
    
    # Safety check - don't try to speak empty strings
    if not text or not text.strip():
        return
    
    try:
        engine.say(text)        # Queue the text
        engine.runAndWait()     # Speak it and wait until finished
        
    except Exception as error:
        # If speech fails for any reason, we still want the program to work
        # It'll just print without speaking rather than crashing entirely
        print(f"[SPEECH ERROR] Could not speak: {error}")
        print("[SPEECH ERROR] Continuing in text-only mode.")


# =============================================================================
# MAIN PROGRAM
# =============================================================================

if __name__ == "__main__":

    # --- INITIALISE VOICE ---
    # Set up the speech engine before we start the conversation
    print("Initialising voice systems...")
    engine = initialise_voice_engine()
    
    # --- STARTUP BANNER ---
    print("\n" + "="*60)
    print("  JARVIS ASSISTANT - Phase 2 Online")
    print("  Model:", MODEL_NAME)
    print("  Voice: ENABLED")
    print("  Type your message and press Enter.")
    print("  Type 'quit' to shut down.")
    print("="*60 + "\n")

    # --- AUTO GREETING ---
    # This tests both the AI connection AND the voice system simultaneously
    print("Jarvis: Initialising systems...\n")
    greeting = chat_with_jarvis(
        "Introduce yourself in one sentence. Mention that you now have a voice."
    )
    
    # Print the response to screen AND speak it out loud
    print(f"Jarvis: {greeting}\n")
    speak(engine, greeting)     # <-- This is the new line vs Phase 1

    # --- CONVERSATION LOOP ---
    # Identical structure to Phase 1, but every response now calls speak()
    while True:
        
        try:
            user_input = input("You: ").strip()
        except KeyboardInterrupt:
            farewell = "Shutting down all systems. Goodbye, Ethan."
            print(f"\nJarvis: {farewell}")
            speak(engine, farewell)
            sys.exit(0)

        # Handle empty input
        if not user_input:
            print("Jarvis: I did not catch that.\n")
            continue

        # Handle shutdown commands
        if user_input.lower() in ["quit", "exit", "goodbye", "bye"]:
            farewell = "Understood. Shutting down all systems. Goodbye, Ethan."
            print(f"\nJarvis: {farewell}")
            speak(engine, farewell)     # Speak the goodbye before exiting
            sys.exit(0)

        # Get AI response
        response = chat_with_jarvis(user_input)
        
        # Print to screen first so you can read while it speaks
        print(f"\nJarvis: {response}\n")
        
        # Then speak it out loud
        speak(engine, response)

# =============================================================================
# END OF PHASE 2
# What we accomplished:
#   [x] Installed pyttsx3 offline text-to-speech engine
#   [x] Built initialise_voice_engine() with configurable rate/volume/voice
#   [x] Built speak() function with error handling
#   [x] Imported Phase 1 brain without rewriting any AI logic (DRY principle)
#   [x] Every response now prints AND speaks simultaneously
#
# Next: Phase 3 adds microphone input so you can speak TO Jarvis
#       instead of typing - making it truly hands-free
# =============================================================================