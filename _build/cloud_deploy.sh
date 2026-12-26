#!/usr/bin/env bash
# 将站点发布目录(dist)部署到 Cloudflare Pages 项目 nhpwr-mao（生产域名 https://mao.nhpwr.com）
# 凭证从本机外部文件读取，不入库；可用环境变量 CF_TOKEN_FILE 覆盖路径
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$(dirname "$HERE")"
TOKEN_FILE="${CF_TOKEN_FILE:-/home/user/Doubao/chats/38460144742976002/sitefarm/state/cf.json}"
export CLOUDFLARE_API_TOKEN="$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['api_token'])" "$TOKEN_FILE")"
export CLOUDFLARE_ACCOUNT_ID="${CLOUDFLARE_ACCOUNT_ID:-d0284d94dab8bb25b26cfccd47a91c6f}"
export PATH="/home/user/.npm-global/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
WRANGLER="$(command -v wrangler || echo /home/user/.npm-global/bin/wrangler)"
cd "$ROOT"
rm -rf dist && mkdir -p dist
rsync -a --exclude='.git' --exclude='dist' --exclude='_build' --exclude='.github' --exclude='.gitignore' --exclude='CNAME' --exclude='README.md' --exclude='.wrangler' ./ dist/
echo "[deploy] staged $(find dist -type f | wc -l) files"
"$WRANGLER" pages deploy dist --project-name nhpwr-mao --branch main --commit-dirty=true 2>&1 | grep -E "Success|Deployment complete|ERROR|error" || true
