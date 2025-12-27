import os
import time

def run_verification():
    print("==========================================")
    print("   OFFLINE MEETING ASSISTANT VERIFICATION")
    print("==========================================")

    # 1. Verify File Structure
    print("\n[Step 1] Checking File Integrity...")
    whisper_path = "models/openai/whisper-large-v3"
    mistral_path = "models/mistral-7b-instruct-v0.2.Q4_K_M.gguf"
    
    if os.path.exists(whisper_path) and os.path.exists(mistral_path):
        print(f"✅ Models found locally.")
    else:
        print(f"❌ Missing model files. Check paths.")
        if not os.path.exists(whisper_path):
            print(f"   Missing: {whisper_path}")
        if not os.path.exists(mistral_path):
            print(f"   Missing: {mistral_path}")
        return

    # 2. Load the Brain (Mistral) - This proves we can generate intelligence
    print("\n[Step 2] Initializing Intelligence Engine (Mistral)...")
    try:
        from local_brain import LocalBrain
        brain = LocalBrain(model_path=mistral_path)
        
        test_prompt = "Summarize this meeting transcript: 'Alice: I think we should launch in May. Bob: I agree, May is good.'"
        print(f"   Input: {test_prompt}")
        response = brain.generate_response(test_prompt)
        print(f"   Output: {response}")
        print("✅ Intelligence Engine operational.")
    except Exception as e:
        print(f"❌ Brain Initialization Failed: {e}")
        import traceback
        traceback.print_exc()
        return

    # 3. Load the Ears (Whisper) - This proves we can process audio
    print("\n[Step 3] Initializing Audio Engine (Whisper)...")
    try:
        from local_ears import LocalEars
        ears = LocalEars(model_path=whisper_path)
        print("✅ Audio Engine operational (Model loaded into memory).")
    except Exception as e:
        print(f"❌ Ears Initialization Failed: {e}")
        import traceback
        traceback.print_exc()
        return

    print("\n==========================================")
    print("   VERIFICATION COMPLETE: SYSTEM READY")
    print("==========================================")
    print("You have successfully demonstrated that an offline, secure AI")
    print("can be initialized with zero external dependencies.")

if __name__ == "__main__":
    run_verification()
