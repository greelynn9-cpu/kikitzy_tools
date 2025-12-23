#!/usr/bin/env python3
import json, os, getpass, subprocess, re
from datetime import date

# ================= CONFIG =================
BASE_DIR = os.path.expanduser("~/tools")
USERS_DB = os.path.join(BASE_DIR, "users.json")
EMPAS_DB = os.path.join(BASE_DIR, "empas_stock.json")
DOWNLOADS = os.path.expanduser("~/storage/downloads")

CEK_SKIN_CMD = "cek_skin_kikitzy"
BALANCE_COST = 1
EMPAS_DAILY_LIMIT = 100
# =========================================


# ---------- FILE HELPERS ----------
def ensure_file(path, default):
    if not os.path.exists(path):
        with open(path, "w") as f:
            json.dump(default, f, indent=2)

def load_json(path, default):
    ensure_file(path, default)
    with open(path) as f:
        return json.load(f)

def save_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

def load_users():
    return load_json(USERS_DB, {})

def save_users(d):
    save_json(USERS_DB, d)

def load_empas():
    return load_json(EMPAS_DB, {"stock": []})

def save_empas(d):
    save_json(EMPAS_DB, d)


# ---------- LOGIN ----------
def login():
    users = load_users()
    print("\n=== LOGIN ===")
    u = input("Username: ").strip()
    p = getpass.getpass("Password: ")
    if u in users and users[u]["password"] == p:
        return u, users[u]
    print("❌ Login gagal")
    return None, None


# ---------- COMMON ----------
def is_admin(user):
    return user.get("role") == "admin"

def charge_if_user(users, username):
    if not is_admin(users[username]):
        if users[username]["balance"] <= 0:
            print("❌ Balance habis")
            return False
        users[username]["balance"] -= BALANCE_COST
        save_users(users)
    return True

def run_cek_skin():
    subprocess.run([CEK_SKIN_CMD])

def reset_empas_counter(user):
    today = date.today().isoformat()
    if user.get("empas_date") != today:
        user["empas_date"] = today
        user["empas_today"] = 0


# ---------- clean (EMAIL:PW) ----------
def clean_email_pw(username):
    users = load_users()
    if not charge_if_user(users, username):
        return

    fname = input("Masukkan nama file txt: ").strip()
    src = os.path.join(DOWNLOADS, fname)
    if not os.path.isfile(src):
        print("❌ File tidak ditemukan")
        return

    results = []
    with open(src, errors="ignore") as f:
        for line in f:
            m = re.search(r'([\w\.-]+@[\w\.-]+)\s*[:|]\s*([^\s=>]+)', line)
            if m:
                results.append(f"{m.group(1)}:{m.group(2)}")

    uniq = list(dict.fromkeys(results))
    if not uniq:
        print("❌ Tidak ditemukan email:password")
        return

    out = os.path.join(DOWNLOADS, "only_email_pass.txt")
    with open(out, "w") as f:
        for x in uniq:
            f.write(x + "\n")

    print("\n✅ SELESAI")
    print(f"📦 Total diambil : {len(uniq)}")
    print(f"💾 Output        : only_email_pass.txt")


# ---------- CLEAN EMAIL / PASSWORD ----------
def clean_tools(username):
    users = load_users()
    if not charge_if_user(users, username):
        return

    print("\nCLEAN TOOLS ===")
    print("1. Clean PASSWORD (ambil email)")
    print("2. Clean EMAIL (ambil password)")
    mode = input("Pilih mode (1/2): ").strip()
    if mode not in ("1", "2"):
        print("❌ Mode tidak valid")
        return

    fname = input("Masukkan nama file txt: ").strip()
    src = os.path.join(DOWNLOADS, fname)
    if not os.path.isfile(src):
        print("❌ File tidak ditemukan")
        return

    try:
        limit = int(input("Ambil berapa hasil? (0 = semua): "))
    except:
        print("❌ Input harus angka")
        return

    results = set()
    with open(src, errors="ignore") as f:
        for line in f:
            parts = re.split(r"[:|\s]+", line.strip())
            if len(parts) >= 2 and "@" in parts[0]:
                results.add(parts[0] if mode == "1" else parts[1])

    data = list(results) if limit == 0 else list(results)[:limit]
    out = fname.replace(".txt", "_email.txt" if mode == "1" else "_password.txt")
    outp = os.path.join(DOWNLOADS, out)
    with open(outp, "w") as f:
        for x in data:
            f.write(x + "\n")

    print("\n✅ SELESAI")
    print(f"🧹 Total unik : {len(results)}")
    print(f"✂️ Diambil    : {len(data)}")
    print(f"💾 Output     : {out}")


