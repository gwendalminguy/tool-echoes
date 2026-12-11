const LOCALE = "fr-FR";

export function formatNumber(value) {
  return value.toLocaleString(LOCALE);
}
