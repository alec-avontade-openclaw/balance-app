#!/bin/bash
# Balance App Launcher
# Growth & Study - Chinese + Spanish + JW.org daily text

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP_DIR="$(dirname "$SCRIPT_DIR")"
PORT=8081

echo "🦞 BALANCE APP LAUNCHER"
echo "===================="
echo ""
echo "Languages: 🇨🇳 Chinese (98 phrases) + 🇪🇸 Spanish (50 phrases)"
echo "Spiritual: 🕊️ JW.org daily text (Isaiah 58-59)"
echo ""

# Kill any existing balance app
fuser -k "${PORT}/tcp" 2>/dev/null

cd "$APP_DIR"
python3 "$APP_DIR/chinese_app.py"
