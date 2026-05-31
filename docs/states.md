# Animation States / 动作状态

The pet uses a Codex-style `8 x 9` spritesheet contract. The atlas is `1536 x 1872`; each frame cell is `192 x 208`.

本项目采用 Codex 风格的 `8 x 9` spritesheet 约定。整图尺寸为 `1536 x 1872`，每个动作格为 `192 x 208`。

## State Map / 状态映射

| Row | State | Frames | English Description | 中文说明 |
| --- | --- | ---: | --- | --- |
| 0 | `idle` | 6 | Back-facing trainee seated at a computer, typing with green terminal rain on screen. | 待机：背对镜头坐在电脑前敲键盘，屏幕有绿色终端雨。 |
| 1 | `running-right` | 8 | Directional movement to the right with basketball motion. | 向右移动：带篮球动作的移动帧。 |
| 2 | `running-left` | 8 | Directional movement to the left with basketball motion. | 向左移动：带篮球动作的移动帧。 |
| 3 | `waving` | 4 | Hover animation: back-facing shoulder-push dance, exaggerated and punchy. | 鼠标悬停：背影肩膀顶，动作夸张有力。 |
| 4 | `jumping` | 5 | Vertical jump loop. | 跳跃动作。 |
| 5 | `failed` | 8 | Awkward failed-state recovery with basketball prop. | 失败状态：尴尬恢复动作，保留篮球道具。 |
| 6 | `waiting` | 6 | Waiting-for-user-input animation: jumps up, slacks off, waves. | 等待用户确认：跳起来偷懒并招手。 |
| 7 | `running` | 6 | Active work state: same back-facing computer setup as idle. | 工作中：背对镜头坐着用电脑，和待机保持一致。 |
| 8 | `review` | 6 | Focused review stance with subtle pose variation. | 审查状态：专注查看，轻微姿态变化。 |

## Visual Rules / 视觉规则

- Keep the pet readable at `192 x 208`.
- Keep transparent backgrounds; avoid white boxes and shadows.
- Do not place important pixels outside the cell boundary.
- Do not add real-person names, logos, watermarks, agency names, or scraped media.
- Update preview GIFs whenever a row changes.

中文规则：

- 在 `192 x 208` 尺寸下仍要能看清角色轮廓。
- 保持透明背景，不要出现白底块或投影残留。
- 不要让关键像素超出单元格边界。
- 不加入真人姓名、Logo、水印、经纪公司名或抓取素材。
- 修改动作行后同步更新预览 GIF。
