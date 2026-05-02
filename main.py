from sistem_kasir import Produk, Keranjang

p1 = Produk("Kopi Kenangan", 25000, 7)
p2 = Produk("Susu UHT", 18000, 7)
p3 = Produk("Keyboard Gaming", 250000, 7)
p4 = Produk("Obat Terlarang", 500000, 5)

p4.barang_ilegal = True
if p4.barang_ilegal:
  print(f"{p4.nama} adalah barang ilegal!")

keranjang_saya = Keranjang()
keranjang_saya.tambah_produk(p1, 10)
keranjang_saya.tambah_produk(p2, 1)
keranjang_saya.tambah_produk(p3, 1)
keranjang_saya.tambah_produk(p4, 1)

keranjang_saya.hapus_produk(p2, 1)
keranjang_saya.cetak_struk(member=True)
keranjang_saya.bayar(500000, member=True)