import { Globe, ChevronDown } from "lucide-react";
import { useTranslation } from "react-i18next";

const languages = [
  { code: "en", label: "English", flag: "/flags/en.svg" },
  { code: "fr", label: "Français", flag: "/flags/fr.svg" },
];

function LanguageSwitch() {
  const { t, i18n } = useTranslation();

  const currentLang =
    languages.find((lang) => lang.code === i18n.resolvedLanguage) ?? languages[0];

  const changeLanguage = (code) => {
    i18n.changeLanguage(code);
    document.activeElement?.blur(); // referme le menu
  };

  return (
    <div title={t("general.change_language")} className="dropdown dropdown-end">
      <div tabIndex={0} role="button" aria-label={t("general.change_language")} className="btn border border-base-300 rounded-md flex items-center gap-2 p-2 sm:p-4">
        <img src={currentLang.flag} alt="" className="hidden sm:inline w-6 h-4 object-cover rounded-sm" />
        <span className="hidden sm:inline font-medium">{currentLang.code.toUpperCase()}</span>
        <ChevronDown className="hidden sm:inline w-4 h-4 opacity-70" />
        <Globe size={20} className="inline sm:hidden" />
      </div>

      <ul tabIndex={0} className="dropdown-content menu bg-base-100 rounded-box mt-3 z-1 w-32 p-2 shadow">
        {languages.map((lang) => (
          <li key={lang.code}>
            <button onClick={() => changeLanguage(lang.code)} className={currentLang.code === lang.code ? "font-semibold text-primary" : ""}>
              {lang.label}
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default LanguageSwitch;
