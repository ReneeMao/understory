# Understory skills website

Live site: https://reneemao.github.io/understory/

Illustrated, step-by-step pages for skills practised together in session (ACT, ADHD, emotions, relationships, new parents and more).

## How this repository is laid out

| Path | What it is |
|---|---|
| `index.html`, `assets/`, `skills/` | The built website. GitHub Pages serves these straight from the `main` branch. |
| `source/` | The Python scripts that generate the website. Edit these, not the HTML. |

Inside `source/`:

- `skills.py`: text and steps for most skill pages, plus the tags
- `illus.py`: the drawing kit for all illustrations (the watercolour water-drop characters, scenes, colours)
- `build.py`: page templates; builds every page
- `perinatal.py`, `grief.py`, `happy.py`, `zones.py`, `love_triangle.py`, `values_sort.py`, `wheel.py`: extra pages, each adds itself to the site
- `assets/styles.css`, `assets/site.js`: site styling and interactions
- `penguin.py`, `penguin_v1.py`: an earlier character style, not used now

## How to rebuild the site

Needs Python 3 only (no extra packages). From the repository root:

```bash
python3 source/build.py .
cp source/assets/* assets/
```

Then open `index.html` in a browser to check, commit, and push to `main`. The live site updates about a minute later.

---

# Understory 技能网站

在线网址：https://reneemao.github.io/understory/

这是一组配插图、按步骤讲解的技能页面，内容是咨询中一起练习的技能（ACT、ADHD、情绪、关系、新手父母等）。

## 仓库结构

| 路径 | 内容 |
|---|---|
| `index.html`、`assets/`、`skills/` | 生成好的网站。GitHub Pages 直接从 `main` 分支发布这些文件。 |
| `source/` | 生成网站的 Python 脚本。要修改内容请改这里，不要直接改 HTML。 |

`source/` 里：

- `skills.py`：大部分技能页的文字、步骤和标签
- `illus.py`：所有插图的绘图工具（水彩水滴小人、场景、颜色）
- `build.py`：页面模板，负责生成所有页面
- `perinatal.py`、`grief.py`、`happy.py`、`zones.py`、`love_triangle.py`、`values_sort.py`、`wheel.py`：额外的页面，每个文件会把自己加进网站
- `assets/styles.css`、`assets/site.js`：网站样式和交互
- `penguin.py`、`penguin_v1.py`：之前试过的企鹅角色，目前没有使用

## 如何重新生成网站

只需要 Python 3，不用装其他包。在仓库根目录运行：

```bash
python3 source/build.py .
cp source/assets/* assets/
```

在浏览器里打开 `index.html` 检查一下，然后提交并推送到 `main`。大约一分钟后在线网站会自动更新。
