# Contributing · 参与营造

Issues and pull requests are welcome in English or Chinese. Start with one
reproducible site or one visual change. For a design, include the player's
route and two views from the same position before and after. For a bug, include
the smallest synthetic layout that shows it, the expected result and the first
failing check. Use local coordinates. See [SECURITY.md](SECURITY.md).

- Keep the folder portable. Do not rely on a private save, credentials or chat.
- Use original work you can contribute under the [MIT license](LICENSE).
  Link design references rather than redistributing other people's builds,
  photos or game textures. Do not submit promotional images in a code change.
- For a new part, record its anchor, clearance, supports and connections.
  Test a rotated placement and a broken example. See the
  [review guide](minecraft-build/references/evaluation.md).
- Describe what was actually tested. Never run a PR against a live world.

## Local checks

From the repository root (Python 3.9+, Node for the server double):

```sh
python3 -I -S -B minecraft-build/scripts/build.py check
python3 -B minecraft-build/scripts/harness.py --core --runtime
```

For the complete suite add NumPy and Pillow. The archive acceptance run also
uses Node and Go 1.25+ with bundled source dependencies. Use a fresh output path:

```sh
python3 -B minecraft-build/scripts/bundle.py release --out ../candidate.zip
```

This reopens the candidate in a temporary directory, checks its payload,
runs the full suite and builds the optional client without downloading Go
modules. Review the changes before refreshing the tracked index with
`unzip -o ../candidate.zip minecraft-build/SHA256SUMS.json`.
For a new skill file, update the allowlist in `scripts/bundle.py` first.
If changing the example guide, regenerate it and its identical copy in `docs/`.

中文或英文均可。请提供最小可复现样例，使用局部坐标，区分模拟测试与实机验证。
新构件要写明锚点、承托、净空和接口，附旋转正例与故障反例。不要提交真实存档、
连接信息、未授权素材或含隐私的截图。发布前从独立目录重新验证完整压缩包。
