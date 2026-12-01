# Idea Reservoir — keep colliding

Unbuilt or half-dreamed inventions. Agents: pick one, implement, catalog, validate.

## Friction → Ancient × Future

| Friction | Ancient | Future | Working title |
|----------|---------|--------|---------------|
| Agent amnesia mid-task | Mnemosyne | Session snapshots | Memory Amphora |
| Tool thrash / N+1 calls | Leyline | Batch RPC | Ley Bundle |
| Ambiguous pronouns in tickets | Oracle of Delphi | Coreference resolution | Delphi Binder |
| Silent partial failures | Cassandra | Structured error bus | Cassandra Bus |
| Over-eager refactors | Gordian Knot | AST surgical patches | Gordian Scalpel |
| Docs drift from code | Scribe monks | Docstest / doctest CI | Scriptorium CI |
| Env snowflakes | Philosopher's Stone | Reproducible builds | Stone Image |
| Prompt injection | Salt circle | Taint tracking | Taint Salt |
| Multi-agent conflict | Council of Elders | CRDT consensus | Elder CRDT |
| Infinite regenerate loops | Ouroboros hunger | Circuit breakers | Hunger Brake |
| Brand voice drift | Muse | Style embeddings | Muse Lint |
| Dead feature flags | Necropolis | Flag archaeology | Flag Necropolis |
| Clock skew bugs | Chronos | Hybrid logical clocks | HLC Sundial |
| Schema migration fear | Phoenix | Expand/contract | Phoenix Migrate |
| Accessibility afterthought | Themis | A11y gates | Themis Gate |
| Observability gaps | Argus | OpenTelemetry | Argus OTEL |
| Dependency confusion | Doppelgänger | Lockfile attestations | Twin Seal |
| Human approval fatigue | Sphinx | Risk-tiered prompts | Sphinx Gate |
| Half-finished PRs | Penelope | Weave/unweave checklist | Penelope Loom |
| Cross-repo inconsistency | Yggdrasil | Monorepo/multi-remote map | World Tree Map |

## Wilder collisions

- **Astral Diff** — compare two agent timelines on the same task; pick the stronger lineage.
- **Chalice of Quorum** — require N independent tool confirmations before destructive ops.
- **Iron Rose** — beautiful API errors that stay machine-parseable.
- **Moonphase Deploy** — deploy cadence tied to risk windows (metaphor for change freezes).
- **Tesseract README** — README that projects different faces for human vs agent readers.
- **Wyrd Graph** — fate/probability graph of likely failure modes before coding.
- **Echolalia Guard** — detect when the agent is parroting the user without understanding.
- **Palimpsest Patch** — layered diffs that keep prior intent visible in review.
- **Hearth Protocol** — warm start: restore the last known-good mental model in ≤10 lines.
- **Riddle Tests** — tests written as riddles the implementation must answer.
- **Mercurial Capstone** — final message that must include proof links or it is incomplete.
- **Velvet Rope API** — public vs private surface enforcement via lint.
- **Ghost Fixture** — fixture that captures absence (timeouts, 404s) as first-class.
- **Candelabra Profiler** — illuminate the hottest candle (hot path) without floodlight dashboards.
- **Hermetic CI** — as in PR description, so in CI gates; mismatch fails the build.

## Product spirits (Maven Dex Corps)

- **Magickqal Concierge Skill** — hall etiquette + matchmaking UX voice.
- **Felon Luv Pulse Skill** — live energy copy without sleaze.
- **Dressing Kit Linter** — enforce PATTERN-BOOK tokens in CSS/HTML.
- **PacketFu Round-Trip Skill** — already seeded as packet-weaver; deepen with tool.
- **Corp Herald** — announce releases in brand voice from conventional commits.

## How to pull from the reservoir

```bash
python tools/sigil-forge/sigil_forge.py "your friction" -n 9
python tools/golem-seed/golem_seed.py skill your-id --description "..."
# implement → catalog → validate
```
