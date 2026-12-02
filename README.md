# Agent Skills Hub

> The private [agent-hub](https://github.com/palaprut/agent-hub) stores the harness-neutral source. This public hub includes the reusable skills and Codex profiles listed below.

A public, agent-readable collection of skills installed by `palaprut`. Each installable skill is in `skills/<name>/SKILL.md`. AI agents can read those files directly from GitHub, and agents supported by the [skills CLI](https://www.skills.sh/docs) can install them with:

```sh
npx skills@latest add palaprut/agent-skills-hub
```

To install one skill, use `--skill` followed by its name. For example:

```sh
npx skills@latest add palaprut/agent-skills-hub --skill teach
```

| Skill | Purpose |
| --- | --- |
| `code-review` | Review a code diff against repository standards and a spec |
| `find-skills` | Discover agent skills from public repositories |
| [`frontend-design`](skills/frontend-design/SKILL.md) | Plan distinctive visual direction for web interfaces |
| `grill-me` | Interview the user to sharpen a plan or design |
| `grill-with-docs` | Interview and create supporting design documents |
| `handoff` | Summarize a session for another agent |
| `implement` | Implement work from a spec or tickets |
| [`inventor`](skills/inventor/SKILL.md) | Automate Autodesk Inventor with safe COM helpers |
| [`mech-cad`](skills/mech-cad/SKILL.md) | Follow a mechanical CAD workflow and consult manual review references |
| `retro` | Review a coding session for process improvements |
| `skill-hub-sync` | Install a requested skill and sync it to this hub |
| `teach` | Build lessons and learning records |
| `to-spec` | Turn a conversation into a spec |
| `to-tickets` | Break a spec or plan into linked tickets |
| [`unslop`](skills/unslop/SKILL.md) | Remove AI writing patterns while preserving meaning and tone |
| [`ui-ux-pro-max`](skills/ui-ux-pro-max/SKILL.md) | Search UI/UX guidance and generate design systems for web, mobile, and desktop |
| [`web-design-guidelines`](skills/web-design-guidelines/SKILL.md) | Review web interfaces for accessibility and usability |

Some skills refer to companion skills such as `grilling`, `domain-modeling`, `tdd`, `writing-for-agents`, or `setup-matt-pocock-skills`. Install those from [Matt Pocock's upstream skills repository](https://github.com/mattpocock/skills) when a workflow calls for them.

## Codex agents

The hub also backs up user-level agent profiles that can be reused across projects.

- [inventor](agents/codex/inventor.toml) handles Autodesk Inventor CAD work on Windows. It asks before starting CAD work when required design inputs are missing or unclear. It handles trivial, reversible edits directly and uses Copilot CLI for bounded tasks with several steps. Its [workflow helper](agents/codex/inventor-workflow.ps1) records the chosen route and verifies the requested output files before delivery. It requires kilograms, fully defined sketches and features, native assembly constraints, and final verification of saved files.

- [cad-reviewer](agents/codex/cad-reviewer.toml) performs read-only CAD design reviews when explicitly requested. The user decides what to fix.

To restore the `inventor` profile, copy the TOML profile and PowerShell helper together to the Codex agents directory. Follow the [Inventor setup](setup/inventor/README.md) for the CLI and COM prerequisites.

## Setup guides

- [Discord MCP on Windows](setup/discord/README.md) restores the local Discord bot integration.
- [Autodesk Inventor on Windows](setup/inventor/README.md) restores the agent and verifies access to a running Inventor session.

## Source and license

The original skills in this hub originated from [mattpocock/skills](https://github.com/mattpocock/skills). This hub collects installed copies; it does not claim authorship. The upstream MIT license and copyright notice are included in [LICENSE](LICENSE). Check upstream for newer versions. `skill-hub-sync`, `mech-cad`, and `inventor` were created for the user's agent hubs.

[`find-skills`](skills/find-skills/SKILL.md) is from [Vercel Labs](https://github.com/vercel-labs/skills/tree/main/skills/find-skills) and includes its [MIT license and copyright notice](skills/find-skills/LICENSE).

[`ui-ux-pro-max`](skills/ui-ux-pro-max/SKILL.md) is from [Next Level Builder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/8db36338810d0942567b97ce439affd1619fcf31) under the [MIT license](skills/ui-ux-pro-max/LICENSE). Its bundled catalogs retain [upstream data attribution](skills/ui-ux-pro-max/data/data-provenance.json) and the Phosphor license notices.

[`frontend-design`](skills/frontend-design/SKILL.md) comes from [Anthropic](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/frontend-design) under the [Apache 2.0 license](skills/frontend-design/LICENSE.txt).

[`web-design-guidelines`](skills/web-design-guidelines/SKILL.md) comes from [Vercel](https://github.com/vercel-labs/agent-skills/tree/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/web-design-guidelines). Its bundled guidelines are attributed to the [pinned upstream source](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md) and include its [MIT license](skills/web-design-guidelines/LICENSE).

[`unslop`](skills/unslop/SKILL.md) comes from [Lauren Tan's pstack plugin](https://github.com/cursor/plugins/tree/main/pstack/skills/unslop) under the [MIT license](skills/unslop/LICENSE).

The older local `code-review` copy differed from the recently installed version. It is preserved in `legacy/` for reference; the version in `skills/code-review/` is the installable one.
