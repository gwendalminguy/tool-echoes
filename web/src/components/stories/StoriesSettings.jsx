import { useStoriesSettings } from "../../context/StoriesSettingsContext";
import { DESIGNS, COLORS, FONTS } from "./options";

const GROUPS = [
  { key: "design", label: "Design", options: DESIGNS },
  { key: "color", label: "Color", options: COLORS },
  { key: "font", label: "Font", options: FONTS },
];

function StoriesSettings() {
  const settings = useStoriesSettings();
  const { setSetting } = settings;

  return (
    <div className="flex flex-col gap-5 w-full sm:w-56">
      <h4 className="text-sm uppercase font-semibold">Settings</h4>
      {GROUPS.map(({ key, label, options }) => {
        const entries = Object.entries(options);

        return (
          <label key={key} className="flex flex-col gap-1">
            <span className="text-sm font-medium mb-1">{label}</span>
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
