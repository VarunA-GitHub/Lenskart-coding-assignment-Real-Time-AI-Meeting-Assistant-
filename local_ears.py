import torch
from transformers import AutoModelForSpeechSeq2Seq, AutoProcessor, pipeline

class LocalEars:
    def __init__(self, model_path="models/openai/whisper-large-v3"):
        print(f"Loading Whisper from {model_path}...")
        
        # Detect hardware (GPU is faster, CPU is compatible)
        device = "cuda:0" if torch.cuda.is_available() else "cpu"
        torch_dtype = torch.float16 if torch.cuda.is_available() else torch.float32

        # Load the model directly from your local folder
        self.model = AutoModelForSpeechSeq2Seq.from_pretrained(
            model_path, 
            torch_dtype=torch_dtype, 
            low_cpu_mem_usage=True, 
            use_safetensors=True
        )
        self.model.to(device)

        self.processor = AutoProcessor.from_pretrained(model_path)

        # Create the pipeline
        self.pipe = pipeline(
            "automatic-speech-recognition",
            model=self.model,
            tokenizer=self.processor.tokenizer,
            feature_extractor=self.processor.feature_extractor,
            max_new_tokens=128,
            chunk_length_s=30,
            batch_size=16,
            return_timestamps=True,
            torch_dtype=torch_dtype,
            device=device,
        )
        print("✅ Local Ears (Whisper) Loaded Successfully.")

    def transcribe(self, audio_path):
        """
        Takes a path to a .wav or .mp3 file and returns text.
        """
        print(f"Listening to {audio_path}...")
        result = self.pipe(audio_path)
        return result["text"]

# Verification block (only runs if you run this file directly)
if __name__ == "__main__":
    ears = LocalEars()
    print("Ears are ready to listen.")
