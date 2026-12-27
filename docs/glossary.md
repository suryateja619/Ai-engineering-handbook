---
title: Glossary
---
# Glossary

Use this reference while reading the handbook. Links lead to the lessons that explain each concept.

## Token

A discrete unit in a model's input/output representation; often a piece of a word, punctuation or whitespace.

## Weights

Learned numerical parameters inside a model that influence its computations.

## Inference

Applying trained parameters to produce an output from new input.

## Agent

A system that uses a model to dynamically select actions toward a goal within defined boundaries. See [Lesson 21](./agents/21-execution-loop.mdx).

## Context window

Bounded model input/generation capacity. See [Lesson 2](./foundations/02-tokens.mdx).

## Embedding

A numerical vector representation of an item in a learned space. See [Lesson 4](./foundations/04-embeddings.mdx).

## Tool calling

A model proposes a structured call; the application validates, authorizes and executes it. See [Lesson 8](./applications/08-function-calling.mdx).

## RAG

Retrieval-augmented generation: supply selected external evidence to the model at inference time. See [Lesson 12](./context/12-rag.mdx).

## MCP

Model Context Protocol: a standard interface for connecting AI applications to capabilities and context. See [Lesson 16](./mcp/16-why-mcp.mdx).

## Durable state

Persisted run records and checkpoints that can be recovered after a worker fails. See [Lesson 23](./agents/23-durable-state.mdx).

## Idempotency

Repeated execution of the same intended operation does not duplicate the effect. See [Lesson 23](./agents/23-durable-state.mdx).

## Grounding

Connecting a claim to supporting, authorized evidence rather than fluent speculation. See [Lesson 15](./context/15-knowledge-graphs.mdx).

## Agent identity

The authenticated runtime/workload identity, distinct from the requester and delegated permissions. See [Lesson 27](./platform/27-identity-governance.mdx).

## Evaluation gate

An explicit pass/fail decision based on quality, safety and operational metrics. See [Lesson 28](./platform/28-evaluation-gates.mdx).

## Other terms

| Term | Meaning |
|---|---|
| AI | Broad field concerned with systems that perform tasks associated with intelligence. |
| Machine learning (ML) | Techniques that learn patterns or decision rules from data. |
| Neural network | A model built from layers of numerical transformations with learned parameters. |
| Deep learning | Machine learning based on multi-layer neural networks. |
| Generative AI | Models that generate new content, such as text, images or audio. |
| Large language model (LLM) | A large neural model trained to model language and related patterns. |
| Model | A learned or specified mathematical function that maps inputs to outputs. |
| Training dataset | Examples used to fit a model; in supervised learning these include expected outputs (labels). |
| Loss | A numerical measure of how far model predictions are from the desired outputs; training typically tries to minimize it. |
| Optimization | A method for selecting or updating parameters to improve a training objective, such as reducing loss. |
| Training | Adjusting model parameters to optimize training objectives. |
| Context | The information supplied to the model for the current computation. |
| Hallucination | A generated claim that is false or unsupported by the available evidence. |
| Attention | A learned mechanism that combines information from permitted context positions. See [Lesson 3](./foundations/03-transformers.mdx). |
| Logit | A raw model score for a candidate token before conversion to a probability. See [Lesson 3](./foundations/03-transformers.mdx). |
| KV cache | Stored attention keys and values reused while generating later tokens. See [Lesson 3](./foundations/03-transformers.mdx). |
| Entailment | Whether evidence logically supports a claim, beyond being about the same topic. See [Lesson 5](./foundations/05-training.mdx). |
| Prompt injection | Untrusted text that a model may follow as if it were an instruction. See [Lesson 6](./applications/06-messages.mdx). |
| Temperature | A decoding setting that sharpens or flattens the token distribution. See [Lesson 7](./applications/07-structured-outputs.mdx). |
| Top-p | Sampling from a smallest high-probability token set that reaches a cumulative probability threshold. See [Lesson 7](./applications/07-structured-outputs.mdx). |
| TTFT | Time to first token: the delay before streamed output begins. See [Lesson 9](./applications/09-streaming-cost.mdx). |
| ANN | Approximate nearest-neighbor search, which trades some recall for speed. See [Lesson 11](./context/11-vector-search.mdx). |
| Recall@k and precision@k | The share of relevant items found in the top k, and the share of the top k that is relevant. See [Lesson 11](./context/11-vector-search.mdx). |
| Chunking | Splitting documents into smaller searchable units. See [Lesson 13](./context/13-chunking.mdx). |
| MCP host, client and server | The AI application, its protocol connection, and the program exposing capabilities. See [Lesson 17](./mcp/17-hosts-clients-servers.mdx). |
| Lease and fencing | Time-limited ownership of work, and a check that rejects writes from an outdated owner. See [Lesson 23](./agents/23-durable-state.mdx). |
| A2A | Agent2Agent, a protocol for exchanging tasks and messages between independent agents. See [Lesson 24](./agents/24-multi-agent.mdx). |
| Control plane and data plane | Management of versions, policy and configuration, versus execution of runs. See [Lesson 26](./platform/26-runtime.mdx). |
| Canary | A limited release used to detect problems before full rollout. See [Lesson 28](./platform/28-evaluation-gates.mdx). |

[Return to the learning roadmap](./roadmap.md).
| Causal mask | Blocks attention to future positions so each token depends only on earlier ones. See [Lesson 3](./foundations/03-transformers.mdx). |
| Server-sent events (SSE) | A text format for sending a series of events over one HTTP response. See [Lesson 9](./applications/09-streaming-cost.mdx). |
| BM25 | A lexical ranking function that favors rare matching terms and adjusts for document length. See [Lesson 11](./context/11-vector-search.mdx). |
| HNSW and IVF | Two ANN index designs: a layered neighbor graph, and clusters of vectors. See [Lesson 11](./context/11-vector-search.mdx). |
| Reciprocal rank fusion (RRF) | Combines ranked lists using positions instead of raw scores. See [Lesson 11](./context/11-vector-search.mdx). |
| Elicitation | An MCP server asking the user for missing input through the client. See [Lesson 18](./mcp/18-primitives.mdx). |
| PKCE | An OAuth protection that makes a stolen authorization code unusable without a secret verifier. See [Lesson 19](./mcp/19-transport-security.mdx). |
| Token passthrough | Forwarding a token to a service it was not issued for; forbidden by MCP. See [Lesson 19](./mcp/19-transport-security.mdx). |
| Confused deputy | A trusted service tricked into using its own authority for someone else. See [Lesson 19](./mcp/19-transport-security.mdx). |
| Model gateway | A shared service that routes model calls and enforces limits, cost and fallback rules. See [Lesson 26](./platform/26-runtime.mdx). |
| MicroVM | A small virtual machine that gives each workload its own guest kernel. See [Lesson 26](./platform/26-runtime.mdx). |
| Token exchange | Swapping one token for a narrower one, for example so an agent can act for a user. See [Lesson 27](./platform/27-identity-governance.mdx). |
