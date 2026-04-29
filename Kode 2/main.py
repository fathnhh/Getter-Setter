#Main 1
from karyawan import Karyawan

def main():
  pegawai1 = Karyawan("Budi")
  
  print(f"Gaji awal {pegawai1.nama}: Rp{pegawai1.gaji}")
  pegawai1.gaji = 4500000
  print("-" * 30)
  print(f"Gaji baru {pegawai1.nama}: Rp{pegawai1.gaji}")

if __name__ == "__main__":
  main()
  