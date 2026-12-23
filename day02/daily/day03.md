\# Day 3 - Open and Closed Models: Groq, Ollama and LangChain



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



I tested three models using the same prompt.



\### Models tested



1\. Large Groq - GPT-OSS 120B

2\. Small Groq - GPT-OSS 20B

3\. Local Ollama - Llama 3.2



\### Prompt used



What is generative AI? Answer in one line.



\### Results



| Model | Response time | Quality score |

|---|---:|---:|

| Groq GPT-OSS 120B | 0.57 seconds | 4/5 |

| Groq GPT-OSS 20B | 0.71 seconds | 4/5 |

| Ollama Llama 3.2 | 9.97 seconds | 3/5 |



\*Quality scores are my subjective evaluation of the answers.\*



\### Observations



\- Large Groq was the fastest in this experiment.

\- Small Groq produced a clear and concise answer.

\- Both Groq models received a quality score of 4/5.

\- Local Ollama successfully generated an answer but took longer.

\- Ollama received a quality score of 3/5.



\## 3. Switching Models Using LangChain



I updated `studybuddy/llm.py` to support both Groq and Ollama.



I used the `LLM\_PROVIDER` environment variable in `.env`:



\- `LLM\_PROVIDER=groq`

\- `LLM\_PROVIDER=ollama`



I successfully tested StudyBuddy with both providers.



This demonstrated that I can switch between cloud and local models without changing the rest of the StudyBuddy application.



\## 4. My StudyBuddy Model Selection



\*\*Selected model: Groq GPT-OSS 120B\*\*



Reason:



\- It achieved a quality score of 4/5.

\- It was the fastest model in my latest experiment.

\- It generated a clear and informative answer.



The small Groq model remains a good alternative.



\## 5. Key Takeaway



Today I learned how open-weight and closed models differ, explored Groq and Ollama, and understood how the LangChain ecosystem makes it easier to switch between LLM providers.



Most importantly, I successfully connected StudyBuddy to both a cloud LLM and a local LLM using a single configurable function.

