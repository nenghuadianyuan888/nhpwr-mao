# 待发文章队列

每天一个文件：`YYYY-MM-DD.json`（10 篇）。由 `.github/workflows/daily-publish.yml` 在北京时间 08:10 读取并发布。

字段：`key`（唯一 slug，字母数字连字符）、`title`、`excerpt`、`cat_key`（selection/process/app/ops）、`body`（HTML 片段，可选 `keywords`、`cover`、`seo_title`、`desc`、`read`、`product`、`related`）。
发布后文章会追加进 `_build/posts_extra.json`，队列文件可保留作台账。
