import { forwardRef } from "react";
import { useTranslation } from "react-i18next";

import BaseStory from "./BaseStory";
import { useFitText } from "../utils/useFitText";

const IntroStory = forwardRef(function IntroStory({ year, totalDuration, totalCount }, ref) {
  const { t, i18n } = useTranslation();

  const minutes = totalDuration.toLocaleString(i18n.language);
  const numberRef = useFitText(minutes);

  return (
    <BaseStory ref={ref} year={year}>
      <div className="story-intro-body">
        <div ref={numberRef} className="story-intro-number">
          {minutes}
        </div>
        <div className="story-intro-unit">{t("stories.templates.intro.minutes", { count: totalDuration })}</div>
        <div className="story-intro-detail">
          {t("general.plays", { count: totalCount })}
        </div>
      </div>
    </BaseStory>
  );
});

export default IntroStory;
