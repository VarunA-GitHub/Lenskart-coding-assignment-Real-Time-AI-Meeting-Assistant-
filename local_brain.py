from llama_cpp import Llama
import os

class LocalBrain:
    def __init__(self, model_path="models/mistral-7b-instruct-v0.2.Q4_K_M.gguf"):
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model not found at {model_path}")
            
        print(f"Loading Mistral from {model_path}...")
        
        # n_ctx=2048 allows it to remember the last ~1500 words of conversation
        self.llm = Llama(
            model_path=model_path,
            n_ctx=2048, 
            verbose=False 
        )
        print("✅ Local Brain (Mistral) Loaded Successfully.")

    def generate_response(self, prompt, system_prompt="You are a helpful meeting assistant."):
        """
        Generates a response from the local LLM.
        """
        # Format for Mistral Instruct
        full_prompt = f"<s>[INST] {system_prompt} {prompt} [/INST]"
        
        output = self.llm(
            full_prompt, 
            max_tokens=256, # Limit response length
            stop=["</s>"], 
            echo=False
        )
        return output['choices'][0]['text'].strip()

# Verification block
if __name__ == "__main__":
    brain = LocalBrain()
    print(brain.generate_response("Say hello to the user."))
