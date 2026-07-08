#!/usr/bin/env python3
"""
把文案拼成小红书txt并落盘。
用法：
    python make_txt.py "岗位名称" 正文文件.txt
或在代码里 import 后调用 build_txt。

输出格式：
    标题
    <空行>
    正文
    <空行>
    标签
"""
import sys
import os

FIXED_TAGS = "#求职 #人工智能就业 #零经验求职 #应届生 #工作不好找我苦了 #开发 #猫猫meme #初入职场 #JD"

TITLE_TMPL = "如果你没经验，可以说自己做过{role}"


def build_txt(role: str, body: str, tags: str = FIXED_TAGS,
              out_dir: str = "/mnt/user-data/outputs") -> str:
    """role: 岗位名称; body: 正文(不含标题不含标签); 返回写出的文件路径。"""
    title = TITLE_TMPL.format(role=role)
    body = body.strip()
    # 若正文里已经带了标题，去掉，避免重复
    if body.startswith(title):
        body = body[len(title):].lstrip()
    content = f"{title}\n\n{body}\n\n{tags}\n"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"{role}.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return path


def _quick_checks(text: str):
    """轻量自检，打印告警，不阻断。"""
    warns = []
    if "——" in text or "\u2014" in text:
        warns.append("出现破折号，需去掉")
    if any(q in text for q in ["“", "”", "\"", "＂"]):
        warns.append("出现双引号，需去掉")
    # 字数（粗略，中文按字符计，去掉标签行和空白）
    body_only = text.split("#")[0]
    n = len("".join(body_only.split()))
    if not (850 <= n <= 1150):
        warns.append(f"正文字数约 {n}，建议落在 900-1100")
    for w in warns:
        print("[warn]", w)
    if not warns:
        print("[ok] 基础自检通过")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    role = sys.argv[1]
    with open(sys.argv[2], encoding="utf-8") as f:
        body = f.read()
    p = build_txt(role, body)
    with open(p, encoding="utf-8") as f:
        _quick_checks(f.read())
    print("written:", p)
