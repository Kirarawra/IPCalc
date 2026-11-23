
# Mengimpor library Tkinter untuk membuat tampilan aplikasi
# messagebox untuk menampilkan pesan kesalahan
# hitung_subnet untuk mengambil fungsi perhitungan dari calculator.py
import tkinter as tk
from tkinter import messagebox
from calculator import hitung_subnet


# Fungsi untuk mengambil input IP Address dan menghitung subnetting
def hitung_ip():
    try:
        # Mengambil IP Address yang dimasukkan pengguna
        ip = input_ip.get()

        # Memproses IP Address menggunakan fungsi hitung_subnet
        hasil = hitung_subnet(ip)

        # Menyiapkan tempat untuk menyimpan hasil perhitungan
        teks_hasil = ""

        # Mengambil setiap nama informasi dan nilainya
        for nama, nilai in hasil.items():
            teks_hasil += f"{nama}: {nilai}\n"

        # Menampilkan hasil perhitungan pada label
        label_hasil.config(text=teks_hasil)

    # Menangani kesalahan jika IP Address tidak valid
    except ValueError:
        # Menampilkan pesan kesalahan kepada pengguna
        messagebox.showerror(
            "Error",
            "IP tidak valid!\nContoh: 192.168.1.10/24"
        )


# Membuat jendela utama aplikasi
window = tk.Tk()

# Mengatur judul dan ukuran jendela aplikasi
window.title("IPCalc TKJ")
window.geometry("400x350")


# Membuat judul aplikasi dengan font Arial tebal
judul = tk.Label(
    window,
    text="KALKULATOR IP ADDRESS",
    font=("Arial", 14, "bold")
)

# Menampilkan judul dengan jarak atas dan bawah
judul.pack(pady=15)


# Membuat teks petunjuk untuk memasukkan IP Address dan Prefix
tk.Label(
    window,
    text="Masukkan IP Address / Prefix:"
).pack()


# Membuat kolom input untuk memasukkan IP Address
input_ip = tk.Entry(window, width=30)
input_ip.pack(pady=5)

# Memberikan contoh IP Address secara otomatis
input_ip.insert(0, "192.168.1.10/24")


# Membuat tombol untuk menjalankan proses perhitungan IP
tombol = tk.Button(
    window,
    text="Hitung IP",
    command=hitung_ip
)

# Menampilkan tombol pada jendela aplikasi
tombol.pack(pady=10)


# Membuat label untuk menampilkan hasil perhitungan subnetting
label_hasil = tk.Label(
    window,
    text="Hasil akan muncul di sini",
    justify="left",
    font=("Arial", 10)
)

# Mengatur posisi label hasil
label_hasil.pack(pady=10)


# Menjalankan aplikasi agar jendela tetap terbuka
window.mainloop()
