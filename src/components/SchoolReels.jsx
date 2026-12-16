import React, { useEffect, useState, useCallback, useRef } from 'react';
import { createPortal } from 'react-dom';
import { motion, AnimatePresence } from 'framer-motion';
import '../css/reels.css';

export default function SchoolReels({
  title = 'Campus Reels & Moments',
  subtitle = 'Swipe or scroll through student activities, assemblies, and joyful campus moments.'
}) {
  const [reels, setReels] = useState([]);
  const [activeIndex, setActiveIndex] = useState(null);
  const railRef = useRef(null);

  useEffect(() => {
    fetch(`/json/school_reels.json?v=${Date.now()}`)
      .then(res => (res.ok ? res.json() : { reels: [] }))
      .then(data => {
        if (Array.isArray(data?.reels)) {
          setReels(data.reels);
        }
      })
      .catch(() => {});
  }, []);

  const scrollRail = useCallback((direction) => {
    const el = railRef.current;
    if (!el) return;
    const step = Math.max(240, Math.round(el.clientWidth * 0.72));
    el.scrollBy({ left: direction * step, behavior: 'smooth' });
  }, []);

  const handleClose = useCallback(() => setActiveIndex(null), []);

  const handlePrev = useCallback((e) => {
    e?.stopPropagation();
    setActiveIndex(prev => (prev === null ? null : (prev - 1 + reels.length) % reels.length));
  }, [reels.length]);

  const handleNext = useCallback((e) => {
    e?.stopPropagation();
    setActiveIndex(prev => (prev === null ? null : (prev + 1) % reels.length));
  }, [reels.length]);

  useEffect(() => {
    if (activeIndex === null) return;
    const onKeyDown = (e) => {
      if (e.key === 'Escape') handleClose();
      if (e.key === 'ArrowRight') handleNext();
      if (e.key === 'ArrowLeft') handlePrev();
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [activeIndex, handleClose, handleNext, handlePrev]);

  if (reels.length === 0) return null;

  const activeReel = activeIndex !== null ? reels[activeIndex] : null;

  return (
    <section className="reels-section" aria-labelledby="school-reels-heading">
      <div className="reels-section-header">
        <div>
          <div className="reels-kicker">
            <i className="fab fa-instagram" aria-hidden="true"></i>
            <span>@shree_jagdamba_convent_school</span>
          </div>
          <h2 id="school-reels-heading" className="reels-heading">{title}</h2>
          <p className="reels-subheading">{subtitle}</p>
        </div>

        <div className="reels-header-actions">
          <div className="reels-rail-controls" aria-label="Scroll reels">
            <button
              type="button"
              className="reels-arrow-btn"
              onClick={() => scrollRail(-1)}
              aria-label="Scroll reels left"
            >
              <i className="fas fa-chevron-left"></i>
            </button>
            <button
              type="button"
              className="reels-arrow-btn"
              onClick={() => scrollRail(1)}
              aria-label="Scroll reels right"
            >
              <i className="fas fa-chevron-right"></i>
            </button>
          </div>

          <a
            href="https://www.instagram.com/shree_jagdamba_convent_school"
            target="_blank"
            rel="noopener noreferrer"
            className="reels-insta-cta"
          >
            <i className="fab fa-instagram" aria-hidden="true"></i>
            <span>Follow on Instagram</span>
          </a>
        </div>
      </div>

      <div className="reels-carousel-wrap">
        <div
          ref={railRef}
          className="reels-carousel-track"
          role="region"
          aria-label="School Reels Carousel"
        >
          {reels.map((reel, idx) => (
            <button
              key={reel.id}
              type="button"
              className="reel-card"
              onClick={() => setActiveIndex(idx)}
              aria-label={`Play reel: ${reel.title}`}
            >
              <img
                src={reel.poster}
                alt={reel.title}
                className="reel-card-thumb"
                loading="eager"
              />
              <div className="reel-card-overlay">
                <span className="reel-play-circle" aria-hidden="true">
                  <i className="fas fa-play"></i>
                </span>

                <div className="reel-bottom-copy">
                  <h3 className="reel-title">{reel.title}</h3>
                  <p className="reel-subtitle">{reel.subtitle}</p>
                </div>
              </div>
            </button>
          ))}
        </div>
      </div>

      {typeof document !== 'undefined' && createPortal(
        <AnimatePresence>
          {activeReel && (
            <motion.div
              className="reel-modal-backdrop"
              onClick={handleClose}
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
            >
              <div className="reel-modal-shell" onClick={(e) => e.stopPropagation()}>
                <button
                  type="button"
                  className="reel-nav-btn reel-nav-prev"
                  onClick={handlePrev}
                  aria-label="Previous reel"
                >
                  <i className="fas fa-chevron-left"></i>
                </button>

                <motion.div
                  key={activeReel.id}
                  className="reel-player-card"
                  initial={{ scale: 0.94, opacity: 0 }}
                  animate={{ scale: 1, opacity: 1 }}
                  exit={{ scale: 0.94, opacity: 0 }}
                  transition={{ duration: 0.2 }}
                >
                  <div className="reel-modal-topbar">
                    <div className="reel-modal-title-wrap">
                      <h3 className="reel-modal-title">{activeReel.title}</h3>
                      <p className="reel-modal-sub">{activeReel.subtitle}</p>
                    </div>
                    <button
                      type="button"
                      className="reel-close-btn"
                      onClick={handleClose}
                      aria-label="Close reel player"
                    >
                      <i className="fas fa-times"></i>
                    </button>
                  </div>

                  <video
                    key={activeReel.video}
                    src={activeReel.video}
                    poster={activeReel.poster}
                    className="reel-video-el"
                    controls
                    autoPlay
                    playsInline
                    preload="auto"
                  />
                </motion.div>

                <button
                  type="button"
                  className="reel-nav-btn reel-nav-next"
                  onClick={handleNext}
                  aria-label="Next reel"
                >
                  <i className="fas fa-chevron-right"></i>
                </button>
              </div>
            </motion.div>
          )}
        </AnimatePresence>,
        document.body
      )}
    </section>
  );
}
