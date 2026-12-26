# Ridge & Rill · A Minecraft building skill for AI agents

**From one cabin to a whole village.** Tell your AI agent what you want in Minecraft. It designs and builds it for you, from a fully furnished cabin to a village with winding lanes, market stalls and lantern-lit docks.

**[See examples](#example)** · [Get started](#start) · [Connect to Minecraft](#connect) · [Why this skill](#why) · [Setup for agents](AGENTS.md) · [Showcase](#gallery) · [Website](https://harrywuxh.github.io/ridge-and-rill/?lang=en) · [简体中文](README.zh-CN.md)

<a name="example"></a>

## What can you build with one prompt?

<a href="docs/images/cabin-island.webp"><img src="docs/images/cabin-island.webp" alt="A timber cabin with a porch facing the lake" width="29%"></a> <a href="docs/images/barracks.webp"><img src="docs/images/barracks.webp" alt="A medieval compound flanked by four watchtowers" width="26%"></a> <a href="docs/images/ferry-shore.jpg"><img src="docs/images/ferry-shore.jpg" alt="Homes, docks and fields on the lakeshore at Wheatsail Ferry" width="41%"></a>

**An island cabin** · [Look inside](docs/images/cabin-entry.webp)

```text
Build me a small cabin on a lake island, with a porch facing the water and space inside for crafting and storage.
```

**Medieval barracks** · [See the training yard](docs/images/barracks-yard.webp)

```text
Build a medieval barracks with a watchtower at each corner and an open training yard in the middle.
```

**A lakeside village** · [Step onto the dock](docs/images/arrival.jpg)

```text
Build a village by the lake. I want to step off the boat, browse the market and follow a path home.
```

_Two independent agents built the cabin and barracks offline. The village example shows Wheatsail Ferry, a project refined over several rounds._

<a name="install-in-codex"></a>
<a name="start"></a>

## Send this to your agent

Your agent installs the skill and checks your setup. No manual downloads or unpacking. Use an agent that can access the web, edit project files and run local commands.

```text
Set up this Minecraft skill for me: https://github.com/HarryWuxh/ridge-and-rill
Install it in this project, check my setup and help me connect. Ask before joining my world. Don’t place any blocks.
```

[Setup for agents](AGENTS.md) · [Manual ZIP](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)

<details>
<summary>Optional: Install with Codex</summary>

We built this project with Codex. You can use any AI agent that can read the skill folder. In a local Codex project, send this and start a new chat after installation:

```text
$skill-installer Install the minecraft-build skill from https://github.com/HarryWuxh/ridge-and-rill/tree/main/minecraft-build
```

</details>

<a name="connect-to-minecraft"></a>
<a name="connect"></a>

## Build in your world

Preview the design and ask for changes without opening Minecraft. With your approval, your agent can build and check it on an empty site in a compatible Bedrock world. A direct connection needs a local network. Setup, joining and building each require permission.

```text
My Bedrock test copy is open. Confirm the private host and port with me. Join only to check world identity, then disconnect. No site checks or building.
```

- **[Bedrock LAN](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.md#host)**: Back up your world and open a test copy. Have your agent check the world and empty site. Approve placement separately, then let it build and verify.
- **[Bedrock behavior pack](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.md#pack)**: Your agent prepares the pack. You import and confirm placement on a supported device.
- **[Java Edition or manual building](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.md#offline)**: Ask for a layer guide and materials list. No world access required.

<a name="why"></a>

## Why Ridge & Rill?

**Plan the whole place before designing each building.** Your agent lays out buildings, paths and open spaces around the way you live. Landmarks guide you, a shared style ties the streets together and a trial in blocks checks that everything fits. As you expand, your agent compares the old and new plans in the same landscape.

<a href="https://harrywuxh.github.io/ridge-and-rill/?lang=en#why"><picture><source media="(max-width: 760px)" srcset="docs/images/readme/atlas-sm.jpg"><img src="docs/images/readme/atlas.jpg" width="100%" alt="Wheatsail Ferry’s market connects the dock, homes and mill. The wide plate also shows the city skyline and a barracks cutaway."></picture></a>

At Wheatsail Ferry, the dock leads straight to the market. From there, cross the bridge home or follow the fields to the mill. [Explore all five views and compare Twinbell Hill before and after →](https://harrywuxh.github.io/ridge-and-rill/?lang=en#why)

<a name="gallery"></a>

## Showcase

<a href="https://harrywuxh.github.io/ridge-and-rill/images/lake.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/lake.jpg" alt="Timber homes, a bell tower and a sailboat on the shore of Wheatsail Ferry" width="100%"></a>

**Wheatsail Ferry from the lake**

<a href="https://harrywuxh.github.io/ridge-and-rill/images/market.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/market.jpg" alt="Path through gardens and market stalls beside a fountain" width="49%"></a> <a href="https://harrywuxh.github.io/ridge-and-rill/images/arcade.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/arcade.jpg" alt="Lanterns lighting the stone arcade at night" width="49%"></a>

**Market gardens · The keep arcade**

<a href="https://harrywuxh.github.io/ridge-and-rill/images/terraces.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/terraces.jpg" alt="The keep, bridge and towers of the mountain city at sunset" width="100%"></a>

**Mountain city at dusk**

[Explore the design stories →](https://harrywuxh.github.io/ridge-and-rill/showcase.html?lang=en)

_Offline renders of project models. Placing Wheatsail Ferry and renovating the mountain city also required separate surveying and construction tools._

---

[Skill entry point](minecraft-build/SKILL.md) · [Optional building references](minecraft-build/references/find.md) · [Showcase](SHOWCASE.md) · [Download the skill](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)

[Contributing](CONTRIBUTING.md) · [Issues](https://github.com/HarryWuxh/ridge-and-rill/issues) · [Security](SECURITY.md) · [MIT license](LICENSE) · [Third-party notices](minecraft-build/NOTICE.md) · [Lucide icons](docs/lucide/LICENSE)

Code and blueprints: MIT. Offline promotional renders © HarryWuxh. The download does not include complete worlds or the promotional renderer.

Independent community project, not affiliated with or approved by Mojang or Microsoft.
