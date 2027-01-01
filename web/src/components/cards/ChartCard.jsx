import { useState, useMemo } from "react";
import { useTranslation } from "react-i18next";

import { BarChart, Bar, ReferenceLine, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid, LabelList } from "recharts";

import { useTheme } from "../../context/ThemeContext";
import { useStatistics } from "../../context/StatisticsContext";

import MonthSelector from "../MonthSelector";

function ChartCard({ cardClass, name }) {
  const { t, i18n } = useTranslation();

  const { theme } = useTheme();
  const { statistics, loading, year } = useStatistics();

  const currentMonth = String(new Date().getMonth() + 1).padStart(2, "0");
  const [selectedMonth, setSelectedMonth] = useState(currentMonth);
  const [metric, setMetric] = useState("duration");
  const [view, setView] = useState("months");

  const monthFormat = new Intl.DateTimeFormat(i18n.language, { month: "long" });
  const dayFormat = new Intl.DateTimeFormat(i18n.language, { day: "numeric", month: "long" });

  const capitalize = (text) =>
    text.charAt(0).toLocaleUpperCase(i18n.language) + text.slice(1);

  const allMonths = Array.from({ length: 12 }, (_, i) => ({
    number: String(i + 1).padStart(2, "0"),
    name: capitalize(monthFormat.format(new Date(year, i, 1))),
  }));

  const months = statistics?.calendar?.months ?? {};
  const summary = statistics?.summary ?? null;

  const getDaysData = (monthNumber) => {
    const days = months?.[monthNumber]?.days ?? {};
    const month = allMonths.find(m => m.number === monthNumber)?.name;

    return Object.entries(days)
      .sort(([a], [b]) => Number(a) - Number(b))
      .map(([day, data]) => ({
        dayNumber: day,
        monthName: month,
        artist: data?.top_artist ?? "",
        duration: data?.duration ?? null,
        totalCount: data?.total_count ?? null,
        totalDuration: data?.total_duration ?? null,
    }));
  };

  const dataDays = getDaysData(selectedMonth);

  const dataMonths = allMonths.map((m) => {
    const data = months?.[m.number]?.summary ?? null;

    return {
      monthNumber: m.number,
      monthName: m.name,
      artist: data?.top_artist ?? "",
      duration: data?.duration ?? null,
      averageCount: data?.average_daily_count ?? null,
      averageDuration: data?.average_daily_duration ?? null,
      totalCount: data?.total_count ?? null,
      totalDuration: data?.total_duration ?? null,
    };
  });

  const dataYear = {
    averageCount: summary?.counts?.average_monthly_count ?? null,
    averageDuration : summary?.durations?.average_monthly_duration ?? null,
  };

  const data = view === "months"
    ? dataMonths
    : dataDays;

  if (loading) return <div className={cardClass}>{t("general.loading")}</div>;
  if (!statistics) return <div className={`${cardClass} col-span-full`}>{t("general.no_data")}</div>;

  return (
    <div className={`${cardClass} col-span-full`}>
      <div className="flex flex-row justify-between">
        {/* Title */}
        <h2 className="text-lg font-semibold mb-5">{name}</h2>

        {/* Chart Tabs */}
        <div className="tabs tabs-box h-8">
          <input onClick={() => setMetric("duration")} type="radio" name="chart_tabs" className="tab h-6" aria-label={t("dashboard.chart.top_artist")} defaultChecked />
          <input onClick={() => setMetric("totalCount")} type="radio" name="chart_tabs" className="tab h-6" aria-label={t("dashboard.chart.total_count")} />
          <input onClick={() => setMetric("totalDuration")} type="radio" name="chart_tabs" className="tab h-6" aria-label={t("dashboard.chart.total_duration")} />
        </div>
      </div>

      {/* Chart */}
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data} margin={{ top: 25, right: 5, left: 0, bottom: 20 }}>
          <CartesianGrid stroke={theme === "light" ? "#ccc" : "#444"} strokeDasharray="5 5" />
          <XAxis dataKey={view === "months" ? "monthNumber" : "dayNumber"} stroke={theme === "light" ? "#555" : "#777"} />
          <YAxis width="auto" stroke={theme === "light" ? "#555" : "#777"} />
          <Tooltip
            formatter={(value) =>
              metric === "totalCount"
                ? [t("general.plays", { count: value }), t("dashboard.chart.count")]
                : [t("general.minutes", { count: value }), t("dashboard.chart.duration")]
            }
            labelFormatter={(_, payload) => {
              if (!payload?.length) return "";
              const { monthName, monthNumber, dayNumber } = payload[0].payload;
              return view === "months"
                ? monthName
                : dayFormat.format(new Date(year, Number(selectedMonth) - 1, Number(dayNumber)));
            }}
            cursor={{
              stroke: theme === "light" ? "#ccc" : "#444",
              fill: "var(--color-base-content)",
              fillOpacity: 0.1,
            }}
            contentStyle={{
              fontSize: "14px",
              borderRadius: "10px",
              backgroundColor: "var(--color-base-100)",
              borderColor: "var(--color-base-300)",
            }}
            labelStyle={{ color: "var(--color-base-content)" }}
            itemStyle={{ color: "var(--color-base-content)" }}
          />
          {metric !== "duration" && (
            <ReferenceLine strokeDasharray="5 5" zIndex={1000} stroke="#4f46e5" y={
              view === "months"
                ? metric === "totalCount"
                  ? dataYear.averageCount
                  : dataYear.averageDuration
                : metric === "totalCount"
                  ? dataMonths[Number(selectedMonth) - 1].averageCount
                  : dataMonths[Number(selectedMonth) - 1].averageDuration
            } />
          )}
          <Bar dataKey={metric} fill="#4f46e5" barSize={view === "months" ? 75 : 25} radius={view === "months" ? [5, 5, 0, 0] : [3, 3, 0, 0]}>
            {metric === "duration" && (
              <LabelList dataKey="artist" position="top" style={{ fontSize: view === "months" ? 12 : 8, fill: theme === "light" ? "#555" : "#777" }} />
            )}
          </Bar>
        </BarChart>
      </ResponsiveContainer>

      {/* View Tabs */}
      <div className="tabs tabs-box h-8 mb-4">
        <input onClick={() => setView("months")} type="radio" name="view_tabs" className="tab h-6 w-1/2" aria-label={t("dashboard.chart.months")} defaultChecked />
        <input onClick={() => setView("days")} type="radio" name="view_tabs" className="tab h-6 w-1/2" aria-label={t("dashboard.chart.days")} />
      </div>

      {/* Months */}
      <MonthSelector allMonths={allMonths} view={view} selectedMonth={selectedMonth} setSelectedMonth={setSelectedMonth} />
    </div>
  );
}

export default ChartCard;
