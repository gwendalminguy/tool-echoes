import { useStoriesSettings } from "../../context/StoriesSettingsContext";
import { DESIGNS, COLORS, FONTS } from "./options";
import { useTranslation } from "react-i18next";

const GROUPS = [
  { key: "design", options: DESIGNS },
  { key: "color", options: COLORS },
  { key: "font", options: FONTS },
];

function StoriesSettings() {
  const { t } = useTranslation();

  const settings = useStoriesSettings();
  const { setSetting } = settings;

  return (
    <div className="flex flex-col gap-5 w-full sm:w-56">
      <h4 className="text-sm uppercase font-semibold">{t("stories.settings.title")}</h4>
      {GROUPS.map(({ key, options }) => {
        const entries = Object.entries(options);

        return (
          <label key={key} className="flex flex-col gap-1">
            <span className="text-sm font-medium mb-1">{t(`stories.settings.${key}`)}</span>
            <select
              className="select select-sm bg-base-200 w-full cursor-pointer"
              value={settings[key]}
              onChange={(event) => setSetting(key, event.target.value)}
              disabled={entries.length < 2}
            >
              {entries.map(([id, option]) => (
                <option key={id} value={id}>
                  {option.label}
                </option>
              ))}
            </select>
          </label>
        );
      })}
    </div>
  );
}

export default StoriesSettings;
