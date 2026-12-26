# 微弧氧化电源产品网站（NH POWER / 济南能华机电）

套用 szwinline.com 的版式结构与视觉语言（主蓝 `#1860B2`、白色吸顶导航、内页深蓝产品横幅、灰色面包屑、深色页脚、右侧在线咨询浮窗），内容按《微弧氧化电源产品网站内容规划表》（飞书表 `AehBsK4jxhzGEGt18cEcrA7S6Qf`）落地。
纯静态多页站：**无需数据库、无需 Node、无需服务器运行时**，可直接放 GitHub Pages / 对象存储 / 任意虚拟主机。

- 页面数：**121**（中文 66 + 英文 55），中英配对页自动互链；内链/资源校验 0 错误；JSON-LD 结构化数据 434 块
- 英文站默认在 `/en/`，`<html lang>`、导航、页脚、面包屑、表单、计算器、浮窗均已本地化
- 访客可读：`index.html`、`products/`、`applications/`、`technology/`、`selection/`、`service/`、`faq/`、`downloads/`、`cases/`、`blog/`、`about/`、`contact/`、`inquiry/`、`sitemap/`
- 机器可读（SEO / GEO）：`sitemap.xml`、`robots.txt`、`rss.xml`、`llms.txt`、`llms-full.txt`、`ai/site-index.json`、`ai/products.json`、`ai/faq.json`、`data/geo.json`、每页 JSON-LD（Organization / WebSite / Product / FAQPage / Article / BreadcrumbList 等）

## 1. 目录结构

```
nh-mao-site/
├─ index.html  products/  applications/  technology/  selection/  service/  faq/
├─ downloads/  cases/  blog/  video/  about/  contact/  inquiry/  thanks/  privacy/  sitemap/
├─ en/…                      英文站（同栏目镜像）
├─ assets/
│   ├─ css/style.css         全站样式（末尾为样式修正补丁块）
│   ├─ js/main.js            导航 / 轮播 / 计算器 / 文章筛选 / 表单校验 / 客服浮窗（中英双语）
│   ├─ img/products|scenes|bg|…   产品透明图、车间实景、工业背景、微信二维码、OG 封面
│   └─ files/*.pdf           3 份可下载资料（产品样本、选型手册、验收清单）
├─ ai/  data/                GEO 用结构化索引
├─ _build/                   静态站生成器（Python 3，仅标准库）
│   ├─ build.py              一键重建全站 + 内链 / JSON-LD / 占位符校验
│   ├─ site_core.py          站点常量（BASE_URL、公司信息、产品参数）
│   ├─ templates.py          head / 导航 / 页脚 / 面包屑 / 浮窗 / JSON-LD / 路由本地化
│   ├─ zh_home.py zh_products.py zh_apps.py zh_tech.py zh_service.py zh_company.py zh_blog*.py
│   ├─ en_pages.py           英文站全部页面
│   ├─ daily_publish.py      每日自动发布（队列 → 写入 → 重建 → IndexNow）
│   ├─ queue/                待发文章队列（每天一个 YYYY-MM-DD.json）
│   ├─ make_pdfs.py          重新生成 3 份 PDF（chromium headless）
│   └─ shoot.py              视觉 QA 截图（Playwright）
├─ .github/workflows/daily-publish.yml   每天北京时间 08:10 自动发布
├─ .nojekyll                 GitHub Pages 关闭 Jekyll 处理
└─ robots.txt sitemap.xml rss.xml llms.txt llms-full.txt 404.html
```

## 2. 本地预览与重建

```bash
# 直接打开即可（file:// 可正常浏览；也可起本地服务）
python3 -m http.server 8080          # 然后访问 http://localhost:8080/

# 修改文案/页面后重建（只用 Python 标准库）
cd _build && python3 build.py
# 期望输出：Built 66 zh + 55 en = 121 pages; links checked: 9011; JSON-LD blocks: 434
#          pair errors: 0 | errors: 0
```

改哪里：

| 想改什么 | 改哪个文件 |
| --- | --- |
| 域名 / 公司信息 / 电话微信 / 产品参数 | `_build/site_core.py` |
| 头部导航、页脚、面包屑、客服浮窗、JSON-LD 模板 | `_build/templates.py` |
| 中文首页 / 产品 / 应用 / 技术选型 / 服务 / 公司案例 / 博客 | `_build/zh_*.py` |
| 英文站全部页面 | `_build/en_pages.py` |
| 全站样式（追加在文件末尾最稳） | `assets/css/style.css` |
| 交互脚本 | `assets/js/main.js` |

