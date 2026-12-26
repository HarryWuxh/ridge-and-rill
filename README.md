<h1 align="center"><a href="https://harrywuxh.github.io/ridge-and-rill/"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/ridge-sm.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/ridge.jpg" width="100%" alt="Ridge &amp; Rill | An AI agent skill for building in Minecraft"></picture></a><br>
  <a href="#install-in-codex"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/install-sm.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/install.png" width="25%" alt="Install in Codex"></picture></a><a href="#connect-to-minecraft"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/connect-sm.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/connect.png" width="25%" alt="Connect to Minecraft"></picture></a><a href="https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/zip-sm.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/zip.png" width="25%" alt="Download ZIP"></picture></a><a href="README.zh-CN.md"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/language-sm.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/language.png" width="25%" alt="中文入门"></picture></a>
</h1>

**Ridge & Rill is a Minecraft building skill for Codex and other AI agents.** Describe a site and get a blueprint you can follow by hand. In a compatible Bedrock world, your agent can also check the site, build with your approval and verify the result.

<p align="center"><a href="https://harrywuxh.github.io/ridge-and-rill/">Gallery</a> · <a href="https://harrywuxh.github.io/ridge-and-rill/island-home.html">Layer guide</a> · <a href="minecraft-build/references/connect.md">Manual</a> · <a href="README.zh-CN.md">中文</a></p>

## Install in Codex

Open a local project. Paste this into **Codex chat**, not the terminal:

```text
$skill-installer Install the minecraft-build skill from
https://github.com/HarryWuxh/ridge-and-rill/tree/main/minecraft-build
```

Prefer a [ZIP download](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)? [Use the manual setup](minecraft-build/references/connect.md#installation). Start a new chat and select `$minecraft-build`. If the skill is missing, restart Codex. [Codex skills](https://developers.openai.com/codex/skills/)

## Connect to Minecraft

Choose one route. Installing the skill doesn't open your world.

- **[Direct LAN](#direct-lan)** · Let your local agent join Bedrock as `LocalBuilder`. No pack needed.
- **[Behavior pack](#behavior-pack)** · Import the agent’s plan and run it yourself in Bedrock.
- **[Build by hand](https://harrywuxh.github.io/ridge-and-rill/island-home.html)** · Follow the floor plans on Java Edition, an unsupported console or offline.

### Direct LAN

1. **In Minecraft**, open a backed-up Overworld test copy. Enable multiplayer and LAN visibility where supported. Stay on the same trusted network as your computer.
2. **On your computer**, use an agent with local terminal and LAN access, Python 3.9+ and Go 1.25+. The bundled client needs local guest access and protocol `2259` (`1.26.70`). [Check compatibility and find the host address](minecraft-build/references/connect.md#host).
3. **In Codex**, privately replace `HOST:PORT` with the host device’s private IPv4 and actual game port, then send:

```text
$minecraft-build Connect to my Bedrock test world at HOST:PORT.
Use the bundled LAN client. Build it locally if needed.
I authorize identify only. Show me the world name, fingerprint
and permission, then stop. Do not check or place blocks.
```

Expect `world=... fingerprint=... permission=...`. Compare the world name with the game. The client exits after each request. [Connection troubleshooting](minecraft-build/references/connect.md#troubleshooting)

<details>
<summary><strong>First build: check a 9 × 7 courtyard tile</strong></summary>

<img src="https://harrywuxh.github.io/ridge-and-rill/inlay.webp" width="280" alt="Top view of the 63-block copper and stone inlay">

Pick a flat stone base away from spawn. Use the first air block above the center as the anchor. Replace the example coordinates below. Keep the site loaded and all entities outside the footprint plus two blocks.

```text
$minecraft-build The world name matches. Use the same fingerprint.
Prepare inlay, rotation 0, at 100 65 100 on stone.
Run check only. Report the bounds and conflicts, then wait.
```

This checks 63 supports and 63 empty positions. `Clear.` means the check passed. Nothing has been placed. [Grant operator access, approve placement and verify after reopening](minecraft-build/references/connect.md#build).

</details>

### Behavior pack

Open [Builder.mcpack](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/Builder.mcpack) on a compatible Bedrock device. Activate it on a test copy and enable commands. As the Overworld operator, type `/scriptevent mb:list 1` in game. A list of blueprint IDs means the pack is listening. [Check and place the same tile](minecraft-build/references/connect.md#pack).

Use a recoverable copy. The tools only add blocks on supported empty sites. They don't demolish builds, transfer inventories or place water automatically. Neither route guarantees Switch compatibility.

## From a brief to a build

> Build a lakeside survival base. Keep the oak, put the workshop by the dock and show me the route home at night. Let me review the design before placing anything.

[![Wheatsail Ferry: timber houses, a bell tower and a windmill seen from the lake](https://harrywuxh.github.io/ridge-and-rill/images/readme/ferry.jpg)](https://harrywuxh.github.io/ridge-and-rill/#ferry)

**Wheatsail Ferry** began in a fresh agent session without the mountain city project or its chat. From the landing, the market awnings frame the hall. A separate bridge takes you straight to the fields.

[![The mountain city: garden stalls by the fountain and the keep arcade at dusk](https://harrywuxh.github.io/ridge-and-rill/images/readme/walk.jpg)](https://harrywuxh.github.io/ridge-and-rill/#ridge)

**The mountain city** is where the skill started. The stairs follow the slope from the market to the gate. Inside, the lamps follow the arcade’s own centerline. [Eight offline renders and field notes](SHOWCASE.md). Full worlds and the promotional renderer aren't bundled.

### Builder’s library

- **70 blueprints · 105 views** · Open `assets/details/index.html` in the [ZIP](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip), browse the [catalog](minecraft-build/assets/details/catalog.json) or [export a rotated guide](minecraft-build/references/connect.md#offline).
- [Plan a route](minecraft-build/references/place.md) · [Prototype a junction](minecraft-build/references/kit.md) · [Inspect stairs, lighting and water](minecraft-build/references/regression.md) · [Record a rollback boundary](minecraft-build/assets/build-record.md)

---

[Contributing](CONTRIBUTING.md) · [Issues](https://github.com/HarryWuxh/ridge-and-rill/issues) · [Security](SECURITY.md) · [MIT license](LICENSE) · [Third-party notices](minecraft-build/NOTICE.md) · [Lucide icons](docs/lucide/LICENSE)

Promotional renders © 2026 HarryWuxh. All rights reserved. Independent community project, not affiliated with or approved by Mojang or Microsoft.
