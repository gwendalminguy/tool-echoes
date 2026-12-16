import { forwardRef } from "react";

import BaseStory from "./BaseStory";
import { formatNumber } from "../utils/formatNumber";
import { useFitText } from "../utils/useFitText";

const IntroStory = forwardRef(function IntroStory({ year, totalDuration, totalCount }, ref) {
  const minutes = formatNumber(totalDuration);
  const numberRef = useFitText(minutes);

  return (
    <BaseStory ref={ref} year={year}>
      <div className="story-intro-body">
        <div ref={numberRef} className="story-intro-number">
          {minutes}
        </div>
        <div className="story-intro-unit">minutes of music</div>
        <div className="story-intro-detail">
          {formatNumber(totalCount)} plays
        </div>
      </div>
    </BaseStory>
  );
});

export default IntroStory;
