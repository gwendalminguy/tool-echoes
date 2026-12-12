// Stories Settings Options

export const DESIGNS = {
  echo: { label: "Echo" },
  poster: { label: "Poster" },
};

export const COLORS = {
  indigo: { label: "Indigo" },
  forest: { label: "Forest" },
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
};

export const DEFAULT_SETTINGS = {
  design: "echo",
  color: "indigo",
  font: "bricolage",
};
