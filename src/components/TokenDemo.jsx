import React,{useState,useId} from 'react';

const examples = [
  {prompt:'The capital of France is', tokens:[[' Paris',96],[' Lyon',2],[' Rome',1],[' other',1]]},
  {prompt:'The developer fixed the', tokens:[[' bug',52],[' issue',25],[' code',15],[' other',8]]},
  {prompt:'I would like a cup of', tokens:[[' coffee',46],[' tea',38],[' water',12],[' other',4]]},
];
export default function TokenDemo(){
  const [entry,setEntry]=useState(0);
  const id=useId();
  const example=examples[entry];
  return <section className="learning-lab" aria-labelledby={id}>
    <h3 id={id}>Explore next-token prediction</h3>
    <fieldset className="prompt-options">
      <legend>Choose a prompt</legend>
      {examples.map((item,i)=><label key={item.prompt}>
        <input type="radio" name={id+'-prompt'} checked={entry===i} onChange={()=>setEntry(i)}/>
        <span>{item.prompt} …</span>
      </label>)}
    </fieldset>
    <p><strong>Context:</strong> {example.prompt}</p>
    {example.tokens.map(([token,pct])=><div key={token} className="prob-row">
      <span>{token.trim()}</span>
      <div className="prob-track" aria-hidden="true"><div className="prob-fill" style={{width:pct+'%'}}/></div>
      <span>{pct}%</span>
    </div>)}
    <p className="lab-caption">Illustrative probabilities, not measured from a real model.</p>
  </section>;
}
