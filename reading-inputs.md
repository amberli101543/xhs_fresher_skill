# 读取输入素材文件

用户提供的岗位职责和帖子素材常见格式：.numbers、.csv、.xlsx、.docx、或直接文字。

## .numbers（苹果Numbers表格）

需要 numbers-parser 库：
```bash
pip install numbers-parser --break-system-packages -q
```
读取：
```python
from numbers_parser import Document
doc = Document('文件.numbers')
for sheet in doc.sheets:
    for table in sheet.tables:
        rows = table.rows()
        header = [c.value if c else None for c in rows[0]]
        print(header)
        for row in rows[1:]:
            vals = [c.value if c else None for c in row]
            # vals[0] 常是标题, vals[1] 常是正文内容
            print(vals[0])
            print(vals[1])
```

## .csv

注意可能带 BOM，用 utf-8-sig：
```python
import csv
with open('文件.csv', encoding='utf-8-sig') as f:
    rows = list(csv.reader(f))
```

## .xlsx

用 openpyxl 或 pandas 读取。

## .docx

```bash
pandoc -t markdown 文件.docx
```

## 两类素材怎么用

1. **岗位职责/技能拆解表**（如"XX JD技能拆解"）：通常有 role_name / capability_name / capability_description 三列。这是骨架，逐条读，提炼出：岗位核心动作、需要的能力、专业术语。用来搭时间线的主干和第三段的核心竞争力。

2. **社交平台工作分享帖子**（如"小红书素材内容_XX"）：通常有标题、内容、点赞/收藏/评论数等列。这是血肉。重点看点赞收藏高的帖子（数据好=读者认可）。从正文里提炼：真实一天的时间安排、具体会遇到的情况、部门协作细节、客户/甲方关系、会踩的坑、常用工具动作、真实情绪和口癖。

先读职责搞清楚岗位是什么，再用帖子把每个时间节点填满具体场景。
