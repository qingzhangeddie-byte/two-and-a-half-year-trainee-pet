# Contributing / 参与贡献

Thanks for improving Two-and-a-Half-Year Trainee Pet.

感谢你改进两年半练习生桌面宠物。

## Project Boundary / 项目边界

This project is an original pixel-style desktop pet. Keep it non-impersonating and non-official.

这是一个原创像素风桌面宠物项目。请保持非真人复刻、非官方项目的边界。

Do not add:

- real-person names, portraits, voices, or identity claims;
- agency names, brand marks, platform watermarks, or endorsement wording;
- scraped screenshots, video frames, raw browser captures, or third-party media;
- generation prompts, decoded work strips, temporary frames, or private local paths.

请不要加入：

- 真人姓名、肖像、声音或身份指向；
- 经纪公司名、品牌标识、平台水印或官方背书暗示；
- 抓取截图、视频帧、浏览器原始截图或无权发布的第三方素材；
- 生成 prompt、decoded 制作过程图、临时帧或本机私有路径。

## Animation Changes / 动画修改

When changing animation rows:

- keep the atlas at `1536 x 1872`;
- keep each cell at `192 x 208`;
- preserve transparent backgrounds;
- update matching preview GIFs in `assets/`;
- update `assets/contact-sheet.png` if the full spritesheet changes;
- run validation before opening a pull request.

修改动作时：

- 保持整图 `1536 x 1872`；
- 保持单格 `192 x 208`；
- 保持透明背景；
- 同步更新 `assets/` 下的预览 GIF；
- 如果 spritesheet 变化，同步更新 `assets/contact-sheet.png`；
- 提交 PR 前先运行校验。

## Validation / 校验

```bash
./scripts/validate-local.sh
./scripts/check-project.sh
./scripts/package-release.sh
./scripts/check-project.sh
```

## Versioning / 版本

This project uses simple semantic versioning:

- patch version: docs, metadata, packaging, search keywords, or small sprite fixes;
- minor version: new animation rows, new install targets, or notable asset changes;
- major version: incompatible pet package layout or renamed stable pet id.

版本规则：

- patch：文档、元数据、打包、搜索关键词、小型素材修复；
- minor：新增动作、安装目标或明显素材变化；
- major：不兼容的包结构变化或稳定 pet id 改名。
