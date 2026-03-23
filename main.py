from harmanlayici import HaberSistemi

# 1. ADIM: Adres ve Üstveri Setini Tanımla
HEDEF_ADRES = "https://gazete.hacettepe.edu.tr/"

# Senin belirlediğin harmanlama kriterleri (Metadata Set)
UST_VERI_SETI = {
    "baslik": "h3.entry-title a",
    "ozet": "div.entry-content p",
    "tarih": "time.entry-date",
    "gorsel": "img.attachment-post-thumbnail",
    "link": "h3.entry-title a"
}

# 2. ADIM: Sistemi Çalıştır
def baslat():
    servis = HaberSistemi(HEDEF_ADRES)
    print(f"Bağlanılıyor: {HEDEF_ADRES}")
    
    harmanlanmis_haberler = servis.harmanla(UST_VERI_SETI)
    
    # 3. ADIM: JSON Çıktısını Al
    if isinstance(harmanlanmis_haberler, list):
        servis.json_kaydet(harmanlanmis_haberler, "hacettepe_haberler.json")
    else:
        print("Bir hata oluştu:", harmanlanmis_haberler)

if __name__ == "__main__":
    baslat()