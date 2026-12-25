import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';

const parts = [
  ['01','LLM foundations','AI, language models, tokens, attention and inference','Start reading'],
  ['02','LLM applications','Prompts, structured outputs, tool calling and streaming','Planned'],
  ['03','Context & knowledge','Embeddings, retrieval, RAG and memory','Planned'],
  ['04','Model Context Protocol','Hosts, servers, tools, transports and security','Planned'],
  ['05','AI agents','Execution loops, planning, state and orchestration','Planned'],
  ['06','Agentic platforms','Runtime, evaluation, governance and observability','Planned'],
];

export default function Home() {
  return (
    <Layout title="Your learning handbook" description="A practical, illustrated guide to AI engineering.">
      <main className="academy-home">
        <section className="academy-hero">
          <div className="academy-inner hero-grid">
            <div>
              <div className="eyebrow">PERSONAL ENGINEERING HANDBOOK</div>
              <h1>Understand AI.<br/>Engineer agents.</h1>
              <p className="hero-lede">A guided learning path from your first language model to reliable, production-grade agentic systems. Built for experienced software engineers who are new to AI.</p>
              <div className="hero-actions">
                <Link className="button button--primary button--lg" to="/docs/foundations/intro">Start lesson 1 →</Link>
                <Link className="button button--secondary button--outline button--lg" to="/docs/roadmap">Explore curriculum</Link>
              </div>
              <p className="hero-meta">30 planned lessons · Python & Go · diagrams & exercises</p>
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
            {parts.map(([number,title,description,status], i) => (
              <article className="course-card" key={number}>
                <div className="course-top"><span className="course-number">Part {number}</span><span className={i===0?'course-status available':'course-status'}>{i===0?'1 of 5 lessons ready':status}</span></div>
                <h3>{title}</h3><p>{description}</p>
                {i===0 ? <Link className="course-link" to="/docs/foundations/intro">Read first lesson →</Link> : <span className="course-pending">5 planned lessons</span>}
              </article>
            ))}
          </div>
          <div className="reading-note"><strong>How to study</strong><p>Read the concept, explore its diagram, run the example, and try the knowledge check. Revisit the glossary whenever a term is unfamiliar.</p></div>
        </section>
      </main>
    </Layout>
  );
}
