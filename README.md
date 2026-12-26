# Ridge & Rill · 山城营造录

An open-source agent skill for planning and building in Minecraft. Start with the route a player will walk, then work down to the last stair, light and waterline.

[中文说明](README.zh-CN.md) · [Download the skill](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip) · [Gallery](https://harrywuxh.github.io/ridge-and-rill/) · [Try a layer guide](https://harrywuxh.github.io/ridge-and-rill/island-home.html)

[![From the gate market to the illuminated ridge, an offline block-model render](docs/images/ridge.jpg)](https://harrywuxh.github.io/ridge-and-rill/)

*The mountain city at dusk. Offline render of a long-running build, not a console screenshot.*

**Unofficial.** Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.

## Start small

**By hand.** Open the [lakeside house](https://harrywuxh.github.io/ridge-and-rill/island-home.html) in a browser. Start at the porch, check the 88 support positions, and build from the floor to the ridge. No login, game connection or Python required to view the plans.

**With an agent.** Extract [minecraft-build.zip](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip). Keep the whole `minecraft-build/` folder together. Place it in your agent's skills directory or point the agent at [SKILL.md](minecraft-build/SKILL.md). For Codex, use `$HOME/.codex/skills/minecraft-build/` and start a new session. The skill and detailed guides are written in Chinese; ask for the response in your language.

> Use $minecraft-build. I have a 13 × 17 lakeshore site, a south entrance and an oak to protect on the east. Show me the walk from dock to workshop, a section through the slope, and the first three layers. State terrain assumptions. Answer in English. Stay offline.

**With Python 3.9+** (standard library, from the extracted folder's parent):

```sh
cd minecraft-build
python3 -I -S -B scripts/bundle.py verify
python3 -I -S -B scripts/build.py check
python3 -I -S -B scripts/build.py list
python3 -I -S -B scripts/layers.py market --turn 90 --out ../market.html
```

Open `market.html` locally. Pick another ID from `list` or browse `assets/details/index.html` after extracting. Use a new output filename for each plan.

## What you get

| Goal | Starting point |
| --- | --- |
| Plan a route before choosing a facade | [Space and scale](minecraft-build/references/design.md) · [Examples](minecraft-build/references/place.md) |
| Choose a build or adapt a detail | [70 local-coordinate blueprints](minecraft-build/assets/details/catalog.json), 105 illustrated views and [layer sheets](minecraft-build/scripts/layers.py) |
| Test a junction, doorway or stair before committing | [17 study modules](minecraft-build/references/kit.md) · [Inspection matrix](minecraft-build/references/regression.md) |
| Keep track of a change and its rollback boundary | [Build log](minecraft-build/assets/build-record.md) · [Survey and reload checks](minecraft-build/references/field.md) |

## Two field studies

[![Wheatsail Ferry: landing, market, bell tower and windmill](docs/images/lake.jpg)](https://harrywuxh.github.io/ridge-and-rill/#ferry)

**Wheatsail Ferry · 麦帆渡** was designed in a fresh agent session with the skill, without the mountain city project or its conversation. Two market awnings frame the hall from the dock. The field path crosses the stream without passing through a house.

Both studies use custom design and rendering work on offline block models. The public kit contains reusable components, **not** the complete worlds, promotional renderer, game textures or a shader pack. [See all eight views and how they were made.](SHOWCASE.md)

## Optional Bedrock tools

The [release](https://github.com/HarryWuxh/ridge-and-rill/releases/latest) includes `Builder.mcpack` inside the ZIP and separately. The manifest targets version `1.21.130` or later with `@minecraft/server` `2.3.0`. This is not a device compatibility guarantee or a direct Switch installer. Java players can adapt the designs, not the runtime.

On a compatible **disposable copy**, enable just this pack. As an authorized operator, try `/scriptevent mb:list 1`. See the [walkthrough](minecraft-build/START.md) for the small `inlay` preflight and [manual](minecraft-build/references/portable.md) for the optional LAN client. Only use an empty, supported site with a restorable backup and explicit approval. No automatic demolition, inventory transfer or water placement. An interrupted job may be partial. Check it again after saving and reopening.

[Contributing](CONTRIBUTING.md) · [Report a problem](https://github.com/HarryWuxh/ridge-and-rill/issues) · [Security](SECURITY.md)

Original code, documentation and blueprints: [MIT](LICENSE). Promotional images: © 2026 HarryWuxh, all rights reserved. Third-party software retains its original licenses. [Notices](minecraft-build/NOTICE.md).
