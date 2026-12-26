# Ridge & Rill · A Minecraft building skill for AI agents

**Describe a house or an entire village in one sentence. Let your agent build it in Minecraft.** Review the design and ask for changes in chat. With your approval, your agent can place and check the build on an empty site in a compatible Bedrock world.

**[Get started](#start)** · [Connect to Minecraft](#connect) · [Setup for agents](AGENTS.md) · [Showcase](#gallery) · [Website](https://harrywuxh.github.io/ridge-and-rill/?lang=en) · [简体中文](README.zh-CN.md)

<a name="install-in-codex"></a>
<a name="start"></a>

## Send this link to your agent

Use an agent with web access, project files and a local terminal. It can install the skill and check your setup for you. No manual downloads or extraction.

```text
https://github.com/HarryWuxh/ridge-and-rill
```

If it just describes the project, send this instead:

```text
Set up this Minecraft skill for me: https://github.com/HarryWuxh/ridge-and-rill
Install it in this project, check my setup and help me connect. Ask before joining my world. Don’t place any blocks.
```

Installation stays out of your game. For Bedrock, open a test copy and privately confirm the host, port and permission to join. Your agent checks the world identity and disconnects. Building needs separate approval.

[Setup for agents](AGENTS.md) · [Manual ZIP](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)

<details>
<summary>Optional: Install with Codex</summary>

We built this project with Codex. You can use any AI agent that can read the skill folder. In a local Codex project, send this and start a new chat after installation:

```text
$skill-installer Install the minecraft-build skill from https://github.com/HarryWuxh/ridge-and-rill/tree/main/minecraft-build
```

</details>

### Pick your first build

Both blueprints come with the skill. Send either prompt to your agent for a preview before opening Minecraft.

<a href="minecraft-build/assets/details/views/island-home-main.webp"><img src="minecraft-build/assets/details/views/island-home-main.webp" alt="Island Cottage: Timber cottage with a lantern-lit porch and chimney" width="34%"></a> <a href="minecraft-build/assets/details/views/garrison-main.webp"><img src="minecraft-build/assets/details/views/garrison-main.webp" alt="Four-Tower Garrison: The main hall and two wings flanked by four corner towers" width="34%"></a>

**Island Cottage** · 11 × 11 blocks · [Preview](minecraft-build/assets/details/views/island-home-main.webp) · [Cutaway](minecraft-build/assets/details/views/island-home-section.webp) · [Layer guide (中文)](https://harrywuxh.github.io/ridge-and-rill/island-home.html)

```text
I’d like to build the included Island Cottage (island-home). Show me the preview and layer guide first.
```

**Four-Tower Garrison** · 87 × 58 blocks · [Preview](minecraft-build/assets/details/views/garrison-main.webp) · [Cutaway](minecraft-build/assets/details/views/garrison-section.webp)

```text
Show me the included Four-Tower Garrison (garrison) and its cutaway. How much space do I need for the whole complex?
```

<a name="connect-to-minecraft"></a>
<a name="connect"></a>

## How do I build it in my world?

You can design without opening Minecraft. To connect directly, your agent needs to run commands on a computer on the same local network.

```text
My Bedrock test copy is open. Confirm the private host and port with me. Join only to check world identity, then disconnect. No site checks or building.
```

- **[Bedrock LAN](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.md#host)**: Back up your world and open a test copy. Have your agent check the world and empty site. Approve placement separately, then let it build and verify.
- **[Bedrock behavior pack](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.md#pack)**: Your agent prepares the pack. You import and confirm placement on a supported device.
- **[Java Edition or manual building](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.md#offline)**: Ask for a layer guide and materials list. No world access required.

<a name="gallery"></a>

## Showcase

<a href="https://harrywuxh.github.io/ridge-and-rill/images/lake.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/lake.jpg" alt="Timber homes, a bell tower and a sailboat on the shore of Wheatsail Ferry" width="100%"></a>

**Wheatsail Ferry**

<a href="https://harrywuxh.github.io/ridge-and-rill/images/market.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/market.jpg" alt="Path through gardens and market stalls beside a fountain" width="49%"></a> <a href="https://harrywuxh.github.io/ridge-and-rill/images/arcade.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/arcade.jpg" alt="Lanterns lighting the stone arcade at night" width="49%"></a>

**Market gardens · The keep arcade**

<a href="https://harrywuxh.github.io/ridge-and-rill/images/terraces.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/terraces.jpg" alt="The keep, bridge and towers of the mountain city at sunset" width="100%"></a>

**Mountain city at dusk**

[Explore the design stories →](https://harrywuxh.github.io/ridge-and-rill/showcase.html?lang=en)

_Offline renders of project models. Changes to the existing mountain city used additional tools._

---

[Skill entry point](minecraft-build/SKILL.md) · [Optional building references](minecraft-build/references/details.md) · [Showcase](SHOWCASE.md) · [Download the skill](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)

[Contributing](CONTRIBUTING.md) · [Issues](https://github.com/HarryWuxh/ridge-and-rill/issues) · [Security](SECURITY.md) · [MIT license](LICENSE) · [Third-party notices](minecraft-build/NOTICE.md) · [Lucide icons](docs/lucide/LICENSE)

Code and blueprints: MIT. Offline promotional renders © HarryWuxh. The download does not include complete worlds or the promotional renderer.

Independent community project, not affiliated with or approved by Mojang or Microsoft.
