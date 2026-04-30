import time

print("=== Brute Force Login Simulator ===\n")

# Already set password (you define it here)
correct_username = "admin"
correct_password = "admin123"   # 🔥 Change this to test

def login(username, password):
    return username == correct_username and password == correct_password

# Wordlist
password_list = ["1234", "admin", "password", "admin123", "secure@123", "letmein"]

username = "admin"

print("🔍 Starting brute force attack...\n")

for pwd in password_list:
    print(f"Trying: {pwd}")
    time.sleep(1)

    if login(username, pwd):
        print(f"\n✅ Password found: {pwd}")
        break
else:
    print("\n❌ Password not found in wordlist")