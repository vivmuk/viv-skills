# Harness Anatomy

A harness is the runtime around a model: it assembles context, exposes and executes tools, governs permissions, persists state and decides when the agent stops. Use these layers as the checklist for a harness edition. Only claim what the evidence supports.

## 1. Interface and session model

- CLI, IDE, desktop, mobile, browser extension, chat or headless API?
- Session vs turn vs step; streaming; can the user steer mid-run?
- Who owns the conversation history and compaction?

## 2. Loop and planning

- ReAct loop, plan-and-execute, planner/critic, reflection, tree search, background daemon?
- Max steps/turns, stopping conditions, continuation after limits, approval interrupts.
- Is planning a real tool with persisted state, or a prompt instruction?

## 3. Tools and execution

- Tool schema generation, names, descriptions, argument validation, error text.
- Parallel tool calls; result truncation; image/binary handling; MCP and external tools.
- Does the prompt describe the tool, or does code/schema enforce it?

## 4. Context and compaction

- System-prompt assembly: static blocks, dynamic blocks, builders, ordering, cache boundary.
- Project memory (`AGENTS.md`, `CLAUDE.md`), skills, user context, environment state.
- Compaction ladder: proactive, reactive, snip, tool-result collapse, remote compaction.
- Token accounting and what triggers a rebuild.

## 5. Memory, state and resume

- Session persistence, checkpoints, crash recovery, resumable jobs, idempotency.
- Durable memory lifecycle, files and artifacts, provenance/lineage.
- What is per-turn, per-session, per-project or global?

## 6. Orchestration

- Subagents, specialists, reviewers, parallel fan-out and merge policy.
- Model routing and per-task model choice; fallback models.
- Who sees the parent context? What is passed and what is hidden?

## 7. Permissions, consent and sandboxing

- Approval gates, allowlists, read-only vs write, risk classification, blast radius.
- Sandbox boundary, filesystem/network limits, secrets isolation, hooks.
- Human-in-the-loop for cost, destructive actions and external side effects.

## 8. Observability, economics and evals

- Trace/event log, run reports, timing, token and cost accounting, budget caps.
- Benchmarks and eval harnesses; routing feedback loops.
- Telemetry scope: what is recorded, retained and sent where?

## 9. Failure handling

- Retries and backoff, timeouts, fallbacks, malformed tool calls, provider policy errors.
- Distinguishing user cancellation, model refusal, provider restriction and local error.
- What happens when a long job outlives the page or the process?

## 10. Distribution and extension

- Packaging, config files, hooks, plugins, skills, update channel.
- What is official, open-source, leaked or reconstructed.

## Patterns worth naming

- **Prompt as generated code** — system prompt assembled from section builders, not a static file.
- **Cache boundary** — static prefix cached; dynamic context appended per session/turn.
- **Tool schema as contract** — the description and validation live together.
- **Compaction ladder** — several strategies for different failure modes.
- **Checkpoint / resume** — durable state and job ids so restarts do not duplicate paid work.
- **HITL gate** — approval before spending or destructive actions.
- **Skill registry / hook system** — behaviour added by plugins with ordering and shadowing.
- **Model router** — per-task model selection with fallback and learned routing.

## Evidence checklist

For every harness claim, record: source kind (source map, npm package, repo, docs, research post, prompt dump), version/commit, date, what exactly it shows, and whether the claim is confirmed or inferred.
