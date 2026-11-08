import { lazy, Suspense } from "react";
import { Brand } from "../components/Brand";
import "../styles/about-contact.css";

const Contact = lazy(() => import("./Contact"));
export function AboutContact() {
  return <section id="about-contact" className="about-contact">
    <div className="about-contact__intro">
      <div className="about-contact__brand"><Brand large /><span>IDEAS. ENGINEERING. IMPACT.</span></div>
      <div>
        <span className="eyebrow"><b>05</b> / ABOUT TSI & CONTACT</span>
        <h2>ENGINEERING FOR A MORE <em>ACCESSIBLE WORLD.</em></h2>
        <p>Techo Spark Industries develops assistive and intelligent electronic solutions around human needs. Our work brings thoughtful engineering to accessible mobility.</p>
      </div>
    </div>
    <Suspense fallback={<div className="about-contact__loading">Loading contact form…</div>}><Contact /></Suspense>
  </section>;
}
