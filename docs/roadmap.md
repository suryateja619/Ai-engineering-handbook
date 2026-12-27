---
title: Learning roadmap
description: A thirty-lesson curriculum from LLM basics to production agentic platforms.
---

# Learning roadmap

Start as an AI beginner and use your existing software engineering knowledge to build toward production agentic platforms. Lesson 1 takes approximately 30 minutes. Later lessons take approximately 10–15 minutes to read, plus their exercises; the capstone and optional provider setup take longer.

**Available: all 30 lessons.** Read in order or revisit the topics relevant to your work. A fictional support assistant connects the applied examples; no real customer records or paid API access are required for the offline labs.

## Part I — LLM foundations

1. [Understanding AI and LLMs](./foundations/01-intro.mdx)
2. [Tokens, tokenization and context windows](./foundations/02-tokens.mdx)
3. [Transformers and attention](./foundations/03-transformers.mdx)
4. [Embeddings and representations](./foundations/04-embeddings.mdx)
5. [Training, fine-tuning, inference and hallucinations](./foundations/05-training.mdx)

After this part, revisit the quizzes and explain the architecture in your own words.

## Part II — LLM applications

6. [Messages, prompts and instruction hierarchy](./applications/06-messages.mdx)
7. [Sampling, temperature and structured outputs](./applications/07-structured-outputs.mdx)
8. [Function calling and tool execution](./applications/08-function-calling.mdx)
9. [Streaming, caching, latency and cost](./applications/09-streaming-cost.mdx)
10. [Build and evaluate a small LLM application](./applications/10-application-lab.mdx)

After this part, revisit the quizzes and explain the architecture in your own words.

## Part III — Context, knowledge and memory

11. [Semantic similarity and vector search](./context/11-vector-search.mdx)
12. [Retrieval-augmented generation (RAG)](./context/12-rag.mdx)
13. [Chunking, indexing and retrieval quality](./context/13-chunking.mdx)
14. [Context engineering and memory](./context/14-context-memory.mdx)
15. [Knowledge graphs and grounding evaluation](./context/15-knowledge-graphs.mdx)

After this part, revisit the quizzes and explain the architecture in your own words.

## Part IV — Model Context Protocol

16. [Why MCP exists and where it fits](./mcp/16-why-mcp.mdx)
17. [Hosts, clients and servers](./mcp/17-hosts-clients-servers.mdx)
18. [Tools, resources and prompts](./mcp/18-primitives.mdx)
19. [Transports, authorization and security](./mcp/19-transport-security.mdx)
20. [Build and inspect a minimal MCP server](./mcp/20-mcp-server-lab.mdx)

After this part, revisit the quizzes and explain the architecture in your own words.

## Part V — AI agents

21. [Workflows versus agents and the execution loop](./agents/21-execution-loop.mdx)
22. [Reasoning, planning and tool selection](./agents/22-planning.mdx)
23. [Agent state, memory and durable execution](./agents/23-durable-state.mdx)
24. [Multi-agent orchestration and agent-to-agent communication](./agents/24-multi-agent.mdx)
25. [Human approval, failure handling and bounded autonomy](./agents/25-bounded-autonomy.mdx)

After this part, revisit the quizzes and explain the architecture in your own words.

## Part VI — Agentic platform engineering

26. [Runtime, isolation and scaling](./platform/26-runtime.mdx)
27. [Agent identity, access and governance](./platform/27-identity-governance.mdx)
28. [Development lifecycle and evaluation gates](./platform/28-evaluation-gates.mdx)
29. [Tracing, observability, reliability and cost](./platform/29-observability.mdx)
30. [End-to-end reference architecture and capstone](./platform/30-capstone.mdx)

After this part, revisit the quizzes and explain the architecture in your own words.

## How to study

- Read the concepts and diagrams, then predict the lab result before running the code.
- Complete the scenario checks and revisit incorrect answers.
- Keep experiments in a local branch and never commit credentials.
- The capstone connects previous patterns; it is a teaching reference, not a production-ready service.
