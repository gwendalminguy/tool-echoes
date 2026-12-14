import { useRef, useState } from "react";
import { Share2, Download } from "lucide-react";

import { useStatistics } from "../context/StatisticsContext";

import StoriesCarousel from "./stories/StoriesCarousel";
import StoriesSettings from "./stories/StoriesSettings";
import IntroStory from "./stories/templates/IntroStory";
import RankingStory from "./stories/templates/RankingStory";
import { exportStory, exportAllStories } from "./stories/utils/exportStory";
import { formatNumber } from "./stories/utils/formatNumber";

const TOP_SIZE = 5;

function StoriesDisplay() {
  const { statistics, year } = useStatistics();

  const dialogRef = useRef(null);
  const storyRefs = useRef([]);

  const [busy, setBusy] = useState(false);
  const [sessionKey, setSessionKey] = useState(0);
  const [current, setCurrent] = useState(0);

const openDialog = () => {
  setSessionKey((key) => key + 1);
  setCurrent(0);

  dialogRef.current?.showModal();
};

  const stories = statistics
    ? [
        {
          id: "intro",
          render: (ref) => (
            <IntroStory
              ref={ref}
              year={year}
              totalDuration={statistics.summary?.durations?.total_duration ?? 0}
              uniqueTitles={statistics.summary?.items?.total_unique_titles ?? 0}
              uniqueArtists={statistics.summary?.items?.total_unique_artists ?? 0}
            />
          ),
        },
        {
          id: "top-artists",
          render: (ref) => (
            <RankingStory
              ref={ref}
              year={year}
              title="Top Artists"
              items={Object.values(statistics.top?.artists ?? [])
                .slice(0, TOP_SIZE)
                .map((item) => ({
                  primary: item.artist,
                  secondary: `${formatNumber(item.duration)} minutes`,
                }))}
            />
          ),
        },
        {
          id: "top-titles",
          render: (ref) => (
            <RankingStory
              ref={ref}
              year={year}
              title="Top Titles"
              items={Object.values(statistics.top?.titles ?? [])
                .slice(0, TOP_SIZE)
                .map((item) => ({
                  primary: item.title,
                  secondary: `${item.artist} (${formatNumber(item.times)} plays)`,
                }))}
            />
          ),
        },
        {
          id: "top-albums",
          render: (ref) => (
            <RankingStory
              ref={ref}
              year={year}
              title="Top Albums"
              items={Object.values(statistics.top?.albums ?? [])
                .slice(0, TOP_SIZE)
                .map((item) => ({
                  primary: item.album,
                  secondary: `${item.artist} (${formatNumber(item.duration)} minutes)`,
                }))}
            />
          ),
        },
        {
          id: "top-genres",
          render: (ref) => (
            <RankingStory
              ref={ref}
              year={year}
              title="Top Genres"
              items={Object.values(statistics.top?.genres ?? [])
                .slice(0, TOP_SIZE)
                .map((item) => ({
                  primary: item.genre,
                  secondary: `${formatNumber(item.duration)} minutes`,
                }))}
            />
          ),
        },
      ]
    : [];

  const download = async (index) => {
    const node = storyRefs.current[index];
    if (!node) return;

    try {
      await exportStory(node, `echoes-${year}-${stories[index].id}`);
    } catch (error) {
      console.error("Story export failed:", error);
    }
  };

  const downloadAll = async () => {
    setBusy(true);

    try {
      const items = stories.map((story, index) => ({
        node: storyRefs.current[index],
        name: `${String(index + 1).padStart(2, "0")}-${story.id}`,
      }));

      await exportAllStories(items, `echoes-${year}-stories`);
    } catch (error) {
      console.error("Stories export failed:", error);
    } finally {
      setBusy(false);
    }
  };

  return (
    <>
      <button
        className="btn border border-base-300 rounded-md py-4"
        onClick={openDialog}
        disabled={!statistics}
        aria-label="Open stories"
      >
        <Share2 size={20} className="text-primary" />
      </button>

      {/* Modal */}
      <dialog ref={dialogRef} className="modal">
        <div className="modal-box w-11/12 max-w-xl flex flex-col justify-between">
          <div className="flex justify-between mb-5 pb-3 border-b border-base-content/10">
            <h3 className="text-lg font-semibold">Stories {year}</h3>
            <form method="dialog">
              <button className="btn btn-sm btn-circle border border-base-300 absolute right-5 top-5" aria-label="Close">
                ✕
              </button>
            </form>
          </div>

          {/* Stories Carousel */}
          {sessionKey > 0 && (
              <div className="flex flex-col sm:flex-row gap-6 items-center sm:items-stretch justify-center">
                <div className="w-full sm:flex-1 min-w-0">
                  <StoriesCarousel
                    key={sessionKey}
                    stories={stories}
                    refs={storyRefs}
                    current={current}
                    setCurrent={setCurrent}
                  />
                </div>

                <div className="flex flex-col gap-6 w-full sm:w-56">
                  <StoriesSettings />

                  <div className="flex gap-2 sm:mt-auto">
                    <button
                      className="btn btn-sm border border-base-300 flex-1 rounded-md"
                      onClick={() => download(current)}
                      disabled={busy}
                      aria-label="Download this story"
                    >
                      <Download size={16} /> Story
                    </button>
                    <button
                      className="btn btn-sm btn-primary flex-1 rounded-md"
                      onClick={downloadAll}
                      disabled={busy}
                      aria-label="Download all stories"
                    >
                      <Download size={16} /> All
                    </button>
                  </div>
                </div>
              </div>
            )}
        </div>

        <form method="dialog" className="modal-backdrop">
          <button>close</button>
        </form>
      </dialog>
    </>
  );
}

export default StoriesDisplay;