## 3. 上线前必须改的 3 处

1. **正式域名**：`_build/site_core.py` 第 5 行 `BASE_URL = 'https://mao.nhpwr.com'` → 改为实际二级域名，并在 `_build/` 下执行 `python3 build.py`（会重写 sitemap / rss / llms / ai / geo / canonical / JSON-LD 内全部绝对地址）。
2. **ICP 备案号**：`_build/templates.py` → `render_footer` 里的 `icp` 变量，当前为「鲁ICP备：上线前填写」占位。
3. **IndexNow 密钥**（开启实时推送）：Workflow 仓库变量 `INDEXNOW_KEY`（如 `nhmao20261226key`），并在站点根目录放同名文件 `<key>.txt`（内容即 key 本身），同时设置 `SITE_HOST`、`BASE_URL`。

## 4. 部署（GitHub Pages + 西部数码二级域名）

1. 在 GitHub 新建仓库（建议 `nh-mao-site`，公开仓库才能用免费 Pages），把本目录全部文件推到 `main` 分支。
2. 仓库 **Settings → Pages**：Source 选 `Deploy from a branch`，分支 `main` / `/ (root)`，保存。
3. **Settings → Pages → Custom domain** 填 `mao.nhpwr.com`（或你定的前缀），勾选 Enforce HTTPS。
4. 西部数码（nhpwr.com 的 DNS 管理）添加记录：类型 `CNAME`，主机记录 `mao`，记录值 `<github用户名>.github.io`，TTL 默认。等待生效后 GitHub 会自动签发 HTTPS 证书。
5. 验证：`https://mao.nhpwr.com/`、`/en/`、`/sitemap.xml`、`/llms.txt`、`/robots.txt` 均可访问；`404.html` 自动生效。
6. 搜索引擎 / AI 平台提交：Google Search Console、Bing Webmaster（导入 GSC 即可）、百度搜索资源平台、头条/360 站长平台提交 `sitemap.xml`；IndexNow 由每日工作流自动推送。

> 注：如仓库放子目录（如 `docs/`），Pages 目录相应选择，并同步调整脚本路径。

## 5. 每日自动发 10 篇文章 + 数据提交

链路：`_build/queue/<日期>.json`（10 篇待发稿）→ `daily_publish.py` 校验并追加到 `_build/posts_extra.json` → `build.py` 重建全站（含 sitemap / rss / llms / ai 索引）→ `git commit && push` → GitHub Pages 生效 → IndexNow 即时推送新文章 URL 与首页、/blog/、rss.xml、sitemap.xml。

- 定时：`.github/workflows/daily-publish.yml`，`cron: '10 0 * * *'`（北京时间 08:10），也支持 Actions 页面手动 `Run workflow` 并指定队列日期。
- 仓库变量（Settings → Secrets and variables → Actions → Variables）：`INDEXNOW_KEY`、`SITE_HOST`（如 `mao.nhpwr.com`）、`BASE_URL`（如 `https://mao.nhpwr.com`）。
- 队列文件格式：JSON 数组，每篇 10 个对象，字段示例：

```json
[
  {
    "key": "mao-power-supply-cooling-design",
    "title": "微弧氧化电源冷却怎么设计？风冷、水冷与槽液温控的配合",
    "excerpt": "50kW 以上为什么建议上水冷？从发热来源、风冷水冷边界到槽液温控联锁一次讲清。",
    "cat_key": "process",
    "keywords": "微弧氧化电源冷却,微弧氧化电源水冷,槽液温控",
    "cover": "assets/img/products/model-100.webp",
    "body": "<h2>功率越大，发热越集中</h2><p>……</p>"
  }
]
```

  - `cat_key` 四选一：`selection` 选型指南 / `process` 工艺技术 / `app` 应用知识 / `ops` 运维排查；`body` 为 HTML 片段（支持 `h2/h3/p/ul/ol/table/strong/blockquote`）；其余字段（`rel`、`crumb`、`seo_title`、`read`、`product`、`related`）缺省自动补齐。
  - 队列为空或文件不存在时脚本安全退出（输出 `PUBLISHED=`，不产生提交）。
  - 本地手动发布/演练：`cd _build && python3 daily_publish.py --date 2026-12-27 --dry-run`；正式发：去掉 `--dry-run`。
