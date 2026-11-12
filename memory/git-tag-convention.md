---
name: git-tag-convention
description: dsa-prep tags each agent-vN milestone commit; ask before tagging
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 46e41357-f2df-4660-991b-937878d7a182
  modified: 2026-07-25T15:15:00.790Z
---

In the **dsa-prep** repo, commits that change the coach/agent config use an `agent-vN:` message prefix, and each such milestone gets a matching **lightweight git tag** (`agent-v0`, `agent-v1`, … latest `agent-v12`, 2026-10-07). The tag series is meant to stay continuous and checkout-able.

**Feedback / how to apply:** After I make a commit on this repo, **ask Sam whether to add the matching git tag** (`agent-v<next>`) — don't auto-create it and don't silently skip it. He decides per-commit. Use the next number in sequence; tags are lightweight (`git tag agent-vN <hash>`). Tags stay local unless he asks to `git push --tags`.

**Why:** He curates the tag series himself as rollback/reference points and wants a say each time. Relates to [[response-preferences]] (outline/confirm before acting).
