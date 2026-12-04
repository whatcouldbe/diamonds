# Setting up Diamonds in GitHub Copilot

Diamonds runs in GitHub Copilot in VS Code with no setup script.

## Get started

1. Clone or download this repository.
2. In VS Code, choose **File → Open Folder…** and open the Diamonds folder.
3. Open Copilot Chat and switch it to **Agent**. A strong model gives the best coaching.
4. Say hello. Diamonds opens the conversation from there.

Copilot reads `AGENTS.md` at the top of the Diamonds folder, which points it at the same `core/` files every other tool uses.

## If Diamonds doesn't introduce itself

Check that the VS Code setting `chat.useAgentsMdFile` is on. It is on by default.

## Keeping a project record

Diamonds asks before it records anything. Today, when you say yes, it writes a `diamonds-vault/` folder into the project you're working on (never into the Diamonds folder itself). Writing to your team's own tool, such as Azure DevOps, is planned.
