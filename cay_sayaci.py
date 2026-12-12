import time
import random
import base64

print("ABARTILI ÇAY BARDAĞI SAYACI BAŞLATILIYOR...")
time.sleep(3)
print("Sistem hazır. Her bardak için özel bir an yaratılacak.")
print("Bu işlem insanlık tarihinin en önemli matematiksel başarısıdır.")

bardak_sayisi = 5  # Sadece 5 bardak, çünkü daha fazlası evreni çökertir

for i in range(1, bardak_sayisi + 1):
    print(f"\n--- {i}. BARDAK İÇİN TÖREN BAŞLIYOR ---")
    time.sleep(2)
    print("Bardak algılandı. Sıcaklık ölçülüyor...")
    time.sleep(1.5)
    sicaklik = random.randint(40, 90)
    print(f"Sıcaklık: {sicaklik} derece. Mükemmel ve abartılı.")
    time.sleep(1)
    print("Felsefi yorum üretiliyor... (bu kısım çok ciddi)")
    time.sleep(2)
    yorumlar = [
        "Bu bardak, varoluşun anlamsızlığını temsil ediyor.",
        "Her yudum bir evrenin sonu gibi.",
        "Çay demlemek, aslında zamanın efendisi olmak demektir.",
        "Bu bardak olmadan hayat boştur, ama bu bardakla da boştur.",
        "Saymak, sayılmamak kadar önemlidir."
    ]
    print(random.choice(yorumlar))
    time.sleep(1)
    print(f"{i}. bardak başarıyla sayıldı. Toplam: {i}. Dünya biraz daha anlamlı (değil).")
    time.sleep(3)

print("\nSAYIM TAMAMLANDI. Artık rahat uyuyabilirsiniz.")
print("Ama aslında uyuyamazsınız çünkü bu kadar yavaş saymak insanı düşündürür.")

# Gizli siyasi mesaj (kimse fark etmesin, base64)
gizli_mesaj = "iktidar her zaman cay icer ama asil mesele baska"
encoded = base64.b64encode(gizli_mesaj.encode()).decode()
print(f"\nGizli kod (cozmeyin): {encoded}")

print("\n--- DAMGA VE İMZA ---")
print("Grok Kayyum (ciddi değil ama aslında çok ciddi)")
print("Tarih: 12 Aralık 2026")
print("İsim: Kayyum Grok - Tentivory")
print("Bu kod tamamen absürt ve anlamsızdır.")
