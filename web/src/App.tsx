import { useEffect } from "react";
import { Link, NavLink, Route, Routes, useLocation } from "react-router-dom";
import { useTheme } from "./lib/theme";
import Overview from "./pages/Overview";
import Trades from "./pages/Trades";
import TradeDetail from "./pages/TradeDetail";
import Assumptions from "./pages/Assumptions";
import Clubs from "./pages/Clubs";
import History from "./pages/History";
import Method from "./pages/Method";

export const REPO_URL = "https://github.com/shirinalapati/Trade-Deadline-Decision-Lab";
export const LAB_URL = "https://shirin-sports-analytics-lab.vercel.app/";

function ScrollTop() {
  const { pathname } = useLocation();
  // Block body on purpose: newer browsers return a Promise from scrollTo, and an effect
  // must return nothing (or a cleanup function) or React crashes on the next navigation.
  useEffect(() => {
    window.scrollTo(0, 0);
  }, [pathname]);
  return null;
}

export default function App() {
  const { dark, toggle } = useTheme();
  const { search } = useLocation();
  const nav = [
    ["/", "overview"],
    ["/trades", "trades"],
    ["/assumptions", "assumptions"],
    ["/clubs", "clubs"],
    ["/history", "history"],
    ["/method", "method"],
  ];
  return (
    <>
      <ScrollTop />
      <header className="top">
        <div className="shell bar">
          <Link to={{ pathname: "/", search }} className="brand">
            <b>trade deadline decision lab</b>
            <span className="hide-sm">2026</span>
          </Link>
          <nav className="main" aria-label="Primary">
            {nav.map(([to, label]) => (
              <NavLink key={to} to={{ pathname: to, search }} end={to === "/"} className={({ isActive }) => (isActive ? "active" : "")}>
                {label}
              </NavLink>
            ))}
          </nav>
          <button className="icon-btn" onClick={toggle} aria-label={dark ? "Switch to light mode" : "Switch to dark mode"}>
            {dark ? "☀" : "☾"}
          </button>
        </div>
      </header>
      <main className="shell">
        <Routes>
          <Route path="/" element={<Overview />} />
          <Route path="/trades" element={<Trades />} />
          <Route path="/trades/:id" element={<TradeDetail />} />
          <Route path="/assumptions" element={<Assumptions />} />
          <Route path="/clubs" element={<Clubs />} />
          <Route path="/history" element={<History />} />
          <Route path="/method" element={<Method />} />
          <Route path="*" element={<Overview />} />
        </Routes>
      </main>
      <footer className="foot">
        <div className="shell spread">
          <span>
            Public data only: MLB Stats API, Baseball-Reference, Baseball Savant, MLB.com, FanGraphs. Not affiliated with MLB or any club.
          </span>
          <span className="row">
            <a href={REPO_URL} target="_blank" rel="noreferrer">code & research report ↗</a>
            <a href={LAB_URL} target="_blank" rel="noreferrer">sports analytics lab ↗</a>
          </span>
        </div>
      </footer>
    </>
  );
}
