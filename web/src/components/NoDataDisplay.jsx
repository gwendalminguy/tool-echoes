import { useTranslation } from "react-i18next";

function NoDataDisplay({ cardClass, year }) {
  const { t } = useTranslation();

  return (
    <div className={`${cardClass} flex flex-col items-center justify-center px-10 py-8 text-xl`}>
      <span className="text-2xl font-semibold mb-5">{year}</span>
      <span className="opacity-50 text-3xl">{t("general.no_data")}</span>
    </div>
  )
}

export default NoDataDisplay;
