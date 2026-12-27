export default {
  handbook: [
    'roadmap',
    {type: "category", label: "I · LLM foundations", collapsed: false, items: ['foundations/intro', 'foundations/tokens', 'foundations/transformers', 'foundations/embeddings', 'foundations/training']},
    {type: "category", label: "II · LLM applications", collapsed: true, items: ['applications/messages', 'applications/structured-outputs', 'applications/function-calling', 'applications/streaming-cost', 'applications/application-lab']},
    {type: "category", label: "III · Context, knowledge and memory", collapsed: true, items: ['context/vector-search', 'context/rag', 'context/chunking', 'context/context-memory', 'context/knowledge-graphs']},
    {type: "category", label: "IV · Model Context Protocol", collapsed: true, items: ['mcp/why-mcp', 'mcp/hosts-clients-servers', 'mcp/primitives', 'mcp/transport-security', 'mcp/mcp-server-lab']},
    {type: "category", label: "V · AI agents", collapsed: true, items: ['agents/execution-loop', 'agents/planning', 'agents/durable-state', 'agents/multi-agent', 'agents/bounded-autonomy']},
    {type: "category", label: "VI · Agentic platform engineering", collapsed: true, items: ['platform/runtime', 'platform/identity-governance', 'platform/evaluation-gates', 'platform/observability', 'platform/capstone']},
    'glossary',
  ],
};
