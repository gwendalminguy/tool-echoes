import { forwardRef } from "react";

import BaseStory from "./BaseStory";
import { formatNumber } from "../utils/formatNumber";

function numberFontSize(text) {
  if (text.length <= 5) return 112;
  if (text.length <= 6) return 94;
  if (text.length <= 7) return 78;
  return 60;
}

const IntroStory = forwardRef(function IntroStory({ year, totalDuration, uniqueTitles, uniqueArtists }, ref) {
  const minutes = formatNumber(totalDuration);

  return (
    <BaseStory ref={ref} year={year}>
      <div className="story-intro-body">
        <div className="story-intro-number" style={{ fontSize: numberFontSize(minutes) }}>
          {minutes}
        </div>
        <div className="story-intro-unit">minutes of music</div>
        <div className="story-intro-detail">
          {formatNumber(uniqueTitles)} different titles from {formatNumber(uniqueArtists)} artists
        </div>
      </div>
    </BaseStory>
  );
});

export default IntroStory;
