import YearSelector from "./YearSelector";
import StoriesDisplay from "./StoriesDisplay";
import ThemeSwitch from "./ThemeSwitch";
import LanguageSwitch from "./LanguageSwitch";

function Navbar({ year, setYear }) {
  return (
    <nav className="navbar fixed top-0 left-0 w-full backdrop-blur-md bg-base-100/70 border-b border-base-300/70 shadow-sm z-100 h-20 transition-all duration-300">
      <div className="max-w-screen-7xl mx-auto px-4 h-full grid grid-cols-[1fr_auto_1fr] items-center w-full">
        {/* Title */}
        <h1 className="justify-self-start text-2xl text-primary font-bold hover:text-primary/90">
          Echoes
        </h1>

        {/* Year Selector */}
        <YearSelector year={year} setYear={setYear} />

        {/* Action Buttons */}
        <div className="justify-self-end flex items-center gap-1 sm:gap-3">
          <StoriesDisplay />
          <ThemeSwitch />
          <LanguageSwitch />
        </div>
      </div>
    </nav>
  );
}

export default Navbar;
