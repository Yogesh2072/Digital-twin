"""Styling constants for the digital twin Gradio app.

The idea: two discs, gold and blue, that overlap in purple. They are the logo,
the avatar and the "thinking" animation, and they slide together as you type.
"""

GOLD = "#ecad0a"
BLUE = "#209dd7"
PURPLE = "#753991"

EXAMPLES = [
    "Tell me about your background and experience.",
    "What kinds of projects are you working on now?",
    "What are your strongest technical skills?",
    "How can I get in touch with you?",
]

CSS = """
/* ---------- Colours and type ---------- */
:root {
  --twin-gold: #ecad0a;
  --twin-blue: #209dd7;
  --twin-purple: #753991;
  --twin-ink: #17122b;            /* text on gold or blue */

  --twin-bg: #1a1530;
  --twin-surface: #272042;
  --twin-surface-hover: #342b56;
  --twin-border: #40366a;
  --twin-text: #f1eefb;
  --twin-muted: #aaa1c9;
  --twin-link: #f6c344;
  --twin-code-bg: #120e24;

  --twin-display: 'Bricolage Grotesque', 'Bricolage Grotesque Variable', 'Trebuchet MS', sans-serif;
  --twin-body: 'Instrument Sans', 'Instrument Sans Variable', 'Segoe UI', system-ui, sans-serif;
  --twin-mono: ui-monospace, 'SF Mono', 'Cascadia Code', Menlo, Consolas, monospace;
}

/* Light mode: Gradio adds `.dark` to <body> when dark; absence = light. */
body:not(.dark) {
  --twin-bg: #f1eef9;
  --twin-surface: #ffffff;
  --twin-surface-hover: #e6e0f5;
  --twin-border: #cfc6e6;
  --twin-text: #211a3b;
  --twin-muted: #645a85;
  --twin-link: #753991;
  --twin-code-bg: #e8e3f5;
}

footer, .built-with, .show-api, .api-docs { display: none !important; }

html, body, gradio-app { background: var(--twin-bg) !important; }

/* ---------- Page ---------- */
.gradio-container {
  background: var(--twin-bg) !important;
  color: var(--twin-text) !important;
  font-family: var(--twin-body) !important;
  width: 100% !important;
  max-width: 820px !important;
  min-width: 0 !important;
  margin: 0 auto !important;
  padding: 0 !important;
}
.gradio-container .main { padding: 20px 24px 24px !important; max-width: 100% !important; }
.gradio-container * { min-width: 0; }
.gradio-container .block, .gradio-container .form, .gradio-container .gr-group,
.gradio-container .styler {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}

/* ---------- Title and the twin mark ----------
   One heading, two states. Before the first message it is the hero; once the
   conversation starts it shrinks into a compact header.
   --d is the disc size, --gap the distance between the two centres. */
.gradio-container .block:has(h1) { overflow: visible !important; padding: 0 !important; }
.gradio-container h1 {
  --d: 28px;
  --gap: 14px;
  position: relative;
  margin: 0 !important;
  padding: 2px 0 2px 56px !important;
  text-align: left !important;
  color: var(--twin-text) !important;
  font-family: var(--twin-display) !important;
  font-size: 22px !important;
  font-weight: 700 !important;
  line-height: 1.3 !important;
  letter-spacing: -0.02em !important;
}
.gradio-container h1::before, .gradio-container h1::after {
  content: '';
  position: absolute;
  top: calc(50% - var(--d) / 2);
  left: 0;
  width: var(--d);
  height: var(--d);
  border-radius: 50%;
}
/* Gold disc; the purple lens is painted where the blue disc sits behind it. */
.gradio-container h1::before {
  z-index: 1;
  background: radial-gradient(circle calc(var(--d) / 2) at calc(50% + var(--gap)) 50%,
    var(--twin-purple) 98%, transparent 100%) var(--twin-gold);
}
.gradio-container h1::after { background: var(--twin-blue); left: var(--gap); }

.contain:has(.placeholder-content) h1 {
  --d: clamp(112px, 20vh, 176px);
  --gap: calc(var(--d) * (0.78 - 0.5 * var(--twin-merge, 0)));
  padding: calc(var(--d) + 8vh + 24px) 0 0 !important;
  text-align: center !important;
  font-size: clamp(44px, 9vw, 76px) !important;
  font-weight: 800 !important;
  line-height: 1 !important;
  letter-spacing: -0.045em !important;
}
.contain:has(.placeholder-content) h1::before,
.contain:has(.placeholder-content) h1::after { top: 8vh; transition: left 0.35s ease-out, background 0.35s; }
.contain:has(.placeholder-content) h1::before { left: calc(50% - var(--d) / 2 - var(--gap) / 2); }
.contain:has(.placeholder-content) h1::after { left: calc(50% - var(--d) / 2 + var(--gap) / 2); }

/* On the start screen the chat area only takes the space left over, so the
   message box is always visible. */
.contain:has(.placeholder-content) .block:has(.bubble-wrap) {
  height: auto !important;
  min-height: 0 !important;
  flex: 1 1 0 !important;
}

/* ---------- Chat area ---------- */
.gradio-container .block:has(.bubble-wrap) { overflow: hidden !important; }
.block:has(.bubble-wrap) > .wrapper { display: flex !important; flex-direction: column; }
.block:has(.bubble-wrap) [data-testid="block-label"],
.block:has(.bubble-wrap) .progress-text { display: none !important; }
.block:has(.bubble-wrap) [data-testid="status-tracker"] { background: transparent !important; border: 0 !important; }
.bubble-wrap { background: transparent !important; flex: 1 1 auto; padding: 0 !important; }
.message-wrap { padding: 4px 4px 20px !important; gap: 0 !important; }

/* ---------- Suggested questions ---------- */
.placeholder-content { justify-content: flex-start !important; padding: 4px !important; }
.placeholder-content .examples {
  display: flex !important;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10px !important;
  max-width: 764px;
  margin: 28px auto 0 !important;
  padding: 0 !important;
}
.placeholder-content .example, .examples td button, [data-testid="examples"] button {
  width: auto !important;
  min-height: 44px !important;
  padding: 10px 18px !important;
  background: var(--twin-surface) !important;
  border: 1px solid transparent !important;
  border-radius: 22px !important;
  box-shadow: none !important;
  transform: none !important;
  cursor: pointer;
}
.placeholder-content .example *, .examples td button {
  color: var(--twin-text) !important;
  font-family: var(--twin-body) !important;
  font-size: 15px !important;
  line-height: 1.4 !important;
  text-align: left !important;
}
.placeholder-content .example * { margin: 0 !important; padding: 0 !important; }
.placeholder-content .example { display: flex !important; align-items: center !important; }
.placeholder-content .example:hover, .examples td button:hover {
  background: var(--twin-surface-hover) !important;
  border-color: var(--twin-blue) !important;
}

/* ---------- Messages ---------- */
.message-row {
  position: relative;
  max-width: 100% !important;
  margin: 18px 0 0 !important;
  background: transparent !important;
}
.message-row .message {
  max-width: 100% !important;
  margin: 0 !important;
  padding: 0 !important;
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}
/* Visitor: a blue bubble on the right. */
.message-row.user-row { align-self: flex-end !important; max-width: min(80%, 560px) !important; }
.message-row.user-row .message .message {
  padding: 11px 18px !important;
  background: var(--twin-blue) !important;
  border-radius: 22px 22px 6px 22px !important;
}
.message-row.user-row .message, .message-row.user-row .message .prose,
.message-row.user-row .message .prose * { color: var(--twin-ink) !important; }

/* Twin: open text beside the mark, so long answers read like a page. */
.message-row.bot-row { width: 100% !important; padding-left: 50px !important; }
.message-row.bot-row .flex-wrap, .message-row.bot-row .message { width: 100% !important; }
.message-row.bot-row::before, .message-row.bot-row::after {
  content: '';
  position: absolute;
  top: 3px;
  left: 0;
  width: 20px;
  height: 20px;
  border-radius: 50%;
}
.message-row.bot-row::before {
  z-index: 1;
  background: radial-gradient(circle 10px at calc(50% + 11px) 50%,
    var(--twin-purple) 96%, transparent 100%) var(--twin-gold);
}
.message-row.bot-row::after { left: 11px; background: var(--twin-blue); }

/* ---------- Text inside messages ---------- */
.message-row, .message-row .message, .message-row .prose,
.message-row .prose *:not(.code_wrap *) { opacity: 1 !important; }
.message-row .prose { display: block; font-family: var(--twin-body) !important; }
.message-row .prose, .message-row .prose p, .message-row .prose li,
.message-row .prose td, .message-row .prose th {
  font-size: 16px !important;
  line-height: 1.6 !important;
}
.message-row.bot-row .prose, .message-row.bot-row .prose :is(p, li, td, th, strong, h1, h2, h3, h4) {
  color: var(--twin-text) !important;
}
.message-row .prose > * { margin: 0 0 12px !important; }
.message-row .prose > *:last-child { margin-bottom: 0 !important; }
.message-row .prose :is(ul, ol) { padding-left: 22px !important; }
.message-row .prose ul { list-style: disc !important; }
.message-row .prose li { margin: 0 0 4px !important; }
.message-row .prose li::marker { color: var(--twin-blue); }
/* Headings in an answer must not pick up the page title's styling. */
.message-row .prose :is(h1, h2, h3, h4) {
  padding: 0 !important;
  font-family: var(--twin-display) !important;
  font-size: 19px !important;
  line-height: 1.3 !important;
}
.message-row .prose h1::before, .message-row .prose h1::after { display: none; }
.message-row.bot-row .prose a {
  color: var(--twin-link) !important;
  text-decoration: underline;
  text-underline-offset: 3px;
}
.message-row .prose code { font-family: var(--twin-mono) !important; font-size: 14px !important; }
.message-row.bot-row .prose :not(pre) > code {
  padding: 2px 6px !important;
  background: var(--twin-surface) !important;
  border: 0 !important;
  border-radius: 6px !important;
  color: var(--twin-text) !important;
}
.message-row .prose pre {
  margin: 0 !important;
  padding: 16px 48px 16px 18px !important;
  background: var(--twin-code-bg) !important;
  border: 0 !important;
  border-radius: 12px !important;
  overflow-x: auto;
}
.message-row .prose pre code { padding: 0 !important; background: transparent !important; }
.message-row .prose table { width: auto !important; border: 0 !important; border-collapse: collapse !important; }
.message-row .prose tr { background: transparent !important; border: 0 !important; }
.message-row .prose :is(th, td) {
  padding: 8px 28px 8px 0 !important;
  background: transparent !important;
  border: 0 !important;
  border-bottom: 1px solid var(--twin-border) !important;
  text-align: left !important;
}

/* ---------- Thinking: the discs circle each other ---------- */
.message.pending {
  position: relative;
  width: 60px !important;
  height: 28px !important;
  min-height: 0 !important;
  margin: 18px 0 0 !important;
  padding: 0 !important;
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}
.container:has(> .message.pending) { margin: 0 !important; }
.message.pending .dots { display: none !important; }
.message.pending::before, .message.pending::after {
  content: '';
  position: absolute;
  top: 3px;
  left: 6px;
  width: 20px;
  height: 20px;
  border-radius: 50%;
  animation: twin-orbit 1.5s linear infinite;
}
.message.pending::before { background: var(--twin-gold); }
.message.pending::after { background: var(--twin-blue); animation-delay: -0.75s; }
@keyframes twin-orbit {
  0%   { transform: translateX(-6px) scale(1);     z-index: 1; }
  25%  { transform: translateX(6px)  scale(1.15);  z-index: 2; }
  50%  { transform: translateX(18px) scale(1);     z-index: 1; }
  75%  { transform: translateX(6px)  scale(0.8);   z-index: 0; }
  100% { transform: translateX(-6px) scale(1);     z-index: 1; }
}

/* ---------- Small icon buttons (copy, retry, undo, clear) ---------- */
.icon-button-wrapper {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}
.icon-button-wrapper > *::before, .icon-button-wrapper > *::after { display: none !important; }
.icon-button-wrapper > * { border-inline: 0 !important; }
.message-buttons .icon-button-wrapper { margin: 0 !important; }
.icon-button-wrapper.top-panel {
  position: static !important;
  align-self: flex-end;
  flex: 0 0 auto;
  margin: 0 !important;
}
.icon-button {
  width: 32px !important;
  height: 32px !important;
  padding: 0 !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  background: transparent !important;
  border: 0 !important;
  border-radius: 50% !important;
  color: var(--twin-muted) !important;
}
.icon-button:hover { background: var(--twin-surface) !important; color: var(--twin-text) !important; }
.message-buttons { margin: 2px 0 0 !important; }
.message-buttons-left { margin-left: 42px !important; }

/* ---------- Message box ---------- */
.input-container {
  display: flex !important;
  align-items: flex-end !important;
  gap: 8px !important;
  padding: 7px !important;
  background: var(--twin-surface) !important;
  border: 1px solid var(--twin-border) !important;
  border-radius: 30px !important;
}
.input-container:focus-within {
  border-color: var(--twin-gold) !important;
  box-shadow: 0 0 0 1px var(--twin-gold) !important;
}
.block:has(> label .input-container) { padding: 1px !important; overflow: visible !important; }
.form:has(.input-container), .styler:has(.input-container),
.gr-group:has(.input-container) { overflow: visible !important; }
textarea, input[type="text"] {
  color: var(--twin-text) !important;
  font-family: var(--twin-body) !important;
  font-size: 16px !important;      /* below 16px, iOS zooms the page on focus */
  line-height: 1.5 !important;
}
.input-container textarea {
  padding: 10px 8px 10px 16px !important;
  background: transparent !important;
  border: 0 !important;
  outline: none !important;
  box-shadow: none !important;
}
textarea::placeholder, input::placeholder { color: var(--twin-muted) !important; opacity: 1; }

.submit-button, .stop-button {
  flex: 0 0 44px !important;
  width: 44px !important;
  height: 44px !important;
  min-height: 0 !important;
  margin: 0 !important;
  padding: 0 !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  background: var(--twin-gold) !important;
  border: 0 !important;
  border-radius: 50% !important;
  box-shadow: none !important;
  color: var(--twin-ink) !important;
  cursor: pointer;
}
.submit-button:hover, .stop-button:hover { background: #ffc73a !important; }
.submit-button svg, .stop-button svg { width: 20px !important; height: 20px !important; color: var(--twin-ink) !important; }

/* Regular buttons, if you add any with gr.Button */
button.lg, button.md, button.sm {
  border-radius: 22px !important;
  font-family: var(--twin-body) !important;
}
button.primary { background: var(--twin-gold) !important; border: 0 !important; color: var(--twin-ink) !important; }

/* ---------- Focus, scrollbar, selection ---------- */
button:focus-visible, a:focus-visible {
  outline: 2px solid var(--twin-gold) !important;
  outline-offset: 2px !important;
}
.bubble-wrap { scrollbar-width: thin; scrollbar-color: var(--twin-border) transparent; }
::selection { background: var(--twin-gold); color: var(--twin-ink); }

/* ---------- Small screens ---------- */
@media (max-width: 640px) {
  .gradio-container .main { padding: 14px 14px 16px !important; }
  .message-row.user-row { max-width: 88% !important; }
  .message-row.bot-row { padding-left: 0 !important; padding-top: 32px !important; }
  .message-buttons-left { margin-left: -8px !important; }
  .placeholder-content .examples { gap: 8px !important; }
  .placeholder-content .example { width: 100% !important; }
}

/* ---------- Reduced motion ---------- */
@media (prefers-reduced-motion: reduce) {
  .gradio-container h1::before, .gradio-container h1::after { transition: none !important; }
  .message.pending::before, .message.pending::after { animation: none; }
  .message.pending::after { transform: translateX(11px); }
}
"""

