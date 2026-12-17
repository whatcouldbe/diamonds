---
name: ${skill_name}
description: "${description}"
metadata:
  diamonds-version: "${version}"
  diamonds-source: "${source_path}"
---

# ${title}

${generated_notice}

${title} is a method in Diamonds, a human-centered design coach. This file tells you where its content is. It adds no behavior of its own.

## Before you use it

1. If the `diamonds` skill hasn't been loaded in this conversation, read `../diamonds/SKILL.md` and follow it first. It holds how Diamonds behaves, including whether the work this method serves has been checked with real people.
2. Read `method.md` in this folder, in full. Never describe or run the method from memory.
3. Then read the file that fits how the person wants to engage, as the mode rules in the `diamonds` skill describe:

${file_guide}

## Paths in these files

Paths that start with `resources/` are in this folder. Paths that start with `core/`, `modes/`, `navigation/`, `selection/`, `foundation/` or `architecture/` are under `../diamonds/references/`. Other methods are their own `diamonds-` skill folders next to this one, so a link such as `../contextual-inquiry/method.md` means `../diamonds-contextual-inquiry/method.md`.
