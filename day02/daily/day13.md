# Day 13 – Building My First AI Agent in n8n



## Objective

Built StudyBuddy, a beginner-friendly AI study assistant using n8n and Groq.



## Workflow Components

\- Chat Trigger – receives user messages.

\- AI Agent – understands questions and selects tools.

\- Groq Chat Model – powers the AI Agent using `openai/gpt-oss-20b`.

\- Simple Memory – maintains conversation context.

\- Wikipedia Tool – retrieves background facts and dates.

\- Calculator Tool – performs mathematical calculations.



\## Simple Memory Configuration

\- Session ID: Connected Chat Trigger Node

\- Context Window Length: 5



## System Instructions

Configured StudyBuddy to:

\- Use Wikipedia for background facts and dates.

\- Use Calculator for arithmetic.

\- Give beginner-friendly explanations under 150 words.

\- End explanations with a check-your-understanding question.

\- Use conversation context for follow-up questions.

\- Be honest when a tool is unavailable.



## Testing Results



1\. \*\*Basic conversation:\*\* Asked about attention mechanisms. StudyBuddy provided a beginner-friendly explanation.

2\. \*\*Wikipedia Tool:\*\* Asked who introduced the Transformer paper and when. It returned the authors and the year 2017. Wikipedia execution succeeded.

3\. \*\*Calculator Tool:\*\* Asked for the number of cells in a 512 × 512 attention matrix. It returned 262,144. Calculator execution succeeded.

4\. \*\*Simple Memory:\*\* Asked what topic I had mentioned studying. After adjusting the System Message, StudyBuddy correctly remembered attention mechanisms.



All four tests passed.



## What I Learned

\- How an AI Agent differs from a fixed workflow.

\- How an AI Agent selects tools based on user questions.

\- How to connect Wikipedia and Calculator tools.

\- How Simple Memory maintains conversation context.

\- How to test and troubleshoot an AI Agent in n8n.



## Conclusion

Successfully built and tested StudyBuddy AI Agent in n8n using Groq, Wikipedia, Calculator and Simple Memory.



\*\*Project:\*\* 14 Days of AI Agents – Day 13

