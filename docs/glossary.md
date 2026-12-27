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
| Tool calling | An application provides tools and a model requests one; trusted application code decides whether and how to execute it. |
| MCP | Model Context Protocol, a standard interface for connecting AI applications to tools and context. |
| RAG | Retrieval-augmented generation: retrieve relevant evidence and supply it to the model for generation. |

[Return to the learning roadmap](./roadmap.md).
