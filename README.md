# Ridge & Rill · A Minecraft building skill for Codex and other AI agents

Tell your agent how you want to find your way home and which details you love up close. It plans the whole place, revises it with you and checks the design before making a layer guide. On compatible Bedrock setups it can also build on an empty site and check the result with your approval.

**[Install in Codex](#start)** · [Can it connect to my world?](#connect) · [简体中文](README.zh-CN.md) · [Website](https://harrywuxh.github.io/ridge-and-rill/?lang=en) · [Design stories](https://harrywuxh.github.io/ridge-and-rill/showcase.html?lang=en)

![The mountain city](https://harrywuxh.github.io/ridge-and-rill/images/ridge.jpg)

## A keep you can spot. A turn you won’t miss.

> “I can spot the keep from the garden, but I keep missing the turn onto the terrace. Can you make the pavilion easier to find without turning it into a second tower?”

The agent kept the tower at its original height. Four stone ribs now carry a lantern room, with sky showing between them. A low roof in the same dark stone marks the turn along the gallery.

<a href="https://harrywuxh.github.io/ridge-and-rill/images/gardenview-before.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/gardenview-before.png" alt="The pale parapet blends into the windows behind it." width="49%"></a> <a href="https://harrywuxh.github.io/ridge-and-rill/images/gardenview-after.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/gardenview-after.png" alt="An open crown marks the keep. A low roof marks the turn. The gallery joins them." width="49%"></a>

> “Please don’t flatten the pavilion, though. That’s where I turn onto the terrace every day. It can be quiet from a distance. Up close, I still want that lantern framed by a stone arch.”

All eight columns stayed put. The detail moved down to the capitals, the underside of the arch and the lantern. You can still walk straight through.

<a href="https://harrywuxh.github.io/ridge-and-rill/images/below-before.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/below-before.png" alt="The heavy cornice hides the arch." width="49%"></a> <a href="https://harrywuxh.github.io/ridge-and-rill/images/below-after.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/below-after.png" alt="A thinner eave brings the arch and lantern into view." width="49%"></a>

**[Compare four views, including the turn and the walk back →](https://harrywuxh.github.io/ridge-and-rill/showcase.html?lang=en#tower)**

_Adapted from the mountain city project. Each pair uses the same camera in two offline models. Surveying and editing the existing world required separate tools._

<a name="install-in-codex"></a>
<a name="start"></a>

## Try it in Codex without opening the game

Open a local project on your computer. Paste this into **Codex chat**:

```text
$skill-installer Install minecraft-build from https://github.com/HarryWuxh/ridge-and-rill/tree/main/minecraft-build
```

Start a new chat. Restart Codex if the skill is missing. Try this or describe your own place:

```text
$minecraft-build Plan a lakeside castle I can live in. I want to recognize my keep from the boat, then follow the wall to the garden without signs. Give me a small pavilion at the turn, with a lantern under a stone arch. Leave some of the ridge visible between the towers. Show me a design first. Stay offline.
```

Once you see a first design, follow up:

```text
I love the arch and lantern when I stand under the pavilion. From the boat, though, the pavilion steals the show. Keep it, and don’t make the keep taller. Show me the change from the water, at the turn in the wall and under the eaves.
```

You can also [download the ZIP](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip) or see the [manual setup and other agents](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.md#installation).

<a name="connect-to-minecraft"></a>
<a name="connect"></a>

## Can my agent join my world?

Installing the skill never joins a game. First ask your agent to check what your setup supports:

```text
$minecraft-build I want to build this in my world. Ask about my device and game version, check my local setup, and tell me what to do next. Don't connect to or change my world yet.
```

- **[Compatible Bedrock LAN](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.md#host)** · Back up your world, open a test copy on the same trusted LAN and enable multiplayer and LAN visibility. Share the host’s local IP and port in private. Identify the world first, then check the empty site. Approve the scope separately before placement and readback.
- **[Bedrock with pack import](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.md#pack)** · Your agent prepares a behavior pack. You import, check, approve and verify it in a test copy.
- **[Java Edition or manual building](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.md#offline)** · Ask for layer instructions adapted to your edition. No world access needed.

The included placement tools only add blocks to compatible empty Bedrock sites. They don't replace existing builds, move inventories or place water automatically. Direct access depends on device, version and permissions.

## What guides you in a village without walls?

A fresh agent designed Wheatsail Ferry without the city files or chat history. From the boat, the bell tower rises above the roofs. On the pier, two stalls frame the steps into town. When the village was later connected to its older neighbor, all 18 hillside houses stayed in place, with woods between the two settlements.

<img src="https://harrywuxh.github.io/ridge-and-rill/images/ferry-shore.jpg" width="49%" alt="The bell tower from the water"> <img src="https://harrywuxh.github.io/ridge-and-rill/images/arrival.jpg" width="49%" alt="The street from the pier">

[Walk from the pier to the hillside village →](https://harrywuxh.github.io/ridge-and-rill/showcase.html?lang=en#ferry)

---

[Skill entry point](minecraft-build/SKILL.md) · [Optional building references](minecraft-build/references/details.md) · [Showcase](SHOWCASE.md) · [Download the skill](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)

[Contributing](CONTRIBUTING.md) · [Issues](https://github.com/HarryWuxh/ridge-and-rill/issues) · [Security](SECURITY.md) · [MIT license](LICENSE) · [Third-party notices](minecraft-build/NOTICE.md) · [Lucide icons](docs/lucide/LICENSE)

Code and blueprints: MIT. Offline promotional renders © HarryWuxh. The download does not include complete worlds or the promotional renderer.

Independent community project, not affiliated with or approved by Mojang or Microsoft.
