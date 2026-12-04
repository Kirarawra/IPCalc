
# Mengimpor library ipaddress untuk melakukan perhitungan IP Address
import ipaddress


# Membuat fungsi untuk menghitung informasi subnetting
def hitung_subnet(ip):

    # Mengubah input IP Address menjadi format interface
    jaringan = ipaddress.ip_interface(ip)

    # Mengambil informasi jaringan berdasarkan IP Address dan Prefix
    subnet = jaringan.network

    # Menyimpan hasil perhitungan subnetting ke dalam dictionary
    hasil = {

        # Menampilkan IP Address yang dimasukkan pengguna
        "IP Address": jaringan.ip,

        # Menampilkan Subnet Mask berdasarkan Prefix
        "Subnet Mask": subnet.netmask,

        # Menampilkan alamat Network
        "Network": subnet.network_address,

        # Menampilkan alamat Broadcast
        "Broadcast": subnet.broadcast_address,

        # Menghitung jumlah host yang dapat digunakan
        # Dikurangi 2 karena Network dan Broadcast tidak digunakan sebagai host
        "Jumlah Host": (
            2 if subnet.prefixlen == 31
            else 1 if subnet.prefixlen == 32
            else max(0, subnet.num_addresses - 2)
        )
    }

    # Mengembalikan seluruh hasil perhitungan ke program utama
    return hasil
