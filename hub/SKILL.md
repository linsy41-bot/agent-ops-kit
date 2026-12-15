---
name: hub
description: Design or verify a read-only context hub, an append-only mailbox, and tested routes across machines or agent tools. Use when ownership, handoff evidence, or cross-machine context is unclear.
---

## Establish the route

1. Read the [Hub protocol](README.md) and [operating notes](PROTOCOL.md). Identify the authoritative project copy, its one writer, the derived hub copy and the recipient. Check the revision and age of any mirror. Resolve conflicts against the authoritative copy.
2. Choose a tested channel that fits the destination and context. Record untested routes as untested. Write the handoff with its source version, scope, excluded actions and expected receipt.
3. Check that the designated writer owns the outbound direction and has authority to send. A change request carried by a letter still needs authorization at the executing side. Prepare a local draft when transmission is outside scope.
4. Confirm delivery from receiver activity and a receipt. If the channel fails, check whether it arrived before retrying under the protocol. Report queued or unknown status as pending.
5. For approved shared writes, acquire the writer lock, verify the starting revision, write, read back and release the lock. Preserve correspondence history with a new correction letter.
