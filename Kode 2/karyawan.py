class Karyawan:
  def __init__(self, nama):
    self.nama = nama
    self.__gaji = 0
  
  @property
  def gaji(self):
    return self.__gaji
  
  @gaji.setter
  def gaji(self, gaji_baru):
    if gaji_baru >= 0:
      self.__gaji = gaji_baru
    else:
      print("Gaji tidak boleh bernilai negatif!")