

\# Day 3 – Open and Closed Models: Groq, Ollama and LangChain



\*\*Date:\*\* 23 December 2026



\## 1. What I Learned



\### Open-weight vs Closed models



\- \*\*Open-weight models:\*\* Models such as Llama, Gemma and Mistral make their trained weights available. They can often be downloaded and run locally, depending on their licence and hardware requirements.

\- \*\*Closed models:\*\* Models such as GPT, Gemini and Claude are generally accessed through provider APIs. Their model weights are not publicly available.



\### Groq vs Ollama



\- \*\*Groq:\*\* Runs models in the cloud and provides fast API-based inference.

\- \*\*Ollama:\*\* Allows models to run locally on my computer.

\- Local models offer more control over where prompts and data are processed.

\- Cloud models reduce local hardware requirements but depend on internet connectivity and provider usage limits.



\### LangChain ecosystem



\- `langchain-core`: Provides the core abstractions and interfaces.

\- `langchain`: Provides higher-level application components.

\- `langchain-groq`: Connects LangChain with Groq models.

\- `langchain-ollama`: Connects LangChain with locally running Ollama models.

\- `LangGraph`: Helps build stateful, multi-step AI agent workflows.

\- `LangSmith`: Helps trace, evaluate and monitor LLM applications.



\## 2. Model Comparison Experiment



I tested three models using the same three prompts.



\### Models tested



1\. Large Groq – GPT-OSS 120B

2\. Small Groq – GPT-OSS 20B

3\. Local Ollama – Llama 3.2



\### Prompts used



1\. What is generative AI? Explain in simple words.

2\. Explain the difference between AI and machine learning in three points.

3\. Give three practical examples of AI agents in education.



\### Results



| Model | Average response time | Quality score |

|---|---:|---:|

| Groq GPT-OSS 120B | 1.38 seconds | 4/5 |

| Groq GPT-OSS 20B | 1.16 seconds | 4/5 |

| Ollama Llama 3.2 | 25.23 seconds | 3/5 |



\*Quality scores are my subjective evaluation of the answers.\*



\### Observations



\- Small Groq was the fastest in my experiment.

\- Large Groq provided detailed and well-structured answers.

\- Both Groq models received a quality score of 4/5.

\- Local Ollama worked successfully but took longer on my computer.

\- The Ollama model received a quality score of 3/5.



\## 3. Switching Models Using LangChain



I updated `studybuddy/llm.py` to support both Groq and Ollama.



I used the `LLM\_PROVIDER` environment variable in `.env`:



\- `LLM\_PROVIDER=groq`

\- `LLM\_PROVIDER=ollama`



I successfully tested StudyBuddy with both providers.



This demonstrated that I can switch between cloud and local models without changing the rest of the StudyBuddy application.



\## 4. My StudyBuddy Model Selection



\*\*Selected model: Groq GPT-OSS 20B\*\*



Reason:



\- It achieved a quality score of 4/5.

\- It had the fastest average response time in my experiment.

\- It provides a good balance between response quality and speed.



The large Groq model remains an alternative when more detailed responses are needed.



\## 5. Key Takeaway



Today I learned how open-weight and closed models differ, explored Groq and Ollama, and understood how the LangChain ecosystem makes it easier to switch between LLM providers.



Most importantly, I successfully connected StudyBuddy to both a cloud LLM and a local LLM using a single configurable function.