JS = """
() => {
  document.title = 'Digital Twin';

  // Fonts. If they can't load, the CSS falls back to system fonts.
  const fonts = document.createElement('link');
  fonts.rel = 'stylesheet';
  fonts.href = 'https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700..800&family=Instrument+Sans:wght@400..700&display=swap';
  document.head.appendChild(fonts);

  // Lets the purple overlap animate smoothly as the discs move.
  try {
    CSS.registerProperty({ name: '--twin-merge', syntax: '<number>', inherits: true, initialValue: '0' });
  } catch (e) { /* already registered, or not supported */ }
  const root = document.documentElement;
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
    root.style.transition = '--twin-merge 0.35s ease-out';
  }

  const messageBox = () =>
    document.querySelector('.input-container textarea') || document.querySelector('textarea');

  // The discs move closer together as the visitor types.
  const updateMerge = () => {
    const box = messageBox();
    const merge = box ? Math.min(box.value.length / 60, 1) : 0;
    root.style.setProperty('--twin-merge', merge.toFixed(2));
  };
  document.addEventListener('input', updateMerge);

  // Focus the message box on load and after each reply. Skipped on touch
  // screens, where it would keep popping the keyboard open.
  const canFocus = matchMedia('(pointer: fine)').matches;
  const focusInput = () => {
    const box = messageBox();
    if (canFocus && box) box.focus();
  };
  setTimeout(focusInput, 300);

  const watchTextarea = (area) => {
    if (area.dataset.twinWatched) return;
    area.dataset.twinWatched = '1';
    let wasDisabled = area.disabled || area.readOnly;
    new MutationObserver(() => {
      const isDisabled = area.disabled || area.readOnly;
      if (wasDisabled && !isDisabled) focusInput();
      wasDisabled = isDisabled;
    }).observe(area, { attributes: true, attributeFilter: ['disabled', 'readonly'] });
  };

  const scan = () => {
    document.querySelectorAll('textarea').forEach(watchTextarea);
    updateMerge();
  };
  setTimeout(scan, 500);
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
}
"""