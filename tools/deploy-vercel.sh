#!/usr/bin/env bash
# Deploy the site/ folder to Vercel as a static site (no build step).
#
#   VERCEL_TOKEN=xxx bash tools/deploy-vercel.sh [project-name]
#
# Requires: curl, python3 (macOS has both). No node/npm needed.
# The token is used only against api.vercel.com and is never written to the site or to git.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SITE="$ROOT/site"
NAME="${1:-instax-parallel}"
: "${VERCEL_TOKEN:?Set VERCEL_TOKEN first}"

[ -f "$SITE/index.html" ] || { echo "missing $SITE/index.html" >&2; exit 1; }

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
cp -R "$SITE/." "$TMP/"
cd "$TMP"

echo "== uploading files =="
FILES_JSON=""
while IFS= read -r f; do
  sha=$(python3 -c 'import hashlib,base64,sys;d=open(sys.argv[1],"rb").read();print(base64.urlsafe_b64encode(hashlib.sha256(d).digest()).decode().rstrip("="))' "$f")
  size=$(wc -c < "$f" | tr -d ' ')
  curl -sS -X POST "https://api.vercel.com/v13/files/$sha" \
    -H "Authorization: Bearer $VERCEL_TOKEN" \
    -H "Content-Type: application/octet-stream" \
    --data-binary "@$f" -o /dev/null
  echo "   $f  ($size bytes)"
  FILES_JSON="${FILES_JSON}${FILES_JSON:+,}{\"file\":\"$f\",\"size\":$size,\"sha\":\"$sha\"}"
done < <(find . -type f | sed 's|^\./||' | sort)

echo "== creating deployment =="
curl -sS -X POST "https://api.vercel.com/v13/deployments" \
  -H "Authorization: Bearer $VERCEL_TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"$NAME\",\"target\":\"production\",\"files\":[${FILES_JSON}],\"projectSettings\":{\"framework\":null,\"outputDirectory\":null,\"cleanUrls\":true}}" \
  > /tmp/vercel-deploy.json

python3 - <<'PY'
import json
d = json.load(open('/tmp/vercel-deploy.json'))
if 'error' in d:
    print("ERROR:", json.dumps(d.get('error'))[:600]); raise SystemExit(1)
print("URL   :", "https://" + (d.get("url") or "?"))
print("STATE :", d.get("readyState") or d.get("state"))
PY
