import React, {useEffect, useRef, useState} from 'react';
import Mermaid from '@theme-original/Mermaid';

export default function ReadableMermaid(props) {
  const ref = useRef(null);
  const [scrollable, setScrollable] = useState(false);

  useEffect(() => {
    const region = ref.current;
    const update = () => {
      const svg = region.querySelector('svg');
      const naturalWidth = svg?.viewBox?.baseVal?.width;
      if (!naturalWidth) return;
      // Do not shrink the diagram's labels indefinitely on narrow screens.
      svg.style.width = `min(100%, ${Math.ceil(naturalWidth)}px)`;
      svg.style.minWidth = `${Math.ceil(naturalWidth * 0.85)}px`;
      svg.style.height = 'auto';
      setScrollable(region.scrollWidth > region.clientWidth + 2);
    };
    const mutations = new MutationObserver(update);
    mutations.observe(region, {childList: true, subtree: true});
    const resize = new ResizeObserver(update);
    resize.observe(region);
    update();
    return () => { mutations.disconnect(); resize.disconnect(); };
  }, []);

  return <div className="readable-diagram">
    {scrollable && <p className="scroll-hint">Scroll diagram horizontally ⇆</p>}
    <div ref={ref} className="diagram-scroll" role="region"
         aria-label="Architecture diagram" tabIndex={scrollable ? 0 : undefined}>
      <Mermaid {...props}/>
    </div>
  </div>;
}
