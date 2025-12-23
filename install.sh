#!/data/data/com.termux/files/usr/bin/bash

echo "🔧 Installing kikitzy_tools..."
sleep 1

pkg update -y
pkg install -y python git nano curl

# storage optional (tidak boleh menghentikan proses)
termux-setup-storage || true

BASE="$HOME/tools"
BIN="$PREFIX/bin"

mkdir -p "$BASE"

echo "📥 Downloading files..."

curl -fsSL https://raw.githubusercontent.com/greelynn9-cpu/kikitzy_tools/main/akun_tools.py -o "$BASE/akun_tools.py"
curl -fsSL https://raw.githubusercontent.com/greelynn9-cpu/kikitzy_tools/main/users.json -o "$BASE/users.json"
curl -fsSL https://raw.githubusercontent.com/greelynn9-cpu/kikitzy_tools/main/empas_stock.json -o "$BASE/empas_stock.json"

chmod +x "$BASE/akun_tools.py"

# PAKSA buat command
rm -f "$BIN/tools_cek"
ln -s "$BASE/akun_tools.py" "$BIN/tools_cek"

echo ""
echo "✅ INSTALL SELESAI"
echo "▶ Tutup Termux, buka lagi"
echo "▶ Lalu ketik: tools_cek"
echo ""
