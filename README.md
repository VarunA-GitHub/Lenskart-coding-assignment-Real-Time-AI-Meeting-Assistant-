# Offline AI Meeting Assistant

A secure, privacy-first AI meeting assistant that runs entirely on your local machine.

## High-Level Architecture

The system is built as a pipeline of two local models:

1.  **The Ears (Hearing)**: `Whisper Large v3` (via HuggingFace Transformers)
    -   Ingests raw audio (wav, mp3).
    -   Converts speech to text with high accuracy.
2.  **The Brain (Reasoning)**: `Mistral 7B Instruct` (via Llama.cpp)
    -   Ingests the transcript.
    -   Performs summarization and answers questions about the specific context of the meeting.

**Flow:**
`Audio File` -> `LocalEars.transcribe()` -> `Transcript` -> `LocalBrain.generate()` -> `Insights`

## Key Assumptions
-   **Hardware**: The user has enough RAM/VRAM to load Whisper Large (~3GB) and a 4-bit Quantized LLM (~4GB) simultaneously.
-   **Input**: The audio is provided as a file (post-processing workflow), though the architecture supports swapping the file reader for a microphone stream.
-   **Single Session**: The assistant handles one meeting at a time; memory resets between runs.

## Trade-offs

| Feature | Choice | Reason |
| :--- | :--- | :--- |
| **Model Hosting** | **Local (Offline)** | Prioritizes **Privacy** and **Security**. No data leaves the machine. Eliminates API costs. |
| **Inference Engine** | **Llama.cpp (GGUF)** | Optimizes for **RAM usage**. Allows running decent LLMs on consumer CPUs/GPUs without massive VRAM. |
| **Latency** | **Batch Processing** | For this prototype, accuracy was prioritized over streaming latency. Real-time streaming is possible but requires more complex threading. |

## Limitations & Future Improvements
1.  **No Speaker Diarization**: The transcript doesn't distinguish between speakers ("Speaker A", "Speaker B"). *Improvement: Integrate Pyannote.audio.*
2.  **Processing Time**: Whisper Large is slow on CPU. *Improvement: Use `distil-whisper` or run on CUDA.*
3.  **Context Window**: Mistral has a limit (usually 4k-8k tokens). Very long meetings might get truncated. *Improvement: Implement RAG (Retrieval Augmented Generation) for long contexts.*

## Setup & Usage

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Download Models**:
    Download the required models (Whisper Large v3 and Mistral 7B) from the following link and place them in the `models/` directory:
    [Download Models from Google Drive](https://drive.google.com/drive/folders/1Bxyk4ha5x0gOB4jdW09rTE86XMp8V2Ob?usp=sharing)
    
    Ensure the folder structure looks like this:
    - `models/openai/whisper-large-v3`
    - `models/mistral-7b-instruct-v0.2.Q4_K_M.gguf`

3.  **Run**:
    ```bash
    python main.py "path/to/meeting_recording.wav"
    ```
    - The assistant will transcribe the audio.
    - You can then ask questions interactively (e.g., "Summarize the key decisions").
