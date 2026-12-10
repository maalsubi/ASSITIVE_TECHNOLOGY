import { useEffect, useRef, useState } from "react";
import "../styles/how-it-works.css";

export function HowItWorks() {
  const videoRef = useRef<HTMLVideoElement>(null);
  const inView = useRef(false);
  const userPaused = useRef(false);
  const automaticPause = useRef(false);
  const [failed, setFailed] = useState(false);
  const [playbackMessage, setPlaybackMessage] = useState("");

  useEffect(() => {
    const video = videoRef.current;
    if (!video) return;
    const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
    const updatePlayback = () => {
      if (!inView.current || document.hidden || reducedMotion.matches) {
        if (!video.paused) {
          automaticPause.current = true;
          video.pause();
        }
      } else if (!userPaused.current && !video.ended) {
        // Browser autoplay restrictions leave the native play control available.
        void video.play().catch(() => {});
      }
    };
    const observer = new IntersectionObserver(([entry]) => {
      inView.current = entry.isIntersecting && entry.intersectionRatio >= 0.5;
      updatePlayback();
    }, { threshold: [0, 0.5] });
    observer.observe(video);
    document.addEventListener("visibilitychange", updatePlayback);
    reducedMotion.addEventListener("change", updatePlayback);
    return () => {
      observer.disconnect();
      document.removeEventListener("visibilitychange", updatePlayback);
      reducedMotion.removeEventListener("change", updatePlayback);
      video.pause();
    };
  }, []);

  const replay = async () => {
    const video = videoRef.current;
    if (!video) return;
    video.currentTime = 0;
    userPaused.current = false;
    setPlaybackMessage("");
    try {
      await video.play();
    } catch {
      setPlaybackMessage("Use the video's play control to start the demonstration.");
    }
  };

  return (
    <section id="how-it-works" className="system-story" aria-labelledby="tsi-demo-heading">
      <div className="system-story__intro">
        <span className="eyebrow"><b>04</b> / HOW IT WORKS</span>
        <h2 id="tsi-demo-heading">FROM DETECTION <em>TO DIRECTION.</em></h2>
        <p>Two devices. A distinct vibration cue for each side.</p>
      </div>
      <figure className="tsi-demo">
        {failed ? (
          <div className="tsi-demo__fallback" role="status">
            <img src="/media/tsi-working-demo.webp" alt="A man with the walking stick in his right hand and one watch on his left wrist." />
            <p>The video is unavailable. The working principle and full transcript are provided below.</p>
          </div>
        ) : (
          <video
            ref={videoRef}
            controls
            playsInline
            muted
            preload="metadata"
            poster="/media/tsi-working-demo.webp"
            aria-label="TSI directional feedback demonstration"
            aria-describedby="tsi-demo-description"
            onPlay={() => { userPaused.current = false; setPlaybackMessage(""); }}
            onPause={() => {
              if (automaticPause.current) automaticPause.current = false;
              else userPaused.current = true;
            }}
            onEnded={() => { userPaused.current = true; }}
            onError={() => setFailed(true)}
          >
            <source src="/media/tsi-working-demo.mp4" type="video/mp4" />
            <track kind="captions" src="/media/tsi-working-demo.en.vtt" srcLang="en" label="English" />
            Your browser cannot play this video. Read the transcript below.
          </video>
        )}
        <figcaption id="tsi-demo-description" className="tsi-demo__caption">
          <span>Illustrative demonstration · 20 seconds</span>
          <span>Starts muted. Turn on sound for narration.</span>
          {!failed && <button type="button" onClick={replay} aria-label="Replay the TSI demonstration">Replay <span aria-hidden="true">↺</span></button>}
        </figcaption>
        <p className="tsi-demo__message" role="status">{playbackMessage}</p>
      </figure>
      <div className="tsi-demo__principle" aria-label="Directional feedback working principle">
        <p><strong>RIGHT-SIDE OBSTACLE</strong><span>Stick module vibrates.</span>Left-wrist watch stays inactive.</p>
        <p><strong>LEFT-SIDE OBSTACLE</strong><span>Left-wrist watch vibrates.</span>Stick module stays inactive.</p>
      </div>
      <details className="tsi-demo__transcript">
        <summary>Read the descriptive transcript</summary>
        <p>A man walks along a pedestrian pathway, holding the walking stick in his right hand and wearing one vibration watch on his left wrist. During normal walking, both devices are inactive.</p>
        <p><strong>Right-side obstacle:</strong> the camera focuses on the stick module. The module provides vibration feedback while the left-wrist watch stays inactive.</p>
        <p><strong>Left-side obstacle:</strong> a separate scenario focuses on the watch on the left wrist. The watch provides vibration feedback while the stick module stays inactive.</p>
        <p>The film closes with a photograph of the TSI module and wearable. The footage and detection effects illustrate the directional feedback principle.</p>
      </details>
    </section>
  );
}
