# Sky Blog (Hexo + Sakura)

基于 [Hexo 8](https://hexo.io/) 与二次元风 [Sakura](https://github.com/honjun/hexo-theme-sakura) 主题的个人静态博客。

- 在线地址：https://zhixiaotx.github.io/skyblog/
- 源码分支：`main`（本仓库）
- 产物分支：`gh-pages`（构建出的静态文件）

> 本 README 是从零开始、把整套工程讲明白的"小白手册"。读完即可：
> 本地跑起来 → 写文章/换封面/换壁纸 → 推 GitHub → 一键部署到
> **GitHub Pages / Cloudflare Pages / Vercel / Netlify** 任一平台。

---

## 目录

1. [技术栈与特性](#1-技术栈与特性)
2. [仓库分支与部署总览](#2-仓库分支与部署总览)
3. [快速开始（30 秒跑起来）](#3-快速开始30-秒跑起来)
4. [目录结构详解（每个文件/夹的作用）](#4-目录结构详解每个文件夹的作用)
5. [写新文章](#5-写新文章)
6. [文章封面图（photos）设置](#6-文章封面图photos设置)
7. [壁纸（首页背景图）设置](#7-壁纸首页背景图设置)
8. [菜单 / 头像 / 音乐 / 社交配置](#8-菜单--头像--音乐--社交配置)
    - [8.5 背景音乐详细设置（换歌单/本地音乐/疑难）](#85-背景音乐详细设置换歌单--本地音乐--疑难解答)
9. [标签 / 分类页空白修复](#9-标签--分类页空白修复)
10. [移动端适配](#10-移动端适配)
11. [相对路径与子目录部署](#11-相对路径与子目录部署)
12. [部署指南](#12-部署指南)
    - [A. GitHub Pages（推荐：先推 `gh-pages` 再部署）](#a-github-pages推荐先推-gh-pages-再部署)
    - [B. Cloudflare Pages](#b-cloudflare-pages)
    - [C. Vercel](#c-vercel)
    - [D. Netlify](#d-netlify)
13. [GitHub Actions 自动化 CI](#13-github-actions-自动化-ci)
14. [常见问题与排错](#14-常见问题与排错)
15. [命令速查（CMD/PowerShell/Git Bash 都可）](#15-命令速查cmdpowershellgit-bash-都可)
16. [避坑清单（必读）](#16-避坑清单必读)
17. [赞赏（"赏"）二维码：换成自己的收款码](#17-赞赏赏二维码换成自己的收款码)
18. [批量导入外部博客文章（84 篇实战）](#18-批量导入外部博客文章84-篇实战)
19. [页脚署名 / 版权文字怎么改](#19-页脚署名--版权文字怎么改)
20. [音乐播放器（myhkw 免插件版）](#20-音乐播放器myhkw-免插件版)
21. [首页头像与头像下方的社交链接](#21-首页头像与头像下方的社交链接)
22. [导航栏站名左边加头像](#22-导航栏站名左边加头像)
23. [去掉标题后面的 ¶ 符号](#23-去掉标题后面的--符号)
24. [关掉头部背景视频（不自动播放）](#24-关掉头部背景视频不自动播放)
25. [看板娘挪到左侧 + 社交图标改回品牌色](#31-看板娘挪到左侧--社交图标改回品牌色)（正文编号 §31）
26. [移动端页脚与电脑端署名统一](#32-移动端页脚与电脑端署名统一)（正文编号 §32）
27. [清单 / 留言板 / 关于子页 + 友人帐「本站」域名无关](#33-清单--留言板--关于子页--友人帐本站域名无关)（正文编号 §33）
28. [关于两篇文章改顶级路径 + 清单/留言板改占位页](#34-关于两篇文章改顶级路径--清单留言板改占位页)（正文编号 §34）
29. [文章页作者信息空头像/空文字修复](#35-文章页作者信息空头像空文字修复)（正文编号 §35）
30. [404 页链接不再写死 /skyblog/ 前缀](#36-404-页链接不再写死-skyblog-前缀)（正文编号 §36）
31. [aixmb.com 数据增量同步](#37-aixmbcom-数据增量同步)（正文编号 §37）
32. [资源导航面板挂到 /nav/](#38-资源导航面板挂到-nav)（正文编号 §38）
33. [顶部菜单 9 项保持单行](#39-顶部菜单-9-项保持单行)（正文编号 §39）
34. [头部菜单不写死水平宽度](#40-头部菜单不写死水平宽度)（正文编号 §40）
35. [头部菜单间距微调](#41-头部菜单间距微调)（正文编号 §41）
36. [/nav/ 两个面板之间加互跳入口](#42-nav-两个面板之间加互跳入口)（正文编号 §42）
37. [把「自动 Logo」版设为 /nav/ 默认页](#43-把自动-logo版设为-nav-默认页)（正文编号 §43）
38. [头部导航条改为不透明纯色](#44-头部导航条改为不透明纯色)（正文编号 §44）
39. [图片目录 /img/aixmb/ 改名为 /img/pic/](#45-图片目录-imgaixmb-改名为-imgpic)（正文编号 §45）
40. [清掉残留的 aixmb 命名](#46-清掉残留的-aixmb-命名脚本改名--路径-bug)（正文编号 §46）

---

## 1. 技术栈与特性

| 模块 | 选型 | 说明 |
| --- | --- | --- |
| 框架 | Hexo 8 (`hexo@8.1.2`) | Node.js 静态博客 |
| 主题 | Sakura（已二次定制） | 二次元风格、动漫背景、APlayer 内嵌 |
| 部署 | GitHub Pages（`gh-pages` 分支） | 也兼容 Cloudflare/Vercel/Netlify |
| 文章渲染 | `hexo-renderer-marked` + `hexo-renderer-ejs/pug/stylus` | |
| 标签/分类 | `hexo-generator-tag` / `hexo-generator-category` | |
| 搜索 | `hexo-generator-search` + Insight 搜索 | |
| RSS | `hexo-generator-feed` → `atom.xml` | |
| 部署插件 | `hexo-deployer-git`（**本仓库禁用，见 §16**） | 仅作依赖保留 |
| 音乐 | 自定义 APlayer（`api.i-meto.com` + 网易云飙升榜） | 坏链自动切下一首 |
| 评论 | 暂未启用（Valine / Waline 留口） | |

---

## 2. 仓库分支与部署总览

```
┌────────────────────────────────────────────────────────┐
│ main（源码，Push 后 GitHub 看到的是这个分支）           │
│ ├─ _config.yml        站点主配置                        │
│ ├─ _config.sakura.yml Sakura 主题覆盖                   │
│ ├─ source/            文章/页面/图片源文件               │
│ ├─ themes/sakura/     主题（含已定制的 layout）          │
│ ├─ scaffolds/         文章/页面模板                     │
│ └─ package.json       依赖                              │
└────────────────────────────────────────────────────────┘
                          ↓  npx hexo g
┌────────────────────────────────────────────────────────┐
│ public/（构建产物，**不要**手动改）                     │
└────────────────────────────────────────────────────────┘
                          ↓  拷贝到独立部署仓
┌────────────────────────────────────────────────────────┐
│ gh-pages（产物，GitHub Pages 真正对外服务的分支）       │
└────────────────────────────────────────────────────────┘
                          ↓  GitHub Pages 自动发布
                   https://zhixiaotx.github.io/skyblog/
```

**两个分支互不干扰**：源码改动推 `main`；产物改动推 `gh-pages`。

---

## 3. 快速开始（30 秒跑起来）

### 前置

- **Node.js 16+**（推荐 18 或 20，本机用 22）
- **Git**
- 一个代码编辑器（VS Code 即可）

### 步骤

```bash
# 1. 克隆
git clone https://github.com/zhixiaotx/skyblog.git
cd skyblog

# 2. 安装依赖（首次或 package.json 变后）
npm install

# 3. 本地预览
npx hexo server
# 浏览器打开 http://localhost:4000/skyblog/
```

> 看到博客首页即成功。停服务按 `Ctrl + C`。

---

## 4. 目录结构详解（每个文件/夹的作用）

```
hexo-blog/
├── _config.yml                # 【站点主配置】标题/URL/语言/部署
├── _config.sakura.yml         # 【Sakura 主题覆盖配置】
├── _config_cf.yml             # 【Cloudflare 部署覆盖】url/root 改为根路径（见 §12.B）
├── package.json               # 【依赖清单】npm install 装这里
├── readme.md                  # 【本文档】
├── .gitignore                 # Git 忽略规则（public/node_modules 不入版本）
├── docs/                      # 项目文档（不参与部署）
│   └── 404-custom-backup.html # 404 渐变版备份（线上 404 如需回退用它）
├── .github/                   # （可选）GitHub Actions CI
│   └── workflows/
│       └── deploy.yml         # 自动构建 + 推送 gh-pages
│
├── source/                    # ★ 所有内容的源头
│   ├── 404.html               #   404 页（渐变+樱花+按钮，自定义版）
│   ├── _posts/                #   文章（Markdown）
│   │   ├── hello-world.md
│   │   ├── GitHub从入门到精通.md
│   │   └── 关于-GitHub-的一些事情.md
│   ├── about/index.md         #   关于页（layout: about 不需要）
│   ├── tags/index.md          #   ★ 标签根页（必须有，否则 /tags/ 404）
│   ├── categories/index.md    #   ★ 分类根页（必须有，否则 /categories/ 404）
│   └── img/                   #   图片资源
│       ├── favicon.png        #     浏览器标签小图标
│       ├── wallpaper/         #     8 张首页背景壁纸
│       │   ├── anime-scene.webp
│       │   ├── china-city.webp
│       │   ├── night-clouds.webp
│       │   ├── city-night.webp
│       │   ├── beach-sailboat.webp
│       │   ├── country-cottage.webp
│       │   ├── hammock.webp
│       │   └── bookshelf.webp
│       └── cover/             #   文章封面图（自己放）
│
├── themes/
│   └── sakura/                # ★ 主题（已定制，不要再 git clone 替换）
│       ├── _config.yml        #   主题默认配置（**改这里影响所有人**）
│       ├── layout/            #   EJS 模板（决定页面长什么样）
│       │   ├── index.ejs      #     首页
│       │   ├── post.ejs       #     文章页
│       │   ├── page.ejs       #     普通页
│       │   ├── archive.ejs    #     归档
│       │   ├── tag.ejs        #     ★ 标签页（根/单标签都走这里）
│       │   ├── category.ejs   #     ★ 分类页（同上）
│       │   ├── links.ejs      #     友人帐
│       │   ├── bangumi.ejs    #     番组
│       │   ├── donate.ejs     #     赞赏
│       │   ├── layout.ejs     #     全局骨架
│       │   ├── _partial/      #     片段（头/脚/菜单/播放器/分享）
│       │   └── _widget/       #     文章卡片/列表项
│       └── source/            #   主题自带 CSS/JS/字体
│           ├── css/style.css  #     ★ 已定制：菜单单行/间距/代码块颜色
│           ├── js/
│           └── fonts/
│
├── scaffolds/                 # 文章/页面/草稿的模板
│   ├── post.md                #   `hexo new` 用的模板
│   ├── page.md                #   `hexo new page` 用的模板
│   └── draft.md               #   草稿
│
└── public/                    # 【构建产物】hexo g 生成；不要手改；不入版本
```

**关键约定**

- 改主题配置 → 优先改 `_config.sakura.yml`（覆盖默认），别动 `themes/sakura/_config.yml`
- 改主题模板/样式 → 可以直接改 `themes/sakura/layout/*`、`themes/sakura/source/css/*`（已定制）
- 改菜单/封面 → 改 front matter 或配置文件，不要动 Markdown 正文外的 HTML

---

## 5. 写新文章

### 5.1 创建文章

```bash
npx hexo new "我的第一篇博客"
# 实际生成：source/_posts/我的第一篇博客.md
```

文件立刻可编辑。Front-matter（`---` 之间的 YAML）会自动生成：

```markdown
---
title: 我的第一篇博客
date: 2026-08-27 18:00:00
tags:
  - 技术
categories:
  - 生活
---
```

### 5.2 Front-matter 字段说明

| 字段 | 必填 | 说明 | 示例 |
| --- | --- | --- | --- |
| `title` | ✅ | 文章标题 | `title: GitHub从入门到精通` |
| `date` | ✅ | 发布时间 | `date: 2026-08-27 15:07:00` |
| `updated` | – | 更新时间 | `updated: 2026-08-28 10:00:00` |
| `tags` | – | 标签（数组） | `tags: [技术, github]` |
| `categories` | – | 分类（数组） | `categories: [技术]` |
| `photos` | – | **封面/缩略图**（数组，第一张为封面） | `photos: [/img/cover/xx.jpg]` |
| `description` | – | 文章摘要 | `description: 一句话简介` |
| `comments` | – | 是否启用评论 | `comments: true` |
| `mathjax` | – | 是否启用数学公式 | `mathjax: true` |
| `top` | – | 置顶（数字越大越靠前） | `top: 100` |

### 5.3 写完预览

```bash
npx hexo server
# 浏览器看 http://localhost:4000/skyblog/
```

写完满意后：

```bash
npx hexo clean && npx hexo generate     # 重新生成 public/
# 然后走 §12 的部署流程
```

### 5.4 写独立页面（如" /留言" /" /清单"）

```bash
npx hexo new page comment       # 生成 source/comment/index.md
# 编辑 front-matter 写 layout: comment 等，详见对应模板
```

### 5.5 完整文章模板（直接复制改）

```markdown
---
title: 文章标题                  # 必填
date: 2026-08-27 21:00:00      # 必填
updated: 2026-08-27 21:00:00
tags:
  - 技术                        # 可多个
  - Hexo
categories:
  - 技术                        # 建议 1 个
photos:
  - /img/cover/your-cover.jpg   # 封面图（可选，第一张作封面/缩略图）
description: 一句话摘要，显示在首页列表
mathjax: false                  # 需要公式时改 true
---

正文从这里开始，用 Markdown 写。

## 二级标题

- 列表项
- **加粗**、*斜体*、`行内代码`

### 代码块（自动高亮，无行号）

```js
console.log("你好");
```

![图片说明](/img/post/xxx.png)
```

**写完发布的标准流程**：

```bash
npx hexo server                 # 1. 本地预览 http://localhost:4000/skyblog/
npx hexo clean && npx hexo generate   # 2. 重新生成 public/
git add . && git commit -m "post: 标题" && git push origin main   # 3. 推源码
# 4. 若配了 GitHub Actions（§13）→ 自动发布；否则走 §A.2 独立目录法推 gh-pages
```

---

## 6. 文章封面图（photos）设置

Sakura 主题用 **`photos` 数组**的第一张作为文章封面和列表缩略图。
（不是 `cover` 字段。）

### 6.1 推荐：本地图片

1. 把图片放到 `source/img/cover/`（目录不存在就 `mkdir`）：
   ```
   source/img/cover/my-article-cover.jpg
   ```
2. 在 front-matter 引用：
   ```markdown
   ---
   title: 我的文章
   photos:
     - /img/cover/my-article-cover.jpg
   ---
   ```

> `/` 开头是 Hexo 约定的"资源根"，Hexo 会自动加 `_config.yml` 里的 `root`（这里是 `/skyblog/`），
> 最终访问 `https://.../skyblog/img/cover/my-article-cover.jpg`。

### 6.2 远程图片（不推荐，慢）

```markdown
photos:
  - https://example.com/some-image.jpg
```

### 6.3 多张图（首页轮播/相册效果）

```markdown
photos:
  - /img/cover/01.jpg
  - /img/cover/02.jpg
```

列表缩略图用第一张；文章页头图也用第一张。

### 6.4 不设置封面

不写 `photos` 字段即可。文章页会用纯文字头部，无封面图。

---

## 7. 壁纸（首页背景图）设置

**入口**：背景图数组在 `themes/sakura/_config.yml` 的 `bg:` 字段。

### 7.1 修改步骤

1. 把壁纸放到 `source/img/wallpaper/`（统一 `.webp` 节省体积）
2. 改 `themes/sakura/_config.yml`：
   ```yaml
   bg:
     - /img/wallpaper/anime-scene.webp
     - /img/wallpaper/china-city.webp
     - /img/wallpaper/night-clouds.webp
     # ...共 8 张
   bgclass: ""   # 空=原图, filter-dim=阴影, filter-grid=横条, filter-dot=点点
   ```
3. **不要**同时在 `_config.sakura.yml` 里写 `bg:`，否则 Hexo 会拼接数组（16 张，前 8 张 CDN 裂图）

### 7.2 为什么必须用本地路径

Sakura 主题默认把 `bg` 拼 CDN 前缀，导致子目录部署（`/skyblog/`）时
图片访问路径错。本仓库的 `themes/sakura/layout/_partial/head.ejs` 已修复，
自动为每张背景图加 `url_for()` 子目录前缀。

### 7.3 添加更多壁纸

只要往 `source/img/wallpaper/` 加文件，然后在 `themes/sakura/_config.yml`
的 `bg:` 数组里加一行即可。

---

## 8. 菜单 / 头像 / 音乐 / 社交配置

**推荐改 `_config.sakura.yml`**（覆盖主题默认），不要直接动 `themes/sakura/_config.yml`。

### 8.1 菜单

```yaml
menus:
  首页:   { path: /, fa: fa-home }
  归档:   { path: /archives/, fa: fa-archive }
  标签:   { path: /tags/, fa: fa-tags }
  分类:   { path: /categories/, fa: fa-folder-open }
  清单:   { path: javascript:;, fa: fa-list-ul }
  留言板: { path: /comment/, fa: fa-pencil-square-o }
  友人帐: { path: /links/, fa: fa-link }
  关于:   { path: /about/, fa: fa-heart }
```

### 8.2 头像 / favicon

```yaml
favicon: /img/favicon.png
avatar:   /img/favicon.png
```

把图片放到 `source/img/favicon.png` 即可。

### 8.3 背景音乐（APlayer）

```yaml
aplayer:
  id: 19723756          # 网易云歌单 ID（飙升榜）
  server: netease
  type: playlist
  fixed: true           # 固定左下角
  autoplay: false        # 不要自动播放（浏览器策略）
  loop: all
  order: random
  preload: auto
  volume: 0.7
```

播放器模板在 `themes/sakura/layout/_partial/aplayer.ejs`，已重写为
**自定义 APlayer**（去掉 MetingJS）—— 坏链自动切下一首。

### 8.4 社交链接

PC 端（左下角图标）：
```yaml
social:
  github: { url: https://github.com/zhixiaotx, img: /img/social/github.png }
  email:  { url: mailto:liuliu19901110@gmail.com, img: /img/social/email.svg }
```

移动端（汉堡菜单里的图标按钮）：
```yaml
msocial:
  github: { url: https://github.com/zhixiaotx, fa: fa-github, color: 333 }
  email:  { url: mailto:liuliu19901110@gmail.com, fa: fa-envelope, color: dd4b39 }
```

### 8.5 背景音乐详细设置（换歌单 / 本地音乐 / 疑难解答）

播放器组件：`themes/sakura/layout/_partial/aplayer.ejs`（已重写为自定义 APlayer，
**去掉 MetingJS**，坏链自动切下一首）。数据源在 `_config.sakura.yml` 的 `aplayer:` 段。

#### 8.5.1 换一个网易云歌单（最常见需求）

```bash
# 1. 浏览器打开网易云音乐网页版，找到想用的歌单
#    https://music.163.com/#/playlist?id=19723756
# 2. 复制地址里 `id=` 后面的数字（19723756 就是歌单 ID）
```

改 `_config.sakura.yml`：

```yaml
aplayer:
  id: 19723756        # ★ 改成你的歌单 ID
  server: netease     # 数据源：网易云
  type: playlist      # 类型：歌单（不是单曲/专辑）
  fixed: true         # 固定显示在左下角
  autoplay: false     # 不要自动播放（浏览器会拦截）
  loop: all
  order: random
  preload: auto
  volume: 0.7
```

重新生成部署（§12）即可生效。

> 想换"单曲"就把 `type` 改成 `song`、`id` 填歌曲 ID；
> 想换"专辑"把 `type` 改成 `album`。

#### 8.5.2 各歌单可播率实测（网易云外链限制）

| 歌单 | ID | 实测可播率（前 12 首） |
| --- | --- | --- |
| 飙升榜 | `19723756` | ~70%（本项目当前使用） |
| 热歌榜 | `3778678` | ~40% |
| 学习纯音乐 | `486899256` | ~83% |
| 学习白噪音 | `2451877636` | ~83% |
| 重度失眠 | `884528449` | ~83% |
| 治愈温柔纯音乐 | `784227484` | ~83% |

> 网易云对 VIP/版权歌曲的外链全部失效（返回 404 或 size=0），
> 所以任何歌单都有一定比例放不了。本项目播放器已做"坏链自动跳下一首"，
> 体验优于官方 MetingJS（它会卡死在出错曲目）。

#### 8.5.3 彻底稳定方案：本地音乐文件

把 mp3 放到 `source/music/`，改播放器为本地列表
（`themes/sakura/layout/_partial/aplayer.ejs` 里的 audio 数组）：

```yaml
# 例如：在 aplayer.ejs 里用本地文件
audio:
  - name: 歌名1
    artist: 歌手1
    url: /music/1.mp3
    cover: /img/wallpaper/anime-scene.webp
  - name: 歌名2
    artist: 歌手2
    url: /music/2.mp3
    cover: /img/wallpaper/city-night.webp
```

本地文件路径以 `/` 开头会自动加 `/skyblog/` 前缀（`url_for`），
100% 可播、无版权限制、加载快。

#### 8.5.4 常见问题

- **一首歌放不了卡住**：网络歌单 VIP 歌 → 换歌单或换本地音乐方案。
- **完全没有声音/播放器不出现**：检查 `_config.sakura.yml` 的 `aplayer:` 是否被误删；
  `api.i-meto.com` 偶发 Cloudflare 403，刷新重试。
- **想彻底关闭音乐**：把 `aplayer:` 整段注释掉即可。

---

## 9. 标签 / 分类页空白修复

**症状**：点击菜单"标签"/"分类"显示空白或 404。
**根因**：没有 `source/tags/index.md` 和 `source/categories/index.md`，
hexo-generator-tag 只生成单标签页（如 `/tags/github/`），
不生成根索引页（`/tags/`）。

**修复**：

1. `source/tags/index.md`：
   ```markdown
   ---
   title: 标签
   layout: tag            # 注意：单数 tag，不是 type: tags
   description: 按标签浏览所有文章
   ---
   ```

2. `source/categories/index.md`：
   ```markdown
   ---
   title: 分类
   layout: category       # 注意：单数 category
   description: 按分类浏览所有文章
   ---
   ```

3. `themes/sakura/layout/tag.ejs` 和 `category.ejs` 已改造：
   - **根索引**（无 `page.tag` / `page.category`）→ 渲染标签/分类列表 + 文章数
   - **单标签/单分类页** → 渲染文章列表（原行为）

**注意**：Sakura 只有 `tag.ejs`（单数），所以 front-matter 必须写 `layout: tag`，
不能用 `type: tags`（会找不到 `tags.ejs` 而回退到 `page.ejs`）。

---

## 10. 移动端适配

### 10.1 现状

- 主题自带 `@media` 响应式：手机访问会自动隐藏侧栏、压缩字体
- 菜单单行（已定制）：`themes/sakura/source/css/style.css`：
  ```css
  .site-top .lower nav.navbar ul { display:flex; flex-wrap:nowrap; white-space:nowrap }
  .site-top .lower nav.navbar ul li { float:none; flex-shrink:0; white-space:nowrap; margin:0 15px }
  ```
- 移动端汉堡菜单：自动启用

### 10.2 自适应优化建议

- 字体大小：编辑 `themes/sakura/source/css/style.css` 的 `@media (max-width: 768px)` 块
- 背景图：移动端建议压缩到 ≤ 200KB（用 `.webp`）
- 播放器：移动端会自动收起为底部条
- 触摸目标 ≥ 44×44 px（菜单间距已调到 15px 满足）

### 10.3 测试设备

```bash
# Chrome 开发者工具 → Toggle device toolbar (Ctrl+Shift+M)
# 测试宽度：375 (iPhone SE) / 768 (iPad) / 1280 (Desktop)
```

---

## 11. 相对路径与子目录部署

本博客部署在 `https://zhixiaotx.github.io/skyblog/`，**子目录 `/skyblog/`** 是 GitHub Pages
project site 的标志。

### 11.1 `_config.yml` 里的关键配置

```yaml
url: https://zhixiaotx.github.io/skyblog
root: /skyblog/                       # ★ 所有 url_for() 自动加此前缀
permalink: :year/:month/:day/:title/
pretty_urls:
  trailing_index: true               # /tags/ 等同于 /tags/index.html
```

### 11.2 主题里的坑

Sakura 主题的部分 `ejs` 直接拼路径，不加 `url_for()`，会导致子目录部署裂图。
**本仓库已修复的清单**：

| 文件 | 问题 | 修复 |
| --- | --- | --- |
| `themes/sakura/layout/_partial/head.ejs` | `var bg = theme.bg` 没加子目录前缀 | 用 `url_for(b)` 包裹 |
| `themes/sakura/layout/_partial/startdash.ejs` | START:DASH 图片拼 CDN | 以 `/` 开头则走 `url_for()` |
| `themes/sakura/layout/_partial/headertop.ejs` | 头像拼 CDN | 以 `/` 开头则走 `url_for()` |

**通用规则**：在主题里看到路径拼接（特别是 `theme.cdn + ...` 或 `theme.xxx + ...`），
要警惕子目录部署问题。优先用 `url_for()`。

---

## 12. 部署指南

### A. GitHub Pages（推荐：先推 `gh-pages` 再部署）

**当前生产方案**——手动构建 + 独立部署仓 + force push，避免 hexo-deployer-git
把源码误推到 gh-pages（详见 §16）。

#### A.1 一次性准备

仓库 Settings → Pages → Source 选 **`gh-pages`** 分支，根目录 `/`。

#### A.2 每次部署

```bash
cd hexo-blog
npx hexo clean && npx hexo generate

# 拷贝产物到独立部署目录
rm -rf D:\skyblog_fix_new\*              # 清空旧产物（保留 .git 和 .nojekyll）
cp -r public/* D:\skyblog_fix_new/
touch D:\skyblog_fix_new/.nojekyll       # 跳过 Jekyll 构建

cd D:\skyblog_fix_new
git add -A
git -c http.version=HTTP/1.1 commit -m "Site updated: $(date +'%Y-%m-%d %H:%M')"
git -c http.version=HTTP/1.1 push -f origin HEAD:gh-pages
```

> `http.version=HTTP/1.1` 是为了避开代理的 HTTP/2 + TLS 兼容问题。如果直连没问题，去掉即可。

#### A.3 用 `hexo d`？

**禁止**。详见 §16，会把源码 push 到 gh-pages。

#### A.4 自动模式：见 §13 GitHub Actions

---

### B. Cloudflare Pages

**优点**：全球 CDN、自动 HTTPS、支持自定义域名、免费。
**注意**：Cloudflare Pages 的 **Framework preset 没有 Hexo 选项**（这正常），选 `None` 后手动填即可。

#### B.0 前提：`_config_cf.yml`（解决样式丢失的关键）

仓库根目录已有 `_config_cf.yml`，它的作用是**覆盖 GitHub Pages 的子目录配置**：

```yaml
url: https://你的项目名.pages.dev   # 改成你的实际 pages.dev 域名
root: /                              # Cloudflare 部署在域名根，不是 /skyblog/ 子目录
```

> ⚠️ **为什么必须有它**：源码 `_config.yml` 的 `root: /skyblog/` 是给 GitHub Pages 子目录用的。
> 不覆盖就部署到 Cloudflare，HTML 里所有资源还是 `/skyblog/css/...` → 域名根下 404 →
> **页面变成裸 HTML（乱码/样式全丢）**。多 config 合并是官方支持的标准做法，
> 且不影响 GitHub Pages 的 main 分支配置。

#### B.1 步骤

1. 登录 [Cloudflare Dashboard](https://dash.cloudflare.com/) → Pages
2. **Connect to Git** → 选 GitHub → 选 `zhixiaotx/skyblog`
3. **Build settings**（Framework preset 选 **None**，手动填）：

   | 项 | 值 |
   | --- | --- |
   | Framework preset | **None**（Cloudflare 没有 Hexo 预设） |
   | Build command | `npx hexo generate --config _config.yml,_config_cf.yml` |
   | Build output directory | `public` |
   | Root directory | `hexo-blog`（如果 monorepo；纯仓库留空） |
   | Node version | `20`（环境变量 `NODE_VERSION=20`） |

4. **Environment variables**（Production）：

   | 变量 | 值 |
   | --- | --- |
   | `NODE_VERSION` | `20` |
   | `PUBLIC_URL` | `https://your-project.pages.dev` |

5. **Save and Deploy**。等 1-2 分钟，构建完即可访问。

> 构建命令里的 `--config _config.yml,_config_cf.yml` 是 Hexo 的**多配置合并**语法：
> 主配置 + CF 覆盖，后者优先级更高。改 `_config_cf.yml` 后 push 到 GitHub，
> Cloudflare 会自动重新构建。

#### B.2 自定义域名

Pages 项目 → Custom domains → `blog.yourname.com`
→ Cloudflare 自动加 CNAME 和 HTTPS。

#### B.3 备选：部署 `gh-pages` 分支（更简单）

如果不想要构建过程，Cloudflare 也可以**直接部署现成的 `gh-pages` 分支**：

| Build settings | 值 |
| --- | --- |
| Framework preset | None |
| Build command | （留空） |
| Build output directory | `/` |
| 分支 | `gh-pages`（Connect to Git 时选） |

零配置、不用管 `_config_cf.yml`，跟着 GitHub Pages 的工作流走即可。

#### B.4 构建失败排查

**症状**：日志出现 `Installing project dependencies: yarn` 然后
`YN0028: The lockfile would have been modified by this install`，exit 1。

**原因**：仓库里同时存在 `package-lock.json`（npm）和 `yarn.lock`（yarn）。
Cloudflare 检测到 `yarn.lock` 就强制用 **Yarn 4** 装依赖，而 Yarn 4 的
"不可变安装"发现 lockfile 需要更新就直接报错。

**解决**：只保留一种包管理器的锁文件。本仓库用 npm：

```bash
git rm yarn.lock          # 删除 yarn.lock（保留 package-lock.json）
git commit -m "fix: 删除 yarn.lock"
git push origin main
```

重新 Save and Deploy，日志应变为 `Installing project dependencies: npm`。

> 判断依据：Cloudflare 按"有 `yarn.lock` 用 yarn，否则有 `package-lock.json` 用 npm"选择
> 包管理器。所以**别让两种锁文件同时存在**。

---

### C. Vercel

**优点**：零配置、自动预览（PR）、全球 CDN。

#### C.1 步骤

1. 登录 [Vercel](https://vercel.com/) → New Project
2. **Import Git Repository** → 选 `zhixiaotx/skyblog`
3. **Configure Project**：

   | 项 | 值 |
   | --- | --- |
   | Framework Preset | Other |
   | Build Command | `npm run build` |
   | Output Directory | `public` |
   | Install Command | `npm install` |

4. **Deploy**。30 秒后拿到 `xxx.vercel.app` URL。

#### C.2 环境变量

Project Settings → Environment Variables：

| Key | Value |
| --- | --- |
| `PUBLIC_URL` | `https://xxx.vercel.app` |

---

### D. Netlify

**优点**：表单/函数/CDN 一体、Git LFS 支持好。

#### D.1 步骤

1. 登录 [Netlify](https://app.netlify.com/) → Add new site → Import existing project
2. 选 GitHub → 选 `zhixiaotx/skyblog`
3. **Build settings**：

   | 项 | 值 |
   | --- | --- |
   | Base directory | `hexo-blog`（monorepo 时） |
   | Build command | `npm run build` |
   | Publish directory | `hexo-blog/public` |
   | Functions directory | （留空） |

4. **Deploy site**。

#### D.2 自定义域名

Site settings → Domain management → Add custom domain。

---

## 13. GitHub Actions 自动化 CI

让 push `main` 后**自动**构建并推 `gh-pages`。

### 13.1 创建工作流文件

`.github/workflows/deploy.yml`：

```yaml
name: Deploy Hexo to gh-pages

on:
  push:
    branches: [main]
  workflow_dispatch:

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'

      - name: Install
        run: npm ci

      - name: Build
        run: npx hexo generate

      - name: Deploy to gh-pages
        uses: peaceiris/actions-gh-pages@v4
        with:
          github_token: ${{ secrets.GITHUB_TOKEN }}
          publish_dir: ./public
          publish_branch: gh-pages
          force_orphan: true
          user_name: 'github-actions[bot]'
          user_email: 'github-actions[bot]@users.noreply.github.com'
```

### 13.2 启用

`git add .github/workflows/deploy.yml && git commit && git push origin main`
→ Settings → Actions → 启用 workflow → 每次推 main 都会自动部署到 gh-pages。

### 13.3 优缺点

| 优点 | 缺点 |
| --- | --- |
| 一键 push 即部署 | 首次配 SSH/Token |
| 构建在云端，本地无需 Node | 调试要等 CI 完成 |
| PR 可预览 | Actions 有时长限制 |

---

## 14. 常见问题与排错

### Q1. 标签/分类页空白 / 404

**原因**：缺 `source/tags/index.md` 或 `source/categories/index.md`。
**解决**：见 §9。

### Q2. 壁纸不显示 / 显示 CDN 默认图

**原因 A**：`themes/sakura/_config.yml` 和 `_config.sakura.yml` 同时写了 `bg:`
→ 数组拼接成 16 张，前 8 张是 CDN（404）。
**解决**：**只在 `themes/sakura/_config.yml` 写本地壁纸**，从 `_config.sakura.yml` 删除 `bg:`。

**原因 B**：`var bg` 渲染的路径缺 `/skyblog/` 子目录前缀。
**解决**：见 §11.2，head.ejs 已修。

### Q3. 文章封面图不显示

**原因**：用了 `cover:` 字段。Sakura 用的是 **`photos:`** 数组。
**解决**：见 §6。若路径以 `/` 开头但还裂图，通常是**缺 `/skyblog/` 子目录前缀**——
本项目已在 `common-article.ejs`、`category-items.ejs`、`index-items.ejs` 全部用
`url_for()` 包裹，`photos: [/img/cover/xxx.jpg]` 会自动加前缀。

### Q4. 网易云音乐播放不了

**原因**：网易云外链 80% 都失效（VIP/版权）。
**解决**：换歌单 ID（已用飙升榜 `19723756`）+ 坏链自动跳下一首（自定义 APlayer）。彻底稳
定方案：把 mp3 放到 `source/music/`，改 APlayer 用本地列表。

### Q5. `git push` 失败 SSL 握手 / Connection reset

**原因**：本机代理与 GitHub 的 HTTP/2 + TLS 不兼容，或代理挂了。
**解决（按顺序试）**：

```bash
# 方案 1：用 HTTP/1.1
git -c http.version=HTTP/1.1 push origin main

# 方案 2：绕过代理直连（Git Bash）
env -u HTTP_PROXY -u HTTPS_PROXY git -c http.proxy= -c https.proxy= \
  -c http.version=HTTP/1.1 push origin main
```

### Q6. `hexo d` 后 GitHub Pages 挂了（404 / 显示源码）

**原因**：`hexo-deployer-git` 在站点根目录本身是 git 仓库时，会把**整个源码**
推送到 gh-pages。
**解决**：**禁用 hexo d**，改用 §A.2 的"独立目录 cp + force push"流程。
详见 §16。

### Q7. 启动 `hexo s` 报文件锁 / 端口占用

```bash
# 杀进程
npx hexo s --debug 2>&1 | grep -i lock
# Windows:
Get-Process node | Stop-Process -Force    # PowerShell
# 或
taskkill /F /IM node.exe                  # CMD
```

### Q8. 代码块每行前面有数字（行号）想去掉

**原因**：`_config.yml` 的 `highlight.line_number: true`。
**解决**：改成 `line_number: false`（本仓库已改），重新生成即只剩代码。

### Q9. 首页文章缩略图显示"猫图"

**原因**：封面路径缺 `/skyblog/` 前缀 → 加载失败 → `onerror` 兜底到 CDN 的
`image-404.png`（猫图）。本项目已在 `index-items.ejs` 修复，
只要文章 `photos:` 写对（见 §6）就显示封面。

### Q10. Cloudflare Pages 构建失败：`YN0028` / `yarn.lock`

**原因**：仓库同时存在 `package-lock.json` 和 `yarn.lock`，Cloudflare 选了
Yarn 4 并因 lockfile 不一致报错。
**解决**：`git rm yarn.lock` 删掉只留 npm 的锁文件（见 §12.B.4），重新部署。

---

## 15. 命令速查（CMD/PowerShell/Git Bash 都可）

> 本机推荐用 **Git Bash**（Windows 已自带）。

| 用途 | 命令 |
| --- | --- |
| 装依赖 | `npm install` |
| 本地预览 | `npx hexo server` |
| 创建文章 | `npx hexo new "标题"` |
| 创建独立页 | `npx hexo new page 路径` |
| 生成静态文件 | `npx hexo generate` |
| 清缓存 | `npx hexo clean` |
| 一键生成+部署（**禁用**） | ~~`npx hexo deploy -g`~~ |
| 推源码 | `git push origin main` |
| 推产物（force） | `git -c http.version=HTTP/1.1 push -f origin HEAD:gh-pages` |
| 看 git 状态 | `git status` |
| 看提交历史 | `git log --oneline -20` |
| 临时 HTTP 服务器（调试） | `npx http-server public -p 8080` |

### 常用 Git Bash 命令

```bash
# 列文件
ls -la
# 看大小
du -sh 文件名
# 搜索内容
grep -rn "关键词" 路径/
# 移动
mv src dst
# 复制（递归）
cp -r src dst
```

### 常用 PowerShell 命令（Windows 管理员）

```powershell
Get-Process node                    # 看 node 进程
Stop-Process -Name node -Force      # 杀 node
Get-ChildItem                       # 列文件（= ls）
Remove-Item xxx -Recurse -Force     # 删（小心！）
```

---

## 16. 避坑清单（必读）

### 🚨 1. 禁用 `hexo d`

`hexo deploy` 配合 `hexo-deployer-git` 在"站点根目录本身是 git 仓库"时，
`.deploy_git` 共享根 `.git` → `git add -A` 作用于整个工作区 → **把源码推到 gh-pages**，
GitHub Pages 看到 404（没有根 `index.html`）。

**强制规范**：本仓库**只用独立目录法**部署（§A.2）。

### 🚨 2. Hexo 主题配置数组是 concat 不是 replace

`_config.{theme}.yml` 和 `themes/{theme}/_config.yml` 同名数组字段是**拼接**
不是覆盖。`bg`、`startdash`、`menus.submenus` 都会拼。

**原则**：同名数组**只在一边配置**，另一边彻底删。

### 🚨 3. 子目录部署必须用 `url_for()`

所有"拼字符串拼出路径"的位置，**优先用 `url_for()`**，
否则 `/skyblog/` 子目录会 404。

### 🚨 4. 改主题前先备份

`themes/sakura/` 是 git 子目录。改之前 `git status` 看一眼，
改完 `git diff` 检查。

### 🚨 5. Sakura 的 `tag.ejs` 是单数

front-matter 写 `layout: tag` 和 `layout: category`，**不要**写
`type: tags`/`type: categories`（找不到 `tags.ejs`，回退 `page.ejs`）。

### 🚨 6. GitHub Pages 必须 `.nojekyll`

不加的话 Jekyll 静默失败时，会沿用旧构建、表现为"提交已上但线上不变"。
**务必** `touch .nojekyll`。

### 🚨 7. 代理推送三板斧

```bash
# ① 默认代理
git push origin main

# ② HTTP/1.1（解决 HTTP/2 + 代理 TLS 不兼容）
git -c http.version=HTTP/1.1 push origin main

# ③ 直连（绕过代理）
env -u HTTP_PROXY -u HTTPS_PROXY git -c http.proxy= -c https.proxy= \
  -c http.version=HTTP/1.1 push origin main
```

### 🚨 8. `url_for()` 要覆盖"所有"文章列表模板

Sakura 的文章卡片有 **3 套**：首页 `_widget/index-items.ejs`、
分类/标签页 `_widget/category-items.ejs`、文章页 `_widget/common-article.ejs`。
凡用到 `post.photos[0]` 的地方都必须 `url_for()` 包裹，漏一套就会在该处裂图
（首页裂图会 `onerror` 兜底成 CDN 猫图 `image-404.png`）。

### 🚨 9. 代码块行号开关在 `_config.yml`

```yaml
highlight:
  line_number: false   # true = 每行前有数字；false = 只要代码
```

改了要 `hexo clean && hexo generate` 才生效。

### 🚨 10. 别让 npm 和 yarn 的锁文件同时存在

`package-lock.json` 和 `yarn.lock` 同时在仓库里，Cloudflare/CI 会优先用
`yarn.lock` → Yarn 4 → `YN0028` 报错。**只用一种包管理器**，本项目用 npm
（见 §12.B.4）。

---

## 17. 赞赏（"赏"）二维码：换成自己的收款码

文章页/独立页底部那个红色 **赏** 按钮，点开弹出的两张图（支付宝、微信）就是赞赏码。
它**不是**文章内容，而是主题模板 + 主题配置渲染出来的。

### 17.1 相关位置一览

| 环节 | 文件 | 说明 |
| --- | --- | --- |
| 图片文件 | `source/img/custom/donate/AliPayQR.jpg`、`WeChanQR.jpg`、`WeChanSQ.jpg` | 目录不存在就自己建；文件名可改，但要和配置一致 |
| 路径配置（主题默认） | `themes/sakura/_config.yml` → `donate:` | 见 17.2 |
| 路径配置（站点覆盖，推荐改这里） | `_config.sakura.yml` | 同名字段优先级更高 |
| 渲染模板 | `themes/sakura/layout/_widget/common-article.ejs`（文章页）第 47-56 行、`common-page.ejs`（独立页）第 18-26 行 | 真正拼出 `<img src>` 的地方 |
| 打赏独立页 | `themes/sakura/layout/donate.ejs` 第 63-65 行 | 同一套 QR 变量 |

主题默认值：

```yaml
donate:
  paypal: https://www.paypal.me/hojuncn
  alipay: /img/custom/donate/AliPayQR.jpg   # 支付宝
  wechat: /img/custom/donate/WeChanQR.jpg   # 微信（文章页弹窗用这张）
  wechatSQ: /img/custom/donate/WeChanSQ.jpg # 微信（打赏页用这张）
```

### 17.2 关键坑：CDN 前缀会盖掉本地图（本项目已修复）

模板里写的是：

```ejs
<img src="<%- (theme.cdn || '') + theme.donate.alipay %>">
```

而 `_config.sakura.yml` 里有 `cdn: https://cdn.jsdelivr.net/gh/honjun/cdn@1.6`，
于是线上实际加载的是：

```
https://cdn.jsdelivr.net/gh/honjun/cdn@1.6/img/custom/donate/AliPayQR.jpg
```

——**这是 Sakura 原作者 honjun 的收款码**，你往 `source/img/custom/donate/` 放新图也不会被用到。

> 2026-11-26 本项目已修复：三处模板改成 `url_for()`，并把收款码换成自己的（见 17.5）。

### 17.3 换成自己收款码（推荐做法）

1. 准备两张正方形收款码，放进 `hexo-blog/source/img/custom/donate/`：
   ```
   source/img/custom/donate/AliPayQR.jpg     # 支付宝
   source/img/custom/donate/WeChanQR.jpg     # 微信
   source/img/custom/donate/WeChanSQ.jpg     # 微信（打赏页，可选）
   ```
2. 把模板里的 CDN 拼接改成 `url_for()`（`common-article.ejs`、`common-page.ejs`、`donate.ejs` 三处一起改）：

   ```ejs
   <!-- 改前 -->
   <li class="alipay-code"><img src="<%- (theme.cdn || '') + theme.donate.alipay%>"></li>
   <li class="wechat-code"><img src="<%- (theme.cdn || '') + theme.donate.wechat%>"></li>

   <!-- 改后：http(s):// 完整外链直接用，/img/... 本地路径自动加 /skyblog/ 前缀 -->
   <li class="alipay-code"><img src="<%- /^https?:\/\//.test(theme.donate.alipay) ? theme.donate.alipay : url_for(theme.donate.alipay) %>"></li>
   <li class="wechat-code"><img src="<%- /^https?:\/\//.test(theme.donate.wechat) ? theme.donate.wechat : url_for(theme.donate.wechat) %>"></li>
   ```

3. 在 `_config.sakura.yml` 里显式声明（方便以后换图，不用动主题）：

   ```yaml
   donate:
     alipay: /img/custom/donate/AliPayQR.jpg
     wechat: /img/custom/donate/WeChanQR.jpg
     wechatSQ: /img/custom/donate/WeChanSQ.jpg
   ```

4. 重新生成并预览：

   ```bash
   npx hexo clean && npx hexo generate
   npx hexo server        # 打开任意文章，点"赏"看弹窗图片是否换成自己的
   ```

### 17.4 想彻底不显示"赏"

把 `themes/sakura/layout/_widget/common-article.ejs` 第 47-56 行整块
`<div class="single-reward"> … </div>` 删掉或注释（`common-page.ejs` 同样处理）。

### 17.5 本项目现状（2026-11-26 已换成自己的收款码）

| 改动项 | 内容 |
| --- | --- |
| 图片文件 | `source/img/custom/donate/AliPayQR.webp`（支付宝）、`WeChanQR.webp`（微信·文章页）、`WeChanSQ.webp`（微信·打赏页） |
| 站点配置 | `_config.sakura.yml` 新增 `donate:` 段，三个键指向上面三张图 |
| 模板 | `common-article.ejs`、`common-page.ejs`、`donate.ejs` 三处改为 `url_for()`（完整外链直用，`/img/...` 自动补 `/skyblog/` 前缀） |
| 构建结果 | 文章页输出 `<img src="/skyblog/img/custom/donate/AliPayQR.webp">` |

以后换码只做一件事：**替换 `source/img/custom/donate/` 里的图片文件**（保持文件名），
然后 `hexo clean && hexo generate` + 部署即可，不用再动模板和配置。

---

## 18. 批量导入外部博客文章（84 篇实战）

2026-11-26 把 `https://aixmb.com/`（WordPress + 子比主题）全站 **84 篇**文章搬进本博客，
下面是完整可复用的做法。

### 18.1 优先用 WordPress REST API，而不是爬 HTML

| 方式 | 结果 |
| --- | --- |
| 抓文章页 HTML | 正文在 `.article-content`，图片是 `data-src` 懒加载，正则容易截断 |
| `wp-json` 接口 | 一次拿到标题/时间/分类/正文 HTML/特色图，最省事 |

```bash
# 先确认接口可用（返回 JSON 即可）
curl "https://aixmb.com/wp-json/wp/v2/posts?per_page=1&_embed=1"
```

- 正文 HTML：`content.rendered`
- 发布时间：`date`（站点本地时间，直接写进 front-matter）
- 分类/标签：`_embedded['wp:term']`
- 封面：`_embedded['wp:featuredmedia'][0].source_url`

### 18.2 转换流程（8 步）

1. 分页拉全量：`/wp-json/wp/v2/posts?per_page=100&page=N&_embed=1`
2. 清洗 HTML：删 `script/ins/style/noscript`、广告容器 `div[id^="container-"]`
3. 剔除「视频讲解」区块：原站结构是 `h2 视频讲解：` + `h2 YouTube：链接` + `h2 哔哩哔哩：链接`，
   按"标题行 + 紧跟的链接行"成组删除；正文里正常提到 YouTube 的句子不会被误删
4. 图片本地化：取 `data-src`（跳过 `thumbnail-lg.svg` 占位图），存到 `source/img/aixmb/<文章ID>/01.png…`，
   正文改写成 `/img/aixmb/<ID>/01.png`
5. HTML → Markdown：`markdownify`（`heading_style="ATX"`、`bullets="-"`）
6. 封面：特色图下载为 `cover.*`，写进 front-matter 的 `photos:`
7. 站内跳转还原：`https://站点/?golink=<base64>` 解码成真实外链（本次还原 111 处）
8. 写 front-matter：`title / date / updated / photos / categories`（原站没标签就留空）

### 18.3 产物形态

```
source/_posts/84 篇 Markdown       文件名 <文章ID>-<标题>.md（带 ID 防重名）
source/img/aixmb/<ID>/cover.*      84 张封面
source/img/aixmb/<ID>/01..NN.*     358 张正文图
```

front-matter 示例：

```yaml
---
title: "不用买服务器！Cloudflare 免费部署开源发卡系统…"
date: 2026-11-25 16:53:27
updated: 2026-11-25 18:32:17
photos:
  - /img/aixmb/1340/cover.png
categories:
  - "未分类"
---
```

### 18.4 发布前三项校验

```bash
# ① 图片引用是否都落地
python check_imgs.py        # 扫 md/HTML 里 /img/aixmb/* 引用，核对文件是否存在

# ② 构建
npx hexo clean && npx hexo generate

# ③ 敏感图排查
#    二维码/收款码 → OpenCV QRCodeDetector 多尺度（0.5/0.8/1/1.6/2.4 倍 + 大图分块）
#    联系方式类   → 用 OpenCV 把正文图拼成联系表，人眼过一遍
```

> 本次 443 张图（84 封面 + 358 正文 + 1）经二维码检测 + 联系表目视，
> 未发现二维码/收款码/微信号/手机号类图片，因此全部保留。

### 18.5 转载文章的处理约定

- 正文不保留"本文转载整理自 … 版权归原作者所有"之类尾巴（本次 84 篇已统一删除）
- 图片全部本地化，原站挂掉也不裂图
- 原站短链/跳转链还原成真实地址，读者点开直达

### 18.6 部署踩坑复盘：gh-pages 被推成源码

**现象**：线上文章还是旧内容；`gh-pages` 分支根目录出现 `_config.yml`、`source/` 等源码文件。

**原因**：`.deploy_git` 里丢了 `.git`，`hexo deploy` 的 git 命令回退到父仓库，
把**整个源码目录**提交并强推到了 `gh-pages`（也就是 §16 第 1 条的实际复现）。

**修复（临时目录 + 产物覆盖 + 强推）**：

```bash
rm -rf .deploy_git deploy_tmp
npx hexo clean && npx hexo generate

# 克隆产物分支到临时目录（不要放在 hexo-blog 里面，避免再次被父仓库 .git 接管）
git clone --depth 1 -b gh-pages https://github.com/zhixiaotx/skyblog.git /tmp/skyblog_pages
cd /tmp/skyblog_pages
find . -maxdepth 1 ! -name .git ! -name . -exec rm -rf {} +
cp -r /path/to/hexo-blog/public/* .
touch .nojekyll

git add -A
git commit -m "Site updated: $(date +'%Y-%m-%d %H:%M')"
git push -f origin gh-pages
```

**验证**：等 1~2 分钟，用带时间戳的地址绕过缓存，确认新内容已上线：

```bash
curl -s "https://zhixiaotx.github.io/skyblog/2026/11/25/文章标题/?t=$(date +%s)" | grep -c "关键内容"
```

---

## 19. 页脚署名 / 版权文字怎么改

页脚那句 `Theme Sakura by Mashiro & Hojun, Powered by Hexo, Hosted by Coding Pages`
**不是配置项**，是主题模板里写死的 HTML，改 `_config*.yml` 无效。

### 19.1 位置

| 内容 | 文件 | 行 |
| --- | --- | --- |
| 版权年 `&copy 2026` | `themes/sakura/layout/_partial/footer.ejs` | 第 19 行 |
| 主题署名/托管声明（整句） | 同上 | 第 22-25 行 |
| 两张预加载 SVG（走 honjun 的 CDN） | 同上 | 第 16-17 行（可删） |

### 19.2 本项目当前文案（2026-11-26 已改）

`footer.ejs` 里已改为：

```html
<p style="color: #666666;"></p>
...
<span style="color: #b9b9b9;">© 2026 <a href="<%- url_for('/') %>">Sky</a> · 基于 <a href="https://hexo.io/">Hexo</a> + <a href="https://github.com/honjun/hexo-theme-sakura">Sakura</a> <i class="iconfont icon-sakura rotating" style="color: #ffc0cb;display:inline-block"></i> 搭建 · 托管于 <a href="https://pages.github.com/">GitHub Pages</a>
</span>
```

页脚显示：**© 2026 Sky · 基于 Hexo + Sakura 🌸 搭建 · 托管于 GitHub Pages**

- **Sky** 是回到首页的链接：`url_for('/')` 渲染成 `/skyblog/`，子目录部署也不会错
  （用 `url_for('/')` 而不是写死 `/`，否则部署到 `/skyblog/` 子目录时点回 404）
- `Sakura` 后面那个旋转的小花花是主题自带的图标字体：
  `<i class="iconfont icon-sakura rotating" style="color:#ffc0cb;display:inline-block"></i>`，改文案时别删掉

### 19.3 想自己再改

直接编辑 `footer.ejs` 第 22-25 行那段 `<p>`，保留 `color: #b9b9b9` 和
`text-decoration: underline dotted rgba(0,0,0,.1)` 这两个样式，视觉才和页脚一致；
改完 `npx hexo clean && npx hexo generate` + 部署。

> 注意：年份是硬编码的，跨年要手动改；也可以写成
> `<%- date(new Date(), 'YYYY') %>` 自动取当前年。

---

## 20. 音乐播放器（myhkw 免插件版）

站点用的是 myhkw.cn 提供的**免插件**播放器：只要一行 `<script>`，不用装 Hexo 插件、不用改 `package.json`。

### 20.1 官方给的原始代码

```html
<script type="text/javascript" id="myhk" src="https://myhkw.cn/api/player/178355703190" key="178355703190" m="1"></script>
```

后台要求：**插到网页源码 `</body>` 之前**；若播放器不加载，再在它前面补一行 jQuery。

### 20.2 本项目落地方式

| 环节 | 位置 |
| --- | --- |
| 模板片段 | `themes/sakura/layout/_partial/music.ejs` |
| 引入位置 | `themes/sakura/layout/layout.ejs` 第 24 行（正好在 `</body>` 之前，符合官方要求） |
| 配置 | `_config.sakura.yml` 的 `music:` 段 |

`music.ejs` 内容：

```ejs
<% if (theme.music && theme.music.enable !== false) { %>
<script type="text/javascript" id="myhk"
  src="https://myhkw.cn/api/player/<%= theme.music.id %>"
  key="<%= theme.music.key || theme.music.id %>"
  m="<%= theme.music.m || '1' %>"></script>
<% } %>
```

`_config.sakura.yml`：

```yaml
music:
  enable: true
  id: "178355703190"
  key: "178355703190"
  m: "1"
```

**换歌单**：去 myhkw.cn 后台重新生成 → 把新的 `id` / `key` 填进这里即可，模板不用动。
**临时关掉**：`enable: false`。

### 20.3 两个注意点

1. **旧播放器已删除**：原先的 `_partial/aplayer.ejs`（meting API + APlayer）已移除并替换为本方案，
   避免两个播放器同时出现、也避免 meting 接口失效导致页面报错。
2. **不需要额外加载 jQuery**：主题的 `js/lib.min.js` 已内置 jQuery（已确认），
   只有在换主题/裁剪脚本后播放器不出现时，才在 `music.ejs` 的 script 前加：

   ```html
   <script type="text/javascript" src="https://myhkw.cn/player/js/jquery.min.js"></script>
   ```

### 20.4 只在首页显示（可选）

把 `layout.ejs` 第 24 行改成：

```ejs
<% if (is_home()) { %><%- partial('_partial/music') %><% } %>
```

### 20.5 自检

```bash
# 播放器脚本接口可用（返回 application/javascript 即正常）
curl -I "https://myhkw.cn/api/player/178355703190"

# 构建产物里应有 myhk 脚本，且不再有旧 APlayer/meting 残留
grep -c "myhkw.cn" public/index.html      # ≥1
grep -c "meting\|APlayer.min.js" public/index.html   # 0
```

---

## 21. 首页头像与头像下方的社交链接

首页头部中间那张圆形头像、以及下面那一排小图标，都由主题配置控制，不用改模板。

### 21.1 头像

| 环节 | 位置 |
| --- | --- |
| 配置 | `_config.sakura.yml` 的 `avatar:` |
| 图片 | 放 `source/img/custom/avatar.jpg`（正方形，建议 ≥200×200） |
| 渲染 | `themes/sakura/layout/_partial/headertop.ejs` 第 6-16 行，圆形裁切由 CSS `.header-tou img` 负责 |

换头像三步：

1. 图片放到 `source/img/custom/avatar.jpg`
2. `_config.sakura.yml` 改 `avatar: /img/custom/avatar.jpg`（以 `/` 开头走 `url_for`，子目录部署不会裂图）
3. `npx hexo clean && npx hexo generate`

也支持直接写外链：`avatar: https://example.com/avatar.jpg`。
当前用的是 `/img/favicon.png`（站点图标兼作头像），所以看着偏小。

### 21.2 头像下方的社交链接

- 配置：`_config.sakura.yml` 的 `social:` 段
- 模板：`headertop.ejs` 第 24-43 行
- 每项字段：`url`（点击去哪）、`img`（图标）、可选 `qrcode`（鼠标悬停弹二维码）

```yaml
social:
  github: {url: https://github.com/zhixiaotx, img: /img/social/github.png}
  sina: {url: https://weibo.com/, img: /img/social/sina.png}
  wangyiyun: {url: https://music.163.com/, img: /img/social/wangyiyun.png}
  zhihu: {url: https://www.zhihu.com/, img: /img/social/zhihu.png}
  email: {url: mailto:liuliu19901110@gmail.com, img: /img/social/email.svg}
  wechat: {url: https://weixin.qq.com/, img: /img/social/wechat.png}
  wechat2: {url: https://mp.weixin.qq.com/, img: /img/social/wechat.png}
```

顺序就是显示顺序（当前 7 个：github / 微博 / 网易云 / 知乎 / 邮箱 / 微信 / 微信公众平台）。
除 GitHub 和邮箱是本项目的真实地址外，其余 5 个填的是**各平台官网的官方地址**做占位，
要换成自己的主页只需改对应 `url`。

### 21.3 两个坑（重要）

1. **旧图标删不掉**：Hexo 会把你写的 `social` 与 `themes/sakura/_config.yml` 里的 `social` **深合并**，
   站点配置里没覆盖到的键会继续显示。所以「增删图标」必须两边同步改
   —— 本项目主题 `_config.yml` 与 `_config.sakura.yml` 已保持一致：
   保留原主题 7 个图标，但把原作者的个人链接（mashirozx 的微博、Hojun 的 QQ 等）全部换成各平台官方地址。
2. **图标图片走 CDN**：`headertop.ejs` 里写的是 `(theme.cdn || '') + img`，**没有** `url_for`，
   所以 `img: /img/social/github.png` 实际加载的是
   `https://cdn.jsdelivr.net/gh/honjun/cdn@1.6/img/social/github.png`。
   想用自己的图标：要么 `img` 写成完整外链，要么把模板这几处改成 `url_for()` 并把图片放进 `source/img/social/`。

### 21.4 微信 / 公众号的悬停二维码

`wechat`（微信）和 `wechat2`（公众号）两个图标带 `qrcode` 字段，鼠标悬停会弹出二维码。

| 环节 | 位置 |
| --- | --- |
| 配置 | `_config.sakura.yml` 的 `social.wechat.qrcode` / `social.wechat2.qrcode` |
| 图片 | `source/img/custom/wechat.webp`、`source/img/custom/wechat-mp.webp` |
| 模板 | `headertop.ejs` 第 31-34 行（已改为 `url_for()`，本地图才能生效） |

```yaml
wechat: {url: https://weixin.qq.com/, img: /img/social/wechat.png, qrcode: /img/custom/wechat.webp}
wechat2: {url: https://mp.weixin.qq.com/, img: /img/social/wechat.png, qrcode: /img/custom/wechat-mp.webp}
```

换二维码只有两种做法：

1. **替换文件**（推荐）：把新二维码覆盖到 `source/img/custom/wechat.webp` 和 `wechat-mp.webp`，文件名保持不变
2. **改配置**：把 `qrcode` 改成完整外链，例如 `qrcode: https://example.com/my-qr.png`

> 注意：`qrcode` 原来走的是 `(theme.cdn || '') + qrcode`，写本地路径会拼成 jsdelivr 上原作者的图；
> 本项目已把这处改成 `url_for()`，所以 `/img/...` 本地路径能正常工作。
> 主题自带的图标 `img:` 仍然走 CDN，两处行为不一样，别混。
>
> 当前这两张图是**临时占位**（复用微信赞赏码），换成你自己的微信/公众号码即可。

### 21.5 手机端

移动端用的是 `msocial:`（Font Awesome 图标，不需要图片），同样受深合并影响。
本项目当前为 github / 微博 / QQ / 邮箱，链接同样是各平台官方地址，改 `_config.sakura.yml` 的 `msocial:` 即可。

### 21.6 自检

```bash
grep -c "img/social/" public/index.html          # 当前项目应为 7
grep -o 'img/custom/wechat[^"]*' public/index.html   # 应为 wechat.webp 与 wechat-mp.webp
```

---

## 22. 导航栏站名左边加头像

顶部导航栏左侧那个「Sky」是纯文字 logo（`.sakurasono` 前缀 + `.shironeko` 站名），
现在在它左边加了一个圆形头像，**复用的就是首页中间那个头像**，所以换头像只改一处。

### 22.1 位置

| 环节 | 文件 / 行 |
| --- | --- |
| 结构 | `themes/sakura/layout/_partial/header.ejs` 第 6-13 行（`.logolink > a` 内） |
| 头像来源 | `_config.sakura.yml` 的 `avatar:`（与首页头像同一项） |
| 样式 | 内联在 `<img>` 上，改 `width/height/border-radius/margin-right` 即可 |

### 22.2 现在的写法

```ejs
<a href="<%- url_for('/') %>" style="display:inline-flex;align-items:center;gap:8px;float:left">
  <% var _navAvatar = theme.avatar || ''; %>
  <% var _navAvatarSrc = /^https?:\/\//.test(_navAvatar) || _navAvatar.indexOf('//') === 0 ? _navAvatar : (_navAvatar.indexOf('/') === 0 ? url_for(_navAvatar) : url_for((theme.cdn || '') + _navAvatar)); %>
  <img class="site-logo-avatar" src="<%- _navAvatarSrc %>" alt="<%= theme.siteName %>"
       style="width:30px;height:30px;border-radius:50%;object-fit:cover;margin:0;flex:0 0 auto;opacity:1;box-shadow:0 0 4px rgba(0,0,0,.15)">
  <span class="sakurasono"><%= theme.prefixName %></span>
  <span class="shironeko"><%= theme.siteName %></span>
</a>
```

**为什么用 `inline-flex` 而不是 `vertical-align:middle`**：导航栏的 `.logolink a` 设了
`height:56px; line-height:56px`，同时主题还有一条 `.site-title img { height:40px; margin-top:17px; opacity:.75 }`
会把头像顶偏、变淡。改成父级 `display:inline-flex; align-items:center` 后由 flex 居中对齐，
再用内联 `margin:0`、`opacity:1` 覆盖掉主题的旧规则，头像和「Sky」就齐平了。

三种 `avatar` 写法都兼容：

- `https://.../a.jpg`（完整外链）→ 直接用
- `/img/favicon.png`（以 `/` 开头）→ 走 `url_for`，自动补 `/skyblog/` 前缀
- `avatar.jpg`（相对路径）→ 拼主题 `cdn`

### 22.3 想让导航栏用另一张图

把上面 `<img>` 的 `src` 直接换成固定路径即可，例如：

```ejs
<img class="site-logo-avatar" src="<%- url_for('/img/custom/logo.png') %>" ...>
```

### 22.4 想调大小 / 去掉

- 大小：改 `width:30px;height:30px`（建议 24–36px；容器是 `inline-flex`，会随高度自动居中）
- 间距：改父级 `<a>` 的 `gap:8px`
- 去掉：把 `<img ...>` 那一行删掉；父级的 `inline-flex` 留着也不影响原来的文字 logo

### 22.5 自检

```bash
grep -o 'site-logo-avatar[^>]*' public/index.html | head -1
# 期望看到 src="/skyblog/img/favicon.png"
```

---

## 23. 去掉标题后面的 ¶ 符号

每篇文章的 `<h2>` 标题末尾都会多出一个红色 `¶`（如「十二、项目地址 ¶」「最后总结 ¶」）。

**它不是正文内容**：Markdown 源文件里搜不到这个字符（`grep ¶ source/_posts/*.md` = 0），
是主题 CSS 的伪元素画出来的：

```css
.entry-content h2:after {
    content:"\00B6";   /* ¶ */
    position:absolute;
    color:#ff6d6d;
    ...
}
.serif .entry-content h2:after { content:"\00B6"; ... }   /* 衬线字体的另一份 */
```

所以改文章没用，只能改样式。

### 23.1 位置与改法

| 环节 | 文件 / 行 |
| --- | --- |
| 规则 | `themes/sakura/source/css/style.css` 第 2103-2118 行（两条：普通 + `.serif` 变体） |
| 改法 | 把 `content:"\00B6";` 改成 `content:none;` |

本项目已把两处都改成 `content:none`，生成后的 `public/css/style.css` 里 `00B6` 出现次数为 0。

### 23.2 顺带说明

- 同一份 CSS 里 `<h3>` 后面还有个 `#`（`.entry-content h3:after { content:"#" }`），
  这次没动；不想要的话同样改成 `content:none`
- 这些样式是**纯 CSS 文件**（不是 `.styl`），直接改 `themes/sakura/source/css/style.css` 即可，
  不用管 stylus 编译

### 23.3 自检

```bash
grep -c '00B6' public/css/style.css     # 应为 0
grep -o 'h2:after {[^}]*}' public/css/style.css | head -2   # 应看到 content:none
```

---

## 24. 关掉头部背景视频（不自动播放）

**现象**：打开首页或任意文章，头部会自动加载并播放背景视频（`Unbroken.mp4`），
中间还会出现「正在载入视频 ...」的提示、右侧有个播放按钮。

### 24.1 它从哪来

| 环节 | 位置 |
| --- | --- |
| 视频地址配置 | `themes/sakura/_config.yml` 的 `movies: {url, name}` |
| 注入到页面 | `themes/sakura/layout/_partial/footer.ejs` 第 47-51 行 → `var Poi.movies = {url, name, live}`（桌面端 `live:"open"`） |
| 播放逻辑 | `themes/sakura/source/js/sakura-app.js`：`Siren.addsource()` 把 `Poi.movies.url/name` 写进 `#bgvideo` 的 `src` → `Siren.splay()` → `s.play()` |
| DOM | `themes/sakura/layout/_partial/headertop.ejs` 的 `#video-container`（含 `#video-btn`、`.video-stu`） |

也就是说：**这不是文章里的视频，是主题自带的"电影背景"功能**，跟 Markdown 内容无关。

### 24.2 本项目的关停改动（三处）

1. `_config.sakura.yml` 里把视频清空：

   ```yaml
   movies:
     url: ""
     name: ""
   ```

2. `headertop.ejs` 第 52-57 行：`#video-container` 加 `display:none`，
   `preload="auto"` 改 `preload="none"`，并删掉 `#video-btn` / `#video-add` / `.video-stu`
   —— 只保留一个空的 `<video id="bgvideo">`，否则 `sakura-app.js` 里 `$('#bgvideo')[0]` 取不到会报错

3. `sakura-app.js` 加卫语句：

   ```js
   addsource: function () {
     if (!Poi.movies || !Poi.movies.name) return
     ...
   }
   liveplay: function () {
     if (!s) return
     ...
   }
   ```

**效果**：浏览器不再请求 `Unbroken.mp4`，头部只显示壁纸大图，也不会出现「正在载入视频」。

### 24.3 想恢复背景视频

把 `url`（视频所在目录）和 `name`（文件名，多个用逗号分隔）填回去，
再去掉 `headertop.ejs` 里 `#video-container` 的 `display:none`、把 `preload` 改回 `auto` 即可。

### 24.4 自检

```bash
grep -o '"movies":{[^}]*}' public/index.html     # 应为 url/name 空
grep -c 'preload="none"' public/index.html       # ≥1
grep -c 'id="video-btn"' public/index.html       # 0
```

> 注意：左下角那个是**音乐播放器**（myhkw），不是视频；它的播放开关在 myhkw.cn 后台设置里。

---

## 25. 部署到 Trae 站点（traesite.cn）

线上地址：<https://skyblog.traesite.cn>（所有人可见）。

### 25.1 和 GitHub Pages 的差别

| 项目 | GitHub Pages | Trae 站点 |
| --- | --- | --- |
| 站点路径 | 子目录 `/skyblog/` | 站点根 `/` |
| 静态资源 | 直接放在 `public/` | 改走版本化挂载 `/_assets/<version>/` |
| 发布形态 | 全部静态文件 | HTML 由 Node 20 进程直出，图片/JS/CSS 等独立上传 |

同一份源码要同时兼容两种环境，靠的是**构建时改 `url` / `root`、打包时改资源前缀**，仓库里的源码不用动。

### 25.2 构建

```bash
# 用临时配置覆盖，不改 _config.yml，GitHub Pages 的子目录部署不受影响
cat > /tmp/trae-deploy-config.yml <<'EOF'
url: https://skyblog.traesite.cn
root: /
EOF

npx hexo clean
npx hexo generate --config "_config.yml,/tmp/trae-deploy-config.yml"
```

`public/` 里的文件数会到 600+，超出静态直发阈值后由部署侧自动转成「Node 20 静态服务 + 版本化资源挂载」，无需手动改项目。

### 25.3 打包时做的两处 URL 适配

1. 文章正文里硬编码的 `/skyblog/img/...` 前缀去掉 `/skyblog`，改为根路径（正文里的绝对路径不受 `root` 影响，只能在这一步改）；
2. HTML 里的资源地址统一加 `/_assets/<version>/` 前缀，**页面跳转链接保持业务路径**（`/archives/`、`/2026/11/25/...` 之类不动）。

### 25.4 自检

```bash
curl -sI https://skyblog.traesite.cn/ | head -1                  # 期望 200
curl -s  https://skyblog.traesite.cn/ | grep -c '/skyblog/'      # 期望 0
curl -sI https://skyblog.traesite.cn/img/favicon.png | head -1   # 307 → 200（旧路径兼容跳转）
```

## 26. 首页社交图标改成站内 SVG

现象：首页描述条下面那排社交图标只有邮箱正常，其余全是破图。

原因：`headertop.ejs` 把图标路径无脑拼到主题 CDN 上（`(theme.cdn || '') + theme.social[i].img`），而 CDN 上的 `img/social/*.png` 实际取不到；`email.svg` 恰好能取到，所以只有它显示。

改法（三处一起改，缺一不可）：

1. 图标放进 `source/img/social/`：`github.svg`、`sina.svg`、`wangyiyun.svg`、`zhihu.svg`、`wechat.svg`、`email.svg`（Font Awesome 免费品牌图标，`fill` 改为 `#ffffff` 适配深色条）；
2. `_config.sakura.yml` 里 `social.*.img` 指向 `/img/social/*.svg`；
3. `headertop.ejs` 增加路径判定：以 `/` 开头走 `url_for()`（站内），以 `http(s)://` 或 `//` 开头原样输出，其余才拼主题 CDN。

### 26.1 自检

```bash
grep -o 'src="[^"]*/img/social/[^"]*"' public/index.html
grep -c 'cdn.jsdelivr.net/gh/honjun/cdn@1.6/img/social' public/index.html   # 期望 0
```

## 27. 标签页 / 分类页封面占位修复

现象：`/tags/xxx/`、`/categories/xxx/` 里出现 `<img data-src="github.img">` 这种地址，必然 404。

原因：`tag.ejs` / `category.ejs` 用 `__(page.tag + '.img')` 取封面，语言文件里没有这个 key 时 Hexo 会**原样返回 key**，于是拼出了 `xxx.img`。

改法：取到的值和 key 相同时视为「没有配置封面」，回退到默认封面图（`https://view.moezx.cc/images/2017/12/03/writing.jpg`）。

## 28. 看板娘（Live2D 猫咪）

之前右下角没有猫：主题里只留了看板娘的 CSS，没有任何加载脚本。

现在的结构：

| 位置 | 内容 |
| --- | --- |
| `source/live2d/lib/` | `L2Dwidget.min.js` + `L2Dwidget.0.min.js`（后者是动态 chunk，靠 `currentScript` 定位，必须和前者同目录） |
| `source/live2d/models/tororo/` | 白猫 tororo 模型（moc / 贴图 / mtn 动作，约 730 KB） |
| `_partial/footer.ejs` 末尾 | 初始化代码：右下角、150×300、悬停变淡、手机端不显示 |

全部是站内资源，不依赖任何第三方 CDN。

### 28.1 换模型 / 改位置

把模型目录整体放进 `source/live2d/models/<名字>/`，改 `footer.ejs` 里的 `jsonPath`；大小改 `display.width / height`，左右位置改 `display.position`。

### 28.2 自检

```bash
ls public/live2d/lib public/live2d/models/tororo
grep -o "jsonPath: '[^']*'" public/index.html
```

页面加载后按 F12 打开控制台执行 `document.querySelector('#live2dcanvas')`，能取到 canvas 即为正常。

## 29. 作者小头像裂图（友人帐 / 关于 / 打赏 / 手机侧边栏）

现象：`/about/` 正文页的作者小头像、`/links/`、`/donate/` 的作者卡片、手机端抽屉里的头像全部裂图，
请求的地址是 `https://cdn.jsdelivr.net/gh/honjun/cdn@1.6/img/favicon.png`（CDN 上根本没有这个文件）。

根因和第 26 节一样：这几个模板把 `theme.avatar`（值已经是站内的 `/img/favicon.png`）又拼了一次主题 CDN，
`url_for()` 对绝对地址原样返回，于是拼出了一个不存在的 CDN 地址。

涉及 4 个模板，统一改成同一段判定：

| 文件 | 位置 |
| --- | --- |
| `layout/links.ejs` | `section.author-profile` 作者卡片 |
| `layout/donate.ejs` | `section.author-profile` 作者卡片 |
| `layout/_widget/common-page.ejs` | 普通页面的作者信息块 |
| `layout/_partial/mheader.ejs` | 手机端抽屉头像 |

```ejs
<% var _avatar = theme.avatar || ''; %>
<% var _avatarSrc = /^https?:\/\//.test(_avatar) || _avatar.indexOf('//') === 0
     ? _avatar
     : (_avatar.indexOf('/') === 0 ? url_for(_avatar) : url_for((theme.cdn || '') + _avatar)); %>
<img src="<%- _avatarSrc %>" ...>
```

判定顺序和 `headertop.ejs` / `header.ejs` 保持一致：`http(s)://` 或 `//` 开头 → 原样；`/` 开头 → 站内 `url_for`；其余 → 拼主题 CDN。

### 29.1 自检

```bash
# 构建产物里不应再出现 CDN 头像地址
grep -rc 'honjun/cdn@1.6/img/favicon.png' public --include=*.html | grep -v ':0' || echo "clean"

# 作者卡片头像应为站内路径
grep -o 'class="profile gravatar"><img src="[^"]*"' public/about/index.html
```

> 另外：仓库原来只有 `about / categories / tags` 三个页面，导航栏里的「友人帐」等入口没有对应页面，
> 点开是 404。已在第 30 节补上 `links` 和 `donate` 两个页面。

## 30. 友人帐 / 打赏 页面

导航栏「友人帐」原来指向 `/links/`，但仓库里没有这个页面，点开 404。现在两个页面都补上了：

| 页面 | 文件 | layout |
| --- | --- | --- |
| `/links/` 友人帐 | `source/links/index.md` | `links` |
| `/donate/` 打赏 | `source/donate/index.md` | `donate` |

### 30.1 友人帐：友链写在 front-matter

`layout/links.ejs` 只认 `page.links`，正文写什么都不显示，所以友链要维护在 front-matter：

```yaml
---
title: 友人帐
layout: links
photos: /img/wallpaper/country-cottage.webp   # 页头大图
links:
  - group: 本站          # 分组名
    desc: 自己的站点      # 可选，分组说明
    items:
      - name: Sky 的博客
        url: https://skyblog.traesite.cn
        img: /img/favicon.png              # 头像，建议用站内路径
        desc: 记录技术与思考
---
```

`img` 加载失败时主题会自动换成默认头像（模板里 `onerror="imgError(this,1)"`）。

### 30.2 打赏：收款码来自主题配置

`layout/donate.ejs` 读的是 `_config.sakura.yml` 里的 `donate`：

```yaml
donate:
  paypal: "javascript:;"                      # 关键：不填会用主题作者的 PayPal 收款链接
  alipay: /img/custom/donate/AliPayQR.webp
  wechat: /img/custom/donate/WeChanQR.webp
  wechatSQ: /img/custom/donate/WeChanSQ.webp
```

> 换收款码只换 `source/img/custom/donate/` 下的图片文件即可，文件名不用改。

### 30.3 自检

```bash
ls public/links/index.html public/donate/index.html
curl -sI https://skyblog.traesite.cn/links/  | head -1     # 200
curl -sI https://skyblog.traesite.cn/donate/ | head -1     # 200
```

---

## 31. 看板娘挪到左侧 + 社交图标改回品牌色

### 31.1 问题

1. Live2D 看板娘默认在右下角，和音乐播放器（`#myhkplayer`，左下 300×181）挤在一起、互相遮挡。
2. 首页 banner 中间那排社交图标（`.top-social_v2`）全是白色剪影，看不出是哪个平台。

### 31.2 看板娘：改 `position` 与 `vOffset`

`themes/sakura/layout/_partial/footer.ejs`：

```ejs
display: { superSample: 2, width: 150, height: 300, position: 'left', hOffset: 0, vOffset: 240 },
```

| 参数 | 原值 | 新值 | 作用 |
|---|---|---|---|
| `position` | `'right'` | `'left'` | 挪到页面左侧 |
| `vOffset` | `-20` | `240` | 往上抬 240px，避开左下 300×181 的播放器 |

**关键坑：不能只靠 CSS 覆盖。** L2Dwidget 会给自己注入内联样式 `bottom: -20px`（值就是 `vOffset`），实测在样式表里写 `#live2d-widget{bottom:240px !important}` 在这套脚本里并不生效，最稳的做法是**直接改 `vOffset`**，让脚本自己算出正确的 `bottom`。

（`style.css` 末尾也留了一条同名规则做双保险，注释已标明。）

### 31.3 社交图标：把 SVG 的 `fill` 从白改回品牌色

`source/img/social/*.svg` 六个文件原来都是 `fill="#ffffff"`，逐个替换：

| 文件 | 颜色 | 平台 |
|---|---|---|
| `github.svg` | `#181717` | GitHub |
| `sina.svg` | `#E6162D` | 新浪微博 |
| `wangyiyun.svg` | `#C20C0C` | 网易云音乐 |
| `zhihu.svg` | `#0084FF` | 知乎 |
| `email.svg` | `#D44638` | 邮箱 |
| `wechat.svg` | `#07C160` | 微信 / 公众号 |

图标仍是本地 SVG（跟着 `url_for()` 走 `/skyblog/img/social/`），没有换回主题的 honjun CDN，避免裂图。

### 31.4 自检

```bash
# 看板娘配置
grep -o "position: 'left'\|vOffset: 240" public/index.html

# 社交图标不再是白色
grep -o 'fill="#[0-9A-Fa-f]*"' public/img/social/*.svg
# → #181717 / #E6162D / #C20C0C / #0084FF / #D44638 / #07C160
```

### 31.5 线上验证

```js
// 看板娘在左侧、抬到播放器上方
const w = document.querySelector('#live2d-widget').getBoundingClientRect();
// { x: 0, y: 170, width: 150, height: 300 }  → left=0，bottom=240
```

音乐播放器 `#myhkplayer` 占底部 40–221px（300×181），看板娘从 240px 起，**两者不再重叠**。

---

## 32. 移动端页脚与电脑端署名统一

### 32.1 问题

电脑端页脚是改过的：

```
© 2026 Sky · 基于 Hexo + Sakura 🌸 搭建 · 托管于 GitHub Pages
```

但手机端点开侧边菜单，最底下还是主题自带的硬编码文字：

```
© 2019 hexo-sakura
```

两处分别写在不同的模板里，改电脑端时漏了移动端。

### 32.2 两处文件

| 位置 | 模板 | 说明 |
|---|---|---|
| 电脑端 | `themes/sakura/layout/_partial/footer.ejs` 第 23 行 | `.footer-device` 里的署名 |
| 移动端 | `themes/sakura/layout/_partial/mheader.ejs` 第 38 行 | `#mo-nav` 抽屉底部，原来是写死的 `&copy 2019 hexo-sakura` |

`mheader.ejs` 那段原来是：

```ejs
<p style="text-align: center; font-size: 13px; color: #b9b9b9;">&copy 2019 hexo-sakura</p>
```

### 32.3 改法

把移动端那行换成和电脑端一致的内容（保留移动端的小字号与居中，加了左右内边距防止贴边）：

```ejs
<p style="text-align: center; font-size: 13px; color: #b9b9b9; padding: 0 12px 10px; line-height: 1.8;">
  <span style="color: #b9b9b9;">© 2026
    <a href="<%- url_for('/') %>" style="color: #b9b9b9; text-decoration: underline dotted rgba(0, 0, 0, .1);">Sky</a>
    · 基于 <a href="https://hexo.io/" target="_blank" ...>Hexo</a>
    + <a href="https://github.com/honjun/hexo-theme-sakura" target="_blank" ...>Sakura</a>
    <i class="iconfont icon-sakura rotating" style="color: #ffc0cb; display: inline-block;"></i>
    搭建 · 托管于 <a href="https://pages.github.com/" target="_blank" ...>GitHub Pages</a>
  </span>
</p>
```

要点：

- 站名 `Sky` 用 `url_for('/')` 回首页，**必须带 `<%- %>`**（不转义），否则子目录 `/skyblog/` 下链接会拼错
- 旋转小花花 `<i class="iconfont icon-sakura rotating">` 一起搬过来，两边视觉一致
- 颜色统一 `#b9b9b9`，和电脑端同色

### 32.4 自检

```bash
# 旧文案不该再出现
grep -rc '2019 hexo-sakura' public/ | grep -v ':0'   # 应无输出

# 移动端抽屉里也有完整署名
grep -o 'id="mo-nav"' public/index.html
grep -c '托管于' public/index.html                     # ≥2（电脑端 + 移动端）

# EJS 占位符别漏渲染成字符串
grep -c '&lt;%-' public/index.html                    # 0
```

### 32.5 备忘

下次改页脚署名，两处一起改：

```
themes/sakura/layout/_partial/footer.ejs    # 电脑端
themes/sakura/layout/_partial/mheader.ejs   # 移动端（#mo-nav 抽屉底部）
```

---

## 33. 清单 / 留言板 / 关于子页 + 友人帐「本站」域名无关

### 33.1 新增的页面

| 页面 | 路径 | 源文件 |
|---|---|---|
| 清单（总览） | `/list/` | `source/list/index.md` |
| 书单 | `/list/books/` | `source/list/books/index.md` |
| 番组 | `/list/bangumi/` | `source/list/bangumi/index.md` |
| 歌单 | `/list/music/` | `source/list/music/index.md` |
| 图集 | `/list/gallery/` | `source/list/gallery/index.md` |
| 留言板 | `/comment/` | `source/comment/index.md` |
| 关于 → 主题 | `/about/theme/` | `source/about/theme/index.md` |
| 关于 → Lab | `/about/lab/` | `source/about/lab/index.md` |

全部用默认 `page` 布局，只靠 front-matter 的 `title` / `photos`，没有写新模板。

### 33.2 导航菜单补上「清单」

`_config.sakura.yml` 原本是：

```yaml
清单: { path: javascript:;, fa: fa-list-ul }   # 点了没反应
```

改成：

```yaml
清单: { path: /list/, fa: fa-list-ul }
```

菜单里的 `path` 由主题 `url_for` 处理，所以写 `/list/` 会正确输出 `/skyblog/list/`。

### 33.3 页面之间的链接用相对路径，别用绝对路径

`source/list/index.md` 里指向子页：

```markdown
- [书单](books/)
- [番组](bangumi/)
```

`source/about/index.md` 里指向子页：

```markdown
- [主题](theme/)
- [Lab](lab/)
```

**为什么不用 `/list/books/`：** 站点部署在 `/skyblog/` 子目录，绝对路径会丢前缀 404；
绑到自定义域名根目录时又要反过来。相对路径两种场景都对。

图集里引图片也同理，页面在 `/list/gallery/`，所以写 `../../img/wallpaper/xxx.webp`。

> ⚠️ Markdown 里的链接 / 图片 **不会** 经过 `url_for`，只有模板里的才走。
> 所以 Markdown 里一律用相对路径。

### 33.4 友人帐「本站」：换成任何域名都回首页

`source/links/index.md` 原来写死了地址：

```yaml
- name: Sky 的博客
  url: https://skyblog.traesite.cn     # 换域名就跳丢
```

改成特殊值 `home`：

```yaml
- name: Sky 的博客
  url: home
```

`themes/sakura/layout/links.ejs` 里加一层判断：

```ejs
<% (group.items||[]).forEach(function (item) {
     var _url = (item.url === 'home') ? '../' : item.url;
%>
  <a class="link-item-inner effect-apollo" href="<%- _url %>" ...>
```

`../` 从 `/links/` 回到站点根，两种部署都能命中：

| 部署方式 | 页面路径 | `../` 指向 | 结果 |
|---|---|---|---|
| GitHub Pages 子目录 | `/skyblog/links/` | `/skyblog/` | ✅ 首页 |
| 自定义域名根目录 | `/links/` | `/` | ✅ 首页 |

### 33.5 留言板暂时没有评论功能

`_config.sakura.yml` 里评论是关的：

```yaml
valine: false
```

所以 `/comment/` 目前只是一张说明页。要真能留言，得配 Valine（LeanCloud 拿 AppID/AppKey）
或 Waline（自托管 serverURL），页面正文里写了具体步骤。

### 33.6 自检

```bash
# 8 个新页面都生成了
for p in list list/books list/bangumi list/music list/gallery comment about/theme about/lab; do
  test -f "public/$p/index.html" && echo "$p OK"
done

# 友人帐本站是相对路径
grep -o 'link-item-inner[^>]*href="[^"]*"' public/links/index.html | head -2
# → href="../"

# 导航清单指向 /list/
grep -o 'href="[^"]*list/"[^>]*>[^<]*' public/index.html | head -1

# Markdown 里没有漏 url_for 的绝对路径
grep -rn '](/img/' source/list source/about | grep -v '../../img'
# 应无输出
```

---

## 34. 关于两篇文章改顶级路径 + 清单/留言板改占位页

### 34.1 为什么要改

上一版把「关于」的两篇文章放在了 `/about/theme/` 和 `/about/lab/`，
但期望的地址是顶级的 `/theme-sakura/` 和 `/lab/`。线上验证：

```
/about/theme/    200   ← 旧地址还在
/theme-sakura/   404   ← 想要的地址不存在
/lab/            404
```

### 34.2 改法：目录搬家

| 旧路径 | 新路径 | 源文件 |
|---|---|---|
| `/about/theme/` | `/theme-sakura/` | `source/theme-sakura/index.md` |
| `/about/lab/` | `/lab/` | `source/lab/index.md` |

Hexo 的页面路径就是 `source/` 下的目录结构，所以搬家 = 挪文件：

```bash
mkdir source/theme-sakura source/lab
move source/about/theme/index.md source/theme-sakura/index.md
move source/about/lab/index.md   source/lab/index.md
rmdir source/about/theme source/about/lab
```

然后 `source/about/index.md` 里的链接要跟着改（`about` 在 `/about/`，
`../` 回到站点根）：

```markdown
- [主题](../theme-sakura/)
- [Lab](../lab/)
```

> 注意：**别用 `/theme-sakura/` 这种绝对路径**。子目录部署（`/skyblog/`）会丢前缀。
> 用 `../theme-sakura/` 这种相对形式，两种部署都对。

### 34.3 清单子页 + 留言板改成占位页

`书单 / 番组 / 歌单 / 图集 / 留言板` 五页统一成占位形式：

```markdown
---
title: 书单
layout: default
photos: /img/wallpaper/bookshelf.webp
---

> 占位页，内容待补。

## 在读

_（待补）_
```

好处是结构先立住、导航能点通，之后往小节里追加内容就行，不用再动模板。

图集占位页保留了两张真图，顺便把图片相对路径的写法留在页面上：

```markdown
![占位图](../../img/wallpaper/beach-sailboat.webp)
```

`../../` 从 `/list/gallery/` 回到站点根——Markdown 里的图片不过 `url_for`，
必须靠相对路径才能在子目录部署下不裂图。

### 34.4 自检

```bash
# 新地址有、旧地址没了
test -f public/theme-sakura/index.html && echo "theme-sakura OK"
test -f public/lab/index.html && echo "lab OK"
test -d public/about/theme || echo "about/theme 已清理"

# 关于页链接指向新地址
grep -o 'href="\.\./theme-sakura/"' public/about/index.html
grep -o 'href="\.\./lab/"' public/about/index.html

# 占位页
grep -l '占位页，内容待补' public/list/*/index.html public/comment/index.html
```

### 34.5 线上验证

```
/theme-sakura/   200
/lab/            200
/list/books/     200（占位）
/list/bangumi/   200（占位）
/list/music/     200（占位）
/list/gallery/   200（占位）
/comment/        200（占位）
```

---

## 35. 文章页作者信息空头像/空文字修复

### 35.1 症状

每篇文章最下面那块作者信息，渲染出来是：

- 一个**空心的圆圈**（应该是圆形头像，图裂了）
- 圆圈下面一个**孤零零的橙色铅笔图标**（后面本该有作者简介文字，空的）
- 作者名字和链接也是空的，点不动

### 35.2 定位

看产物 HTML 就能确定：

```html
<section class="author-profile">
  <div class="info" ...>
    <a href="" class="profile gravatar"><img src="" ... height="70" width="70"></a>
    <div class="meta">
      <span class="title">Author</span>
      <h3 itemprop="name"><a href="" itemprop="url" rel="author"></a></h3>
    </div>
  </div>
  <hr>
  <p><i class="iconfont icon-write"></i></p>
</section>
```

`href=""`、`src=""`、作者名为空、简介为空 —— 四个字段全是空字符串。

模板在 `themes/sakura/layout/_widget/common-article.ejs`，原来直接取：

```ejs
<a href="<%- post.authorLink %>"><img src="<%- post.avatar%>" alt="<%- post.author %>"></a>
<h3><a href="<%- post.authorLink%>"><%- post.author %></a></h3>
<p><i class="iconfont icon-write"></i><%- post.authorAbout%></p>
```

这四个字段属于**单篇文章 front-matter** 里的可选键，我们的文章（尤其批量导入的那 80 多篇）
一个都没写，于是全部渲染成空。

### 35.3 修法：加站点级回退

```ejs
<%
  var _author = post.author || config.author || theme.siteName || 'Sky';
  var _authorLink = post.authorLink || url_for('/about/');
  var _av = post.avatar || theme.avatar || '';
  var _avSrc = /^https?:\/\//.test(_av) || _av.indexOf('//') === 0
    ? _av
    : (_av.indexOf('/') === 0 ? url_for(_av) : url_for((theme.cdn || '') + _av));
  var _about = post.authorAbout || '用文字记录技术与生活，欢迎交流。';
%>
<section class="author-profile">
  <div class="info" ...>
    <a href="<%- _authorLink %>" class="profile gravatar">
      <img src="<%- _avSrc %>" itemprop="image" alt="<%- _author %>" height="70" width="70">
    </a>
    <div class="meta">
      <span class="title">Author</span>
      <h3 itemprop="name"><a href="<%- _authorLink %>" itemprop="url" rel="author"><%- _author %></a></h3>
    </div>
  </div>
  <hr>
  <p><i class="iconfont icon-write"></i><%- _about %></p>
</section>
```

优先级：单篇 front-matter → 站点 `_config.yml` 的 `author` → 主题 `siteName` → 兜底 `Sky`。

头像那段三分类判断和 header、about、links 页用的是同一套（外部 URL 直接用 /
`/` 开头走 `url_for` / 相对路径才拼 CDN 前缀），这样 `theme.avatar` 配的是
`/img/favicon.png` 时能正确输出 `/skyblog/img/favicon.png`。

变量块放在模板最顶部（`pattern-center-blank` 之前），因为下面的顶部 banner 也要复用同一组变量（见 35.5）。

### 35.4 自检

```bash
f=$(ls -d public/2026/*/*/*/index.html | head -1)
python - "$f" <<'PY'
import re, sys
h = open(sys.argv[1], encoding='utf-8').read()
m = re.search(r'<section class="author-profile".*?</section>', h, re.S)
s = m.group(0)
print('空 href:', 'href=""' in s)
print('空 src :', 'src=""' in s)
print(s[:400])
PY
```

输出应为 `空 href: False`、`空 src : False`，并且能看到 `/skyblog/img/favicon.png` 和作者名。

想全站扫一遍（推荐，能一次确认 162 个页面都没问题）：

```python
import glob, re
bad = []
for p in glob.glob("public/**/index.html", recursive=True):
    h = open(p, encoding="utf-8").read()
    for pat in (r'<section class="author-profile".*?</section>', r'<p class="entry-census">.*?</p>'):
        m = re.search(pat, h, re.S)
        if m and ('href=""' in m.group(0) or 'src=""' in m.group(0)):
            bad.append(p)
print("broken:", len(bad))
```

实测结果：`author-profile broken: 0`、`entry-census broken: 0`。

### 35.5 顶部 banner 的作者行是同一个 bug

同一个模板 `common-article.ejs` 在文件开头还有一段 banner 作者行，用的是同样那四个裸变量：

```ejs
<p class="entry-census">
  <span><a href="<%- post.authorLink%>"><img src="<%- post.avatar%>"></a></span>
  <span><a href="<%- post.authorLink%>"><%- post.author %></a></span>
  <span class="bull">·</span><%= date(post.date, 'YYYY-M-D') %><span class="bull">·</span>
  <span id="busuanzi_value_page_pv"></span>次阅读</p>
```

产物里就是 `<a href=""></a>` + `<img src="">`，页面上表现为日期前面**多悬着一个孤零零的 `·`**、
头像位置留白。既然根因相同，一起改成复用同一组变量：

```ejs
<a href="<%- _authorLink %>"><img src="<%- _avSrc %>" alt="<%- _author %>"></a>
<a href="<%- _authorLink %>"><%- _author %></a>
```

没有配图（走 `.entry-header` 分支）的那处 `<%- post.author %>` 也一起换成 `<%- _author %>`。

三处统一后，改一次 front-matter 或一次站点配置，上下两处同时生效，不会再各走各的。

### 35.6 想给某篇文章单独设置作者

在那篇文章的 front-matter 里加即可，会覆盖站点默认值：

```yaml
author: 某某
authorLink: https://example.com
avatar: /img/custom/avatar.jpg
authorAbout: 这段话会出现在铅笔图标后面
```

---

## 36. 404 页链接不再写死 `/skyblog/` 前缀

### 36.1 症状

访问一个不存在的地址，404 页面上「浏览文章」按钮跳到：

```
https://skyblog.rainsky.cc.cd/skyblog/archives/   ← 404
```

而正确的应该是 `https://skyblog.rainsky.cc.cd/archives/`。

### 36.2 原因

`source/404.html` 里两个按钮是**硬编码**的：

```html
<a href="/skyblog/">回到首页</a>
<a class="ghost" href="/skyblog/archives/">浏览文章</a>
```

`/skyblog` 这个前缀只属于 GitHub Pages 的**子目录部署**（`zhixiaotx.github.io/skyblog/`）。
一旦用自定义域名（`skyblog.rainsky.cc.cd`）把站点挂在根目录，`/skyblog/archives/` 就不存在了。

同一个问题还藏在背景图和 favicon 上：

```css
.bg { background: url(/skyblog/img/wallpaper/night-clouds.webp) ... }  /* 自定义域名下裂图 */
```

```html
<link rel="icon" href="/img/favicon.png">   /* 子目录部署下裂图 */
```

### 36.3 为什么不能直接写相对路径

404 是服务器兜底页，浏览器地址栏保留的是**用户输错的那个地址**，深度不固定：

| 出错地址 | `./` 解析结果 | 对不对 |
| --- | --- | --- |
| `/nonexistent` | `/` | ✅ |
| `/nonexistent/deep/path` | `/nonexistent/deep/` | ❌ |

所以单靠 `../` 这类相对路径，深层 404 会算错。做法是**静态值给相对路径 + 脚本修正**，两层保险。

### 36.4 只靠 `location.pathname` 猜前缀也不够（踩过的坑）

第一版修法是：

```js
var P = location.pathname.indexOf('/skyblog/') === 0 ? '/skyblog' : '';
```

在 `github.io/skyblog/xxx` 下正确。但用户在自定义域名下打开
`https://skyblog.rainsky.cc.cd/skyblog/archives/`（这就是他点坏的链接）时，
`pathname` 以 `/skyblog/` 开头 → 判定成子目录部署 → 按钮又指回 `/skyblog/archives/` → 继续 404。

**根因：用户输错的地址本身可能就带着 `/skyblog`，用一个不可信的字符串去推断部署方式，必然翻车。**

正确做法：不猜，**探测**。两个候选根各发一个 `HEAD` 请求，谁返回 200 用谁。

### 36.5 改法

按钮先写相对路径（脚本挂了单层 404 也能用），并给容器标记「未就绪」：

```html
<div class="btn" data-ready="0">
  <a href="./" id="lnk-home">回到首页</a>
  <a class="ghost" href="./archives/" id="lnk-archives">浏览文章</a>
</div>
```

```css
/* 探测完成前禁止点击，避免点到还没修正的地址 */
.btn[data-ready="0"] a { pointer-events: none; opacity: 0.55; }
```

body 末尾做探测与修正：

```js
(function () {
  var btn = document.querySelector('.btn');
  var home = document.getElementById('lnk-home');
  var arch = document.getElementById('lnk-archives');
  var bg = document.querySelector('.bg');
  var timer;

  function done() {
    clearTimeout(timer);
    if (btn) btn.setAttribute('data-ready', '1');   // 探测结束才放行点击
  }

  function apply(P) {
    home.href = P + '/';
    arch.href = P + '/archives/';
    if (bg) bg.style.backgroundImage = 'url("' + P + '/img/wallpaper/night-clouds.webp")';

    var icon = document.head.querySelector('link[data-site-icon]');
    if (!icon) {
      icon = document.createElement('link');
      icon.rel = 'icon';
      icon.setAttribute('data-site-icon', '1');
      document.head.appendChild(icon);
    }
    icon.href = P + '/img/favicon.png';
  }

  // 本地双击打开 public/404.html：file:// 下只能走同目录相对路径
  if (location.protocol === 'file:') {
    home.href = 'index.html';
    arch.href = 'archives/';
    done();
    return;
  }

  // 先按 pathname 猜一个，让背景图尽快就位（这只是预判，最终以探测为准）
  var guess = location.pathname.indexOf('/skyblog/') === 0 ? '/skyblog' : '';
  apply(guess);

  // 依次探测两个候选根，谁 200 用谁；2 秒兜底放行
  var cands = guess === '/skyblog' ? ['/skyblog', ''] : ['', '/skyblog'];
  timer = setTimeout(done, 2000);

  (function probe(i) {
    if (i >= cands.length) { done(); return; }
    fetch(cands[i] + '/', { method: 'HEAD', cache: 'no-store' })
      .then(function (r) {
        if (r.ok) { apply(cands[i]); done(); }
        else { probe(i + 1); }
      })
      .catch(function () { probe(i + 1); });
  })(0);
})();
```

背景图的 CSS 里只留渐变兜底，不要写 `url()` —— 否则脚本执行前浏览器会先发一个错误路径的请求：

```css
.bg {
  background: radial-gradient(circle at 50% 32%, #1b2a41, #0d1117 70%) center/cover no-repeat;
}
```

各种情况下的探测结果：

| 访问地址 | `pathname` 猜测 | 探测 | 最终按钮 |
| --- | --- | --- | --- |
| `github.io/skyblog/xxx` | `/skyblog` | `/skyblog/` 200 | `/skyblog/arc…` |
| `自定义域名/xxx` | `''` | `/` 200 | `/archives/` |
| `自定义域名/skyblog/archives/` | `/skyblog`（错） | `/skyblog/` 404 → `/` 200 | `/archives/` ✅ |

### 36.6 顺带：让 404 页别再套主题 layout

Hexo 会把 `source/404.html` 当成普通 page 渲染，塞进主题的 header/footer 里 ——
成品 `404.html` 有 500 多行，还带着整套主题 CSS/JS 和一堆 `/skyblog/` 绝对路径。

在 `_config.yml` 里让它原样复制：

```yaml
skip_render:
  - 404.html # 404 页是自带完整 HTML 的独立文件，原样复制，不套主题 layout
```

改完产物只剩 206 行，`/skyblog` 只出现在预判和候选根数组里。

### 36.7 自检

```bash
npx hexo clean && npx hexo generate

# 1. 不应再套主题 layout
grep -c 'saukra_css' public/404.html   # 期望 0
wc -l public/404.html                  # 期望 ~206

# 2. 探测逻辑就位
grep -n 'cands\|data-ready\|HEAD' public/404.html

# 3. 两个按钮存在且 id 正确
grep -n 'lnk-home\|lnk-archives' public/404.html
```

浏览器实测三种情况：

| 访问地址 | 「浏览文章」应指向 |
| --- | --- |
| `https://zhixiaotx.github.io/skyblog/xxx` | `/skyblog/archives/` |
| `https://zhixiaotx.github.io/skyblog/a/b/c` | `/skyblog/archives/`（深层也不能算成 `/skyblog/a/`） |
| `https://skyblog.rainsky.cc.cd/skyblog/archives/` | `/archives/`（地址自带 `/skyblog` 也要纠正） |

---

## 37. aixmb.com 数据增量同步

### 37.1 为什么需要增量

站内文章基本都来自 [AI星码](https://aixmb.com/)（WordPress 站点），对方持续更新，本地不能每次全量重抓 ——
全量重抓会覆盖掉已经手工调过的正文、重复下载几百张图。

`tools/import_posts.py` 做的是**增量**：只补本地没有的 id，已有文件一个字都不动。

### 37.2 增量怎么判断

远端用 WP REST API 拿全部文章 id，本地扫 `source/_posts/` 下所有 `{id}-标题.md` 的文件名前缀：

```python
local = {}
for name in os.listdir(POSTS_DIR):
    m = re.match(r"^(\d+)-", name)
    if m:
        local[m.group(1)] = name

targets = [p for p in remote if str(p["id"]) not in local]
```

一条判断就够，因为**文件名里带了 WordPress 的 post id**，这是稳定不变的；标题改了也只是文件重命名，不产生重复导入。

### 37.3 本轮同步结果（2026-12-05）

```
远端 88 篇    本地 84 篇    新增 4 篇
```

| id | 日期 | 标题 | 分类 | 配图 |
| --- | --- | --- | --- | --- |
| 1408 | 2026-12-05 | 🆓 又发现一个长期免费的域名！支持 IPv4、IPv6，NAS 和个人服务器都能用！ | 免费资源 | cover + 01.png |
| 1372 | 2026-12-02 | 🔥 AI 如何自动化部署网站？不用买服务器！Cloudflare 零成本搭建私人笔记系统 | 网站搭建 | cover + 01.webp |
| 1358 | 2026-12-01 | 🔥 不用买服务器！Cloudflare 免费搭建 USDT 收款系统，还能对接自己的发卡商城！ | 网站搭建 | cover + 01~04.webp |
| 1351 | 2026-11-29 | 不想聊天记录被保存？这个开源加密聊天系统太有意思了！Cloudflare 免费部署 | 网站搭建 | cover + 01~02.webp |

产物：文章从 84 → 88 篇，构建文件 693 → 713，全站图片引用 0 处失效。

### 37.4 用法

```bash
# 只看差异，不写任何文件
python tools/import_posts.py --dry-run

# 增量同步（默认：只补本地缺失的 id）
python tools/import_posts.py

# 只处理指定几篇
python tools/import_posts.py --ids 1408 1372

# 强制重新生成（会覆盖本地手工改动，慎用）
python tools/import_posts.py --ids 1408 --force

# 顺带刷新远端改过的文章（比对 front-matter 的 updated）
python tools/import_posts.py --update
```

### 37.5 转换规则（与仓库现有 84 篇保持一致）

**文件命名**

```
source/_posts/{id}-{标题}.md        # 半角 <>:"/\|?* 清掉，全角符号和空格保留
```

**front-matter** 只保留五个键，和已有文章完全一致：

```yaml
---
title: "标题原文"
date: 2026-12-05 13:48:16        # WP 的 date，不加引号
updated: 2026-12-05 19:46:55     # WP 的 modified
photos:
  - "/img/aixmb/1408/cover.webp"
categories:
  - "免费资源"
---
```

不写 `tags` / `description` / `author` / `source_url` —— 老 84 篇都没有，保持一致。

**图片**

- 封面取 `featured_media` → `source/img/aixmb/{id}/cover.{ext}`
- 正文图取 `data-src`（`src` 只是 `thumbnail-lg.svg` 占位）→ 按出现顺序 `01.{ext}` `02.{ext}` …
- 扩展名沿用原图（png/jpg/webp 混用，不强行转换）
- 已存在且非空的图片跳过，所以重复运行不会重复下载

**正文清洗**

| 处理 | 说明 |
| --- | --- |
| 删「视频讲解：/ YouTube：/ 哔哩哔哩：」 | 这三个 h2 在本地博客里没有意义，且是 `golink` 跳转 |
| `golink` 还原 | `?golink=<base64>&nonce=xxx` 解码成真实地址，避免链到别人的跳转页 |
| 图片 alt 统一 `Ai星码博客` | 与老文章一致 |
| 内联 `on*` 属性清掉 | `onclick` 之类在静态站没用 |
| 压掉 3+ 连续空行 | 转换后会多出空行 |

### 37.6 自检

```bash
# 1. 增量是否还有遗漏（应为 0）
python tools/import_posts.py --dry-run

# 2. 全站图片引用是否都能对上文件
python -c "
import glob, os, re
bad = 0
for p in glob.glob('source/_posts/[0-9]*.md'):
    for pid, name in re.findall(r'/img/aixmb/(\d+)/([^)\s\"\']+)', open(p, encoding='utf-8').read()):
        if not os.path.exists(f'source/img/pic/{pid}/{name}'):
            bad += 1
print('broken refs:', bad)
"

# 3. 构建后页面数
npx hexo clean && npx hexo generate
ls public/2026/12/*/ | head
```

实测：`broken refs: 0`，构建 713 个文件，`2026/12` 下生成 01/02/05 三个日期目录。

---

## 38. 资源导航面板挂到 `/nav/`

### 38.1 两个文件

`资源导航面板.html` 与 `资源导航面板_自动Logo.html` 是两份自包含的单页应用（HTML + CSS + JS + 数据全在一个文件里），
分别对应：

| 源文件 | 落地位置 | 差异 |
| --- | --- | --- |
| `资源导航面板.html` | `source/nav/index.html` → `/nav/` | 每条数据带 `cover` 字段，用文章封面当缩略图 |
| `资源导航面板_自动Logo.html` | `source/nav/auto-logo.html` → `/nav/auto-logo.html` | 不带 `cover`，靠脚本按域名自动抓站点 logo |

数据结构是页面内的一行 `const DATA = [...];`，每条六个字段：

```js
{"n":"dynv6","u":"https://dynv6.com","f":"免费动态 DNS 服务…","c1":"免费资源","c2":"免费域名","cover":"../img/aixmb/1408/cover.webp"}
```

### 38.2 三处必须改的地方

**1. 封面路径要换成站点内相对路径**

面板原本是本地文件，`cover` 写的是工作区路径：

```
hexo-blog/source/img/aixmb/1408/cover.webp     ← 放进博客后必然裂图
```

改成相对路径（`/nav/` 是单层目录，`../` 正好回到站点根）：

```
../img/aixmb/1408/cover.webp
```

> 🚨 别写 `/skyblog/img/...`。子目录部署能用，自定义域名下就 404 了 —— 和第 27 步是同一个坑。
> `../` 从 `/nav/` 回到站点根，两种部署都对，`/nav/` 和 `/nav/auto-logo.html` 也都成立。

**2. 加进 `skip_render`**

这是第 36 步踩过的坑：Hexo 会把 `source` 下的 `.html` 当普通 page 渲染，套上主题的 header/footer，
产物会变成 500+ 行、混进整套主题 CSS/JS。

```yaml
skip_render:
  - 404.html
  - nav/*.html   # /nav/ 资源导航面板，自带完整 HTML/CSS/JS，原样复制
```

**3. 给个入口**

导航菜单加一项，否则页面藏起来没人点得到：

```yaml
menu:
  清单: { path: /list/, fa: fa-list-ul }
  资源: { path: /nav/, fa: fa-th-large }
  留言板: { path: /comment/, fa: fa-pencil-square-o }
```

### 38.3 数据更新

面板里的 `DATA` 数组和文章是两条线，博客新增文章后要单独补：

- 带封面的版本要同时给 `cover`（路径见 38.2）
- 自动 Logo 版本不要写 `cover`
- 保持 `n / u / f / c1 / c2` 五个键齐全，`c1` 只能取
  `自建服务 / 免费资源 / 云服务器 / 开源项目 / AI 与技术`（页面顺序由脚本里的 `ORDER` 决定）

当前两份数据都是 **92 条** = 88 篇转载文章 + 4 条博客自身内容（GitHub 入门、你好世界、关于 GitHub、Hexo + Sakura 搭建）。

### 38.4 自检

```bash
npx hexo clean && npx hexo generate

# 1. 两个文件都生成了，且没被套主题 layout
ls public/nav/                         # index.html  auto-logo.html
grep -c 'saukra_css' public/nav/index.html     # 期望 0

# 2. 数据条数与封面路径
grep -o '"c1":' public/nav/index.html | wc -l                  # 期望 92
grep -o '\.\./img/pic/' public/nav/index.html | wc -l        # 期望 92

# 3. 菜单入口存在
grep -o 'href="/skyblog/nav/"' public/index.html
```

浏览器实测：`/nav/` 页脚显示「共 92 篇资源」，首屏 4 张卡片是 dynv6 / EdgeEver / HashPay / NodeCrypt，封面图正常加载，控制台无报错。

---

## 39. 顶部菜单 9 项保持单行

### 39.1 症状

加完「资源」菜单项后，桌面端顶部导航的第二行单独掉出来一个「资源」：

```
🏠 首页   🗄 归档   🏷 标签   📁 分类   📋 清单   ✏ 留言板   🔗 友人帐   ♥ 关于
📊 资源
```

### 39.2 原因：菜单其实是 float 布局，不是 flex

Sakura 的菜单模板是：

```ejs
<nav class="mobile-fit-control hide">
  <ul id="menu-new" class="menu">
```

注意 `nav` 的 class 是 `mobile-fit-control`，**不是** `navbar`。而主题 CSS 里那条「不换行」的规则写的是：

```css
.site-top .lower nav.navbar ul { display:flex; flex-wrap:nowrap; white-space:nowrap }
```

选择器匹配不上，于是实际生效的是更早的一条：

```css
.site-top ul { display:inline-block }
.site-top ul li { float:left; margin:0 15px }
```

`float:left` 的盒子排满是会**自动换到下一行**的。8 项刚好塞下，第 9 项就被挤下去了。

### 39.3 修法：只针对 `#menu-new` 强制 flex 单行

```css
/* 桌面端顶部菜单：菜单项增加到 9 个后 float 布局会把最后一项挤到第二行 */
.site-top .lower nav ul#menu-new {
    display: flex;
    flex-wrap: nowrap;
    white-space: nowrap;
}

.site-top .lower nav ul#menu-new > li {
    float: none;
    flex: 0 0 auto;
    margin: 0 10px;
}

.site-top .lower nav ul#menu-new > li > a {
    white-space: nowrap;
}
```

三个要点：

1. **用 id 不用 class**。移动端抽屉菜单是 `ul#menu-new-1`（`mheader.ejs`），只管 `#menu-new` 就不会把抽屉也改成横向。
2. **`li` 要 `float:none`**。父级变 flex 后，子项残留的 `float` 在某些浏览器里仍会参与布局，显式清掉更稳。
3. **顺带把 `margin` 从 15px 收到 10px**。9 项总共省下约 90px 横向空间，不至于顶到搜索框。

`flex-wrap:nowrap` 是硬性不换行，哪怕窗口再窄也不会掉行（极端窄的情况下会被裁切，但那时已经切到移动端布局了）。

### 39.4 自检

```bash
npx hexo clean && npx hexo generate
grep -n 'menu-new' public/css/style.css        # 应能看到 3 条规则

# 浏览器控制台：9 项 offsetTop 应全部相同
# [...document.querySelectorAll('#menu-new > li')].map(li => li.offsetTop)
```

> ⚠️ 本地用 `python -m http.server` 起 `public/` 验证时，页面引用的是 `/skyblog/css/style.css`，
> 而服务器根目录是 `public/`，会全部 404 导致整页无样式、菜单看起来是竖排的。
> 要么把 `public/` 挂到 `/skyblog/` 路径下再测，要么直接看线上。

### 39.5 补充：桌面端 / 移动端是两套菜单

| 断点 | 容器 | 布局 |
| --- | --- | --- |
| > 1200px | `ul#menu-new`（`header.ejs`，`.navbar` 里） | 顶部横向一行 |
| ≤ 1200px | `ul#menu-new-1`（`mheader.ejs`，`#mo-nav` 抽屉） | 纵向列表 |

所以要改顶部菜单的排版，认准 `#menu-new`；改抽屉要认 `#menu-new-1`，两边互不影响。

---

## 40. 头部菜单不写死水平宽度

### 40.1 症状

上一节把菜单改成 flex 单行后，菜单条本身仍被一个**写死的最小宽度**框住：

```css
.site-top .lower-cantiner {
    position: absolute;
    left: 50%;
    min-width: 758.4px;   /* ← 罪魁祸首 */
}
```

窗口宽度变化时，这个容器不会跟着内容自适应，窄的时候顶着 758.4px，宽的时候也不舒展。

### 40.2 这段居中是怎么实现的

Sakura 用的是「绝对定位找中点 + 反向位移一半」的老技巧：

```css
.site-top .lower-cantiner { position:absolute; left:50%; min-width:758.4px }
.site-top .lower { display:inline-block; position:relative; left:-50% }
```

- `.lower-cantiner` 定位到页面水平中点
- `.lower` 再向左移动自身宽度的 50%

所以只要 `.lower` 的宽度由内容决定，这套居中就成立 —— `min-width` 只是历史遗留的兜底，菜单变多以后反而成了枷锁。

### 40.3 修法：容器铺满头部 + flex 居中

只去掉 `min-width` 还不够 —— 菜单会停在偏右的位置，不在整条头部正中。要两件事一起做：

```css
/* 头部菜单容器不再写死最小宽度（原来 min-width:758.4px） */
.site-top .lower-cantiner {
    left: 0 !important;      /* 原来是 left:50%，定位到中点后靠 -50% 回退 */
    right: 0 !important;     /* 左右都撑满 => 容器宽度 = 整条头部宽度 */
    min-width: 0 !important; /* 干掉 758.4px 硬下限 */
    display: flex;
    justify-content: center; /* 菜单在这个满宽容器里居中 */
}

.site-top .lower {
    position: static !important;  /* 取消原来的 relative + left:-50% 位移 */
    left: auto !important;
    display: flex;
    margin: 15px 0 0 0 !important; /* 原为 15px 0 0 10px，左边距会让整体右偏 */
}
```

为什么这样改：

| 原来 | 现在 |
| --- | --- |
| `left:50%` + `left:-50%` 靠自身宽度反推中点 | 容器 `left:0;right:0` 铺满头部，`flex` + `justify-content:center` 直接居中 |
| `min-width:758.4px` 兜底 | 宽度随内容，无下限 |
| 菜单项多到放不下就换行 | 配合 `#menu-new { flex-wrap:nowrap }` 永不换行 |

`pointer-events` 不用动：容器仍是 `none`、`.lower` 仍是 `auto`，两条原有规则保留，点击不受影响。

### 40.4 自检

```bash
grep -n 'lower-cantiner' public/css/style.css
# 末尾（约 7887 行）应看到 left/right/min-width/display:flex 四条
```

浏览器里验证：菜单左右边界到页面左右边界的距离应大致相等（红框居中于整个头部），
拖动窗口宽度时始终单行、始终居中，不出现左右偏移。

---

## 41. 头部菜单间距微调

### 41.1 为什么现在敢调大

上一节把容器改成「铺满头部 + flex 居中」之后，菜单两侧有了充足余量，所以项间距可以从 10px 放宽回接近原设计的 16px，而不用担心把「资源」挤到第二行。

```css
.site-top .lower nav ul#menu-new > li {
    float: none;
    flex: 0 0 auto;
    margin: 0 16px;   /* 原 10px，放宽后更舒展 */
}
```

> 🚨 **别动容器的定位方式**。曾试过把 `.lower-cantiner` 改成 `left:0; right:0; display:flex; justify-content:center` 再让 `.lower` 变 `position:static`，
> 结果菜单脱离头部中点、向左跑到「Sky」logo 上重叠了。Sakura 的 `left:50%` + `left:-50%` 组合才是可靠的居中手法 ——
> **只去掉 `min-width` 和 `margin-left` 就够，定位相关的四个属性一个都别碰**。

### 41.2 调间距只改这一处

菜单的横向间距**只由 `li` 的 `margin` 决定**，不需要动 `padding`、`gap`：

| 想调的地方 | 改什么 |
| --- | --- |
| 项与项之间 | `#menu-new > li` 的 `margin: 0 Npx` |
| 单个菜单项内部（图标与文字） | `#menu-new > li > a` 的 `padding` |
| 整块菜单离左右边缘 | 不用改，flex 居中会自动均分 |

> ⚠️ 不要给 `#menu-new` 加 `gap`。`li` 上已经有 `margin`，两者会叠加，间距会变成 `margin*2 + gap`，很难算。

### 41.3 间距上限怎么估

粗算公式：`9 项 × (图标 14px + 文字约 40px + margin×2)`。

- `margin:0 10px` → 约 630px
- `margin:0 16px` → 约 740px
- `margin:0 24px` → 约 880px

桌面端断点是 1200px，容器铺满整条头部，所以 16px 有足够余量；想再宽松可以试 20px，但超过 24px 就容易在 1280px 屏幕上贴到右侧搜索图标。

### 41.4 自检

```bash
npx hexo clean && npx hexo generate
grep -n 'margin: 0 16px' public/css/style.css    # 期望 1 条
```

浏览器里 9 项应仍是单行、居中，项间距比之前明显舒展。

---

## 42. /nav/ 两个面板之间加互跳入口

### 42.1 症状

`/nav/` 目录下其实是**两个独立页面**：

| 文件 | 地址 |
| --- | --- |
| `source/nav/index.html` | `/nav/` |
| `source/nav/auto-logo.html` | `/nav/auto-logo.html` |

第二个一直存在、也一直是 200，但页面上没有任何入口 —— 从首页点「资源」进来只能看到第一个面板，另一个等于藏起来了。

### 42.2 修法：header 里各加一个胶囊按钮

`index.html`（封面图版）：

```html
<h1>技术资源导航</h1>
<p id="sub"></p>
<a class="nav-switch" href="auto-logo.html">切换到「自动 Logo」版 →</a>
```

`auto-logo.html`（自动 Logo 版）：

```html
<a class="nav-switch" href="./">← 返回「封面图」版</a>
```

样式两边一致：

```css
.nav-switch{display:inline-block;margin-top:5px;font-size:12px;line-height:1.6;
  color:#0a84ff;text-decoration:none;border:1px solid rgba(10,132,255,.35);
  border-radius:999px;padding:1px 10px;white-space:nowrap;transition:.2s}
.nav-switch:hover{background:rgba(10,132,255,.1);border-color:rgba(10,132,255,.6)}
```

### 42.3 链接为什么用相对路径

- `auto-logo.html`：同目录文件，直接写文件名
- `./`：回到 `/nav/`，由服务器解析目录索引到 `index.html`

**不要写 `/nav/auto-logo.html`**。子目录部署（`/skyblog/nav/`）和自定义域名根目录部署（`/nav/`）都要求路径不带站点前缀，相对路径两种都成立，写死绝对路径就只对其中一种生效。

### 42.4 自检

```bash
npx hexo clean && npx hexo generate
grep -o '<a class="nav-switch"[^>]*>[^<]*</a>' public/nav/index.html public/nav/auto-logo.html
```

应分别输出指向 `auto-logo.html` 和 `./` 的两条链接。

---

## 43. 把「自动 Logo」版设为 /nav/ 默认页

### 43.1 做法：换文件名，不换内容

需求是让 `/nav/` 直接打开「自动 Logo」版。有两种思路：

| 思路 | 问题 |
| --- | --- |
| 把两段 HTML 内容互相覆盖 | 内容 30KB 级，diff 巨大，历史全糊，回滚困难 |
| **交换文件名（采用）** | 改动只有 2 个路径 + 2 行链接，diff 极小 |

```bash
git mv source/nav/index.html source/nav/cover.html      # 原封面图版挪走
git mv source/nav/auto-logo.html source/nav/index.html  # 自动 Logo 版成为默认
```

用 `git mv` 而不是 `mv`，git 才能把它识别成 rename，而不是「删一个文件 + 加一个文件」。

改完的结果：

| 文件 | 角色 | 大小 |
| --- | --- | --- |
| `source/nav/index.html` | 默认页（自动 Logo 版） | 35.9 KB |
| `source/nav/cover.html` | 备用页（封面图版） | 38.5 KB |

### 43.2 别忘了同步改互跳链接

文件名一变，上一节加的两个按钮就全指向不存在的地方了。必须一起改：

```html
<!-- index.html（默认，自动 Logo 版） -->
<a class="nav-switch" href="cover.html">切换到「封面图」版 →</a>

<!-- cover.html（备用，封面图版） -->
<a class="nav-switch" href="./">← 返回「自动 Logo」版</a>
```

判断规则：**指向默认页用 `./`，指向备用页用具体文件名**。`./` 永远解析到目录索引，以后想再换默认页只改文件、不用再动链接。

### 43.3 两个页面怎么区分

两个文件大小接近、结构相同，验证时用这两个特征：

- 封面图版：数据里每条带 `cover` 字段，文件更大（约 38.5 KB）
- 自动 Logo 版：数据里没有 `cover`，靠脚本抓 favicon，文件略小（约 35.9 KB）

### 43.4 自检

```bash
npx hexo clean && npx hexo generate
ls -l public/nav/                       # index.html 应约 35.9KB
grep -o '<a class="nav-switch"[^>]*>[^<]*</a>' public/nav/*.html
```

期望输出：

```
public/nav/index.html: <a class="nav-switch" href="cover.html">切换到「封面图」版 →</a>
public/nav/cover.html: <a class="nav-switch" href="./">← 返回「自动 Logo」版</a>
```

---

## 44. 头部导航条改为不透明纯色

### 44.1 症状

页面往下滚、头部变成固定条之后，菜单栏不是纯白 —— 能隐约看到下面的卡片、封面图和文字透上来。

### 44.2 根因：`.yya` 留了 5% 透明度

```css
.yya {
    position: fixed;
    left: 0;
    background: rgba(255, 255, 255, .95);   /* ← 还有 5% 透明 */
    box-shadow: 0 1px 40px -8px rgba(0,0,0,.5)
}
```

`.95` 在纯白背景上看不出来，但页面上有封面图、彩色卡片时，透上来的那一点点就会让菜单文字发花。

### 44.3 修法

```css
/* 头部固定导航条改为不透明纯色 */
.site-header.yya {
    background: #ffffff !important;
}

.site-top .lower-cantiner,
.site-top .lower,
.site-top .lower nav {
    background: #ffffff;
}
```

两层一起改的原因：

- `.site-header.yya` 是整条头部的底
- `.lower-cantiner / .lower / nav` 是菜单条本身，主题里这几层原本是透明的，
  只改最外层在某些浏览器组合下仍会露出缝隙

### 44.4 别改错了对象

首页未滚动时的**透明 banner 是设计的一部分**，不要一起改：

| 元素 | 期望效果 |
| --- | --- |
| `.headertop`（首页大图区） | 保持透明，图片满铺 |
| `.site-header.yya`（滚动后的固定条） | 纯白不透明 ← 本次只改这个 |
| `.site-footer` | 仍是 `rgba(255,255,255,.8)`，本次不动 |

`grep` 一下会看到好几处 `rgba(255,255,255,.x)`，逐个确认选择器再动手，别一把梭。

### 44.5 自检

```bash
npx hexo clean && npx hexo generate
grep -n 'site-header.yya' public/css/style.css | tail -1
# 末尾应能看到新增的 background: #ffffff !important
```

浏览器里滚动页面，菜单条应完全不透底。

---

## 45. 图片目录 /img/aixmb/ 改名为 /img/pic/

### 45.1 两步走

```bash
# 1. 先挪目录（git mv 保留历史）
git mv source/img/aixmb source/img/pic

# 2. 再全量替换文本引用
```

替换范围：`source/**/*.md`、`source/nav/*.html`、`tools/*.py`。

本次实际影响：**91 个文件、558 处引用**，涉及 88 个文章子目录、455 张图。

### 45.2 关键坑：只替换 `img/aixmb`，不要替换 `aixmb`

目录名里的 `aixmb` 同时也是**源站域名**（`https://aixmb.com/`）。如果直接全局替换 `aixmb`：

| 原文 | 错误替换后 |
| --- | --- |
| `/img/aixmb/1408/cover.webp` | `/img/pic/1408/cover.webp` ✅ |
| `https://aixmb.com/1340.html` | `https://pic.com/1340.html` ❌ 外链全废 |

所以替换的**最小片段是 `img/aixmb`**，带上 `img/` 前缀就天然避开了域名。

### 45.3 Windows 下的批量替换脚本（无 BOM）

PowerShell 5 的 `Set-Content -Encoding UTF8` **会写入 BOM**，中文可能出问题。用 .NET 的写法：

```powershell
$utf8 = New-Object System.Text.UTF8Encoding($false)   # $false = 不加 BOM
$files = @()
$files += Get-ChildItem -Path "source" -Recurse -File -Include *.md, *.html
$files += Get-ChildItem -Path "tools"  -Recurse -File -Include *.py, *.md

foreach ($f in $files) {
    $c = [System.IO.File]::ReadAllText($f.FullName, $utf8)
    if ($c -like "*img/aixmb*") {
        $n = $c.Replace("img/aixmb", "img/pic")   # 用 Replace 而非正则，避免转义
        [System.IO.File]::WriteAllText($f.FullName, $n, $utf8)
    }
}
```

### 45.4 验证

```bash
npx hexo clean && npx hexo generate
ls public/img/pic | wc -l      # 88 个子目录
ls public/img/aixmb            # 应不存在
grep -r "img/aixmb" public --include=*.html   # 应为 0
```

本次结果：`public/img/pic` 455 个文件、`public/img/aixmb` 不存在、页面残留 0。

顺带确认外链没被误伤：

```bash
grep -c "aixmb\.com" tools/import_posts.py   # 仍应为 3
```

### 45.5 为什么用 git mv 而不是改名后重新 add

`git mv` 让 git 识别成 rename，`git log --follow <file>` 能跨改名追到历史。
直接 `mv` 再 `git add -A` 在 git 眼里是「删除 455 个文件 + 新增 455 个文件」，
历史就断在这里了。

---

## 46. 清掉残留的 aixmb 命名（脚本改名 + 路径 bug）

### 46.1 上一轮漏掉的两处

§45 只替换了文本里的 `img/aixmb` 字符串，但有两处**不含这个连续片段**，被漏掉了：

| 位置 | 原内容 | 问题 |
| --- | --- | --- |
| `tools/import_aixmb.py` 脚本名 | 文件名带 aixmb | 命名与实际无关 |
| 同文件 L45 | `os.path.join(ROOT, "source", "img", "aixmb")` | **真 bug**：下次跑脚本会往已删除的旧目录写图 |

第二处尤其隐蔽 —— 路径是用 `os.path.join` 拼出来的，字符串里根本没有 `img/aixmb` 这个连续子串，所以全局替换扫不到。**批量替换永远要回头检查「拼接出来的路径」**。

### 46.2 修法

```bash
git mv tools/import_aixmb.py tools/import_posts.py
```

```python
# tools/import_posts.py
IMG_DIR = os.path.join(ROOT, "source", "img", "pic")   # 原为 "aixmb"
```

```powershell
python tools/import_posts.py              # 增量：只补缺失
python tools/import_posts.py --dry-run    # 只看差异不写文件
python tools/import_posts.py --ids 1408 1372
python tools/import_posts.py --force --ids 1408
```

### 46.3 哪些 aixmb 必须保留

清完之后还剩两类，**都不能动**：

| 类型 | 例子 | 原因 |
| --- | --- | --- |
| 源站域名 | `BASE = "https://aixmb.com"`、`https://aixmb.com/1340.html` | 数据来源，改了脚本就抓不到 |
| 第三方账号 / 域名 | `github.com/aixmbcom/IP-Carrier-Lookup`、`qrcode.aixmb.cn` | 文章正文里的客观事实 |

还有一个中间地带：**历史章节里的旧路径描述**（§28 导入工具、§38 nav 面板里写的 `source/img/aixmb/...`）。
这些是对当时操作的记录，保留原样，不跟着改 —— 但要知道它们已经过时了，当前有效路径一律是 `img/pic/`。

判断标准：**能执行的（脚本、命令、自检代码）必须改；描述「当时做了什么」的历史记录可以留**。

### 46.4 自检

```bash
python -m py_compile tools/import_posts.py       # 语法自检
grep -c "import_aixmb" README.md                 # 应为 0
ls tools/                                        # 应为 import_posts.py
find . -path ./public -prune -o -name "img" -type d -print   # 不应出现 aixmb 目录
```

本次结果：脚本 `SYNTAX_OK`、两个文档 `import_aixmb` 均为 0、`public/img/aixmb` 不存在。

### 46.5 教训

批量替换只对**字面量**有效。凡是用 `os.path.join`、字符串拼接、模板变量拼出来的路径，
一律要单独 grep 每个片段核对，否则就是「显示上全改完了，运行时还在写旧目录」。

---

## 许可证

本项目代码 MIT 协议。Sakura 主题遵循其原作者协议。
文章内容版权归原作者所有（转载文章已注明来源）。

本仓库源码 MIT。Sakura 主题遵循其原作者协议。
文章内容版权归原作者所有（转载文章已注明来源）。

## 致谢

- [Hexo](https://hexo.io/)
- [Sakura](https://github.com/honjun/hexo-theme-sakura)
- [APlayer](https://github.com/DIYgod/APlayer)