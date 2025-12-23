#!/data/data/com.termux/files/usr/bin/bash
set -e

echo "🔧 Installing kikitzy_tools..."
sleep 1

pkg update -y
pkg install -y python git nano curl
termux-setup-storage

BASE="$HOME/tools"
BIN="$PREFIX/bin"

mkdir -p "$BASE"

curl -fsSL https://raw.githubusercontent.com/greelynn9-cpu/kikitzy_tools/main/akun_tools.py -o "$BASE/akun_tools.py"
curl -fsSL https://raw.githubusercontent.com/greelynn9-cpu/kikitzy_tools/main/users.json -o "$BASE/users.json"
curl -fsSL https://raw.githubusercontent.com/greelynn9-cpu/kikitzy_tools/main/empas_stock.json -o "$BASE/empas_stock.json"

chmod +x "$BASE/akun_tools.py"
ln -sf "$BASE/akun_tools.py" "$BIN/tools_cek"

echo "✅ INSTALL SELESAI"
echo "Jalankan dengan: tools_cek"
