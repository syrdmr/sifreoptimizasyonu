import tkinter as tk
from tkinter import messagebox
import tkinter.ttk as ttk
import re

# En yaygın kullanılan parolalar listesi
yaygin_parolalar = [
    "123456", "password", "123456789", "12345", "1234", 
    "qwerty", "abc123", "letmein", "welcome", "monkey", "123123"
]

def parola_gucluk_kontrol(parola):
    """
    Girilen parolanın güvenliğini kontrol eder.
    Eğer parola yaygınsa veya minimum özellikleri sağlamıyorsa,
    hata mesajı döner; aksi halde puanca göre güvenlik seviyesi belirlenir.
    Dönüş değerleri: (seviye, puan)z
    """
    puan = 0
    if parola.lower() in yaygin_parolalar:
        hata_mesaji = f"Girdiğiniz '{parola}' parolası çok yaygın ve güvenli değil. Lütfen başka bir parola seçin."
        return (hata_mesaji, 0)
    
    # Minimum uzunluk kontrolü
    if len(parola) >=6:
        puan += 0
    if len(parola)>=8:
        puan+=1
    elif len(parola)<6:
        hata_mesaji="Parolanız 6 karakterden az olmamalıdır."
        return (hata_mesaji, 0)
    
    # Büyük harf kontrolü
    if re.search(r'[A-Z]', parola):
        puan += 1
    # Küçük harf kontrolü
    if re.search(r'[a-z]', parola):
        puan += 1
    # Rakam kontrolü
    if re.search(r'[0-9]', parola):
        puan += 1
    # Özel karakter kontrolü
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', parola):
        puan += 1

    # Puan değerine göre parolanın güvenlik seviyesi
    if puan <= 1:
        seviye = "Çok Zayıf"
    elif puan == 2:
        seviye = "Zayıf"
    elif puan == 3:
        seviye = "Orta"
    elif puan == 4:
        seviye = "Güçlü"
    elif puan == 5 and len(parola)>=8:
        seviye = "Çok Güçlü"

    return (seviye, puan)

