import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { BrowserRouter } from "react-router-dom";
import App from "./App";
import { AssumptionProvider } from "./lib/assumptions";
import "./styles.css";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <BrowserRouter>
      <AssumptionProvider>
        <App />
      </AssumptionProvider>
    </BrowserRouter>
  </StrictMode>,
);
