<h1 align="center"><a href="https://harrywuxh.github.io/ridge-and-rill/"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/ridge-sm.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/ridge.jpg" width="100%" alt="Ridge &amp; Rill | An AI agent skill for building in Minecraft"></picture></a><br>
  <a href="#install-in-codex"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/install-sm.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/install.png" width="25%" alt="Install in Codex"></picture></a><a href="#connect-to-minecraft"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/connect-sm.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/connect.png" width="25%" alt="Connect to Minecraft"></picture></a><a href="https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/zip-sm.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/zip.png" width="25%" alt="Download ZIP"></picture></a><a href="README.zh-CN.md"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/language-sm.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/language.png" width="25%" alt="中文入门"></picture></a>
</h1>

**Ridge & Rill is a Minecraft skill that lets Codex and other AI agents design, build and check places for you.** Describe where you'd like to live and what you want to keep. Your agent works out a design, checks it and revises it in conversation. When you're happy, build by hand or approve a first build in a compatible Bedrock world.

[Website](https://harrywuxh.github.io/ridge-and-rill/?lang=en) · [Showcase](https://harrywuxh.github.io/ridge-and-rill/showcase.html) · [Connect to Minecraft](#connect-to-minecraft) · [中文](README.zh-CN.md)

## Start with one request

> $minecraft-build Design a lakeside village I can live in long term. I'd love to fish outside my door. Keep the old oak by the water. Show me the whole place first.

[![Wheatsail Ferry: timber houses, a bell tower and a windmill seen from the lake](https://harrywuxh.github.io/ridge-and-rill/images/readme/ferry.jpg)](https://harrywuxh.github.io/ridge-and-rill/showcase.html#ferry)

**Wheatsail Ferry** · An agent started this settlement in a fresh session with the skill, without the mountain city project or its conversation. [Visit the ferry](https://harrywuxh.github.io/ridge-and-rill/showcase.html#ferry)

No blueprint selection or game connection needed. Your agent plans the homes, paths and everyday facilities, checks the design and brings it back for review. Change your mind? Just say so.

> Make the docks livelier. Keep the houses just as they are. Show me the new view from the boat.

## Keep building in your own world

[![The mountain city: garden stalls by the fountain and the keep arcade at dusk](https://harrywuxh.github.io/ridge-and-rill/images/readme/walk.jpg)](https://harrywuxh.github.io/ridge-and-rill/showcase.html#city-title)

**The mountain city** · The market, keep and water court took shape over many rounds of player feedback. [Explore the project and its design decisions](SHOWCASE.md)

Share a screenshot or existing model. Tell your agent which part to change and which parts to leave alone. It can work the change into the surrounding design, check for side effects or just inspect a problem. What it can verify depends on your inputs and the access you grant.

## Install in Codex

Open a local project. Paste this into **Codex chat**, not the terminal:

```text
$skill-installer Install the minecraft-build skill from
https://github.com/HarryWuxh/ridge-and-rill/tree/main/minecraft-build
```

Prefer a [ZIP download](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)? [Use the manual setup](minecraft-build/references/connect.md#installation). Start a new chat and select `$minecraft-build`. If the skill is missing, restart Codex.

Send the lake brief above or describe your own idea. You can design and revise without opening the game.

## Connect to Minecraft

**Not sure what your device supports?** Ask your agent first:

```text
$minecraft-build Help me build this in Minecraft. Check my computer,
ask for the game details you need and recommend a way to build.
Don't connect to a world or make changes yet.
```

- **[Let the agent join Bedrock](minecraft-build/references/connect.md#host)**. Open a recoverable test copy on the same trusted LAN. Privately share the host's local IP and port with your local agent. Authorize identification first. After you confirm the world, it can check an empty site, wait for your approval, build and verify.
- **[Confirm in game](minecraft-build/references/connect.md#pack)**. On a compatible Bedrock device, ask the agent to prepare a behavior pack and approve placement yourself. [Example pack](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/Builder.mcpack)
- **[Follow a layer guide](https://harrywuxh.github.io/ridge-and-rill/island-home.html)**. Ask for hand-building instructions if you're on Java Edition, use an unsupported device or enjoy placing the blocks yourself.

The bundled tools only add blocks to supported empty sites. They don't demolish buildings, transfer inventories or place water automatically. Not every console or server supports direct connections. Back up your world first. [Compatibility and setup](minecraft-build/references/connect.md)

[Skill entry point](minecraft-build/SKILL.md) · [Optional building references](minecraft-build/references/details.md) · [Showcase](SHOWCASE.md) · [Download the skill](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)

The examples are offline models with custom rendering. Neither complete world nor the promotional renderer is included.

---

[Contributing](CONTRIBUTING.md) · [Issues](https://github.com/HarryWuxh/ridge-and-rill/issues) · [Security](SECURITY.md) · [MIT license](LICENSE) · [Third-party notices](minecraft-build/NOTICE.md) · [Lucide icons](docs/lucide/LICENSE)

Promotional renders © 2026 HarryWuxh. All rights reserved. Independent community project, not affiliated with or approved by Mojang or Microsoft.
