import time

def hitung_jeda_spesifik(kategori, urutan):
    # 1. RUMUS JEDA BUDAYA
    if kategori == "Budaya":
        return (urutan // 2) + 2 if urutan % 2 != 0 else urutan // 2

    # 2. RUMUS JEDA ARTIS
    elif kategori == "Artis":
        blok = (urutan - 1) // 5
        posisi = (urutan - 1) % 5
        deret_dasar = [5, 1, 4, 2, 3]
        return deret_dasar[posisi] + (blok * 5)

    # 3. RUMUS JEDA POLITIK
    elif kategori == "Politik":
        u = ((urutan - 1) % 10) + 1
        return 11 - ((u + 1) // 2) if u % 2 != 0 else u // 2

    # 4. RUMUS JEDA EKONOMI
    elif kategori == "Ekonomi":
        u = ((urutan - 1) % 20) + 1
        pola_manual = [20, 1, 19, 2, 18, 3, 17, 3, 17, 4]
        if u <= len(pola_manual):
            return pola_manual[u - 1]
        else:
            return 21 - ((u + 1) // 2) if u % 2 != 0 else u // 2
                
    # 5. RUMUS JEDA YOUTUBE SHORTS
    elif kategori == "YouTube Shorts":
        u = ((urutan - 1) % 30) + 1
        return 31 - ((u + 1) // 2) if u % 2 != 0 else u // 2
                    
    return 5


def dapatkan_link_afiliasi(topik_konten):
    """
    LOGIKA AFILIASI: Robot mendeteksi kata kunci dari konten viral, 
    lalu mencocokkannya dengan produk komisi tinggi di Marketplace Anda (Shopee/Tokopedia/TikTok Shop).
    """
    # Simulasi database produk afiliasi Anda di Supabase
    database_afiliasi = {
        "baju": "https://shope.ee",
        "makeup": "https://tokopedia.link",
        "gadget": "https://tiktok.com",
        "umum": "https://shope.ee"
    }
    
    # Analisis kata kunci secara sederhana
    topik_lowercase = topik_konten.lower()
    
    if "dance" in topik_lowercase or "artis" in topik_lowercase:
        return database_afiliasi["makeup"]  # Target penonton shorts artis biasanya suka skincare/makeup
    elif "hp" in topik_lowercase or "teknologi" in topik_lowercase:
        return database_afiliasi["gadget"]
    elif "style" in topik_lowercase or "outfit" in topik_lowercase:
        return database_afiliasi["baju"]
    else:
        return database_afiliasi["umum"]  # Link sapu jagat jika tidak ada kata kunci khusus


# --- SIMULASI ROBOT MENGHASILKAN DUIT KOMISI ---
print("🤖 ROBOT AFILIASI & KONTEN OTOMATIS AKTIF...\n")

# Contoh konten viral terbaru hasil pindaian robot
konten_trending = "Yeonjun - Ice Cream MV Dance Challenge TikTok"
kategori_sekarang = "YouTube Shorts"
postingan_ke = 1

# 1. Robot mencari link komisi yang paling cocok dengan isi video
link_komisi_anda = dapatkan_link_afiliasi(konten_trending)

# 2. Robot menghitung jeda postingan agar aman dari banned
menit_jeda = hitung_jeda_spesifik(kategori_sekarang, postingan_ke)

# 3. Hasil akhir yang siap di-upload ke internet
print(f"🎬 KONTEN READY : {konten_trending}")
print(f"🔗 LINK AFILIASI DITEMPEL: {link_komisi_anda}")
print(f"📝 CAPTION OTOMATIS: 'Gak mau ketinggalan tren? Cek produk yang dipakai di video ini di sini ya: {link_komisi_anda} #shorts'")
print(f"💤 STATUS: Sukses upload. Robot tidur {menit_jeda} menit sesuai rumus.")