def parola_gucluk_gui():
    # Pencere ayarları
    pencerem = tk.Tk()
    pencerem.title("Parola Gücü Analiz Aracı")
    pencerem.geometry("500x400")
    pencerem.resizable(False, False)
    pencerem.configure(bg="#f0f0f0")

    # Güvenlik seviyesine göre renk haritası
    colors = {
        "Çok Zayıf": "#FF6347",    # Tomato
        "Zayıf": "#FF4500",        # OrangeRed
        "Orta": "#FFD700",         # Gold
        "Güçlü": "#ADFF2F",        # GreenYellow
        "Çok Güçlü": "#32CD32"     # LimeGreen
    }

    # Başlık
    title_label = tk.Label(pencerem, text="Parola Gücü Analiz Aracı", font=("Helvetica", 18, "bold"),
                           bg="#f0f0f0", fg="#333")
    title_label.grid(row=0, column=0, columnspan=3, pady=15)

    # Açıklama metni
    aciklama = tk.Label(pencerem, text="Bir parola girin ve güvenlik seviyesini analiz edin.",
                        font=("Arial", 12), bg="#f0f0f0", fg="#555")
    aciklama.grid(row=1, column=0, columnspan=3, pady=5)

    # Parola giriş alanı
    parola_label = tk.Label(pencerem, text="Parola:", font=("Arial", 12),
                             bg="#f0f0f0", fg="#333")
    parola_label.grid(row=2, column=0, padx=10, pady=10, sticky="e")
    parola_entry = tk.Entry(pencerem, font=("Arial", 12), show="*", bd=2, relief="solid", width=30)
    parola_entry.grid(row=2, column=1, padx=10, pady=10, sticky="w", columnspan=2)
    
    # Parolayı göster/gizle kontrolü
    show_password = tk.BooleanVar(value=False)
    def toggle_password():
        if show_password.get():
            parola_entry.config(show="")
        else:
            parola_entry.config(show="*")
            
    show_password_cb = tk.Checkbutton(pencerem, text="Parolayı Göster", variable=show_password,
                                      command=toggle_password, bg="#f0f0f0", font=("Arial", 10))
    show_password_cb.grid(row=3, column=1, sticky="w", padx=10)

    # Sonuç etiketi (wraplength ile metin sarmalama aktif)
    sonuc_label = tk.Label(pencerem, text="Parola Gücü: ", font=("Arial", 14, "bold"),
                            bg="#f0f0f0", fg="#333", wraplength=450)
    sonuc_label.grid(row=4, column=0, columnspan=3, pady=15)
    
    # Parola gücünü görsel sunan progress bar
    progress = ttk.Progressbar(pencerem, orient='horizontal', length=300, mode='determinate', maximum=5)
    progress.grid(row=5, column=0, columnspan=3, pady=10)

    def parola_kontrol():
        parola = parola_entry.get().strip()
        if not parola:
            messagebox.showinfo("Bilgi", "Lütfen bir parola giriniz.")
            return

        sonuc, puan = parola_gucluk_kontrol(parola)
        # Eğer dönen sonuç hata mesajı içeriyorsa (örn. yaygın parola veya kısa parola)
        if "güvenli değil" in sonuc.lower() or "en az" in sonuc.lower():
            messagebox.showwarning("Uyarı", sonuc)
            sonuc_label.config(text="Parola Gücü: Zayıf", fg=colors.get("Zayıf", "#FF6347"))
            progress['value'] = 0
        else:
            sonuc_label.config(text=f"Parola Gücü: {sonuc}", fg=colors.get(sonuc, "#333"))
            progress['value'] = puan

    # Kontrol butonu
    kontrol_button = tk.Button(pencerem, text="Parolayı Kontrol Et", font=("Arial", 12),
                                fg="white", bg="#4CAF50", relief="raised", bd=3, command=parola_kontrol)
    kontrol_button.grid(row=6, column=0, columnspan=3, pady=15)
    
    # Formu sıfırlama fonksiyonu
    def reset_form():
        parola_entry.delete(0, tk.END)
        sonuc_label.config(text="Parola Gücü: ", fg="#333")
        progress['value'] = 0
        show_password.set(False)
        parola_entry.config(show="*")

    # Reset butonu
    reset_button = tk.Button(pencerem, text="Formu Temizle", font=("Arial", 10),
                             fg="#333", bg="#ddd", relief="raised", bd=2, command=reset_form)
    reset_button.grid(row=7, column=0, columnspan=3, pady=10)

    pencerem.mainloop()

if __name__ == "__main__":
    parola_gucluk_gui()





#2 

import string
import secrets


def rastgele_parola_uret(uzunluk=12, buyuk_harf=True, kucuk_harf=True, rakam=True, sembol=True):
    """
    Belirtilen kriterlere göre güvenli bir rastgele parola üretir.
    En az bir karakter türünden seçim yapılmadıysa ValueError fırlatır.
    """
    karakterler = ""
    if buyuk_harf:
        karakterler += string.ascii_uppercase  # Büyük harfler
    if kucuk_harf:
        karakterler += string.ascii_lowercase  # Küçük harfler
    if rakam:
        karakterler += string.digits  # Rakamlar
    if sembol:
        karakterler += string.punctuation  # Özel karakterler

    if not karakterler:
        raise ValueError("En az bir karakter türü seçilmelidir.")

    # Her seçili türden en az bir karakter ekleyelim
    parola = []
    if buyuk_harf:
        parola.append(secrets.choice(string.ascii_uppercase))
    if kucuk_harf:
        parola.append(secrets.choice(string.ascii_lowercase))
    if rakam:
        parola.append(secrets.choice(string.digits))
    if sembol:
        parola.append(secrets.choice(string.punctuation))

    # Geri kalan karakterleri genel kümeden seçelim
    for _ in range(uzunluk - len(parola)):
        parola.append(secrets.choice(karakterler))

    secrets.SystemRandom().shuffle(parola)
    return ''.join(parola)

