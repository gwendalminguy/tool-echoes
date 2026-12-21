import { createContext, useContext, useState, useEffect } from "react";

import { DESIGNS, COLORS, FONTS, DEFAULT_SETTINGS } from "../components/stories/options";

const StoriesSettingsContext = createContext();

const STORAGE_KEY = "echoes:stories-settings";

// Read Storage
function loadSettings() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));

    return {
      design: DESIGNS[saved?.design] ? saved.design : DEFAULT_SETTINGS.design,
      color: COLORS[saved?.color] ? saved.color : DEFAULT_SETTINGS.color,
      font: FONTS[saved?.font] ? saved.font : DEFAULT_SETTINGS.font,
    };
  } catch {
    return DEFAULT_SETTINGS;
  }
}

export function StoriesSettingsProvider({ children }) {
  const [settings, setSettings] = useState(loadSettings);

  const setSetting = (key, value) => {
    setSettings((prev) => ({ ...prev, [key]: value }));
  };

  // Save
  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(settings));
    } catch {
      // ...
    }
  }, [settings]);

  // Font
  useEffect(() => {
    const { family, load } = FONTS[settings.font];

    load()
      .then(() => document.fonts.load(`700 1em ${family}`))
      .catch((error) => console.error("Font loading failed:", error));
  }, [settings.font]);

  return (
    <StoriesSettingsContext.Provider value={{ ...settings, setSetting }}>
      {children}
    </StoriesSettingsContext.Provider>
  );
}

export function useStoriesSettings() {
  return useContext(StoriesSettingsContext);
}