# ---------- CREATE EMPAS ----------
def create_empas(username):
    users = load_users()
    empas = load_empas()
    user = users[username]

    reset_empas_counter(user)

    if not is_admin(user):
        if user["balance"] <= 0:
            print("❌ Balance habis")
            return
        if user["empas_today"] >= EMPAS_DAILY_LIMIT:
            print("❌ Limit 100 EMPAS/hari tercapai")
            return

    try:
        req = int(input("Ambil berapa EMPAS?: "))
    except:
        print("❌ Input harus angka")
        return

    stock = empas.get("stock", [])
    if len(stock) < req:
        print(f"❌ Stok EMPAS tidak cukup (tersisa {len(stock)})")
        return

    taken = stock[:req]
    empas["stock"] = stock[req:]
    save_empas(empas)

    out = os.path.join(DOWNLOADS, "empas_output.txt")
    with open(out, "a") as f:
        for x in taken:
            f.write(x + "\n")

    if not is_admin(user):
        user["empas_today"] += len(taken)
        user["balance"] -= BALANCE_COST
        users[username] = user
        save_users(users)

    print("\n✅ CREATE EMPAS SELESAI")
    print(f"📦 Diambil : {len(taken)}")
    print(f"📉 Sisa stok: {len(empas['stock'])}")
    print(f"💾 Output  : empas_output.txt")


# ---------- MENUS ----------
def admin_menu(username):
    while True:
        print("\n=== ADMIN MENU ===")
        print("1. Cek Skin")
        print("2. clean (EMAIL:PW)")
        print("3. Clean Email / Password")
        print("4. Create EMPAS")
        print("5. Create Akun User")
        print("6. Transfer Balance ke User")
        print("0. Logout")
        c = input("> ")

        if c == "1":
            run_cek_skin()
        elif c == "2":
            clean_email_pw(username)
        elif c == "3":
            clean_tools(username)
        elif c == "4":
            create_empas(username)
        elif c == "5":
            users = load_users()
            u = input("Username baru: ")
            p = getpass.getpass("Password: ")
            users[u] = {
                "password": p,
                "role": "user",
                "balance": 0,
                "empas_today": 0,
                "empas_date": ""
            }
            save_users(users)
            print("✅ User dibuat")
        elif c == "6":
            users = load_users()
            u = input("User tujuan: ")
            amt = int(input("Jumlah: "))
            users[u]["balance"] += amt
            save_users(users)
            print("✅ Balance terkirim")
        elif c == "0":
            break


def user_menu(username):
    while True:
        users = load_users()
        user = users[username]
        reset_empas_counter(user)
        save_users(users)

        print(f"\nBalance: {user['balance']}")
        print("1. Cek Skin")
        print("2. clean (EMAIL:PW)")
        print("3. Clean Email / Password")
        print("4. Create EMPAS")
        print("0. Logout")
        c = input("> ")

        if c == "1":
            if not charge_if_user(users, username):
                continue
            run_cek_skin()
        elif c == "2":
            clean_email_pw(username)
        elif c == "3":
            clean_tools(username)
        elif c == "4":
            create_empas(username)
        elif c == "0":
            break


# ---------- MAIN ----------
def main():
    u, data = login()
    if not u:
        return
    if data["role"] == "admin":
        admin_menu(u)
    else:
        user_menu(u)

if __name__ == "__main__":
    main()
