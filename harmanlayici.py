import requests
from bs4 import BeautifulSoup
import json

class HaberSistemi:
    def __init__(self, hedef_url):
        self.url = hedef_url
        self.headers = {"User-Agent": "Hacettepe-Bot/1.0 (Education Project)"}

    def harmanla(self, ust_veri_seti):
        try:
            response = requests.get(self.url, headers=self.headers, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Gazete Hacettepe haber blokları 'article' etiketidir
            makaleler = soup.find_all('article')
            sonuc_listesi = []

            for makale in makaleler:
                veri = {}
                for anahtar, selector in ust_veri_seti.items():
                    element = makale.select_one(selector)
                    if element:
                        if anahtar == "link":
                            veri[anahtar] = element.get('href')
                        elif anahtar == "gorsel":
                            veri[anahtar] = element.get('src') or element.get('data-src')
                        else:
                            veri[anahtar] = element.get_text(strip=True)
                    else:
                        veri[anahtar] = None
                
                if veri.get("baslik"):
                    sonuc_listesi.append(veri)
            
            return sonuc_listesi
        except Exception as e:
            return {"hata": str(e)}

    def json_kaydet(self, veri, dosya_adi="cikti.json"):
        with open(dosya_adi, "w", encoding="utf-8") as f:
            json.dump(veri, f, ensure_ascii=False, indent=4)
        print(f">>> Veri '{dosya_adi}' olarak kaydedildi.")