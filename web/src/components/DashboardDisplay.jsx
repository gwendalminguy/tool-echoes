import { useState, useEffect } from "react";
import { useTranslation } from "react-i18next";

import { useStatistics } from "../context/StatisticsContext";

import ItemCard from "./cards/ItemCard";
import TopCard from "./cards/TopCard";
import NumberCard from "./cards/NumberCard";
import ChartCard from "./cards/ChartCard";

import LoadingDisplay from "./LoadingDisplay";
import NoDataDisplay from "./NoDataDisplay";

const visibleCard = "bg-base-100 rounded-2xl shadow-lg p-6 border border-base-200";
const invisibleCard = "rounded-2xl p-6";

function DashboardDisplay() {
  const { t } = useTranslation();

  const { statistics, loading, year } = useStatistics();

  const [totalUniqueArtists, setTotalUniqueArtists] = useState(null);
  const [totalUniqueAlbums, setTotalUniqueAlbums] = useState(null);
  const [totalUniqueTitles, setTotalUniqueTitles] = useState(null);
  const [totalUniqueGenres, setTotalUniqueGenres] = useState(null);

  const [averageDailyCount, setAverageDailyCount] = useState(null);
  const [averageDailyDuration, setAverageDailyDuration] = useState(null);
  const [averageMonthlyCount, setAverageMonthlyCount] = useState(null);
  const [averageMonthlyDuration, setAverageMonthlyDuration] = useState(null);
  const [totalCount, setTotalCount] = useState(null);
  const [totalDuration, setTotalDuration] = useState(null);

  const [dataArtists, setDataArtists] = useState([]);
  const [dataAlbums, setDataAlbums] = useState([]);
  const [dataTitles, setDataTitles] = useState([]);
  const [dataGenres, setDataGenres] = useState([]);

  useEffect(() => {
    if (!statistics) return;

    setTotalUniqueArtists(statistics.summary?.items?.total_unique_artists ?? null);
    setTotalUniqueAlbums(statistics.summary?.items?.total_unique_albums ?? null);
    setTotalUniqueTitles(statistics.summary?.items?.total_unique_titles ?? null);
    setTotalUniqueGenres(statistics.summary?.items?.total_unique_genres ?? null);

    setAverageDailyCount(statistics.summary?.counts?.average_daily_count ?? null);
    setAverageDailyDuration(statistics.summary?.durations?.average_daily_duration ?? null);
    setAverageMonthlyCount(statistics.summary?.counts?.average_monthly_count ?? null);
    setAverageMonthlyDuration(statistics.summary?.durations?.average_monthly_duration ?? null);
    setTotalCount(statistics.summary?.counts?.total_count ?? null);
    setTotalDuration(statistics.summary?.durations?.total_duration ?? null);

    setDataArtists(
      Object.values(statistics.top?.artists ?? []).map((item) => ({
        primary: item.artist,
        secondary: t("general.minutes", { count: item.duration }),
      }))
    );

    setDataAlbums(
      Object.values(statistics.top?.albums ?? []).map((item) => ({
        primary: `${item.album}`,
        secondary: `${item.artist} • ${t("general.minutes", { count: item.duration })}`,
      }))
    );

    setDataTitles(
      Object.values(statistics.top?.titles ?? []).map((item) => ({
        primary: `${item.title}`,
        secondary: `${item.artist} • ${t("general.plays", { count: item.times })}`,
      }))
    );

    setDataGenres(
      Object.values(statistics.top?.genres ?? []).map((item) => ({
        primary: item.genre,
        secondary: t("general.minutes", { count: item.duration }),
      }))
    );
  }, [statistics]);

  if (loading) return <LoadingDisplay cardClass={invisibleCard} />;
  if (!statistics) return <NoDataDisplay cardClass={invisibleCard} year={year} />;

  return (
    <div className="bg-base-200 grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-5 p-5 pt-25 w-full">
      <ItemCard cardClass={visibleCard} data={totalUniqueArtists} unit="artists" />
      <ItemCard cardClass={visibleCard} data={totalUniqueAlbums} unit="albums" />
      <ItemCard cardClass={visibleCard} data={totalUniqueTitles} unit="titles" />
      {/* <ItemCard cardClass={visibleCard} data={totalUniqueGenres} unit="genres" /> */}

      <TopCard cardClass={visibleCard} name={t("dashboard.top.artists")} data={dataArtists} />
      <TopCard cardClass={visibleCard} name={t("dashboard.top.albums")} data={dataAlbums} />
      <TopCard cardClass={visibleCard} name={t("dashboard.top.titles")} data={dataTitles} />
      {/* <TopCard cardClass={visibleCard} name={t("dashboard.top.genres")} data={dataGenres} /> */}

      <NumberCard cardClass={visibleCard} name={t("dashboard.statistics.daily_average")} dataCount={averageDailyCount} dataDuration={averageDailyDuration} />
      <NumberCard cardClass={visibleCard} name={t("dashboard.statistics.monthly_average")} dataCount={averageMonthlyCount} dataDuration={averageMonthlyDuration} />
      <NumberCard cardClass={visibleCard} name={t("dashboard.statistics.total")} dataCount={totalCount} dataDuration={totalDuration} />

      <ChartCard cardClass={visibleCard} name={t("dashboard.chart.title")} />
    </div>
  );
}

export default DashboardDisplay;
