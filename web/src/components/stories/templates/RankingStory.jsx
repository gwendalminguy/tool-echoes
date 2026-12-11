import { forwardRef } from "react";

import BaseStory from "./BaseStory";

const RankingStory = forwardRef(function RankingStory({ year, title, items }, ref) {
  return (
    <BaseStory ref={ref} year={year}>
      <h2 className="story-heading">{title}</h2>

      <ol className="story-ranking-list">
        {items.map((item, index) => (
          <li key={index} className="story-ranking-item">
            <span className="story-ranking-number">{index + 1}</span>
            <div className="story-ranking-text">
              <div className="story-ranking-primary">{item.primary}</div>
              <div className="story-ranking-secondary">{item.secondary}</div>
            </div>
          </li>
        ))}
      </ol>
    </BaseStory>
  );
});

export default RankingStory;
