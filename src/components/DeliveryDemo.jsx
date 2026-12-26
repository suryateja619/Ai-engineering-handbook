import React, {useId, useState} from 'react';

const DATA = [1, 2, 3, 4, 5].map(distance => ({distance, minutes: 10 + 5 * distance}));
const STAGES = [
  {label: 'Initial', base: 2, rate: 2},
  {label: 'Stage 1', base: 5, rate: 3},
  {label: 'Stage 2', base: 8, rate: 4},
  {label: 'Trained', base: 10, rate: 5},
];
const predict = (base, rate, distance) => base + rate * distance;

function DeliveryPlot({base, rate}) {
  const x = miles => 44 + 59 * miles;
  const y = minutes => 175 - 3.8 * minutes;
  return <svg className="delivery-plot" viewBox="0 0 365 220" role="img"
    aria-label={`Historical deliveries from 1 to 5 miles are 15, 20, 25, 30, and 35 minutes. The current model is ${base} plus ${rate} minutes per mile.`}>
    {[0, 10, 20, 30, 40].map(minutes =>
      <g key={minutes}>
        <line className="delivery-grid" x1={x(0)} y1={y(minutes)} x2={x(5)} y2={y(minutes)}/>
        <text x="35" y={y(minutes)+4} textAnchor="end">{minutes}</text>
      </g>
    )}
    {[0, 1, 2, 3, 4, 5].map(miles =>
      <text key={miles} x={x(miles)} y="192" textAnchor="middle">{miles}</text>
    )}
    <path className="delivery-axis" d={`M ${x(0)} ${y(40)} V ${y(0)} H ${x(5)}`}/>
    <text className="delivery-axis-title" x="44" y="15">Time (minutes)</text>
    <text className="delivery-axis-title" x="191" y="211" textAnchor="middle">Distance (miles)</text>
    <line className="delivery-model-line" x1={x(0)} y1={y(base)} x2={x(5)} y2={y(predict(base, rate, 5))}/>
    {DATA.map(({distance, minutes}) =>
      <circle key={distance} className="delivery-point" cx={x(distance)} cy={y(minutes)} r="4.5"/>
    )}
  </svg>;
}

/** Illustrative checkpoints demonstrate parameter adjustment, not a real training trace. */
export function DeliveryTrainingDemo() {
  const id = useId();
  const [stage, setStage] = useState(0);
  const {base, rate} = STAGES[stage];
  const fiveMilePrediction = predict(base, rate, 5);
  const averageError = DATA.reduce((total, row) => total + Math.abs(row.minutes - predict(base, rate, row.distance)), 0) / DATA.length;

  return <section className="learning-lab delivery-lab" aria-labelledby={id}>
    <h3 id={id}>Explore training</h3>
    <p>Choose a training stage. Watch the model parameters change and the prediction line approach the historical data.</p>
    <div className="delivery-stages" role="group" aria-label="Training stage">
      {STAGES.map(({label}, i) =>
        <button type="button" key={label} className="delivery-stage" aria-pressed={i === stage}
          onClick={() => setStage(i)}>{label}</button>
      )}
    </div>
    <div className="delivery-stats" aria-live="polite">
      <div><span>Base time</span><strong>{base} min</strong></div>
      <div><span>Time per mile</span><strong>{rate} min</strong></div>
    </div>
    <DeliveryPlot base={base} rate={rate}/>
    <div className="delivery-legend">
      <span><i className="delivery-legend-dot" aria-hidden="true"/> Actual deliveries</span>
      <span><i className="delivery-legend-line" aria-hidden="true"/> Model prediction</span>
    </div>
    <div className="delivery-results" aria-live="polite">
      <div><span>Predicted time for 5 miles</span><strong>{fiveMilePrediction} min</strong></div>
      <div><span>Actual delivery time</span><strong>35 min</strong></div>
      <div><span>Absolute error for 5 miles</span><strong>{Math.abs(35 - fiveMilePrediction)} min</strong></div>
      <div><span>Mean absolute error (all five examples)</span><strong>{averageError} min</strong></div>
    </div>
    <p className="lab-caption">The stages are hand-picked examples of improving weights, not measurements of an actual optimizer. The final line fits this deliberately simple dataset exactly.</p>
  </section>;
}

/** Use fixed learned parameters to predict for a new input. */
export function DeliveryInferenceDemo() {
  const id = useId();
  const [distance, setDistance] = useState(6);
  const {base, rate} = STAGES[STAGES.length - 1];
  return <section className="learning-lab delivery-lab" aria-labelledby={id}>
    <h3 id={id}>Explore inference</h3>
    <p>The trained parameters are fixed. Change the input distance to generate a new prediction.</p>
    <div className="delivery-range-label">
      <label htmlFor={id+'-distance'}>Delivery distance</label>
      <strong>{distance} miles</strong>
    </div>
    <input className="delivery-range" id={id+'-distance'} type="range" min="1" max="10" step="1"
      value={distance} onChange={e => setDistance(Number(e.target.value))}/>
    <div className="delivery-range-label"><small>1 mile</small><small>10 miles</small></div>
    <div className="delivery-output" aria-live="polite">
      <span>Base time + distance × time per mile</span>
      <strong>{base} + ({distance} × {rate})</strong>
      <span>Predicted delivery time</span>
      <strong className="delivery-output-value">{predict(base, rate, distance)} minutes</strong>
      <span>Parameters unchanged: 10 min, 5 min/mile</span>
    </div>
    <p className="lab-caption">The slider changes the input, not the weights. This is inference, even for new distances outside the five training examples. Real-world delivery times may not follow this simple relationship.</p>
  </section>;
}
