import { forwardRef } from "react";

import "../Stories.css";
import { useStoriesSettings } from "../../../context/StoriesSettingsContext";
import { FONTS } from "../options";

// Shared Story Frame (360 x 640 - 9:16)
const BaseStory = forwardRef(function BaseStory({ year, children }, ref) {
  const { design, color, font } = useStoriesSettings();

  return (
    <div
      ref={ref}
      className="story"
      data-design={design}
      data-color={color}
      style={{ "--story-font": FONTS[font].family }}
    >
      <div className="story-content">
        <span className="story-brand">Echoes {year}</span>
        {children}
      </div>
    </div>
  );
});

export default BaseStory;
