#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
从 aixmb.com (WordPress) 增量同步文章到 Hexo Sakura 博客。

增量规则：
- 拉取远端全部文章 id，与 source/_posts 下已有的「{id}-标题.md」比对
- 只处理本地缺失的 id（默认），已有文章不覆盖
- --force 强制重新生成指定 id；--update 同时刷新 modified 有变化的文章

产物格式（与仓库现有 84 篇保持一致）：
- 文件：source/_posts/{id}-{标题}.md
- 封面：source/img/aixmb/{id}/cover.{ext}  ->  front-matter photos
- 正文图：source/img/aixmb/{id}/01.{ext}, 02.{ext} ...
- front-matter 只保留 title / date / updated / photos / categories

清洗规则：
- 移除「视频讲解：/ YouTube：/ 哔哩哔哩：」三个标题块
- 图片 data-src 才是原图，src 是占位；下载原图并按顺序重命名
- 站点外链 golink 跳转（?golink=base64&nonce=xxx）还原成真实 URL

用法：
    python tools/import_aixmb.py              # 增量：只补缺失
    python tools/import_aixmb.py --dry-run    # 只看差异不写文件
    python tools/import_aixmb.py --ids 1408 1372
    python tools/import_aixmb.py --force --ids 1408
"""

import argparse
import base64
import binascii
import os
import re
import sys
import time

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as to_md

BASE = "https://aixmb.com"
API = BASE + "/wp-json/wp/v2"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS_DIR = os.path.join(ROOT, "source", "_posts")
IMG_DIR = os.path.join(ROOT, "source", "img", "aixmb")

SESSION = requests.Session()
SESSION.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
})

IMG_EXT = (".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg")
VIDEO_TITLES = ("视频讲解", "YouTube", "哔哩哔哩")


# ---------- 基础工具 ----------

def get_json(url, retries=3):
    last = None
    for i in range(retries):
        try:
            r = SESSION.get(url, timeout=60)
            r.raise_for_status()
            return r.json()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1.5 * (i + 1))
    raise last


def q(value):
    """YAML 双引号转义"""
    s = str(value).replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")
    return '"' + s + '"'


def plain(html):
    return BeautifulSoup(html or "", "html.parser").get_text(" ", strip=True)


def safe_name(title, pid):
    """Windows 安全文件名，保留全角符号与空格（与仓库现有命名一致）"""
    name = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "", title).strip()
    name = re.sub(r"\s+", " ", name)
    return f"{pid}-{name}.md"


def decode_golink(href):
    """https://aixmb.com/?golink=<base64>&nonce=xxx  ->  真实地址"""
    if "golink=" not in href:
        return href
    m = re.search(r"golink=([^&]+)", href)
    if not m:
        return href
    token = m.group(1)
    token += "=" * (-len(token) % 4)
    try:
        real = base64.b64decode(token).decode("utf-8")
    except (binascii.Error, UnicodeDecodeError):
        return href
    return real if real.startswith("http") else href


def download(url, dest_dir, name):
    """下载到 dest_dir/name，返回相对站点根的路径；已存在且非空则跳过"""
    os.makedirs(dest_dir, exist_ok=True)
    path = os.path.join(dest_dir, name)
    rel = "/" + os.path.relpath(path, os.path.join(ROOT, "source")).replace("\\", "/")

    if os.path.exists(path) and os.path.getsize(path) > 0:
        return rel
    try:
        r = SESSION.get(url, timeout=60)
        r.raise_for_status()
        if len(r.content) < 100:
            return None
        with open(path, "wb") as f:
            f.write(r.content)
        return rel
    except Exception as e:  # noqa: BLE001
        print(f"    ! 图片下载失败 {url} -> {e}")
        return None


def pick_ext(url, default=".webp"):
    ext = os.path.splitext(url.split("?")[0])[1].lower()
    return ext if ext in IMG_EXT else default


# ---------- 正文转换 ----------

def convert_body(html, pid, stats):
    soup = BeautifulSoup(html or "", "html.parser")
    img_dir = os.path.join(IMG_DIR, str(pid))

    # 1) 干掉视频讲解块
    for el in list(soup.find_all(["h1", "h2", "h3", "h4", "p", "div"])):
        text = el.get_text(" ", strip=True).rstrip("：:")
        if text.startswith(VIDEO_TITLES):
            el.decompose()
            stats["video_removed"] += 1

    # 2) 外链还原 golink
    for a in soup.find_all("a", href=True):
        real = decode_golink(a["href"])
        if real != a["href"]:
            a["href"] = real
            stats["golink_fixed"] += 1

    # 3) 图片本地化并按顺序重命名
    idx = 0
    for img in soup.find_all("img"):
        real = img.get("data-src") or img.get("data-original") or img.get("src")
        if not real:
            img.decompose()
            continue
        if "thumbnail-lg.svg" in real:
            real = img.get("data-src") or img.get("data-original")
        if not real:
            img.decompose()
            continue

        idx += 1
        name = f"{idx:02d}{pick_ext(real)}"
        rel = download(real, img_dir, name)
        if rel:
            img["src"] = rel
            stats["img_ok"] += 1
        else:
            img["src"] = real
            stats["img_fail"] += 1
        img["alt"] = "Ai星码博客"
        for attr in ("data-src", "data-original", "srcset", "class", "loading",
                     "decoding", "width", "height", "style"):
            img.attrs.pop(attr, None)

    # 4) 清掉内联事件
    for tag in soup.find_all(True):
        for attr in list(tag.attrs):
            if attr.startswith("on"):
                del tag.attrs[attr]

    body = to_md(str(soup), heading_style="ATX", bullets="-")
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    return body


