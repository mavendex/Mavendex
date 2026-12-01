---
id: enochian-codec
mythic: Enochian Codec
plain: Serialization & Schema Codec
lineage: Enochian × codecs/schemas
kind: core
safety: defensive-friendly
---

# Enochian Codec (Serialization & Schema Codec)

> Speak angelic wire formats with strict encode/decode round-trips.

**Lineage:** Enochian × codecs/schemas

## Practices

1. Round-trip every new schema with fixtures.
2. Version codecs; reject unknown critical fields explicitly.
3. Document endianness and nullability.
4. Prefer boring formats (JSON/protobuf) unless the domain demands more.
