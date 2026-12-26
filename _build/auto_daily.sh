#!/usr/bin/env bash
# 服务器端每日自动撰稿 + 发布：生成 10 篇 → 重建 → 部署 Cloudflare Pages → 推 GitHub → IndexNow
# 用法：bash auto_daily.sh [YYYY-MM-DD]（默认北京时间今天）；可重复执行，已发布过的日期不会重复生成
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
export PATH="/home/user/.npm-global/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
DATE="${1:-$(TZ=Asia/Shanghai date +%F)}"
LOG="$HERE/logs/daily.log"; mkdir -p "$HERE/logs"
{
  echo "===== $(TZ=Asia/Shanghai date '+%F %T') auto_daily 开始 ($DATE) ====="
  python3 "$HERE/daily_gen.py" --date "$DATE" || { echo "撰稿失败"; exit 1; }
  bash "$HERE/daily_run.sh" "$DATE"
  echo "===== $(TZ=Asia/Shanghai date '+%F %T') auto_daily 结束 ====="
} >> "$LOG" 2>&1