def parola_uret_gui():
    # Ana pencere oluşturuluyor
    root = tk.Tk()
    root.title("Güçlü Parola Üretici")
    root.geometry("450x500")
    root.resizable(False, False)

    # ttk tema kullanarak modern görünüm elde ediliyor
    style = ttk.Style(root)
    style.theme_use('clam')

    # Ana frame kurulumu
    main_frame = ttk.Frame(root, padding=20)
    main_frame.pack(expand=True, fill=tk.BOTH)

    # Başlık etiketi
    title_label = ttk.Label(main_frame, text="Parola Üretici", font=("Arial", 20, "bold"))
    title_label.grid(row=0, column=0, columnspan=2, pady=10)

    # Parola uzunluğu girişi
    length_label = ttk.Label(main_frame, text="Parola Uzunluğu (Varsayılan 12):", font=("Arial", 12))
    length_label.grid(row=1, column=0, sticky=tk.W, pady=5)
    uzunluk_entry = ttk.Entry(main_frame, width=10, font=("Arial", 12))
    uzunluk_entry.insert(0, "12")
    uzunluk_entry.grid(row=1, column=1, sticky=tk.E, pady=5)

    # Karakter türü seçenekleri
    buyuk_harf_var = tk.BooleanVar(value=True)
    kucuk_harf_var = tk.BooleanVar(value=True)
    rakam_var = tk.BooleanVar(value=True)
    sembol_var = tk.BooleanVar(value=True)

    buyuk_harf_check = ttk.Checkbutton(main_frame, text="Büyük Harf", variable=buyuk_harf_var)
    buyuk_harf_check.grid(row=2, column=0, sticky=tk.W, pady=5)
    kucuk_harf_check = ttk.Checkbutton(main_frame, text="Küçük Harf", variable=kucuk_harf_var)
    kucuk_harf_check.grid(row=2, column=1, sticky=tk.W, pady=5)
    rakam_check = ttk.Checkbutton(main_frame, text="Rakam", variable=rakam_var)
    rakam_check.grid(row=3, column=0, sticky=tk.W, pady=5)
    sembol_check = ttk.Checkbutton(main_frame, text="Özel Karakterler", variable=sembol_var)
    sembol_check.grid(row=3, column=1, sticky=tk.W, pady=5)

    # Üretilen parolayı gösteren etiket
    parola_label = ttk.Label(main_frame, text="Üretilen Parola: ", font=("Arial", 14), wraplength=380)
    parola_label.grid(row=4, column=0, columnspan=2, pady=20)

    def generate_password():
        """
        Kullanıcının seçtiği ayarlara göre parola üretir
        ve etikete yazar.
        """
        try:
            uzunluk = int(uzunluk_entry.get())
            if uzunluk < 4:
                messagebox.showerror("Hata", "Parola uzunluğu minimum 4 olmalıdır.")
                return
            parola = rastgele_parola_uret(
                uzunluk,
                buyuk_harf=buyuk_harf_var.get(),
                kucuk_harf=kucuk_harf_var.get(),
                rakam=rakam_var.get(),
                sembol=sembol_var.get()
            )
            parola_label.config(text=f"Üretilen Parola:\n{parola}")
        except ValueError as e:
            messagebox.showerror("Hata", f"Geçerli bir değer giriniz.\n{e}")

    # Parola üretme butonu
    generate_button = ttk.Button(main_frame, text="Parola Üret", command=generate_password)
    generate_button.grid(row=5, column=0, columnspan=2, pady=10)

    def copy_clipboard():
        """
        Üretilen parolayı panoya kopyalar.
        """
        parola = parola_label.cget("text").replace("Üretilen Parola:\n", "").strip()
        if not parola:
            messagebox.showinfo("Bilgi", "Kopyalanacak parola yok.")
        else:
            root.clipboard_clear()
            root.clipboard_append(parola)
            messagebox.showinfo("Bilgi", "Parola panoya kopyalandı!")

    # Kopyala butonu
    copy_button = ttk.Button(main_frame, text="Kopyala", command=copy_clipboard)
    copy_button.grid(row=6, column=0, columnspan=2, pady=5)

    def clear_fields():
        """
        Giriş alanlarını ve seçenekleri varsayılan ayarlara döndürür.
        """
        uzunluk_entry.delete(0, tk.END)
        uzunluk_entry.insert(0, "12")
        buyuk_harf_var.set(True)
        kucuk_harf_var.set(True)
        rakam_var.set(True)
        sembol_var.set(True)
        parola_label.config(text="Üretilen Parola: ")

    # Temizle butonu
    clear_button = ttk.Button(main_frame, text="Temizle", command=clear_fields)
    clear_button.grid(row=7, column=0, columnspan=2, pady=5)

    root.mainloop()

if __name__ == "__main__":
    parola_uret_gui()
