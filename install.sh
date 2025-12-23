#!/data/data/com.termux/files/usr/bin/bash

echo "🔧 Installing kikitzy_tools..."
sleep 1

pkg update -y
pkg install -y python git nano curl

# storage OPTIONAL, tidak boleh menghentikan script
termux-setup-storage >/dev/null 2>&1 || true

BASE="$HOME/tools"
BIN="$PREFIX/bin"

mkdir -p "$BASE"

echo "📥 Downloading files..."

curl -fsSL https://raw.githubusercontent.com/greelynn9-cpu/kikitzy_tools/main/akun_tools.py -o "$BASE/akun_tools.py"
curl -fsSL https://raw.githubusercontent.com/greelynn9-cpu/kikitzy_tools/main/users.json -o "$BASE/users.json"
curl -fsSL https://raw.githubusercontent.com/greelynn9-cpu/kikitzy_tools/main/empas_stock.json -o "$BASE/empas_stock.json"

chmod +x "$BASE/akun_tools.py"

# paksa buat command
rm -f "$BIN/tools_cek"
ln -s "$BASE/akun_tools.py" "$BIN/tools_cek"

echo ""
echo "✅ INSTALL SELESAI"
echo "👉 TUTUP Termux, buka lagi"
echo "👉 lalu ketik: tools_cek"
echo ""
