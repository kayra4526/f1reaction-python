import customtkinter as ctk
import random
import time

# Arayüz Ayarları
ctk.set_appearance_mode("dark")
app = ctk.CTk()
app.title("F1 Start - Refleks Testi")
app.geometry("500x400")

baslangic_zamani = 0
durum = "bekliyor" # Durumlar: bekliyor, kirmizi, yesil

def butona_basildi():
    global baslangic_zamani, durum
    
    if durum == "bekliyor":
        # Testi başlat: 5 Kırmızı ışık yanar
        durum = "kirmizi"
        ana_buton.configure(
            text="🔴 🔴 🔴 🔴 🔴\n\n5 KIRMIZI IŞIK YANDI\nSÖNMESİNİ BEKLE...", 
            fg_color="#c0392b", 
            hover_color="#c0392b"
        )
        
        # 2 ile 5 saniye arasında rastgele bir bekleme süresi
        rastgele_sure = random.randint(2000, 5000)
        app.after(rastgele_sure, isiklari_sondur)
        
    elif durum == "kirmizi":
        # Işıklar sönmeden gaza basıldı (False Start / Erken Kalkış)
        durum = "bekliyor"
        ana_buton.configure(
            text="⚠️ KURAL İHLALİ (FALSE START) ⚠️\n\nIşıklar sönmeden hareket ettin!\n\nTekrar denemek için tıkla.", 
            fg_color="#f39c12", 
            hover_color="#e67e22"
        )
        
    elif durum == "yesil":
        # Doğru zamanda basıldı, tepki süresini hesapla
        tepki_suresi = (time.time() - baslangic_zamani) * 1000
        durum = "bekliyor"
        
        # Dereceye göre pilot seviyesi belirleme
        if tepki_suresi < 200:
            yorum = "🏆 ŞAMPİYON REFLEKSİ!\n(Griddeki en iyi kalkış)"
        elif tepki_suresi < 300:
            yorum = "🏎️ Podyuma Çıkarır.\n(Çok iyi reaksiyon)"
        elif tepki_suresi < 400:
            yorum = "🏁 Ortalama Bir Start.\n(Puan barajındasın)"
        else:
            yorum = "🐢 Motor mu Boğuldu?\n(Çok yavaş kaldın)"
            
        ana_buton.configure(
            text=f"{yorum}\n\n⏱️ Reaksiyon Süren: {tepki_suresi:.0f} ms\n\nYeni tur için tıkla.", 
            fg_color="#8e44ad", 
            hover_color="#9b59b6"
        )

def isiklari_sondur():
    global baslangic_zamani, durum
    # Eğer erken basılmadıysa ışıklar söner ve yarış başlar
    if durum == "kirmizi":
        durum = "yesil"
        baslangic_zamani = time.time() # Kronometreyi başlat
        ana_buton.configure(
            text="🟢 IŞIKLAR SÖNDÜ VE YARIŞ BAŞLADI! 🟢\n\nŞİMDİ BAS!!!", 
            fg_color="#27ae60", 
            hover_color="#2ecc71"
        )

# Ekrana tam oturan dev buton
ana_buton = ctk.CTkButton(
    app, 
    text="🏎️ F1 REAKSİYON TESTİ 🏎️\n\nGrid'e yerleşmek için tıkla!", 
    font=("Arial", 22, "bold"), 
    command=butona_basildi, 
    width=460, 
    height=360, 
    corner_radius=20
)
ana_buton.pack(padx=20, pady=20)

app.mainloop()