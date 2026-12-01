# Idea Reservoir — keep colliding

Unbuilt or half-dreamed inventions. Agents: pick one, implement, catalog, validate.

## Implemented (waves 1–6)

Waves 1–5 plus mist-clearing wave 6: Dragon Ledger · Janus Router · Glamour Diff · Hearth Tour · Mummy Archive · Shadow Twin · Babel Graph · Coat of Arms · Scale Polish · Lethe Policy · Sibyl Rank · Twin Tokens · Styx Ferry · Icarus Ceiling · Ariadne Thread · Hydra Patch · Chimera API · Pegasus Deploy · ops-oracle plugin

## Still in the mist

| Friction | Ancient | Future | Working title |
|----------|---------|--------|---------------|
| License compliance fog | Codex Hammurabi | SBOM/license gates | Hammurabi SBOM |
| Chaos in prod-like envs | Loki | Controlled fault injection | Loki Fault (safe envs) |
| Prompt/version drift | Palimpsest v2 | Prompt registries | Prompt Reliquary |
| Multi-cloud identity mash | Proteus | Workload identity map | Proteus Identity |
| GraphQL sprawl | Hydra schema | Schema lint/budgets | Schema Hydra |
| Cache invalidation lies | Maya | Explicit purge rites | Maya Cache |
| Feature store skew | Anansi | Training/serving skew checks | Anansi Skew |
| Consent/UX dark patterns | Ma'at | Consent lint | Maat Consent |
| Binary artifact provenance | Seal of Solomon | Sigstore-style attest | Solomon Seal |
| Nested agent recursion | Ouroboros depth | Recursion depth caps | Depth Brake |

## Wilder collisions (unbuilt)

- **Hammurabi SBOM** — license/policy gates as law tablets.
- **Loki Fault** — controlled faults in non-prod only.
- **Prompt Reliquary** — versioned prompts with relics (hashes).
- **Proteus Identity** — workload identity across clouds.
- **Maya Cache** — purge rites that cannot lie.
- **Anansi Skew** — training/serving feature skew detector.
- **Maat Consent** — consent and dark-pattern lint for UX.
- **Solomon Seal** — artifact attestation before ship.
- **Depth Brake** — nested-agent recursion governor.
- **Nexus Loom** — cross-plugin skill dependency graph.
- **Echo Chamber** — detect agents agreeing without evidence.
- **Glass Observatory** — read-only prod inspection playbooks.
- **Seed Vault** — reproducible RNG/seeds for evals.
- **Karma Ledger** — reliability score from incident history.

## How to pull from the reservoir

```bash
python3 tools/sigil-forge/sigil_forge.py "your friction" -n 9
python3 tools/golem-seed/golem_seed.py skill your-id --description "..."
# implement → catalog → validate
```
