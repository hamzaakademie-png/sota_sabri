import os
from PIL import Image

# 1. Klasör yollarını tam kontrol et
input_folder = 'img' 
output_folder = 'img_webp'

# Giriş klasörü var mı?
if not os.path.exists(input_folder):
    print(f"❌ HATA: '{input_folder}' klasörü bulunamadı! Lütfen script ile aynı yerde olduğundan emin ol.")
else:
    # Çıkış klasörünü oluştur
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"✅ '{output_folder}' klasörü oluşturuldu.")

    print("🚀 İşlem başlıyor...")
    files = [f for f in os.listdir(input_folder) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    
    if not files:
        print("❌ HATA: Klasörün içinde resim dosyası bulunamadı.")

    for filename in files:
        try:
            img_path = os.path.join(input_folder, filename)
            with Image.open(img_path) as img:
                # Web için ideal boyut (isteğe bağlı)
                img.thumbnail((1200, 1200)) 
                
                clean_name = os.path.splitext(filename)[0]
                img.save(os.path.join(output_folder, f"{clean_name}.webp"), "WEBP", quality=80)
                print(f"✔ Dönüştürüldü: {filename}")
        except Exception as e:
            print(f"❌ {filename} dönüştürülürken hata: {e}")

    print("\n🏁 İŞLEM TAMAMLANDI!")