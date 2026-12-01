---
id: mummy-archive
mythic: Mummy Archive
plain: Pinned Eval Fixture Vault
lineage: Mummy × dataset versioning
kind: core
safety: defensive-friendly
wave: 6
---

# Mummy Archive (Pinned Eval Fixture Vault)

> Wrap eval fixtures so they cannot silently rot in the tomb.

**Lineage:** Mummy × dataset versioning

## Practices

1. Pin fixture versions/hashes.
2. Fail when golden outputs drift without blessing.
3. Document how to intentionally re-wrap a mummy.
4. Never edit goldens casually in the same PR as the model change without note.