# ---------- 单篇 ----------

def build_post(post, cats_map, stats):
    pid = post["id"]
    title = plain(post["title"]["rendered"])

    cover = None
    mid = post.get("featured_media") or 0
    if mid:
        try:
            media = get_json(f"{API}/media/{mid}")
            src = media.get("source_url")
            if src:
                cover = download(src, os.path.join(IMG_DIR, str(pid)),
                                 "cover" + pick_ext(src))
        except Exception as e:  # noqa: BLE001
            print(f"    ! 封面获取失败: {e}")

    body = convert_body(post["content"]["rendered"], pid, stats)

    cats = [cats_map[c] for c in post.get("categories", []) if c in cats_map]
    lines = [
        "---",
        f"title: {q(title)}",
        f"date: {post['date'].replace('T', ' ')}",
        f"updated: {post['modified'].replace('T', ' ')}",
    ]
    if cover:
        lines += ["photos:", f"  - {q(cover)}"]
    if cats:
        lines += ["categories:"] + [f"  - {q(c)}" for c in cats]
    lines += ["---", ""]

    return "\n".join(lines) + "\n" + body + "\n", safe_name(title, pid)


# ---------- 主流程 ----------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", nargs="*", type=int, help="只处理指定 id")
    ap.add_argument("--force", action="store_true", help="已存在也重新生成")
    ap.add_argument("--update", action="store_true", help="已存在但 modified 变了也重新生成")
    ap.add_argument("--dry-run", action="store_true", help="只打印差异")
    args = ap.parse_args()

    os.makedirs(POSTS_DIR, exist_ok=True)
    os.makedirs(IMG_DIR, exist_ok=True)

    print(">>> 拉取分类...")
    cats_map = {c["id"]: c["name"] for c in get_json(f"{API}/categories?per_page=100")}

    print(">>> 拉取远端文章列表...")
    remote = []
    page = 1
    while True:
        batch = get_json(f"{API}/posts?per_page=100&page={page}"
                         f"&_fields=id,date,modified,title,featured_media,categories")
        if not batch:
            break
        remote.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    print(f"    远端 {len(remote)} 篇")

    # 本地已有 id -> 文件名
    local = {}
    for name in os.listdir(POSTS_DIR):
        m = re.match(r"^(\d+)-", name)
        if m:
            local[m.group(1)] = name
    print(f"    本地 {len(local)} 篇")

    targets = []
    for p in remote:
        pid = str(p["id"])
        if args.ids and p["id"] not in args.ids:
            continue
        if pid in local and not args.force:
            if args.update:
                old = os.path.join(POSTS_DIR, local[pid])
                head = open(old, encoding="utf-8").read(600)
                m = re.search(r"^updated:\s*(.+)$", head, re.M)
                old_mod = m.group(1).strip() if m else ""
                if old_mod == p["modified"].replace("T", " "):
                    continue
            else:
                continue
        targets.append(p)

    print(f"\n>>> 待处理 {len(targets)} 篇")
    if not targets:
        print("已是最新，无需更新。")
        return

    if args.dry_run:
        for p in targets:
            print(f"    {p['id']}  {p['date'][:10]}  {plain(p['title']['rendered'])[:50]}")
        return

    stats = {"written": 0, "failed": 0, "img_ok": 0, "img_fail": 0,
             "video_removed": 0, "golink_fixed": 0}

    for i, p in enumerate(targets, 1):
        try:
            full = get_json(f"{API}/posts/{p['id']}")
            content, filename = build_post(full, cats_map, stats)
            with open(os.path.join(POSTS_DIR, filename), "w", encoding="utf-8") as f:
                f.write(content)
            stats["written"] += 1
            print(f"[{i}/{len(targets)}] OK   {filename}")
        except Exception as e:  # noqa: BLE001
            stats["failed"] += 1
            print(f"[{i}/{len(targets)}] FAIL id={p['id']}: {e}")

    print("\n========== 统计 ==========")
    for k, v in stats.items():
        print(f"{k}: {v}")
    print(f"文章目录: {POSTS_DIR}")
    print(f"图片目录: {IMG_DIR}")


if __name__ == "__main__":
    sys.exit(main())
