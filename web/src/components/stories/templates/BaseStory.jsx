import { forwardRef } from "react";
import "@fontsource-variable/bricolage-grotesque";

import "../Stories.css";

// Shared Story Frame (360 x 640 - 9:16)
const BaseStory = forwardRef(function Story({ year, children }, ref) {
  return (
    <div ref={ref} className="story">
      <div className="story-content">
        <span className="story-brand">Echoes {year}</span>
        {children}
      </div>
    </div>
  );
});

export default BaseStory;
