/* ==========================================================================
   AVINASH KUMAR — EDITORIAL MOTION & INTERACTION ENGINE
   ========================================================================== */

(function () {
  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // 1. Brief Preloader Curtain
  const preloader = document.getElementById('editorialPreloader');
  if (preloader) {
    if (prefersReduced) {
      preloader.remove();
    } else {
      window.addEventListener('DOMContentLoaded', () => {
        setTimeout(() => {
          preloader.classList.add('is-done');
          setTimeout(() => preloader.remove(), 700);
        }, 320);
      });
    }
  }

  // 2. Subtle Desktop Cursor Enhancement
  const cursorRing = document.getElementById('cursorRing');
  if (cursorRing && !prefersReduced && window.matchMedia('(hover: hover)').matches) {
    let mouseX = -100, mouseY = -100, ringX = -100, ringY = -100;
    document.addEventListener('mousemove', (e) => {
      mouseX = e.clientX;
      mouseY = e.clientY;
      cursorRing.classList.add('is-visible');
    }, { passive: true });

    document.addEventListener('mouseleave', () => {
      cursorRing.classList.remove('is-visible');
    });

    const hoverTargets = 'a, button, .portrait-frame, .work-cover';
    document.addEventListener('mouseover', (e) => {
      if (e.target.closest(hoverTargets)) cursorRing.classList.add('is-hover');
    });
    document.addEventListener('mouseout', (e) => {
      if (e.target.closest(hoverTargets)) cursorRing.classList.remove('is-hover');
    });

    const animateCursor = () => {
      ringX += (mouseX - ringX) * 0.22;
      ringY += (mouseY - ringY) * 0.22;
      cursorRing.style.left = ringX + 'px';
      cursorRing.style.top = ringY + 'px';
      requestAnimationFrame(animateCursor);
    };
    requestAnimationFrame(animateCursor);
  }

  // 3. Header Scroll & Light/Dark Section Contrast Adaptation
  const header = document.getElementById('siteHeader');
  const navLinks = document.querySelectorAll('.nav-menu a[href^="#"]');
  const sections = document.querySelectorAll('section[id]');

  function updateHeaderState() {
    if (!header) return;
    const scrollY = window.scrollY;
    header.classList.toggle('is-scrolled', scrollY > 40);

    // Detect if header sits over a light paper section
    const probeY = scrollY + 48;
    let overPaper = false;
    document.querySelectorAll('.section-paper').forEach((sec) => {
      const top = sec.offsetTop;
      const bottom = top + sec.offsetHeight;
      if (probeY >= top && probeY < bottom) overPaper = true;
    });
    header.classList.toggle('is-light-nav', overPaper && scrollY > 40);

    // Active section indicator
    let activeId = '';
    sections.forEach((sec) => {
      if (probeY + 120 >= sec.offsetTop) activeId = sec.id;
    });
    navLinks.forEach((link) => {
      link.classList.toggle('is-active', link.getAttribute('href') === '#' + activeId);
    });
  }

  window.addEventListener('scroll', updateHeaderState, { passive: true });
  updateHeaderState();

  // 3B. Subtle Background Parallax (Respects reduced-motion & desktop only)
  const parallaxImgs = document.querySelectorAll('.bg-art-img[data-parallax]');
  if (parallaxImgs.length && !prefersReduced && window.matchMedia('(min-width: 769px)').matches) {
    let ticking = false;
    window.addEventListener('scroll', () => {
      if (!ticking) {
        requestAnimationFrame(() => {
          parallaxImgs.forEach((img) => {
            const rect = img.parentElement.parentElement.getBoundingClientRect();
            const offset = rect.top * -0.08;
            img.style.transform = `translate3d(0, ${offset.toFixed(1)}px, 0)`;
          });
          ticking = false;
        });
        ticking = true;
      }
    }, { passive: true });
  }

  // 4. Mobile Drawer
  const mobileMenuBtn = document.getElementById('mobileMenuBtn');
  const mobileDrawer = document.getElementById('mobileDrawer');
  const mobileCloseBtn = document.getElementById('mobileCloseBtn');

  function toggleMobileDrawer(open) {
    if (!mobileDrawer) return;
    mobileDrawer.classList.toggle('is-open', open);
    mobileDrawer.setAttribute('aria-hidden', open ? 'false' : 'true');
    if (mobileMenuBtn) mobileMenuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    document.body.style.overflow = open ? 'hidden' : '';
  }

  if (mobileMenuBtn) mobileMenuBtn.addEventListener('click', () => toggleMobileDrawer(true));
  if (mobileCloseBtn) mobileCloseBtn.addEventListener('click', () => toggleMobileDrawer(false));
  if (mobileDrawer) {
    mobileDrawer.querySelectorAll('a').forEach((a) => {
      a.addEventListener('click', () => toggleMobileDrawer(false));
    });
  }

  // 5. Scroll Reveal Observer
  const revealEls = document.querySelectorAll('.reveal');
  if (!prefersReduced && 'IntersectionObserver' in window) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-in');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.08, rootMargin: '0px 0px -40px 0px' });
    revealEls.forEach((el) => observer.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add('is-in'));
  }

  // 6. Selected Work Category Filtering
  const filterPills = document.querySelectorAll('.filter-pill');
  const workItems = document.querySelectorAll('.work-item');
  const workCountBadge = document.getElementById('workCountBadge');

  filterPills.forEach((pill) => {
    pill.addEventListener('click', () => {
      const selected = pill.dataset.filter;
      filterPills.forEach((p) => p.classList.remove('is-active'));
      pill.classList.add('is-active');

      let visibleCount = 0;
      workItems.forEach((item) => {
        const cats = (item.dataset.categories || '').split(',').map((c) => c.trim());
        const show = selected === 'all' || cats.includes(selected);
        item.classList.toggle('is-hidden', !show);
        if (show) {
          visibleCount++;
          item.classList.add('is-in');
        }
      });

      if (workCountBadge) {
        workCountBadge.textContent = `${String(visibleCount).padStart(2, '0')} PROJECT${visibleCount === 1 ? '' : 'S'}`;
      }
    });
  });

  // 7. Portrait Lightbox & Feedback Modal
  function bindModal(triggerId, modalId, closeId) {
    const trigger = document.getElementById(triggerId);
    const modal = document.getElementById(modalId);
    const closeBtn = document.getElementById(closeId);
    if (!modal) return;
    if (trigger) {
      trigger.addEventListener('click', () => modal.classList.add('is-open'));
      trigger.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          modal.classList.add('is-open');
        }
      });
    }
    if (closeBtn) closeBtn.addEventListener('click', () => modal.classList.remove('is-open'));
    modal.addEventListener('click', (e) => {
      if (e.target === modal) modal.classList.remove('is-open');
    });
  }

  bindModal('portraitTrigger', 'photoModal', 'photoModalClose');
  bindModal('openFeedbackBtn', 'feedbackModal', 'feedbackModalClose');

  // 8. Quick Case Study Drawer (used in static index.html or quick preview)
  const caseModal = document.getElementById('caseStudyModal');
  const caseModalBody = document.getElementById('caseStudyModalBody');
  const caseModalClose = document.getElementById('caseStudyModalClose');

  if (caseModal && caseModalClose) {
    caseModalClose.addEventListener('click', () => caseModal.classList.remove('is-open'));
    caseModal.addEventListener('click', (e) => {
      if (e.target === caseModal) caseModal.classList.remove('is-open');
    });
  }

  document.querySelectorAll('[data-case-slug]').forEach((btn) => {
    btn.addEventListener('click', (e) => {
      if (window.CASE_STUDIES_DATA && caseModal && caseModalBody) {
        e.preventDefault();
        const slug = btn.dataset.caseSlug;
        const cs = window.CASE_STUDIES_DATA[slug];
        if (!cs) return;
        caseModalBody.innerHTML = `
          <div style="font-family:var(--font-mono);font-size:11px;letter-spacing:0.1em;text-transform:uppercase;color:var(--ink-dark-muted);margin-bottom:10px;">
            ${cs.classification} · ${cs.timeline} · ${cs.role}
          </div>
          <h2 style="font-family:var(--font-display);font-size:clamp(1.75rem,3vw,2.5rem);line-height:1.1;margin-bottom:12px;">${cs.title}</h2>
          <p style="font-size:1.05rem;color:var(--ink-dark-muted);margin-bottom:24px;">${cs.tagline}</p>
          <div style="display:grid;gap:20px;border-top:1px solid var(--border-light);padding-top:20px;">
            <div><strong>Overview</strong><p style="margin-top:6px;color:var(--ink-dark-muted);">${cs.intro}</p></div>
            <div><strong>Problem Addressed</strong><p style="margin-top:6px;color:var(--ink-dark-muted);">${cs.problem}</p></div>
            <div><strong>Engineering Objectives</strong><ul style="margin:8px 0 0 18px;color:var(--ink-dark-muted);">${cs.objectives.map(o => `<li style="margin-bottom:6px;">${o}</li>`).join('')}</ul></div>
            <div><strong>Architecture & Workflow</strong><div style="display:grid;gap:10px;margin-top:8px;">${cs.architecture_steps.map(s => `<div style="padding:12px 14px;background:#fff;border:1px solid var(--border-light);border-radius:10px;"><span style="font-family:var(--font-mono);font-size:11px;color:var(--accent-cobalt);">${s.step}</span> <strong>${s.title}</strong><div style="font-size:0.9rem;color:var(--ink-dark-muted);margin-top:4px;">${s.detail}</div></div>`).join('')}</div></div>
            <div><strong>Verified Outcomes</strong><ul style="margin:8px 0 0 18px;color:var(--ink-dark-muted);">${cs.outcomes.map(o => `<li style="margin-bottom:6px;">${o}</li>`).join('')}</ul></div>
            <div style="font-family:var(--font-mono);font-size:11.5px;color:var(--ink-dark-muted);padding:12px;background:var(--bg-paper-subtle);border-radius:8px;">Asset Note: ${cs.asset_note}</div>
          </div>
        `;
        caseModal.classList.add('is-open');
      }
    });
  });

  // 9. Contact Form Submission (/api/contact)
  const contactForm = document.getElementById('contactForm');
  const contactStatus = document.getElementById('contactStatus');
  if (contactForm) {
    contactForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const btn = document.getElementById('contactSubmitBtn');
      const payload = {
        name: document.getElementById('contactName').value.trim(),
        email: document.getElementById('contactEmail').value.trim(),
        subject: document.getElementById('contactSubject').value.trim(),
        message: document.getElementById('contactMessage').value.trim()
      };
      btn.disabled = true;
      btn.textContent = 'Sending...';
      try {
        const res = await fetch('/api/contact', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });
        const data = await res.json();
        if (data.success) {
          contactStatus.style.display = 'block';
          contactStatus.style.color = '#34D399';
          contactStatus.textContent = data.message;
          contactForm.reset();
        } else {
          throw new Error(data.error || 'Unable to send message.');
        }
      } catch (err) {
        contactStatus.style.display = 'block';
        contactStatus.style.color = '#F87171';
        contactStatus.textContent = err.message || 'Network error. Please email directly.';
      } finally {
        btn.disabled = false;
        btn.textContent = 'Send Message →';
      }
    });
  }

  // 10. Feedback Form Submission (/api/feedback)
  const feedbackForm = document.getElementById('feedbackForm');
  const fbStatus = document.getElementById('fbStatus');
  if (feedbackForm) {
    feedbackForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const payload = {
        name: document.getElementById('fbName').value.trim(),
        role: document.getElementById('fbRole').value.trim(),
        company: document.getElementById('fbCompany').value.trim(),
        rating: document.getElementById('fbRating').value,
        comment: document.getElementById('fbComment').value.trim()
      };
      try {
        const res = await fetch('/api/feedback', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });
        const data = await res.json();
        if (data.success) {
          fbStatus.style.display = 'block';
          fbStatus.style.color = '#34D399';
          fbStatus.textContent = data.message;
          setTimeout(() => window.location.reload(), 900);
        } else {
          throw new Error(data.error || 'Could not submit endorsement.');
        }
      } catch (err) {
        fbStatus.style.display = 'block';
        fbStatus.style.color = '#F87171';
        fbStatus.textContent = err.message;
      }
    });
  }

  // 11. AVi AI Assistant Widget (/api/chat)
  const chatFab = document.getElementById('chatFab');
  const chatWindow = document.getElementById('chatWindow');
  const chatCloseBtn = document.getElementById('chatCloseBtn');
  const chatForm = document.getElementById('chatForm');
  const chatInput = document.getElementById('chatInput');
  const chatMessages = document.getElementById('chatMessages');
  const chatTyping = document.getElementById('chatTyping');

  if (chatFab && chatWindow) {
    chatFab.addEventListener('click', () => {
      chatWindow.classList.toggle('open');
      if (chatWindow.classList.contains('open') && chatInput) chatInput.focus();
    });
  }
  if (chatCloseBtn && chatWindow) {
    chatCloseBtn.addEventListener('click', () => chatWindow.classList.remove('open'));
  }

  function appendChatMessage(text, isUser) {
    if (!chatMessages) return;
    const div = document.createElement('div');
    div.className = isUser ? 'chat-msg user' : 'chat-msg bot';
    div.textContent = text;
    chatMessages.appendChild(div);
    chatMessages.scrollTop = chatMessages.scrollHeight;
  }

  async function sendChatQuery(query) {
    if (!query) return;
    appendChatMessage(query, true);
    if (chatTyping) chatTyping.style.display = 'flex';
    try {
      const res = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: query })
      });
      const data = await res.json();
      appendChatMessage(data.reply || 'Sorry, I could not process that request.', false);
    } catch {
      appendChatMessage('Unable to reach AVi backend right now. Please try again.', false);
    } finally {
      if (chatTyping) chatTyping.style.display = 'none';
    }
  }

  if (chatForm) {
    chatForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const q = chatInput.value.trim();
      if (!q) return;
      chatInput.value = '';
      sendChatQuery(q);
    });
  }

  document.querySelectorAll('.chip-btn[data-query]').forEach((chip) => {
    chip.addEventListener('click', () => sendChatQuery(chip.dataset.query));
  });
})();
