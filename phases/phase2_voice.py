# =============================================================================
# JARVIS ASSISTANT - PHASE 2: Voice Synthesis
# =============================================================================
import sys
import pyttsx3

sys.path.insert(0, 'phases')
from phase1_core import chat_with_jarvis, MODEL_NAME


def initialise_voice_engine(verbose=True):
    """
    Validates that pyttsx3 works and prints available voices.
    In Phase 3+, verbose=False skips the voice list printout.
    
    Returns:
        selected_voice_id (str): The voice ID to use for all speak() calls.
    """
    
    # Create a temporary engine just to read the voice list
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    
    if verbose:
        print("\n[VOICE SYSTEM] Available voices on your system:")
        for i, voice in enumerate(voices):
            print(f"  [{i}] {voice.name}")
    
    # Index 0 = Microsoft David (male) on Windows
    selected_voice_index = 0
    selected_voice_id = voices[selected_voice_index].id
    
    if verbose:
        print(f"[VOICE SYSTEM] Selected: {voices[selected_voice_index].name}\n")
    
    # Shut down the temporary engine cleanly
    engine.stop()
    
    # Return just the voice ID string, not the engine object
    # This way speak() creates a fresh engine every single call
    return selected_voice_id


def speak(voice_id, text):
    """
    Converts text to audible speech by creating a FRESH engine every call.
    
    This solves the Windows SAPI5 bug where pyttsx3 silently stops producing
    audio after the first runAndWait() call when reusing the same engine.
    
    By creating a new engine instance each time, we completely sidestep
    the reuse problem. The performance cost is negligible.
    
    Parameters:
        voice_id (str): The voice ID string returned by initialise_voice_engine()
        text (str): The text to read aloud.
    """
    
    if not text or not text.strip():
        return
    
    try:
        # Create a completely fresh engine instance for this speak call
        engine = pyttsx3.init()
        engine.setProperty('rate', 165)
        engine.setProperty('volume', 1.0)
        engine.setProperty('voice', voice_id)
        
        engine.say(text)
        engine.runAndWait()
        engine.stop()
        
    except Exception as error:
        print(f"[SPEECH ERROR] Could not speak: {error}")
        print("[SPEECH ERROR] Continuing in text-only mode.")


# =============================================================================
# MAIN PROGRAM
# =============================================================================
if __name__ == "__main__":

    print("Initialising voice systems...")
    voice_id = initialise_voice_engine(verbose=True)

    print("\n" + "="*60)
    print("  JARVIS ASSISTANT - Phase 2 Online")
    print("  Model:", MODEL_NAME)
    print("  Voice: ENABLED")
    print("  Type your message and press Enter.")
    print("  Type 'quit' to shut down.")
    print("="*60 + "\n")

    print("Jarvis: Initialising systems...\n")
    greeting = chat_with_jarvis(
        "Introduce yourself in one sentence. Mention that you now have a voice."
    )
    print(f"Jarvis: {greeting}\n")
    speak(voice_id, greeting)

    while True:
        try:
            user_input = input("You: ").strip()
        except KeyboardInterrupt:
            farewell = "Shutting down all systems. Goodbye, Ethan."
            print(f"\nJarvis: {farewell}")
            speak(voice_id, farewell)
            sys.exit(0)

        if not user_input:
            print("Jarvis: I did not catch that.\n")
            continue

        if user_input.lower() in ["quit", "exit", "goodbye", "bye"]:
            farewell = "Understood. Shutting down all systems. Goodbye, Ethan."
            print(f"\nJarvis: {farewell}")
            speak(voice_id, farewell)
            sys.exit(0)

        response = chat_with_jarvis(user_input)
        print(f"\nJarvis: {response}\n")
        speak(voice_id, response)

# =============================================================================
# END OF PHASE 2
# =============================================================================