# Ideogram 4 KJ Prompt Crafter

把任意自然语言、设计 brief、参考图描述、旧提示词或多语言输入，转换成详细、稳定、可校验的 Ideogram 4 结构化 JSON，适配 Kijai 的 **Ideogram 4 Prompt Builder KJ** 节点。

Convert ideas, briefs, image descriptions, legacy prompts, and multilingual input into detailed, canonical Ideogram 4 JSON captions compatible with KJNodes.

## 适用场景

这个 Skill 面向已经在 ComfyUI / KJNodes 中使用 **Ideogram 4 Prompt Builder KJ** 的用户，帮助把松散想法、中文 brief、参考图描述、旧提示词、海报文案、包装设计、角色设定和产品拍摄需求整理成可直接导入的 Ideogram 4 caption JSON。

它重点解决三件事：

- 把自然语言转换成 Ideogram 4 源码兼容的结构化字段；
- 保留可见文字、中文、标点、大小写、日期、价格、品牌词和排版层级；
- 自动避开 KJ caption 不支持的根字段，把宽高比与画布尺寸留给 ComfyUI / KJ 节点处理。

## 特性

- 任意输入转 Ideogram 4 结构化 JSON
- 严格遵守 KJ / Ideogram 原生字段与字段顺序
- 支持摄影、插画、3D、海报、封面、包装、角色、产品和复杂文字排版
- 精确保留中文及其他 Unicode 可见文字
- 支持 `obj` / `text` 元素、可选边界框和色板
- 自动避免不支持的 `aspect_ratio`、`width`、`height`、`negative_prompt` 等根字段
- 原生边界框：0–1000 整数网格，`[ymin,xmin,ymax,xmax]`
- 全局色板最多 16 色，单元素最多 5 色，统一大写 `#RRGGBB`
- 附带独立 JSON 校验与规范化工具
- 默认不要求宽高比；画布尺寸继续由 ComfyUI / KJ 节点负责

## 默认输出契约

默认情况下，Skill 只输出一个有效 JSON 对象，不带 Markdown 围栏、标题、解释、负面提示词或额外粘贴说明。输出可以直接进入 KJ 节点的 `import_json` 输入。

需要解释、多个版本、可读性格式化或字段分析时，可以在请求中显式说明。

## 源码兼容基线

本技能按 2026-07-15 的上游源码制作和验证：

- [Ideogram 4 Prompting Guide](https://github.com/ideogram-oss/ideogram4/blob/main/docs/prompting.md)
- [Ideogram 4 CaptionVerifier](https://github.com/ideogram-oss/ideogram4/blob/main/src/ideogram4/caption_verifier.py)
- [Ideogram 4 Magic Prompt](https://github.com/ideogram-oss/ideogram4/blob/main/src/ideogram4/magic_prompt.py)
- [ComfyUI-KJNodes Ideogram 4 node](https://github.com/kijai/ComfyUI-KJNodes/blob/main/nodes/ideogram4_nodes.py)

具体 commit 和版本漂移处理方式见 [`source-baseline.md`](skills/ideogram4-kj-prompt-crafter/references/source-baseline.md)。

## 安装

### 方法一：克隆后复制

```bash
git clone https://github.com/AI-KSK/ideogram4-kj-prompt-crafter.git
cp -R ideogram4-kj-prompt-crafter/skills/ideogram4-kj-prompt-crafter ~/.codex/skills/
```

Windows PowerShell：

```powershell
git clone https://github.com/AI-KSK/ideogram4-kj-prompt-crafter.git
Copy-Item -Recurse ideogram4-kj-prompt-crafter\skills\ideogram4-kj-prompt-crafter "$HOME\.codex\skills\"
```

重启 Codex 或开始一个新任务后即可使用。

### 方法二：使用 Codex Skill Installer

让 Codex 执行：

```text
Use skill-installer to install the skill from:
https://github.com/AI-KSK/ideogram4-kj-prompt-crafter/tree/main/skills/ideogram4-kj-prompt-crafter
```

## 使用

显式调用：

```text
Use $ideogram4-kj-prompt-crafter to turn this idea into a detailed KJ-compatible Ideogram 4 JSON prompt:
一位穿黑色刺绣旗袍的银发女性，青绿色背景，电影时尚肖像。
```

也可以直接输入：

```text
把这个海报 brief 转成 Ideogram 4 KJ JSON，完整保留全部中文标题和日期。
```

默认输出为单个、紧凑、无 Markdown 围栏的 JSON 对象，可直接送入 KJ 节点的 `import_json`。

## JSON 结构

```json
{
  "high_level_description": "...",
  "style_description": {
    "aesthetics": "...",
    "lighting": "...",
    "medium": "graphic_design",
    "art_style": "...",
    "color_palette": ["#RRGGBB"]
  },
  "compositional_deconstruction": {
    "background": "...",
    "elements": [
      {
        "type": "obj",
        "bbox": [100, 200, 900, 800],
        "desc": "...",
        "color_palette": ["#RRGGBB"]
      },
      {
        "type": "text",
        "bbox": [80, 60, 240, 520],
        "text": "原样保留的文字",
        "desc": "..."
      }
    ]
  }
}
```

摄影分支使用以下顺序：

```text
aesthetics → lighting → photo → medium → color_palette
```

非摄影分支使用以下顺序：

```text
aesthetics → lighting → medium → art_style → color_palette
```

## 21:9 与约 200 万像素

宽高比不是 JSON 根字段。请在 KJ / ComfyUI 画布中设置尺寸。

严格 21:9、接近 200 万像素且宽高均为 16 的倍数时，推荐：

```text
2128 × 912 = 1,940,736 pixels
```

## 校验提示词

```bash
python skills/ideogram4-kj-prompt-crafter/scripts/validate_caption.py caption.json
```

规范化字段顺序、色值大小写并输出紧凑 JSON：

```bash
python skills/ideogram4-kj-prompt-crafter/scripts/validate_caption.py caption.json --canonicalize > caption.min.json
```

## 目录结构

```text
skills/ideogram4-kj-prompt-crafter/
├── SKILL.md
├── agents/openai.yaml
├── references/
│   ├── craft.md
│   ├── examples.md
│   ├── schema.md
│   └── source-baseline.md
└── scripts/
    └── validate_caption.py
```

仓库根目录只保留安装和引用所需内容：`README.md`、`LICENSE` 与 `skills/ideogram4-kj-prompt-crafter/`。可安装 Skill ZIP 和 86 条 21:9 / 约 200 万像素润色提示词 DOCX 属于发布包附件，不是 Skill 运行时必需文件。

## 说明

- 这是独立制作的源码兼容技能，不是 Ideogram 官方托管 Magic Prompt 的复制品。
- Ideogram 的线上生产 Magic Prompt 与公开源码版本并不相同，生成结果可能存在差异。
- 上游字段发生变化时，应优先以官方 `caption_verifier.py` 和 KJ 的 `ideogram4_nodes.py` 为准。

## License

[MIT](LICENSE)