- **文章供给方式（二选一）**：
  - A. 在云主机 cron 每日提前生成 10 篇写入 `_build/queue/<次日>.json` 并 push（可在云主机侧复用大模型生成，控重口径同站群：标题含关键词、首段出现关键词、4-gram Jaccard 控重）；
  - B. 由豆包定时任务每天把 10 篇成稿写入我本机仓库的 `_build/queue/` 后推送。
- 已用一篇测试稿跑通全链路（队列→写入→构建 122 页→回滚恢复 121 页），并清理了测试产物。

## 6. 已完成的可视化/功能验证

- 桌面 1440px：中文首页、英文首页、工作原理、双极性产品页、计算器、文章详情、关于我们、联系、询价、网站地图等截图逐页目检，修正了蓝色卡片按钮文字、英文首页 hero 排版与面包屑、hero 标题换行、原理图标注重叠、二维码说明对比度等问题。
- 移动端 390px：hero、两列服务、产品卡、汉堡菜单、悬浮咨询浮窗正常。
- 交互实测（Playwright）：中英文计算器（1.5 dm² / 12 A/dm² / 600 V → 18 A / 10.8 kW / 13.5 kW / NHWYDM750-20，清空输入给校验提示）；博客分类筛选（12 篇 → 选「运维排查」显示 1 篇）；中英文询价表单空提交校验提示；移动端菜单开合；控制台 0 报错。
- 英文站正文扫描：无残留中文（仅品牌名「能华机电」与语言切换「中文」）。

## 7. 内容口径与待补事项（请知悉）

- **公司名**：docx 原文为「济南能华机电设有限公司」，站点按「济南能华机电**设备**有限公司」处理，如有误请在 `_build/site_core.py` 修正后重建。
- **示例内容**：案例中心 4 篇（铝合金散热器产线、镁合金压铸打样、钛合金医疗双极性、100kW 交付纪实）均在页面与列表中明确标注「示例」，数据为脱敏演示值；正式案例请提供真实项目资料后替换。
- **资质证书页**：`about/certificates/` 为占位说明页（docx 未提供证书扫描件），未虚构任何证书；拿到扫描件后放入 `assets/img/` 并改 `_build/zh_company.py`。
- **视频中心**：`video/` 为占位页（暂无视频文件），可后续嵌入或替换为托管链接。
- **图片处理范围**：产品图沿用素材自带透明底并统一裁边压缩为 WebP，场景图仅调色压缩；docx 中要求的「机柜图加公司名、产品图统一换背景、发布配图水印（公司名下方加电话 18766446695）」**尚未**在图片上实施（如需，可对 `_build/assets_src/` 里的原图批处理后再 `prepare_assets.py`，或另做一版带水印发布图专供自媒体分发）。
- **在线询价表单**：纯静态站无后端，提交后调用访客本机邮件客户端发往 18766446695@163.com 并跳转「感谢页」；如需后台留资，可后续接 Formspree / 飞书多维表格 / 自建接口。
- **英文站未配对页**：中文 `video/`、`about/certificates/`、`404.html` 及 12 篇中文博客无英文版；英文站另有 4 篇独立英文文章。属正常差异，构建配对校验 0 错误。
- **标题长度**：17 个中文标题 >34 字符、49 个英文标题 >40 字符（最长 69），构建报告 `_build/build_report.json` 有清单，属于 SEO 标题像素宽度的可选项，未强行截断；如需压缩可逐条改对应模块的 `title`/`seo_title`。
- **页脚 ICP** 与 **BASE_URL** 见第 3 节，上线前必须处理。

## 8. 生成器速查

```bash
cd _build
python3 build.py                 # 重建全站 + 校验（退出码 0=无 error）
python3 make_pdfs.py             # 重新生成 3 份 PDF（需 chromium）
python3 shoot.py                 # 重新截图（可加参数如 index.html 只截某页）
python3 daily_publish.py --date YYYY-MM-DD [--dry-run]
```

`build.py` 会把页数、错误、缺失配对、过长标题、缺失 pid 写入 `_build/build_report.json`，便于每次改稿后核对。