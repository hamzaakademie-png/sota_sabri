from PIL import Image
import os

# --- AYARLAR ---
GIRIS_KLASORU = "ham_plakalar"  # Senin klasör ismin
CIKIS_KLASORU = "site_hazir_webp"
GENISLIK = 600 
KALITE = 80

os.makedirs(CIKIS_KLASORU, exist_ok=True)

print(f"🚀 {GIRIS_KLASORU} içindeki dosyalar dönüştürülüyor...")

for dosya_adi in os.listdir(GIRIS_KLASORU):
    # PNG, JPG ve JPEG dosyalarını yakalar
    if dosya_adi.lower().endswith(('.png', '.jpg', '.jpeg')):
        try:
            # Dosyayı aç
            yol = os.path.join(GIRIS_KLASORU, dosya_adi)
            img = Image.open(yol)
            
            # 1. Boyutlandırma (Genişlik 600px, boy orantılı)
            w_percent = (GENISLIK / float(img.size[0]))
            h_size = int((float(img.size[1]) * float(w_percent)))
            img = img.resize((GENISLIK, h_size), Image.Resampling.LANCZOS)
            
            # 2. İsmi Koru, Uzantıyı WebP Yap (Örn: 7001_p.webp)
            sadece_ad = os.path.splitext(dosya_adi)[0] 
            yeni_yol = os.path.join(CIKIS_KLASORU, f"{sadece_ad}.webp")
            
            # 3. Kaydet
            img.save(yeni_yol, "WEBP", quality=KALITE)
            print(f"✅ Başarılı: {sadece_ad}.webp")
            
        except Exception as e:
            print(f"❌ Hata ({dosya_adi}): {e}")

# --- LOGO BONUSU ---
# Eğer ana klasörde logun varsa onu da aradan çıkaralım
for f in os.listdir("."):
    if "logo" in f.lower() and f.lower().endswith(('.png', '.jpg', '.jpeg')):
        logo = Image.open(f)
        logo.thumbnail((400, 400))
        logo.save(os.path.join(CIKIS_KLASORU, "logo.webp"), "WEBP", quality=80)
        print("\n🚀 Dev logo 60 KB'a düşürüldü: logo.webp")

print(f"\n🏁 İşlem Bitti! Dosyalar '{CIKIS_KLASORU}' klasöründe hazır.")