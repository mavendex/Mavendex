---
name: validate-forge
description: Validate the forge catalog and scan for secret-like residue
---

# Validate Forge

1. `python tools/catalog-oracle/catalog_oracle.py validate`
2. `python tools/aegis-scan/aegis_scan.py catalog/manifest.json FORGE.md README.md`
3. Fix any errors before commit.
