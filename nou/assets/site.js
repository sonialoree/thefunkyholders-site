/* The Funky Holders — small, dependency-free. Every effect is optional and respects reduced motion. */
{
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const raf = requestAnimationFrame;
  // the page scrolls inside <body> (hides the phone's scroll bar); these read and follow that scroll
  const SC = document.body;
  const sy = () => SC.scrollTop, smax = () => Math.max(1, SC.scrollHeight - SC.clientHeight);
  const onScrollEv = (fn) => SC.addEventListener('scroll', fn, { passive: true });

  // intro: tap to light the candle (with sound) -> logo -> calm loop until Enter. Once per visit; #intro replays it.
  const intro = $('#intro');
  if (intro) {
    let seen = false;
    try { seen = sessionStorage.getItem('tfh-intro') === '1'; } catch (e) {}
    if (location.hash === '#intro') seen = false;
    if (seen) intro.remove();
    else {
      document.body.appendChild(intro); // above the header and the candle
      const v = $('#intro-v'), lp = $('#intro-loop'), amb = $('#intro-amb'), mus = $('#intro-music'), D = intro.dataset;
      const hi = Math.max(screen.width, screen.height) * (devicePixelRatio || 1) > 2900; // 4K-class screens get the 2160p file
      v.src = hi ? D.srcHi : D.src;
      SC.style.overflow = 'hidden';
      let done = false, lit = false, looping = false;
      const fade = (m, to, ms) => { const from = m.volume, t0 = performance.now(); const step = t => { const k = Math.min(1, (t - t0) / ms); m.volume = Math.min(1, Math.max(0, from + (to - from) * k)); if (k < 1) raf(step); else if (!to) m.pause(); }; raf(step); };
      let musicOn = false;
      const ready = () => {
        if (intro.classList.contains('ready')) return;
        intro.classList.add('ready');
        // the logo arrives with music: the piece fades in, the candle crackle stays softly underneath
        if (lit && !v.muted && mus.src) {
          mus.volume = 0;
          const pm = mus.play(); if (pm && pm.then) pm.then(() => { musicOn = true; fade(mus, .75, 1800); if (!amb.paused) fade(amb, .3, 1500); }).catch(() => {});
          if (!v.paused) fade(v, .45, 1500);
        }
      };
      const leave = () => {
        if (done) return; done = true;
        try { sessionStorage.setItem('tfh-intro', '1'); } catch (e) {}
        intro.classList.add('out'); SC.style.overflow = '';
        [v, amb, mus].forEach(m => { if (!m.paused && !m.muted) fade(m, 0, 1200); });
        setTimeout(() => { v.pause(); lp.pause(); amb.pause(); mus.pause(); intro.remove(); }, 1300);
      };
      const startLoop = () => {
        if (looping) return; looping = true; ready();
        lp.currentTime = 0;
        const swap = () => { lp.classList.add('on'); v.pause(); };
        const pl = lp.play();
        pl && pl.then ? pl.then(() => lp.requestVideoFrameCallback ? lp.requestVideoFrameCallback(swap) : swap()).catch(() => {}) : swap();
        if (!v.muted) { amb.volume = 0; const pa = amb.play(); pa && pa.then && pa.then(() => fade(amb, musicOn ? .3 : .8, 1200)).catch(() => {}); }
      };
      const light = () => {
        if (lit) return; lit = true; intro.classList.add('lit');
        lp.src = hi ? D.loopHi : D.loop; lp.load();
        // unlock the ambient sound inside the tap, so it may start later when the loop begins
        if (mus.dataset.src) { mus.src = mus.dataset.src; mus.volume = 0; const um = mus.play(); if (um && um.then) um.then(() => { if (!musicOn) { mus.pause(); mus.currentTime = 0; } }).catch(() => {}); }
        amb.volume = 0; const ua = amb.play(); if (ua && ua.then) ua.then(() => { amb.pause(); amb.currentTime = 0; }).catch(() => {});
        v.muted = false; v.volume = 1;
        const p = v.play();
        if (p && p.catch) p.catch(() => { v.muted = true; v.play().catch(() => { v.poster = D.end; ready(); }); });
      };
      if (calm) { v.removeAttribute('src'); v.poster = D.end; lit = true; intro.classList.add('lit'); ready(); }
      else {
        v.addEventListener('timeupdate', () => { if (v.duration && v.currentTime > v.duration - 2.6) ready(); if (v.duration && v.duration - v.currentTime < 0.1) startLoop(); });
        v.addEventListener('ended', startLoop);
      }
      $('.intro-light').addEventListener('click', e => { e.stopPropagation(); light(); });
      $('.intro-enter').addEventListener('click', e => { e.stopPropagation(); leave(); });
      $('.intro-skip').addEventListener('click', e => { e.stopPropagation(); leave(); });
      intro.addEventListener('click', () => { if (!lit) light(); else if (intro.classList.contains('ready')) leave(); });
      addEventListener('keydown', e => { if (e.key === 'Escape') leave(); else if (e.key === 'Enter') (lit ? (intro.classList.contains('ready') && leave()) : light()); });
    }
  }

  // header: solid after the top, hides while scrolling down
  const hd = $('#hd');
  let lastY = sy();
  const onScroll = () => {
    const y = sy();
    hd.classList.toggle('solid', y > 24);
    hd.classList.toggle('hide', y > lastY && y > 160 && !document.body.classList.contains('menu-open'));
    lastY = y;
  };
  onScrollEv(onScroll); onScroll();

  // mobile menu
  const burger = $('.burger');
  burger && burger.addEventListener('click', () => {
    const o = document.body.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', o); $('#menu').setAttribute('aria-hidden', !o);
  });

  // reveal on scroll
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12 });
  $$('.rv').forEach(el => io.observe(el));

  // burning candle line
  const stick = $('#stick');
  const burnBox = stick.parentNode, story = !!$('.story-end');
  if (story) stick.insertAdjacentHTML('beforeend', '<i class="smoke"></i>');
  const burn = () => { const p = sy() / smax(); stick.style.height = (100 - Math.min(1, p) * 90) + '%'; if (story) burnBox.classList.toggle('out', p > .985); };
  onScrollEv(burn); addEventListener('resize', burn); burn();

  // calm neon wax in the background (metaballs on a tiny canvas) + candlelight that follows the pointer
  const wax = $('#wax'), gx = wax.getContext('2d'), GW = 128, GH = 72;
  wax.width = GW; wax.height = GH;
  const fr = gx.createImageData(GW, GH), px = fr.data;
  const COL = [[53, 208, 255], [139, 92, 255], [255, 79, 179], [255, 162, 94], [139, 92, 255], [255, 79, 179], [53, 208, 255]];
  const BL = COL.map((c, i) => ({ c, r: .13 + (i % 3) * .03, ax: .28 + (i * .07) % .22, ay: .22 + (i * .05) % .18, sx: .5 + i * .13, sy: .4 + i * .11, px: i * 1.7, py: i * 2.3, cx: (i + .5) / COL.length }));
  const m = { x: .7, y: .4, tx: .7, ty: .4, p: 0, tp: 0 };
  let aspect = innerWidth / innerHeight, last = 0, idle;
  const paint = t => {
    const sc = sy() / smax(), tt = t * .0001 + sy() * .0006, rs = Math.min(1, Math.max(.5, aspect * .95));
    const Q = BL.map(b => ({ x: (b.cx + b.ax * Math.sin(tt * b.sx + b.px)) * aspect, y: .5 + b.ay * Math.sin(tt * b.sy + b.py) + (sc - .5) * .25 * Math.cos(b.px), r2: b.r * b.r * rs * rs, c: b.c }));
    m.x += (m.tx - m.x) * .08; m.y += (m.ty - m.y) * .08; m.p += (m.tp - m.p) * .06;
    if (m.p > .02) Q.push({ x: m.x * aspect, y: m.y, r2: ((.06 + .08 * m.p) * rs) ** 2, c: [255, 190, 110] });
    let o = 0;
    for (let j = 0; j < GH; j++) for (let i = 0; i < GW; i++, o += 4) {
      const x = i / GW * aspect, y = j / GH;
      let F = 0, r = 0, g = 0, b = 0;
      for (let k = 0; k < Q.length; k++) { const q = Q[k], dx = x - q.x, dy = y - q.y, w = q.r2 / (dx * dx + dy * dy + .002); F += w; r += w * q.c[0]; g += w * q.c[1]; b += w * q.c[2]; }
      const a = Math.min(1, Math.max(0, (F - .8) / .9)), inv = 1 / (F || 1), lift = 1 + Math.min(.3, (F - 1) * .16);
      px[o] = Math.min(255, r * inv * lift); px[o + 1] = Math.min(255, g * inv * lift); px[o + 2] = Math.min(255, b * inv * lift);
      px[o + 3] = a * a * (3 - 2 * a) * 78;
    }
    gx.putImageData(fr, 0, 0);
  };
  const loop = t => { if (t - last > 33) { last = t; paint(t); } raf(loop); };
  addEventListener('resize', () => { aspect = innerWidth / innerHeight; if (calm) paint(5000); });
  calm ? paint(5000) : raf(loop);
  const glow = $('#glow');
  const lit = (x, y) => {
    m.tx = x / innerWidth; m.ty = y / innerHeight; m.tp = 1;
    glow.style.transform = `translate3d(${x}px,${y}px,0)`; glow.classList.add('on');
    clearTimeout(idle); idle = setTimeout(() => { m.tp = 0; glow.classList.remove('on'); }, 2200);
  };
  if (!calm) {
    addEventListener('pointermove', e => lit(e.clientX, e.clientY), { passive: true });
    addEventListener('touchmove', e => { const t = e.touches[0]; t && lit(t.clientX, t.clientY); }, { passive: true });
  }

  // hero slideshow
  const slides = $$('.slides img');
  if (slides.length) {
    const cap = $('#cap-t'), num = $('#cap-n');
    let i = 0;
    const show = n => {
      const prev = slides[i]; i = n % slides.length;
      slides.forEach(s => s.classList.remove('on', 'prev')); prev.classList.add('prev'); slides[i].classList.add('on');
      cap.textContent = slides[i].dataset.t; cap.href = slides[i].dataset.href; num.textContent = String(i + 1).padStart(2, '0') + ' / ' + String(slides.length).padStart(2, '0');
    };
    show(0);
    if (!calm) setInterval(() => document.hidden || show(i + 1), 6200);
  }

  // statements: words light up as you scroll
  $$('.words').forEach(words => {
    words.innerHTML = words.textContent.trim().split(/\s+/).map(w => `<span>${w}</span>`).join(' ');
    const ws = $$('span', words);
    const lightUp = () => {
      const r = words.getBoundingClientRect(), p = Math.min(1, Math.max(0, (innerHeight * .8 - r.top) / (r.height + innerHeight * .25)));
      ws.forEach((w, k) => w.classList.toggle('lit', calm || k / ws.length <= p));
    };
    onScrollEv(lightUp); lightUp();
  });

  // collections list: a photo follows the pointer
  const peek = $('.peek');
  if (peek && !calm) {
    let tx = 0, ty = 0, cx = 0, cy = 0;
    $$('.rows a').forEach(a => {
      a.addEventListener('pointerenter', () => { peek.src = a.dataset.img; peek.classList.add('on'); });
      a.addEventListener('pointerleave', () => peek.classList.remove('on'));
    });
    addEventListener('pointermove', e => { tx = e.clientX + 28; ty = e.clientY - 150; }, { passive: true });
    const follow = () => { cx += (tx - cx) * .14; cy += (ty - cy) * .14; peek.style.transform = `translate3d(${cx}px,${cy}px,0) rotate(${(tx - cx) * .03}deg)`; raf(follow); };
    follow();
  }

  // candles page: filters from the URL hash (#sweet, #lilac …)
  const grid = $('#grid');
  if (grid) {
    const cards = $$('.card', grid), count = $('#count'), links = $$('.f-type a, .f-col a');
    const apply = () => {
      const f = location.hash.slice(1) || 'all';
      links.forEach(a => a.toggleAttribute('aria-current', a.getAttribute('href') === '#' + f));
      let n = 0;
      cards.forEach(c => {
        const ok = f === 'all' || c.dataset.t === f || c.dataset.c.split(' ').includes(f);
        c.hidden = !ok; if (ok) { n++; c.classList.add('in'); }
      });
      count.textContent = n;
    };
    addEventListener('hashchange', apply); apply();
  }

  // candle page: gallery thumbnails
  const gal = $('.pdp-gal');
  if (gal) {
    const main = $('#main'), photos = JSON.parse(gal.dataset.photos), btns = $$('.thumbs button', gal);
    btns.forEach((b, k) => b.addEventListener('click', () => {
      const p = photos[k]; main.style.opacity = 0;
      setTimeout(() => { main.src = p.l; main.srcset = ''; main.width = p.w; main.height = p.h; main.onload = () => main.style.opacity = 1; }, 220);
      btns.forEach((x, j) => x.setAttribute('aria-current', j === k));
    }));
  }
}
