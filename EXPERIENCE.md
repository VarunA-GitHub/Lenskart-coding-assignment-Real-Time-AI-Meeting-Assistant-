# My Experience in Developing an Offline Meeting Assistant

The execution of this project was very engaging. I initially targeted integrating the LiveKit Cloud API and the Groq API, which, under the circumstances, I regarded as the simplest approach. The reason for this is because this pathway is quick, efficient, and reduces irrelevant computational noise on the workstation.

However, I later decided to put in place the system entirely offline.

This motivation is derived from the problem statement that highlighted issues to be dealt with like handling partial data and optimization for latency. Further, it made one realize that local processing would afford comprehensive control over the whole data pipeline.

The processing of data requested in the task involves personal data and thus requires special consideration of privacy concerns. Using third-party services should be avoided whenever possible.

The most problematic part was setting up the environment. The libraries torch and numpy seemed to be incompatible, showing a “DLL load failed” error. This required deleting and rebuilding the virtual environment and reinstalling dependencies at compatible versions. The weight downloading of Whisper Large v3 was particularly slower since the model is quite large.

The configuration of "The Brain" with llama-cpp-python went rather smoothly once dependencies were resolved. It is quite astonishing that a 7B-parameter model can work with reasonable efficiency on conventional, consumer-grade hardware. The corresponding limitation is that such a model does not possess the breadth of knowledge characteristic of GPT-4; however, for tasks like summarizing text transcripts, it approaches near-optimal performance when compared to alternatives like Mistral.

With an extra day available, I would apportion it to satisfy the following priorities:
1.  **Diarization**: The output presented here is essentially a continuous textual artifact. It is important to determine who said what in the meeting discourse.
2.  **Streaming**: Currently, all processing is done in one pass over the entire file. This would be a significant amount of computational work to implement streaming. Streaming would be a challenging technical task that would require delving deep into the model capabilities and not just using API calls.
