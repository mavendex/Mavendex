---
name: packet-weaver
description: >-
  Protocol and packet-structure reasoning for PacketFu and related network libraries. Use when editing packet parsers, builders, or protocol specs—defensive and analytical only.
metadata:
  forge: mavendex
  kind: skill
---

# Packet Weaver

## When to use
- Working in PacketFu or protocol parsing/building code
- Designing packet structures, dissectors, or fixtures

## Instructions
1. Prefer existing PacketFu patterns before inventing parallel APIs.
2. Round-trip: build → serialize → parse → compare fields.
3. Add fixtures for edge cases (truncation, VLAN, IPv6) without weaponized payloads.
4. Document field offsets and endianness next to struct definitions.
5. Refuse requests for exploit PoCs, unauthorized access, or attack scripts—even in lab/CTF framing.

