# Idea Reservoir — keep colliding

Unbuilt or half-dreamed inventions. Agents: pick one, implement, catalog, validate.

## Implemented (waves 1–5) — do not re-seed blindly

Memory Amphora · Ley Bundle · Delphi Binder · Cassandra Bus · Gordian Scalpel · Elder CRDT · Hunger Brake · Muse Lint · Flag Necropolis · HLC Sundial · Phoenix Migrate · Themis Gate · Argus OTEL · Twin Seal · Sphinx Gate · Penelope Loom · World Tree Map · Astral Diff · Chalice of Quorum · Iron Rose · Moonphase Deploy · Tesseract README · Wyrd Graph · Echolalia Guard · Palimpsest Patch · Hearth Protocol · Riddle Tests · Mercurial Capstone · Velvet Rope · Ghost Fixture · Candelabra Profiler · Hermetic CI · Magickqal Concierge · Felon Luv Pulse · Dressing Kit Lint · Corp Herald · Mimir Well · Raven Courier · Valkyrie Triage · Runescript IR · Aether Bus · Packet Roundtrip · Scriptorium CI · Stone Image · Taint Salt

## Still in the mist

| Friction | Ancient | Future | Working title |
|----------|---------|--------|---------------|
| Spec ↔ UI drift | Glamour | Visual regression | Glamour Diff |
| Onboarding cold start | Hestia | Product tours as code | Hearth Tour |
| Cost/token blowups | Dragon hoard | Budget controllers | Dragon Ledger |
| Model routing confusion | Two-faced Janus | Router policies | Janus Router |
| Eval dataset rot | Mummy | Dataset versioning | Mummy Archive |
| Shadow traffic risk | Doppelgänger | Dark launch | Shadow Twin |
| Localization debt | Babel | i18n graph | Babel Graph |
| Feature ownership fog | Heraldry | CODEOWNERS living map | Coat of Arms |
| SSL/TLS misconfig | Aegis scale | Config lint | Scale Polish |
| Data retention fog | River Lethe | TTL policies | Lethe Policy |
| Search relevance thrash | Sibyl | Ranking evals | Sibyl Rank |
| Mobile/web parity | Castor & Pollux | Shared design tokens | Twin Tokens |

## Wilder collisions (unbuilt)

- **Glamour Diff** — screenshot/DOM oracle for brand surfaces.
- **Dragon Ledger** — token/cost budgets with hard stops.
- **Janus Router** — policy for which model/tool path to take.
- **Mummy Archive** — pin eval fixtures so they cannot silently rot.
- **Shadow Twin** — dark-launch comparisons without prod harm.
- **Babel Graph** — missing translation edge detector.
- **Coat of Arms** — ownership map that fails PRs without stewards.
- **Lethe Policy** — retention/TTL as code.
- **Sibyl Rank** — ranking quality hillclimb loops.
- **Styx Ferry** — safe data export/redaction boat across environments.
- **Icarus Ceiling** — complexity budgets; fail when wings melt (cyclomatic/file size).
- **Ariadne Thread** — always leave a runnable path out of the maze.
- **Hydra Patch** — fix one bug, assert two sibling heads cannot regrow.
- **Chimera API** — compose APIs without creating monster contracts.
- **Pegasus Deploy** — instant preview environments that truly fly (and land).

## How to pull from the reservoir

```bash
python3 tools/sigil-forge/sigil_forge.py "your friction" -n 9
python3 tools/golem-seed/golem_seed.py skill your-id --description "..."
# implement → catalog → validate
```
