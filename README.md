# Ridge & Rill · A Minecraft building skill for AI agents

**Describe a house or an entire village in one sentence. Let your agent build it in Minecraft.** Review the design and ask for changes in chat. With your approval, your agent can place and check the build on an empty site in a compatible Bedrock world.

**[Download the skill](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)** · [Connect to Minecraft](#connect) · [Showcase](#gallery) · [Website](https://harrywuxh.github.io/ridge-and-rill/?lang=en) · [简体中文](README.zh-CN.md)

<a name="install-in-codex"></a>
<a name="start"></a>

## Start with your own AI agent

[Download the ZIP](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip). Unzip it, put the entire `minecraft-build` folder in a project your agent can read, then send this message:

```text
Read minecraft-build/SKILL.md in this project and use that skill for my Minecraft builds.
```

If your agent supports skill imports, you can import the whole folder instead.

<details>
<summary>Optional: Install with Codex</summary>

We built this project with Codex. You can use any AI agent that can read the skill folder. In a local Codex project, send this and start a new chat after installation:

```text
$skill-installer Install the minecraft-build skill from https://github.com/HarryWuxh/ridge-and-rill/tree/main/minecraft-build
```

</details>

### Try either prompt, or write your own

> Build me a two-story lakeside cabin with a workshop downstairs and a lake view upstairs.

> Build a medieval fishing village with paths connecting the docks, market and homes.

Want a change? Just say “Make the dock a little wider.” No need to describe the village again.

<a name="connect-to-minecraft"></a>
<a name="connect"></a>

## How do I build it in my world?

You can design without opening Minecraft. To connect directly, your agent needs to run commands on a computer on the same local network.

```text
I want to build this in my game. Check my setup and edition, then explain how to connect. Don’t join or change my world yet.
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
