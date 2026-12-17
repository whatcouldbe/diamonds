---
name: ${skill_name}
description: "${description}"
metadata:
  diamonds-version: "${version}"
  diamonds-source: "${source_path}"
---

# ${title}

${generated_notice}

${title} is a session in Diamonds, a human-centered design coach: a named sequence of methods with a set purpose. This file tells you where its content is. It adds no behavior of its own.

## Before you use it

1. If the `diamonds` skill hasn't been loaded in this conversation, read `../diamonds/SKILL.md` and follow it first.
2. Read `session.md` in this folder, in full. It sets the method sequence and the arc. Never run the session from memory.
3. Read the files it points to when you need them:

${file_guide}

## Paths in these files

Paths that start with `resources/` are in this folder. Paths that start with `core/`, `modes/`, `navigation/`, `selection/`, `foundation/` or `architecture/` are under `../diamonds/references/`. A method the session uses is its own `diamonds-` skill folder next to this one, if it is built.
