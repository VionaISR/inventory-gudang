import requests
import smtplib
from email.mime.text import MIMEText
import time

# Konfigurasi email
EMAIL_PENGIRIM = "vionaindahray23@gmail.com"
EMAIL_PENERIMA = "vinraylibra23@gmail.com"
PASSWORD = "wdoo buno worg elwj"  # App password Gmail, bukan password biasa

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465

# Ambil URL Ngrok dari container ngrok (via service name 'ngrok')
def get_ngrok_url():
    try:
        res = requests.get("http://ngrok:4040/api/tunnels", timeout=10)
        tunnels = res.json().get("tunnels", [])
        for tunnel in tunnels:
            if tunnel["proto"] == "https":
                return tunnel["public_url"]
    except Exception as e:
        print("Gagal ambil URL Ngrok:", e)
        return None

# Kirim email
def kirim_email(url):
    msg = MIMEText(f"URL Ngrok kamu: {url}")
    msg["Subject"] = "URL Ngrok Aktif"
    msg["From"] = EMAIL_PENGIRIM
    msg["To"] = EMAIL_PENERIMA

    try:
        server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)
        server.login(EMAIL_PENGIRIM, PASSWORD)
        server.send_message(msg)
        server.quit()
        print("✅ Email berhasil dikirim ke", EMAIL_PENERIMA)
    except Exception as e:
        print("❌ Gagal kirim email:", e)

# Tunggu ngrok ready
url = None
for i in range(10):
    print(f"Mencoba ambil URL Ngrok (percobaan {i+1})...")
    url = get_ngrok_url()
    if url:
        break
    time.sleep(2)

if url:
    print("✅ URL Ngrok ditemukan:", url)
    kirim_email(url)
else:
    print("❌ URL Ngrok tidak ditemukan setelah 10 percobaan.")
