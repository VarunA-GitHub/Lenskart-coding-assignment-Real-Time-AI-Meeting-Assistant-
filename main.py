import sys
import os
import argparse
from local_ears import LocalEars
from local_brain import LocalBrain

def main():
    parser = argparse.ArgumentParser(description="Offline Meeting Assistant")
    parser.add_argument("audio_file", help="Path to the audio file to process (wav, mp3, m4a, etc.)")
    args = parser.parse_args()

    audio_path = args.audio_file

    if not os.path.exists(audio_path):
        print(f"❌ Error: File not found at {audio_path}")
        return

    print("==========================================")
    print("      OFFLINE MEETING ASSISTANT")
    print("==========================================")
    
    # 1. Initialize
    try:
        print("\n[Init] Loading Models...")
        ears = LocalEars()
        brain = LocalBrain()
    except Exception as e:
        print(f"❌ Initialization Failed: {e}")
        return

    # 2. Transcribe
    print("\n[Step 1] Listening to Meeting (Transcribing)...")
    try:
        transcript = ears.transcribe(audio_path)
        print(f"\n📝 Transcript:\n{'-'*20}\n{transcript}\n{'-'*20}")
    except Exception as e:
        print(f"❌ Transcription Failed: {e}")
        return

    # 3. Interactive Intelligence
    print("\n[Step 2] Meeting Intelligence Ready.")
    print("You can now ask questions about the meeting. Type 'summary' for a summary or 'exit' to quit.")
    
    while True:
        try:
            user_input = input("\n> ")
            if user_input.lower() in ["exit", "quit", "q"]:
                print("Goodbye!")
                break
            
            if not user_input.strip():
                continue

            # Construct prompt based on request
            if user_input.lower() == "summary":
                prompt = f"Please provide a concise summary of the following meeting transcript:\n\n{transcript}"
            else:
                prompt = f"Based on the following meeting transcript, answer this question: {user_input}\n\nTranscript:\n{transcript}"

            print("Thinking...")
            response = brain.generate_response(prompt)
            print(f"\n🤖 Agent:\n{response}")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"❌ Error during generation: {e}")


if __name__ == "__main__":
    main()
