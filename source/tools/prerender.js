/* Pre-render the agency site's script-built sections into plain HTML.
 *
 * Runs the page's own render functions (core.js + site.js) against a tiny stub DOM and prints
 * what each one wrote, as JSON: { "#cases": {"innerHTML": "..."}, "[data-face]": {"outerHTML": "..."} }.
 * build4.py puts that HTML into index.html so search engines and AI crawlers that do not run
 * JavaScript still read the projects, services, team, testimonial and FAQ.
 *
 * Usage: node prerender.js <bundle.js>   (the same JS the page runs, without the outer IIFE)
 */
'use strict';
const fs = require('fs');
const vm = require('vm');

const writes = {};
const noop = () => undefined;
// A stand-in element: records innerHTML / textContent / outerHTML, ignores everything else.
function stub(sel) {
  const rec = sel ? (writes[sel] = writes[sel] || {}) : {};
  const target = { style: { setProperty: noop }, classList: { add: noop, remove: noop, toggle: noop, contains: () => false }, dataset: {} };
  return new Proxy(target, {
    get(t, k) {
      if (k in t) return t[k];
      if (k === 'innerHTML' || k === 'textContent' || k === 'outerHTML') return rec[k] || '';
      if (k === 'querySelector') return s => stub(null);
      if (k === 'querySelectorAll') return () => [];
      if (k === 'getBoundingClientRect') return () => ({ left: 0, top: 0, width: 0, height: 0 });
      if (k === 'clientWidth' || k === 'offsetWidth' || k === 'scrollWidth') return 1200;
      if (typeof k === 'symbol') return undefined;
      return noop;
    },
    set(t, k, v) {
      if (k === 'innerHTML' || k === 'textContent' || k === 'outerHTML') rec[k] = String(v);
      else t[k] = v;
      return true;
    }
  });
}

const document = {
  documentElement: stub(null),
  body: stub(null),
  querySelector: sel => stub(sel),
  querySelectorAll: () => [],
  getElementById: id => stub('#' + id),
  addEventListener: noop,
  createElement: () => stub(null),
  fonts: { ready: Promise.resolve() },
  hidden: false
};
const window = {
  document,
  matchMedia: () => ({ matches: false, addEventListener: noop, addListener: noop }),
  addEventListener: noop, removeEventListener: noop,
  requestAnimationFrame: noop, cancelAnimationFrame: noop,
  scrollY: 0, innerWidth: 1440, innerHeight: 900,
  location: { hash: '', href: 'https://www.onestop-solutions.in/', search: '' },
  localStorage: { getItem: () => null, setItem: noop, removeItem: noop },
  navigator: { clipboard: { writeText: () => Promise.resolve() } }
};
window.window = window;
const ctx = vm.createContext({
  window, document, console: { log: noop, warn: noop, error: noop },
  navigator: window.navigator, location: window.location, localStorage: window.localStorage,
  matchMedia: window.matchMedia, requestAnimationFrame: noop, setTimeout: noop, clearTimeout: noop,
  setInterval: noop, clearInterval: noop, IntersectionObserver: undefined, ResizeObserver: undefined,
  MutationObserver: function () { return { observe: noop, disconnect: noop }; },
  fetch: () => new Promise(noop), URL, URLSearchParams, Date, Math, JSON, Promise
});

const src = fs.readFileSync(process.argv[2], 'utf8');
vm.runInContext(src, ctx, { filename: 'bundle.js' });
writes.__data = ctx.__SEO || null;  // the page's own data (FAQ, services, projects) for schema
process.stdout.write(JSON.stringify(writes));
