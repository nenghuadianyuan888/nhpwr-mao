#!/usr/bin/env bash
# 每日自动发布：拉取队列文章 -> 重建全站 -> 部署 Cloudflare Pages -> 提交回 GitHub
# 队列：_build/queue/<北京时间日期>.json（10 篇/天）；无队列则安全退出，不产生提交
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$(dirname "$HERE")"
cd "$ROOT"
export PATH="/home/user/.npm-global/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
DATE="${1:-$(TZ=Asia/Shanghai date +%F)}"
[ -z "${INDEXNOW_KEY:-}" ] && [ -f "$HOME/.config/nhpwr/indexnow_mao.key" ] && INDEXNOW_KEY="$(cat "$HOME/.config/nhpwr/indexnow_mao.key")"
git fetch -q origin main && git merge -q --ff-only origin/main || true
OUT="$(python3 _build/daily_publish.py --date "$DATE" 2>&1)"; echo "$OUT"
URLS="$(printf '%s\n' "$OUT" | grep '^PUBLISHED=' | head -1 | cut -d= -f2-)"
if [ -z "$URLS" ]; then echo "[daily] 今日无新文章，结束"; exit 0; fi
# IndexNow 即时推送（密钥文件位于站点根 <key>.txt）
if [ -n "${INDEXNOW_KEY:-}" ]; then export INDEXNOW_KEY SITE_HOST="mao.nhpwr.com" BASE_URL="https://mao.nhpwr.com"; python3 - "$URLS" <<'PY' || true
import os,sys,json,urllib.request
urls=sys.argv[1].split()
key=os.environ['INDEXNOW_KEY']; host='mao.nhpwr.com'
data=json.dumps({'host':host,'key':key,'keyLocation':f'https://{host}/{key}.txt','urlList':urls}).encode()
req=urllib.request.Request('https://api.indexnow.org/indexnow',data=data,headers={'Content-Type':'application/json; charset=utf-8'})
try:
    print('[indexnow]', urllib.request.urlopen(req,timeout=20).status)
except Exception as e: print('[indexnow] failed', e)
PY
fi
bash _build/cloud_deploy.sh
git add -A && git commit -q -m "content: daily publish $DATE" && git push -q origin main && echo "[daily] pushed to GitHub"
