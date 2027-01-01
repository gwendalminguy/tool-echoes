import { useLayoutEffect, useRef } from "react";

import { useStoriesSettings } from "../../../context/StoriesSettingsContext";

const REFERENCE_SIZE = 100;
const DEFAULT_MAX = 84;
const MIN_SIZE = 24;

// Reduce Font Size -> Fit Container Width
export function useFitText(text) {
  const ref = useRef(null);
  const { font, design } = useStoriesSettings();

  useLayoutEffect(() => {
    const element = ref.current;
    if (!element) return;

    const fit = () => {
      const available = element.parentElement.clientWidth;

      element.style.fontSize = `${REFERENCE_SIZE}px`;
      const measured = element.offsetWidth;

      if (!available || !measured) return;

      const max =
        parseFloat(getComputedStyle(element).getPropertyValue("--number-max")) || DEFAULT_MAX;

      const size = Math.floor((REFERENCE_SIZE * available) / measured);

      element.style.fontSize = `${Math.min(max, Math.max(MIN_SIZE, size))}px`;
    };

    fit();

    document.fonts.addEventListener("loadingdone", fit);
    return () => document.fonts.removeEventListener("loadingdone", fit);
  }, [text, font, design]);

  return ref;
}
