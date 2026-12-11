import { useRef, useState } from "react";

// Carousel "Scroll Snap"
function StoriesCarousel({ stories, refs, onDownload, busy }) {
  const scrollerRef = useRef(null);
  const [current, setCurrent] = useState(0);

  const lastIndex = stories.length - 1;

  const goTo = (index) => {
    const scroller = scrollerRef.current;
    if (!scroller) return;

    scroller.scrollTo({ left: index * scroller.clientWidth, behavior: "smooth" });
  };

  const handleScroll = (event) => {
    const { scrollLeft, clientWidth } = event.currentTarget;
    setCurrent(Math.round(scrollLeft / clientWidth));
  };

  const handleKeyDown = (event) => {
    if (event.key === "ArrowLeft" && current > 0) {
      event.preventDefault();
      goTo(current - 1);
    }

    if (event.key === "ArrowRight" && current < lastIndex) {
      event.preventDefault();
      goTo(current + 1);
    }
  };

  return (
    <div className="flex flex-col items-center gap-5">
      <div
        ref={scrollerRef}
        onScroll={handleScroll}
        onKeyDown={handleKeyDown}
        tabIndex={0}
        aria-label="Stories"
        className="carousel w-full"
      >
        {stories.map((story, index) => (
          <div key={story.id} className="carousel-item w-full justify-center">
            {/* Preview 75 % */}
            <div className="w-[270px] h-[480px] overflow-hidden rounded-xl">
              <div className="w-[360px] h-[640px] scale-75 origin-top-left">
                {story.render((element) => {
                  refs.current[index] = element;
                })}
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Navigation */}
      <div className="flex items-center justify-evenly gap-5 text-sm">
        <button
          disabled={current === 0}
          onClick={() => goTo(current - 1)}
          className={`px-2 cursor-pointer ${current === 0 && "text-gray-400"}`}
          aria-label="Previous Story"
        >
          ←
        </button>

        <div className="flex gap-5">
          {stories.map((story, index) => (
            <button
              key={story.id}
              onClick={() => goTo(index)}
              aria-label={`Story ${index + 1}`}
              className={`w-3 h-3 rounded-full transition-all duration-300 cursor-pointer ${
                index === current ? "bg-primary" : "bg-primary/20"
              }`}
            />
          ))}
        </div>

        <button
          disabled={current === lastIndex}
          onClick={() => goTo(current + 1)}
          className={`px-2 cursor-pointer ${current === lastIndex && "text-gray-400"}`}
          aria-label="Next Story"
        >
          →
        </button>
      </div>

      <button className="btn border border-base-300 rounded-md mb-5" onClick={() => onDownload(current)} disabled={busy}>
        Download
      </button>
    </div>
  );
}

export default StoriesCarousel;
