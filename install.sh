#!/data/data/com.termux/files/usr/bin/bash
set -e

echo "🔧 Installing kikitzy_tools..."
sleep 1

# Update & install dependency
pkg update -y
pkg install -y python git nano curl

# Akses storage
termux-setup-storage

BASE="$HOME/tools"
BIN="$PREFIX/bin"

# Buat folder tools
mkdir -p "$BASE"

echo "📥 Downloading files..."

curl -fsSL https://raw.githubusercontent.com/greelynn9-cpu/kikitzy_tools/main/akun_tools.py -o "$BASE/akun_tools.py"
curl -fsSL https://raw.githubusercontent.com/greelynn9-cpu/kikitzy_tools/main/users.json -o "$BASE/users.json"
curl -fsSL https://raw.githubusercontent.com/greelynn9-cpu/kikitzy_tools/main/empas_stock.json -o "$BASE/empas_stock.json"

chmod +x "$BASE/akun_tools.py"
ln -sf "$BASE/akun_tools.py" "$BIN/tools_cek"

echo ""
echo "✅ INSTALL SELESAI"
echo "▶ Jalankan tools dengan perintah:"
echo ""
echo "tools_cek"
echo ""
