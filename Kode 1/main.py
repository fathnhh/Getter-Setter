#Main 2
from karyawan import Karyawan

def main():
  pegawai1 = Karyawan("Budi")
  
  print(f"Gaji awal {pegawai1.nama}: Rp{pegawai1.get_gaji()}")
  pegawai1.set_gaji(4500000)
  print("-" * 30)
  print(f"Gaji baru {pegawai1.nama}: Rp{pegawai1.get_gaji()}")

if __name__ == "__main__":
  main()
  