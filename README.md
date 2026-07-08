# 小红书文案 Skill — Cursor 本地部署

## 这个包是什么

把"如果你没经验，可以说自己做过XXXX岗位"文案生成流程做成了 Cursor 可直接用的规则。

## 目录结构

```
cursor-package/
├── .cursor/
│   └── rules/
│       └── xiaohongshu-post.mdc      ← Cursor 规则文件（触发+流程）
└── skill-assets/
    └── xiaohongshu-no-experience-post/
        ├── SKILL.md                  ← 原始skill文档（参考用）
        ├── references/               ← 结构/写作/自检/样板等细则
        └── scripts/make_txt.py       ← 生成txt并自检的脚本
```

## 部署步骤

1. 把 `.cursor` 和 `skill-assets` 两个文件夹**整个复制到你的 Cursor 项目根目录**。
   如果项目里已经有 `.cursor/rules/`，只需把 `xiaohongshu-post.mdc` 放进去即可。

2. 重启或重新打开 Cursor，让它加载新规则。

3. 在 Cursor 的 Chat/Agent 面板里按这个格式发指令：

   ```
   生成AI数据分析师主题文案，参考材料如下：
   [粘贴岗位职责/技能拆解]
   [粘贴帖子素材]
   ```

   Agent 会自动匹配规则并按三段式流程生成。

## 注意事项

- **自动触发不稳时**：手动 @ 一下规则文件强制生效：
  `@.cursor/rules/xiaohongshu-post.mdc 生成XX主题文案，参考材料如下：...`

- **.numbers 素材**：本地解析需 `pip install numbers-parser`。更省事是先在 Numbers 里导出成 CSV 再喂给它。

- **脚本落盘**：`make_txt.py` 需要本地 Python 3。若不想装环境，可让 Agent 直接把文案输出在对话里，格式一样（标题+正文+固定标签）。

- **改标签/改岗位名**：标签固定写在 mdc 和 SKILL.md 里；如需长期改动，直接编辑 `xiaohongshu-post.mdc` 的"硬性规则速记"部分即可。
