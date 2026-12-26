import React,{useState,useId} from 'react';

export default function Quiz({questions}){
  const id=useId();
  const [answers,setAnswers]=useState({});
  const [submitted,setSubmitted]=useState(false);
  const total=questions.filter((q,i)=>answers[i]===q.correct).length;
  return <section className="learning-lab" aria-labelledby={id}>
    <h3 id={id}>Knowledge check</h3>
    <p>Choose one answer per question, then check your understanding. After checking, change any answer to revise your score.</p>
    {questions.map((q,i)=><fieldset key={q.question} className="quiz-question">
      <legend>{i+1}. {q.question}</legend>
      <div className="quiz-options">
        {q.options.map((option,j)=><label key={option}>
          <input type="radio" name={id+'-'+i} checked={answers[i]===j} onChange={()=>setAnswers(a=>({...a,[i]:j}))}/>
          <span>{option}</span>
        </label>)}
        {submitted&&<p className="quiz-feedback" aria-live="polite">{answers[i]===q.correct?'Correct.':'Not quite.'} {q.explanation}</p>}
      </div>
    </fieldset>)}
    <div className="quiz-actions">
      {submitted?<><span role="status"><strong>Score: {total}/{questions.length}</strong></span><button className="button button--secondary" onClick={()=>{setAnswers({});setSubmitted(false);}}>Reset all</button></>:<button className="button button--primary" disabled={Object.keys(answers).length!==questions.length} onClick={()=>setSubmitted(true)}>Check answers</button>}
    </div>
    <p className="lab-caption">Answers stay in this page session; no data is sent to a server.</p>
  </section>;
}
