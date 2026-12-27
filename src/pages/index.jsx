import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';

const parts = [
  ['01','LLM foundations','AI, language models, tokens, attention and inference','/docs/foundations/intro'],
  ['02','LLM applications','Prompts, structured outputs, tool calling and streaming','/docs/applications/messages'],
  ['03','Context & knowledge','Embeddings, retrieval, RAG and memory','/docs/context/vector-search'],
  ['04','Model Context Protocol','Hosts, servers, tools, transports and security','/docs/mcp/why-mcp'],
  ['05','AI agents','Execution loops, planning, state and orchestration','/docs/agents/execution-loop'],
  ['06','Agentic platforms','Runtime, evaluation, governance and observability','/docs/platform/runtime'],
];

export default function Home() {
  return (
    <Layout title="AI Engineering Handbook" description="A practical, illustrated guide to AI engineering.">
      <main className="academy-home">
        <section className="academy-hero">
          <div className="academy-inner hero-grid">
            <div>
              <div className="eyebrow">AI ENGINEERING HANDBOOK</div>
              <h1>Understand AI.<br/>Engineer agents.</h1>
              <p className="hero-lede">A guided learning path from your first language model to reliable, production-grade agentic systems. Built for experienced software engineers who are new to AI.</p>
              <div className="hero-actions">
                <Link className="button button--primary button--lg" to="/docs/foundations/intro">Start lesson 1 →</Link>
                <Link className="button button--secondary button--outline button--lg" to="/docs/roadmap">Explore curriculum</Link>
              </div>
              <p className="hero-meta">30 available lessons · Code · diagrams & exercises</p>
            </div>
            <div className="hero-diagram" aria-label="Learning path from a language model to grounded applications, agents and reliable platforms">
              <div className="diagram-label">THE LEARNING PATH</div>
              <div className="diagram-node"><span>01</span><div><strong>Language models</strong><small>Understand how generation works</small></div></div>
              <div className="diagram-line"/>
              <div className="diagram-node"><span>02</span><div><strong>Context & tools</strong><small>Connect models to real information</small></div></div>
              <div className="diagram-line"/>
              <div className="diagram-node active"><span>03</span><div><strong>AI agents</strong><small>Coordinate multi-step work</small></div></div>
              <div className="diagram-line"/>
              <div className="diagram-node"><span>04</span><div><strong>Production platforms</strong><small>Make execution safe and reliable</small></div></div>
            </div>
          </div>
        </section>
        <section className="academy-inner course-section">
          <div className="section-heading"><div><h2>Your curriculum</h2><p>Six phases, with each concept building on the last.</p></div><Link to="/docs/roadmap">Full roadmap →</Link></div>
          <div className="course-grid">
            {parts.map(([number,title,description,href], i) => (
              <article className="course-card" key={number}>
                <div className="course-top"><span className="course-number">Part {number}</span><span className="course-status available">5 of 5 lessons ready</span></div>
                <h3>{title}</h3><p>{description}</p>
                <Link className="course-link" to={href}>Read first lesson →</Link>
              </article>
            ))}
          </div>
          <div className="reading-note"><strong>How to study</strong><p>Read the concept, explore its diagram, run the example, and try the knowledge check. Revisit the glossary whenever a term is unfamiliar.</p></div>
        </section>
      </main>
    </Layout>
  );
}
