import React, {useEffect, useRef, useState} from 'react';
import OriginalMDXComponents from '@theme-original/MDXComponents';

function ReadableTable(props) {
  const ref = useRef(null);
  const [scrollable, setScrollable] = useState(false);
  useEffect(() => {
    const region = ref.current;
    const update = () => setScrollable(region.scrollWidth > region.clientWidth + 2);
    const resize = new ResizeObserver(update);
    resize.observe(region);
    resize.observe(region.querySelector('table'));
    update();
    return () => resize.disconnect();
  }, []);
  return <div className="readable-table">
    {scrollable && <p className="scroll-hint">Scroll table horizontally ⇆</p>}
    <div ref={ref} className="table-scroll" role="region" aria-label="Reference table"
         tabIndex={scrollable ? 0 : undefined}>
      <table {...props}/>
    </div>
  </div>;
}

export default {...OriginalMDXComponents, table: ReadableTable};
