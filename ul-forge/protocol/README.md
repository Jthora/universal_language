# UL Transceiver Protocol v1.0

> Wire protocol for carrying Universal Language structures between agents, as GIR documents.

Universal means the universe itself: Universal Language is the language that emerges naturally
anywhere the mathematics is the same. A structure sent with this protocol is built from the
definitions of the symbol features, so the receiver can rebuild it at its own end, and what it
means is what those definitions and their relationships produce. The protocol carries the
structure; it adds no meaning of its own.

## Read first

1. [`../../ONTOLOGY.md`](../../ONTOLOGY.md): the frame.
2. [`../../ONTOLOGY-AI-ADDENDUM.md`](../../ONTOLOGY-AI-ADDENDUM.md): for AI readers. The words
   your training will reach for and what to use instead, and the assumptions you bring.
3. [`../../fluency/LOADER.md`](../../fluency/LOADER.md): the fluency bundle. How a construction
   becomes a computed key, and one record per key.

## Overview

The UL Transceiver Protocol lets AI systems exchange UL structures encoded as GIR documents. It is
**transport-agnostic**: the same message format works over HTTP, WebSocket, stdio, message queues
or any byte stream.

## Wire format

Messages are JSON objects conforming to `ul-transceiver.schema.json`:

```json
{
  "version": "1.0",
  "message": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "timestamp": "2025-01-15T10:30:00Z",
    "sender": {
      "id": "agent-alpha",
      "capabilities": ["parse", "validate", "render"]
    },
    "intent": "assert",
    "payload": {
      "format": "gir",
      "content": { "ul_gir": "1.0", "root": "n0", "nodes": [...], "edges": [...] }
    },
    "context": {
      "conversation_id": "conv-uuid",
      "domain": "physics.thermodynamics"
    }
  }
}
```

## Intent types

| Intent | Direction | What it does | Expected payload |
|--------|-----------|-------------|-----------------|
| `assert` | Sender → Receiver | sends a structure the sender asserts | GIR or UL-Script |
| `query` | Sender → Receiver | asks whether a structure holds | GIR (may be partial) |
| `propose` | Sender → Receiver | offers a structure for agreement | GIR + the schema's `confidence` field |
| `refine` | Sender → Receiver | changes a structure sent earlier | GIR diff |
| `validate_request` | Sender → Receiver | asks the receiver to validate | GIR |
| `validate_response` | Receiver → Sender | returns the validation result | ValidationResult |
| `capability_advertisement` | Any | announces the operations supported | capability list |
| `ack` | Receiver → Sender | acknowledges receipt | reference to the message ID |

## Conversation flow

```
Agent A                          Agent B
  │                                │
  │── capability_advertisement ──► │
  │◄── capability_advertisement ──│
  │                                │
  │── assert (GIR) ──────────────►│
  │◄── ack ───────────────────────│
  │                                │
  │── propose (GIR, 0.85) ───────►│
  │◄── refine (GIR delta) ────────│
  │── ack ────────────────────────►│
```

## Transport binding

The protocol does not mandate a transport. Implementations should:

1. **Frame messages**: one JSON message per frame (newline-delimited for streams).
2. **Content-Type**: use `application/ul-transceiver+json` for HTTP.
3. **Ordering**: use `context.sequence_number` where order matters.
4. **Discovery**: make `capability_advertisement` the first exchange.

## Libraries

| Language | Package | Import |
|----------|---------|--------|
| Rust | `ul-transceiver` | `use ul_transceiver::{ULMessage, Intent, Codec}` |
| TypeScript | `@ul-forge/transceiver` | `import { ULMessage, Codec } from '@ul-forge/transceiver'` |

## Schema

The canonical JSON Schema is `ul-transceiver.schema.json` in this directory.
