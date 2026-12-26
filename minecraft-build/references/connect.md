# Connect your AI agent to Minecraft

[中文](connect.zh-CN.md) · [Project](https://github.com/HarryWuxh/ridge-and-rill) · [Client source](../lan/main.go)

Pick **LAN** to let a local agent connect, **[pack](#pack)** to run an agent's blueprint yourself, or **[offline](#offline)** for plans. Don't use both writers for one job. No separate MCP server or game account credentials are needed by this skill.

## Installation

Send the [project link](https://github.com/HarryWuxh/ridge-and-rill) to an agent with internet access, local files and a terminal. Or send this:

> Set up this Minecraft skill for me: https://github.com/HarryWuxh/ridge-and-rill
> Install it in this project, check my setup and help me connect. Ask before joining my world. Don’t place any blocks.

The agent follows the [setup guide](https://github.com/HarryWuxh/ridge-and-rill/blob/main/AGENTS.md) to fetch, verify, install and load the skill in your project. No manual download or extraction. For an existing installation run `python3 -I -S -B scripts/onboard.py doctor` instead. Offline plans do not need Go. `lan: compiled` is a local build check, not a connection. Ask before installing missing dependencies.

**Manual installation (optional)**

[Download the ZIP](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip) and keep the extracted `minecraft-build` folder intact. Put it in a local project your agent can read, or use your agent’s skill installer. Keep one copy.

> Read minecraft-build/SKILL.md in this project and use that skill for my Minecraft builds.

> I’d like to build the included Island Cottage (island-home). Show me the preview and layer guide first.

Once loaded, use plain language. Your agent can design with file access alone. To join a game it also needs to run local commands on the same trusted LAN as the host. Otherwise, use offline plans. Ask for answers in your language; most reference material is Chinese. Keep project files outside the skill directory.

<details>
<summary>Optional: Install with Codex</summary>

Open a local project in Codex and send:

```text
$skill-installer Install the minecraft-build skill from https://github.com/HarryWuxh/ridge-and-rill/tree/main/minecraft-build
```

Start a new chat. For a manual project install, the path should be `.agents/skills/minecraft-build/SKILL.md`. Try `$minecraft-build` and restart Codex if the skill doesn’t appear. See [Codex skills](https://developers.openai.com/codex/skills/).

</details>

## Host

1. Use a **restorable test copy**, not your only save. Check that the copy has a distinct name. Enter the Overworld and keep the test area loaded.
2. For a player-hosted world use **Play → edit the world → Multiplayer → Multiplayer Game + Visible to LAN Players** where available. Reopen it. Keep your computer and host on the same trusted LAN. [Bedrock LAN setup](https://help.minecraft.net/hc/en-us/articles/35697355112717)
3. Find the host's **private IPv4** in that device's network settings or your router's connected-device list. Use the game port confirmed by the host. For a dedicated server read `server-port` in `server.properties` ([server guide](https://help.minecraft.net/hc/en-us/articles/49914677714957)). `19132` is common, not guaranteed. If both programs are on the same computer, use its private LAN IPv4, not `localhost`. If the endpoint isn't known, stop and ask the host. Don't guess, scan, open router ports or post addresses in issues.
4. The client requires Python 3.9+ for plans and Go 1.25+ for a local build. It expects RakNet protocol `2259` (bundled version `1.26.70`), local guests, a world name, a LevelID and command replies. For placement, commands must be allowed and the owner must authorize the operator. LAN visibility alone does not guarantee this. No Realms, Microsoft login, required resource packs or Java server connection. A Switch may be a compatible host; it does **not** run the client. Keep authentication and network protections in place.

Send this privately, replacing `HOST:PORT`:

```text
Connect to my Bedrock test world at HOST:PORT using the bundled LAN client. Build the client locally if needed. I authorize identify only. Show me the world name, fingerprint and permission, then stop. Do not check or place blocks.
```

Only for the specifically approved test copy, the agent runs `python3 -I -S -B scripts/onboard.py identify --server HOST:PORT --allow-join` inside the skill directory. This builds a temporary client and checks identity only. Only `world: identified_and_disconnected` confirms a successful join and exit.

A local connection briefly joins as `LocalBuilder` and may start game simulation. `identify` sends no construction commands. Expect `world="..." fingerprint=... permission=...`. Match the world name and check the site yourself. Save the fingerprint for this endpoint only. The client disconnects; it doesn't wait in chat for new instructions.

## Build

![9 × 7 inlay](../assets/details/views/inlay-main.webp)

1. **Plan.** Pick a 9 × 7 flat stone base away from spawn. The center in the first air layer is the anchor. At `100 65 100`, X runs 96–104 and Z runs 97–103. Layer 64 must be stone and 65 empty. Change the coordinates to your site. Keep all entities, including both players, outside that box plus two blocks. Stay close enough to keep it loaded.
2. **Check.** Tell the agent: “I confirmed the world name. Generate an `inlay` plan at 100 65 100, turn 0. Use the recorded fingerprint and `stone` base. Check only, show bounds and conflicts, then stop.” For a trusted isolated test world, the owner can grant the joining client operator status manually during the `-wait-op` window (60 seconds). `permission=2` indicates operator. Revoke temporary access afterwards.
3. **Review.** Expect 126 checks, 63 planned writes, zero deferred water and `Clear.` followed by a confirmation value. This is not consent. If you have checked the site and backup, explicitly approve *only this plan*. The client rechecks, writes into air and reads back. A failure can leave partial changes. Stop and inspect instead of repeating the job.
4. **Reload.** Save, reopen and keep the site loaded. Request a fresh `identify` and compare the fingerprint. If unchanged, ask for `verify` against the same plan. Inspect the edge and path at walking height. A different fingerprint requires a new identity check; never force a match.

### Exact commands for the local agent

Run from the unpacked skill folder. These examples use a writable sibling directory. For an installed skill, substitute absolute paths to the scripts and a fresh project output directory. On Windows use `py -3` and `.\builder.exe`. Replace the capitalized values; each phase needs its own decision.

**Local build and plan only:**

```sh
python3 -I -S -B scripts/build.py check
python3 -I -S -B scripts/build.py plan inlay --at 100 65 100 --turn 0 --out ../inlay.json
python3 -I -S -B scripts/bundle.py lan --out ../client
cd ../client
go test -mod=vendor .
go build -mod=vendor -o builder .
```

**After permission to join**, from the new client directory:

```sh
./builder -server HOST:PORT -mode identify
```

**After confirming identity** (`WORLD` = fingerprint, not display name):

```sh
./builder -server HOST:PORT -world WORLD -mode check -plan ../inlay.json -base stone -wait-op
```

**Only with separate approval and an actual backup** (`CHECK` = value from this preflight, `-backup` acknowledges a backup; it does not make one):

```sh
./builder -server HOST:PORT -world WORLD -mode apply -plan ../inlay.json -base stone -confirm CHECK -backup -wait-op
```

**After reload and identity confirmation:**

```sh
./builder -server HOST:PORT -world WORLD -mode verify -plan ../inlay.json -base stone -wait-op
```

## Pack

This route runs in the game, not through a live agent. The [pack](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/Builder.mcpack) declares Bedrock `1.21.130` minimum and `@minecraft/server 2.3.0`. Open it with Minecraft on a device supporting local import. In the test world's settings select **Behavior Packs → Available → Builder → Activate**. Activate only one Builder pack, allow cheats on this copy and enter the Overworld as an operator. [Activate a pack](https://help.minecraft.net/hc/en-us/articles/24120525083533) · [Script events](https://learn.microsoft.com/en-us/minecraft/creator/commands/commands/scriptevent?view=minecraft-bedrock-stable)

1. In game chat, run `/scriptevent mb:list 1`. You should see ten blueprint IDs.
2. Prepare the empty site described above. Replace the coordinates in `/scriptevent mb:check inlay 0 100 65 100`. The first `0` is rotation in degrees.
3. Check the displayed bounds and backup. Only if approved, use the exact one-time `mb:apply` command the game returns as the same player. If expired, recheck. `mb:stop` requests a stop, not rollback.
4. After `Readback OK`, save and reopen. Run `/scriptevent mb:verify inlay 0 100 65 100` with the same coordinates. For a custom design ask your agent to create a model and export a new pack via `build.py pack --model`. The provided pack doesn't receive new designs over chat.

## Offline

Open [the 15-layer house](../assets/island-home.html) locally or the [online guide](https://harrywuxh.github.io/ridge-and-rill/island-home.html). To try a different asset, run these commands from the skill folder with a new output filename:

```sh
python3 -I -S -B scripts/bundle.py verify
python3 -I -S -B scripts/build.py list
python3 -I -S -B scripts/layers.py market --turn 90 --out ../market.html
```

## Troubleshooting

| Symptom | Next step |
| --- | --- |
| My agent can't see the skill | Check for double nesting after unzip. Keep the whole folder with `SKILL.md` directly inside. |
| Timeout or failed join | Confirm the local execution environment, LAN visibility, host IPv4, port, supported protocol and guest policy. Don't disable authentication. Try the pack or offline plans. |
| No operator permission | Owner decides whether to grant it during `-wait-op`. The agent cannot grant itself access. |
| Check stops or reports a conflict | Inspect the first failing position, foundation, loaded chunks and entity buffer. Pick another empty site, don't clear it automatically. |
| No response to `mb:list` | Check pack activation, commands, operator role, dimension and API compatibility. This is separate from LAN. |

Plans don't place water, move inventories or replace occupied blocks. Read the [tool reference](portable.md) for the full limits. Independent community project, not affiliated with or approved by Mojang or Microsoft.
