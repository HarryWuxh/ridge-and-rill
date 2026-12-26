# Ridge & Rill | An AI agent skill for building in Minecraft

**Tell Codex what you want to build.** The `minecraft-build` skill turns a brief into a site plan, layer-by-layer blueprints and a block list. On a compatible **Minecraft Bedrock** world, your local agent can join over LAN, check the site, place blocks with your approval and verify the result.

[中文说明](README.zh-CN.md) · [Install in Codex](#install-in-codex) · [Connect to Minecraft](#connect-to-minecraft) · [Download ZIP](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip) · [Gallery](https://harrywuxh.github.io/ridge-and-rill/)

[![From the market to the mountain gate: an offline render of the original city](docs/images/ridge.jpg)](https://harrywuxh.github.io/ridge-and-rill/)

> “Build a lakeside survival base. Keep the oak, put the workshop by the dock and show me the route home at night. Let me review the design before placing anything.”

## Install in Codex

Open a local project in Codex. Paste this into **Codex chat**, not the terminal:

```text
$skill-installer Install the minecraft-build skill from https://github.com/HarryWuxh/ridge-and-rill/tree/main/minecraft-build
```

Start a new chat and select `$minecraft-build`. If it isn't listed, restart Codex. [Manual install or another agent](minecraft-build/references/connect.md#installation) · [Codex skills](https://developers.openai.com/codex/skills/)

## Connect to Minecraft

Choose **one** route. Installing the skill gives the agent the tools; it does not open your world.

| What you have | Who places blocks? | Start here |
| --- | --- | --- |
| Local Codex + compatible private Bedrock LAN | The agent joins as `LocalBuilder`. No pack needed. | [Connect directly](#direct-lan) |
| Bedrock with local pack import and commands | You run the agent's plan in game. No direct connection needed. | [Use a behavior pack](#behavior-pack) |
| Java Edition, an unsupported console, or no game open | You build from the plans. | [Try a house plan](https://harrywuxh.github.io/ridge-and-rill/island-home.html) |

### Direct LAN

1. **In Minecraft:** open a backed-up Overworld test copy. Under Multiplayer, enable multiplayer and LAN visibility where supported. Keep it open on the same trusted network as your computer. Find the **host device's** private IPv4 address and actual game port.
2. **On your computer:** use a local agent with terminal and LAN access, Python 3.9+ and Go 1.25+. The bundled client targets protocol `2259` (`1.26.70`) with local guest access. [Check compatibility and find the address](minecraft-build/references/connect.md#host).
3. **In Codex:** replace `HOST:PORT` privately with that address and port, then paste:

```text
$minecraft-build Connect to my Bedrock test world at HOST:PORT using the bundled LAN client. Build the client locally if needed. I authorize identify only. Show me the world name, fingerprint and permission, then stop. Do not check or place blocks.
```

**Connected?** You should get `world=... fingerprint=... permission=...`. The client exits after each request. Compare the world name with your game. If you don't see it, use the [connection checklist](minecraft-build/references/connect.md#troubleshooting).

### First build: a 9 × 7 courtyard tile

<img src="minecraft-build/assets/details/views/inlay-main.webp" width="300" alt="Top view of the 63-block stone and copper inlay">

Pick an empty site on flat stone, away from spawn. The anchor is the **first air block** above the center. Replace the example coordinates below. Keep the site loaded and players and other entities outside the footprint plus two blocks.

```text
$minecraft-build The world name matches. Prepare inlay, rotation 0, at 100 65 100 on stone. Use the fingerprint you just showed me. Run check only. Report the bounds and conflicts, then wait.
```

At these example coordinates the plan checks 63 supports and 63 empty positions. A passing preflight ends in `Clear.` Nothing has been placed. [Grant operator access, approve placement and verify after reopening](minecraft-build/references/connect.md#build).

### Behavior pack

Open [Builder.mcpack](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/Builder.mcpack) on a compatible Bedrock device, activate it on the test copy and enable commands. As the Overworld operator, type `/scriptevent mb:list 1` in game. A list of blueprint IDs means the pack is listening. [Check and place the same tile](minecraft-build/references/connect.md#pack).

The public tools add blocks on supported, empty sites. They don't demolish existing builds, transfer inventories or place water automatically. Test on a recoverable copy. Neither route is a universal Switch installer.

## From one house to a settlement

[![Wheatsail Ferry, a lakeside settlement with market, mill, farm and timber houses](docs/images/lake.jpg)](https://harrywuxh.github.io/ridge-and-rill/#ferry)

**Wheatsail Ferry** started in a fresh agent session without the original city project or its chat. From the landing you can see the hall between two awnings. A separate bridge takes you straight to the fields. [Eight offline renders and field notes](SHOWCASE.md). The full worlds and cinematic renderer aren't bundled.

- [70 blueprints, 105 views](minecraft-build/assets/details/catalog.json): open `assets/details/index.html` locally or [export a rotated layer guide](minecraft-build/references/connect.md#offline).
- [Plan a route](minecraft-build/references/place.md) · [Prototype a junction](minecraft-build/references/kit.md) · [Inspect stairs, light and water](minecraft-build/references/regression.md) · [Record a rollback boundary](minecraft-build/assets/build-record.md).
- [Contribute](CONTRIBUTING.md) · [Issues](https://github.com/HarryWuxh/ridge-and-rill/issues) · [Security](SECURITY.md).

[MIT](LICENSE) for original code, documents and blueprints. Promotional renders © 2026 HarryWuxh, all rights reserved. [Third-party notices](minecraft-build/NOTICE.md).

Independent community project, not affiliated with or approved by Mojang or Microsoft.
