# Edition Format

The existing editions are self-contained, mobile-first HTML emails: dark terminal palette, monospace body, one column, roughly 680px max width. Keep the same information architecture so the series stays comparable week to week.

## Header

- Badge: `SYSTEM PROMPT LAB` + edition number.
- Title: `#N — <Product / surface>` (for example, `#24 — Claude Mobile iOS`).
- Subtitle: product and surface.
- Meta grid: product, version/model, captured date, source type, confidence.
- Pills: `system prompt` / `harness` / `leaked` / `open-source` / `official`.

## Body sections

1. **One-screen version** — 3–5 bullets with the single most important finding.
2. **The system prompt (or harness)** — minimal primary excerpt in a scrollable prompt block with source label. For a harness-only edition, show the tool schema/loop evidence instead.
3. **Harness anatomy** — always include when evidence exists, using the layers from `harness-anatomy.md`:
   - loop and planning
   - tools and execution
   - context and memory
   - permissions and safety
   - orchestration and state
   Mark each as prompt-enforced, schema-enforced, runtime-enforced, or unknown.
4. **Deep dive** — 2–4 short, specific sections explaining the design bet and its trade-off. Name the architecture.
5. **Evolution** — optional; only with two real versions.
6. **Takeaways worth stealing** — actionable patterns another harness builder can use.
7. **Not worth copying** — what fails, for whom, and why.
8. **Leak radar** — recent system-prompt or harness leaks from the last 7 days, with source and confidence. If none: "No new harness leak found this week."
9. **Sources & confidence** — numbered sources, capture dates, labels and caveats.

## Style rules

- Self-contained HTML: inline CSS, no external fonts or scripts required; readable on a phone.
- Quote sparingly and accurately; preserve code blocks as preformatted text.
- Every claim is traceable to a source or labelled as analysis.
- Optional key visual (e.g. an infographic) should serve the argument, not replace it.
- Podcast episode: multi-voice, 8–12 minutes, summarizes that week's editions and cites edition numbers.
