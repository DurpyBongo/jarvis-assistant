# =============================================================================
# JARVIS ASSISTANT - PHASE 3: Hands-Free Voice Input
# =============================================================================
import sys
import time
import speech_recognition as sr

sys.path.insert(0, 'phases')
from phase1_core import chat_with_jarvis, MODEL_NAME
from phase2_voice import initialise_voice_engine, speak

# Phrases that trigger a clean shutdown
# Using a list means ANY of these will work, solving the cutoff problem
SHUTDOWN_PHRASES = [
    "goodbye jarvis",
    "goodbye jar",      # catches cutoff of "jarvis"
    "goodbye ja",       # catches heavier cutoff
    "shutdown jarvis",
    "shut down",
    "exit jarvis",
    "turn off",
]

LISTEN_TIMEOUT = 7          # Increased from 5 - more time to start speaking
PHRASE_TIME_LIMIT = 20      # Increased from 15 - longer sentences won't cut off
CALIBRATION_DURATION = 1.5


def initialise_microphone():
    recogniser = sr.Recognizer()
    recogniser.energy_threshold = 300
    recogniser.dynamic_energy_threshold = True
    
    # THIS IS THE KEY FIX FOR PROBLEM 2
    # pause_threshold = how many seconds of silence means you stopped talking
    # Default was 0.8 - way too short, cuts off the end of sentences
    # 1.2 gives you a natural pause without feeling sluggish
    recogniser.pause_threshold = 1.2
    
    # non_speaking_duration: how much silence to keep before a phrase
    # Increasing this helps capture the full beginning of what you say
    recogniser.non_speaking_duration = 0.8
    
    microphone = sr.Microphone()
    return recogniser, microphone


def calibrate_for_noise(recogniser, microphone):
    print("[MIC] Calibrating for ambient noise...")
    print(f"[MIC] Please stay quiet for {CALIBRATION_DURATION} seconds...\n")
    with microphone as source:
        recogniser.adjust_for_ambient_noise(source, duration=CALIBRATION_DURATION)
    print(f"[MIC] Calibration complete.")
    print(f"[MIC] Energy threshold set to: {recogniser.energy_threshold:.0f}")
    print("[MIC] Jarvis is now listening. Speak clearly.\n")


def is_shutdown_command(text):
    """
    Checks if the transcribed text contains any shutdown phrase.
    
    Using a function for this makes the logic easy to read and extend.
    .lower() makes it case-insensitive so "Goodbye Jarvis" works too.
    
    Parameters:
        text (str): The transcribed speech to check.
    
    Returns:
        bool: True if a shutdown phrase was detected, False otherwise.
    """
    text_lower = text.lower()
    for phrase in SHUTDOWN_PHRASES:
        if phrase in text_lower:
            return True
    return False


def listen_for_speech(recogniser, microphone):
    """
    Captures one phrase from microphone and converts to text.
    
    Returns:
        str or None: Transcribed text, or None if nothing understood.
    """
    with microphone as source:
        print("Listening... (speak now)")
        try:
            audio = recogniser.listen(
                source,
                timeout=LISTEN_TIMEOUT,
                phrase_time_limit=PHRASE_TIME_LIMIT
            )
        except sr.WaitTimeoutError:
            print("(No speech detected - still listening...)\n")
            return None

    print("Transcribing...")
    try:
        text = recogniser.recognize_google(audio, language="en-US")
        print(f"[HEARD] {text}\n")
        return text
    except sr.UnknownValueError:
        print("(Could not understand audio - please speak clearly)\n")
        return None
    except sr.RequestError as error:
        print(f"[ERROR] Speech recognition unavailable: {error}")
        return None


# =============================================================================
# MAIN PROGRAM
# =============================================================================
if __name__ == "__main__":

    print("\n" + "="*60)
    print("  JARVIS ASSISTANT - Phase 3 Online")
    print("  Model:", MODEL_NAME)
    print("  Voice: ENABLED")
    print("  Microphone: ENABLED")
    print("  Say 'goodbye Jarvis' to shut down.")
    print("="*60 + "\n")

    print("[BOOT] Initialising voice engine...")
    voice_id = initialise_voice_engine(verbose=False)

    print("[BOOT] Initialising microphone...")
    recogniser, microphone = initialise_microphone()

    calibrate_for_noise(recogniser, microphone)

    startup_message = (
        "Jarvis online. Voice systems active. "
        "I am listening. How can I assist you?"
    )
    print(f"Jarvis: {startup_message}\n")
    speak(voice_id, startup_message)

    while True:
        try:
            user_speech = listen_for_speech(recogniser, microphone)

            if user_speech is None:
                continue

            # --- SHUTDOWN CHECK ---
            # Runs BEFORE sending to AI so we never accidentally
            # process a goodbye as a regular question
            if is_shutdown_command(user_speech):
                farewell = "Understood. Shutting down all systems. Goodbye, Ethan."
                print(f"Jarvis: {farewell}")
                speak(voice_id, farewell)
                time.sleep(1)
                sys.exit(0)

            print("Jarvis: Thinking...\n")
            response = chat_with_jarvis(user_speech)

            print(f"Jarvis: {response}\n")
            speak(voice_id, response)

            # Gap so Jarvis doesn't hear his own voice as input
            time.sleep(1.0)

        except KeyboardInterrupt:
            farewell = "Keyboard interrupt detected. Shutting down. Goodbye."
            print(f"\nJarvis: {farewell}")
            speak(voice_id, farewell)
            sys.exit(0)

        except Exception as error:
            print(f"[ERROR] Unexpected error: {error}")
            print("[INFO] Recovering and continuing...\n")
            time.sleep(1)
            continue

# =============================================================================
# END OF PHASE 3
# Fixes applied:
#   [x] pause_threshold increased 0.8 -> 1.2 (stops cutting off sentences)
#   [x] PHRASE_TIME_LIMIT increased 15 -> 20 (longer sentences supported)
#   [x] LISTEN_TIMEOUT increased 5 -> 7 (mo