# 两年半练习生 Codex Pet｜唱跳 Rap 篮球像素桌面宠物

中文完整版: [README.zh-CN.md](README.zh-CN.md)

一个原创像素风 Codex 桌面宠物：两年半练习生梗感、唱跳 Rap、篮球动作、背影肩膀顶、坐在电脑前敲键盘，屏幕里有绿色终端雨；鼠标悬停时会转入夸张的肩膀顶动作；等待确认时会跳起来偷懒招手。

An original pixel-style desktop pet for Codex custom pet workflows: a two-and-a-half-year trainee meme-inspired coding pet with rap-dance energy, basketball motion, green terminal rain, exaggerated shoulder-push movement, and lazy approval-wave moments.

Current version: `0.1.1`

![Showcase](assets/preview-showcase.gif)

## Why This Project Exists / 项目定位

这个项目把中文互联网梗感做成一个可安装、可二次创作、可开源维护的桌面宠物包。它保留“练习生”“篮球”“肩膀顶”“开工敲代码”的幽默气质，但不使用真人姓名，不发布原视频截图，也不把角色描述成任何真实人物复刻。

This project turns Chinese internet meme energy into a clean, installable, open-source desktop pet package. It keeps the playful trainee, basketball, shoulder-push, and coding-at-work feeling without using real-person names, video frames, or identity claims.

See [NOTICE.md](NOTICE.md) before redistributing modified versions.

## Keywords / 搜索关键词

两年半练习生, 唱跳 Rap, 唱跳rap, 篮球, 篮球梗, 桌面宠物, 像素宠物, Codex pet, desktop pet, pixel pet, two-and-a-half-year trainee, two and a half year trainee, rap dance, basketball dance, Chinese meme pet

## Preview / 预览

| State | Preview | Description |
| --- | --- | --- |
| Idle / 待机 | ![Idle](assets/preview-idle.gif) | Back-facing computer work with green terminal rain. / 背对镜头坐着敲键盘，屏幕有绿色终端雨。 |
| Hover / 悬停 | ![Hover](assets/preview-hover.gif) | Exaggerated shoulder-push dance pose. / 夸张的背影肩膀顶动作。 |
| Waiting / 等待确认 | ![Waiting](assets/preview-waiting.gif) | Jumps up, slacks off, and waves for attention. / 跳起来偷懒并向你招手。 |

Full spritesheet review:

![Contact sheet](assets/contact-sheet.png)

## Install / 安装

Copy the packaged pet into your Codex custom pets directory:

```bash
cp -R pets/two-and-a-half-year-trainee ~/.codex/pets/
```

Then set your selected custom avatar in `~/.codex/config.toml`:

```toml
selected-avatar-id = "custom:two-and-a-half-year-trainee"
```

Restart Codex if the old pet is still cached.

把宠物包复制到 Codex 自定义宠物目录：

```bash
cp -R pets/two-and-a-half-year-trainee ~/.codex/pets/
```

然后在 `~/.codex/config.toml` 中选择它：

```toml
selected-avatar-id = "custom:two-and-a-half-year-trainee"
```

如果界面仍显示旧宠物，重启 Codex。

You can also use the helper script:

```bash
./scripts/install-local.sh --select
```

## Package / 文件结构

```text
pets/two-and-a-half-year-trainee/
  VERSION
  pet.json
  spritesheet.webp
```

Project metadata is in [project.json](project.json). Release history is in [CHANGELOG.md](CHANGELOG.md). Release steps are in [docs/release-checklist.md](docs/release-checklist.md).

The sprite atlas is `1536 x 1872`, split into `8 x 9` cells. Each cell is `192 x 208` pixels. Transparent cells are intentionally empty.

精灵图尺寸为 `1536 x 1872`，按 `8 x 9` 单元格排列，每格 `192 x 208`。空白透明格是正常的。

## Animation States / 动作状态

The current atlas uses the Codex pet row contract:

| Row | State | Motion |
| --- | --- | --- |
| 0 | `idle` | Back-facing computer work / 背影电脑工作待机 |
| 1 | `running-right` | Basketball movement to the right / 向右移动篮球动作 |
| 2 | `running-left` | Basketball movement to the left / 向左移动篮球动作 |
| 3 | `waving` | Back-facing shoulder-push hover / 背影肩膀顶悬停 |
| 4 | `jumping` | Jump motion / 跳跃 |
| 5 | `failed` | Failed or awkward recovery / 失败或尴尬恢复 |
| 6 | `waiting` | Lazy jump-wave for approval / 等待确认时跳起来招手 |
| 7 | `running` | Active computer work / 工作中敲键盘 |
| 8 | `review` | Focused review stance / 专注查看 |

More detail is in [docs/states.md](docs/states.md).

## Validation / 校验

The packaged atlas was validated with:

- format: `WEBP`
- mode: `RGBA`
- size: `1536 x 1872`
- transparent RGB residue pixels: `0`
- errors: `0`
- warnings: `0`

Validation metadata is stored at [assets/validation.json](assets/validation.json).

Run local validation:

```bash
./scripts/validate-local.sh
./scripts/check-project.sh
```

Build a release ZIP:

```bash
./scripts/package-release.sh
./scripts/check-project.sh
```

Continuous validation also runs on GitHub Actions for every push and pull request.

## Contributing / 参与贡献

Good contributions should preserve the project boundary:

- keep the character original and non-impersonating;
- do not add real-person names, agency names, video screenshots, or platform watermarks;
- keep exported sprites transparent and aligned to `192 x 208` cells;
- include updated preview GIFs when changing animation rows;
- run a visual review before opening a PR.

欢迎提交动作优化、像素风统一、安装脚本、文档翻译或 Codex pet 兼容性改进。请保持原创边界，不要加入真人姓名、经纪公司名、视频截图或平台水印。

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution rules and validation commands.

## License / 许可证

MIT. See [LICENSE](LICENSE).
