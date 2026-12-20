# UTS Pemrograman Dasar - Kasir & Pemecah Kembalian Cerdas
# Nama : SULISTIYA HANDAYANI
# NIM  : 260305009
# MK   : Pemrograman Dasar

nama_lengkap = "SULISTIYA HANDAYANI"
nim = "260305009"
nama_toko = "SULIS PASHION"

print("=" * 55)
print(f"TOKO {nama_toko.upper()}")
print(f"Kasir: {nama_lengkap} ({nim})")
print("=" * 55)

pembeli = input("Nama Pembeli               : ")
nama1 = input("Nama Barang 1               : ")
harga1 = float(input("Harga Barang 1 (Rp)         : "))
qty1 = int(input("Jumlah Barang 1             : "))
nama2 = input("Nama Barang 2               : ")
harga2 = float(input("Harga Barang 2 (Rp)         : "))
qty2 = int(input("Jumlah Barang 2             : "))
status_member = input("Member? (ya/tidak)          : ").strip()
uang_bayar = float(input("Uang Bayar (Rp)             : "))

subtotal = (harga1 * qty1) + (harga2 * qty2)
ppn = subtotal * 0.11
total_bayar = subtotal + ppn


dapat_voucher = (total_bayar >= 100000) and (status_member.lower() == 'ya')


kembalian = int(uang_bayar - total_bayar)

p50000 = kembalian // 50000
sisa = kembalian % 50000
p20000 = sisa // 20000
sisa = sisa % 20000
p10000 = sisa // 10000
sisa = sisa % 10000
p5000 = sisa // 5000
sisa = sisa % 5000
p2000 = sisa // 2000
sisa = sisa % 2000
p1000 = sisa // 1000
sisa = sisa % 1000


print()
print("=" * 55)
print(f"{'STRUK PEMBELIAN':^55}")
print("=" * 55)
print(f"Pembeli       : {pembeli}")
print(f"{nama1}: {qty1} x Rp{harga1:,.0f} = Rp{harga1 * qty1:,.0f}")
print(f"{nama2}: {qty2} x Rp{harga2:,.0f} = Rp{harga2 * qty2:,.0f}")
print("-" * 55)
print(f"Subtotal      : Rp{subtotal:,.0f}")
print(f"PPN 11%       : Rp{ppn:,.0f}")
print(f"Total Bayar   : Rp{total_bayar:,.0f}")
print(f"Uang Bayar    : Rp{uang_bayar:,.0f}")
print(f"Kembalian     : Rp{kembalian:,.0f}")
print(f"Dapat Voucher : {dapat_voucher}")
print("-" * 55)
print("Rincian Lembar Kembalian:")
print(f"  Rp50.000 : {p50000} lembar")
print(f"  Rp20.000 : {p20000} lembar")
print(f"  Rp10.000 : {p10000} lembar")
print(f"  Rp5.000  : {p5000} lembar")
print(f"  Rp2.000  : {p2000} lembar")
print(f"  Rp1.000  : {p1000} lembar")
print(f"  Sisa     : Rp{sisa:,.0f}")
print("=" * 55)
print("Terima kasih telah berbelanja!")
