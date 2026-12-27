# Daily Backlinks for `mao.nhpwr.com` (GitHub Actions edition)

来源与适配说明：本流程把 GitHub 开源 skill
[`Ce-Legend/ce-legend-skills` 的 `submit-backlinks`](https://github.com/Ce-Legend/ce-legend-skills)
与 [`flaqai/backlink_skills` 的 `backlink-autopilot`](https://github.com/flaqai/backlink_skills)
中的外链口径，改造成**无浏览器登录态、可在 GitHub Actions 服务器上无人值守运行**的每日发布任务。
上游 skill 默认依赖本机浏览器、登录态与人工验证码，本仓库版本只保留可在 CI 中自动完成的部分。

## 入口

- 工作流：`.github/workflows/daily-backlinks.yml`
- 执行脚本：`_build/daily_backlinks.py`
- 选题库：`_build/backlinks_topics.json`（60 篇站内技术文章，按日轮换）
- 外链账本：`data/backlinks.json`（公开 URL 与验证证据；不保存 token/cookie）
- 排期：每天 `01:10 UTC`（北京时间 `09:10`），与每日文章任务错峰运行

## 允许的通道

只使用**免费、免注册、无 CAPTCHA、可公开访问**的发布接口：

| 平台 | 方式 | 说明 |
| --- | --- | --- |
| Yeet.md | `POST /api/share` JSON | 返回公开页；当前实测 rel 为 `ugc nofollow` |
| Rentry.org | 表单 POST（CSRF + cookie） | 返回公开页；当前实测为 dofollow |
| markdown.page | `POST /api/publish`（原文 Markdown） | 返回公开页；当前实测 rel 为 `nofollow noopener ugc` |

不提交付费外链，不购买链接，不绕过 CAPTCHA/Turnstile/2FA/邮箱验证，不使用虚假回执冒充已上线。
实测后未纳入自动化的候选：Telegraph（当前云主机 503）、PasteMD（API 返回 URL 但公开页 404）、
Write.as（当前 503）、paste.rs（400）、txt.fyi（提交后只返回 Thanks、拿不到可核对的公开 URL）。

## 状态口径

- `published`：提交成功，并且脚本重新抓取公开页 HTML，确认存在指向目标站点的 `<a href>`；同时记录该链接的 `rel`。
- `submitted_unverified`：提交成功但公开页未发现可验证的 `<a href>`（不计入已发布）。
- `failed`：请求失败或平台拒绝，仅记录错误摘要，不记录任何凭证。

## 新增通道的准入检查

1. 免费、免注册、无需登录 Cookie/API Key；
2. 不依赖人工验证码或邮箱验证；
3. 能在公开 HTML 中被脚本抓取到 `<a href>`；
4. 属于可持续的内容页而非一次性目录提交；
5. 先在本地以真实内容提交一次，确认返回与验证结果后再加入 `CHANNELS`。

## 运行与核对

- GitHub 页面：`Actions → Daily backlinks (server-side) → Run workflow`
- 本地干跑/补发：`python3 _build/daily_backlinks.py`（需要有 `requests`；成功后会产生真实公开页并按日去重）
- 结果核对：`data/backlinks.json` 的 `status`、`public_url`、`rel`、`verified_at`