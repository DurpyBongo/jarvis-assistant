# =============================================================================
# JARVIS ASSISTANT - PHASE 1: Local AI Core
# =============================================================================
import ollama
import sys

MODEL_NAME = "gemma3:4b"

SYSTEM_PROMPT = """
You are Jarvis, a highly intelligent and slightly witty personal AI assistant.
You were built by a student developer as a local, privacy-first AI system.
Your responses are concise, helpful, and occasionally clever - never verbose.
You do not have access to the internet. All your knowledge is baked in.
When you do not know something, say so honestly rather than guessing.
Keep responses to 2-4 sentences unless asked for more detail.
"""

conversation_history = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    }
]


def chat_with_jarvis(user_message):
    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=conversation_history
        )
    except Exception as error:
        print(f"\n[ERROR] Could not reach Ollama: {error}")
        print("[HINT] Make sure Ollama is running in the background.")
        return "I am sorry, I could not connect to my brain right now."

    ai_reply = response['message']['content']

    conversation_history.append({
        "role": "assistant",
        "content": ai_reply
    })

    return ai_reply


if __name__ == "__main__":

    print("\n" + "="*60)
    print("  JARVIS ASSISTANT - Phase 1 Online")
    print("  Model:", MODEL_NAME)
    print("  Type your message and press Enter.")
    print("  Type 'quit' to shut down.")
    print("="*60 + "\n")

    print("Jarvis: Initialising systems...\n")
    greeting = chat_with_jarvis("Introduce yourself in one sentence.")
    print(f"Jarvis: {greeting}\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except KeyboardInterrupt:
            print("\n\nJarvis: Keyboard interrupt. Shutting down.")
            sys.exit(0)

        if not user_input:
            print("Jarvis: I did not catch that.\n")
            continue

        if user_input.lower() in ["quit", "exit", "goodbye", "bye"]:
            print("\nJarvis: Shutting down all systems. Goodbye.")
            sys.exit(0)

        response = chat_with_jarvis(user_input)
        print(f"\nJarvis: {response}\n")