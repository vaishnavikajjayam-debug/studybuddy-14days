# Day 12 – Introduction to n8n



## Objective

Learn how to build and execute an AI workflow using n8n, a visual workflow automation platform.



## Workflow Created

I created a StudyBuddy AI summarization workflow using these nodes:



1\. \*\*Manual Trigger:\*\* Starts the workflow when I click Execute Workflow.

2\. \*\*HTTP Request:\*\* Fetches the Transformer architecture article from the Wikipedia REST API.

3\. \*\*Edit Fields:\*\* Extracts the article title and text using expressions.

4\. \*\*Basic LLM Chain:\*\* Sends the article content to a Groq chat model and generates three beginner-friendly bullet points.



## Expressions Used



\*\*Title:\*\*

`{{ $json.title }}`



\*\*Article extract:\*\*

`{{ $json.extract.slice(0, 800) }}`



## What I Learned



\- A trigger starts a workflow.

\- Nodes perform individual tasks and pass data to the next node.

\- JSON items carry structured data between nodes.

\- Expressions dynamically access and transform data.

\- An LLM node can use an AI model to generate summaries.



## Result



Successfully executed the StudyBuddy workflow using n8n Cloud, Wikipedia API, and a Groq chat model. The workflow generated three beginner-friendly bullet points about Transformer architecture.



## Conclusion



This task helped me understand how visual automation connects APIs, data processing, and large language models without writing the entire workflow in Python code.

