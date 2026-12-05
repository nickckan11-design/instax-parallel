#!/usr/bin/env bash
# HackBiz 2026 — 開機一條龍。到場坐低先做呢一步。
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PATH="$HOME/.local/bin:$HOME/.opencode/bin:$PATH"

echo "== 1/5 檢查關鍵服務"
if ! browse status --json 2>/dev/null | grep -q '"connected":true'; then
  echo "browse 未連接 → 開 relay"
  (browse serve >/tmp/hackbiz-browse.log 2>&1 &)
  sleep 2
fi
browse status 2>/dev/null | grep -E "Extension|Browser" || echo "   (browse 未連接，稍後用 'browse install' 重新配對)"

echo "== 2/5 檢查模型"
opencode auth list 2>/dev/null | grep -qi minimax && echo "   MiniMax 憑證 OK" || echo "   [!] 冇 MiniMax 憑證，執行：opencode auth login"

echo "== 3/5 起網站伺服器"
bash "$HERE/serve.sh" --no-open

echo "== 4/5 防止電腦瞓（4 小時）"
if ! pgrep -q caffeinate; then
  (caffeinate -dimsu -t 30000 >/dev/null 2>&1 &)
  echo "   已鎖住電腦唔會瞓（到 ~5 點）"
fi

echo "== 5/5 開瀏覽器"
open "http://localhost:4173/" 2>/dev/null || true

cat <<'EOF'

  已就緒。開場白（用嚟叫 agent 做事）：

  「讀 CHALLENGE.md，照住做 site/」                → 砌網站
  「將 site 入面啲 [placeholder] 換成真內容」        → 填內容
  「幫我寫 4 分鐘 pitch 講稿」                    → 講稿
  「截圖做 evidence」                              → 實證圖
  「check 吓啲數據係咪真」                        → 查證

  隨時可睇：cat RUNBOOK.md | cat TEAM.md | cat PROMPTS.md
EOF
