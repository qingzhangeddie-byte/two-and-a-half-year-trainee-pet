# 两年半练习生 Codex Pet｜唱跳 Rap 篮球像素桌面宠物

两年半练习生是一个原创像素风 Codex 桌面宠物。它的核心气质是：两年半练习生梗感、唱跳 Rap、唱跳rap、篮球动作、背影肩膀顶、坐在电脑前认真又有点偷懒地开工。

当前版本：`0.1.1`

![预览](assets/preview-showcase.gif)

## 项目边界

这个项目不是任何真实人物、经纪公司、品牌、平台或权利方的官方项目，也不使用真人姓名作为角色身份。项目名是中文互联网语境下的玩笑式表达，角色本身按原创像素宠物处理。

开源发布时建议保持这个边界：

- 不写真人姓名；
- 不附原视频截图；
- 不把角色描述成真人复刻；
- 不暗示官方授权、合作或背书；
- 不加入平台水印、经纪公司名称或粉圈攻击性文案。

完整说明见 [NOTICE.md](NOTICE.md)。

## 搜索关键词

两年半练习生, 唱跳 Rap, 唱跳rap, 篮球, 篮球梗, 桌面宠物, 像素宠物, Codex pet, desktop pet, pixel pet, two-and-a-half-year trainee, two and a half year trainee, rap dance, basketball dance, Chinese meme pet

## 预览

| 场景 | 预览 | 说明 |
| --- | --- | --- |
| 待机 | ![待机](assets/preview-idle.gif) | 背对镜头坐在电脑前敲键盘，屏幕显示绿色终端雨。 |
| 鼠标悬停 | ![悬停](assets/preview-hover.gif) | 背影肩膀顶，动作夸张，头发有飞扬感。 |
| 等待确认 | ![等待](assets/preview-waiting.gif) | 小人跳起来偷懒，并向用户招手。 |

完整 spritesheet：

![完整动作表](assets/contact-sheet.png)

## 安装

把宠物包复制到 Codex 自定义宠物目录：

```bash
cp -R pets/two-and-a-half-year-trainee ~/.codex/pets/
```

然后编辑 `~/.codex/config.toml`：

```toml
selected-avatar-id = "custom:two-and-a-half-year-trainee"
```

如果 Codex 仍显示旧宠物，重启 Codex 或打开新窗口，让界面重新加载自定义宠物。

也可以直接使用脚本安装并选中：

```bash
./scripts/install-local.sh --select
```

## 文件结构

```text
pets/two-and-a-half-year-trainee/
  VERSION
  pet.json
  spritesheet.webp
```

`spritesheet.webp` 是最终宠物文件：

- 尺寸：`1536 x 1872`
- 单格：`192 x 208`
- 布局：`8` 列 x `9` 行
- 格式：`WEBP RGBA`
- 透明残留像素：`0`

项目元数据见 [project.json](project.json)，版本记录见 [CHANGELOG.md](CHANGELOG.md)，发布检查清单见 [docs/release-checklist.md](docs/release-checklist.md)。

本地校验：

```bash
./scripts/validate-local.sh
./scripts/check-project.sh
```

生成发布 ZIP：

```bash
./scripts/package-release.sh
./scripts/check-project.sh
```

每次 push 和 pull request 也会通过 GitHub Actions 自动校验。

## 动作状态

| 行 | 状态 | 动作 |
| --- | --- | --- |
| 0 | `idle` | 背影坐着弄电脑，作为待机动画 |
| 1 | `running-right` | 向右移动时的篮球动作 |
| 2 | `running-left` | 向左移动时的篮球动作 |
| 3 | `waving` | 鼠标悬停时的背影肩膀顶 |
| 4 | `jumping` | 跳跃 |
| 5 | `failed` | 失败或尴尬恢复 |
| 6 | `waiting` | 等待用户确认时跳起来招手 |
| 7 | `running` | 工作中，背影坐着敲键盘 |
| 8 | `review` | 专注查看 |

更详细的开发说明见 [docs/states.md](docs/states.md)。

## 贡献建议

欢迎提交：

- 更顺滑的动作帧；
- 更统一的像素风细节；
- 更好的安装脚本；
- Codex pet 兼容性改进；
- 文档翻译或 README 优化。

提交动画改动时，请同时更新 `assets/` 下的预览 GIF，并确保 spritesheet 仍然是透明背景、尺寸正确、单元格对齐。

贡献规则和校验命令见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可证

MIT。详见 [LICENSE](LICENSE)。
