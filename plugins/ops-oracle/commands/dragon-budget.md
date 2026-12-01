---
name: dragon-budget
description: Initialize and spend a Dragon Ledger attention budget
---

# Dragon Budget

```bash
python3 tools/dragon-ledger/dragon_ledger.py --book .forge/dragon-ledger.json init --budget 20
python3 tools/dragon-ledger/dragon_ledger.py --book .forge/dragon-ledger.json spend --amount 1 --note "explored cores"
python3 tools/dragon-ledger/dragon_ledger.py --book .forge/dragon-ledger.json status
```

When `stopped: true`, hard-stop and summarize.
