// Stories Settings Options

export const DESIGNS = {
  echo: { label: "Echo" },
  poster: { label: "Poster" },
  aurora: { label: "Aurora" },
};

export const COLORS = {
  indigo: { label: "Indigo" },
  forest: { label: "Forest" },
  fuchsia: { label: "Fuchsia" },
};

export const FONTS = {
  bricolage: {
    label: "Bricolage Grotesque",
    family: '"Bricolage Grotesque Variable"',
    load: () => import("@fontsource-variable/bricolage-grotesque"),
  },
  fraunces: {
    label: "Fraunces",
    family: '"Fraunces Variable"',
    load: () => import("@fontsource-variable/fraunces"),
  },
  sofia: {
    label: "Sofia Sans Condensed",
    family: '"Sofia Sans Condensed Variable"',
    load: () => import("@fontsource-variable/sofia-sans-condensed"),
  },
};

export const DEFAULT_SETTINGS = {
  design: "echo",
  color: "indigo",
  font: "bricolage",
};
