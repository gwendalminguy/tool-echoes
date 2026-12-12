import { useRef, useState } from "react";
import { Share2, Settings } from "lucide-react";

import { useStatistics } from "../context/StatisticsContext";

import StoriesCarousel from "./stories/StoriesCarousel";
import StoriesSettings from "./stories/StoriesSettings";
import IntroStory from "./stories/templates/IntroStory";
import RankingStory from "./stories/templates/RankingStory";
import { exportStory } from "./stories/utils/exportStory";
import { formatNumber } from "./stories/utils/formatNumber";

const TOP_SIZE = 5;

function StoriesDisplay() {
  const { statistics, year } = useStatistics();

  const dialogRef = useRef(null);
  const storyRefs = useRef([]);

  const [open, setOpen] = useState(false);
  const [busy, setBusy] = useState(false);
  const [sessionKey, setSessionKey] = useState(0);
  const [settingsMode, setSettingsMode] = useState(false);

const openDialog = () => {
  setSessionKey((key) => key + 1);
  setSettingsMode(() => false);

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
    for (let index = 0; index < stories.length; index++) {
      await download(index);
    }
    setBusy(false);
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
      <dialog ref={dialogRef} className="modal" onClose={() => setOpen(false)}>
        <div className="modal-box w-11/12 max-w-xl h-21/24 divide-y divide-base-content/10 flex flex-col justify-between">
          <div className="flex justify-between mb-5 pb-3">
            <h3 className="text-lg font-semibold">Stories {year}</h3>
            <button role="button" className="btn border border-base-300 rounded-md py-4" onClick={() => setSettingsMode(!settingsMode)}>
              <Settings size={20} className="text-primary" />
            </button>
          </div>

          {/* Stories Carousel */}
          {sessionKey > 0 && (
            <div className="flex flex-col sm:flex-row gap-6 items-center sm:items-start justify-center">
              <div className="w-full sm:flex-1 min-w-0">
                <StoriesCarousel
                  key={sessionKey}
                  stories={stories}
                  refs={storyRefs}
                  onDownload={download}
                  busy={busy}
                />
              </div>

              {settingsMode && <StoriesSettings />}
            </div>
          )}

          <div className="modal-action">
            <form method="dialog">
              <button className="btn border border-base-300 rounded-md">Close</button>
            </form>
            <button className="btn btn-primary rounded-md" onClick={downloadAll} disabled={busy}>
              Download All
            </button>
          </div>
        </div>

        <form method="dialog" className="modal-backdrop">
          <button>close</button>
        </form>
      </dialog>
    </>
  );
}

export default StoriesDisplay;
