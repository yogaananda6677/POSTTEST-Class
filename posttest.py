class HitungPembayaran:
    def __init__(self, idMenu, namaMenu, harga, jumlah, totalHarga):
        self.idMenu = idMenu
        self.namaMenu = namaMenu
        self.harga = harga
        self.jumlah = jumlah
        self.totalHarga = totalHarga
    
    def insertPembayaran(self):
        pass

    def updatePembayaran(self):
        pass

    def deleteDataPembayaran(self):
        pass

    def cariDataPembayaranByIdMenu(self):
        pass

class pembayaranTunai(HitungPembayaran):
    def hitungTotalHarga(self):
        pass

class pembayaranByCard(HitungPembayaran):
    def hitungTotalHarga(self):
        pass

class TabelHitungPembayaran():
    def __init__(self, idMenu, namaMenu, harga, jumlah, totalHarga):
        self.idMenu = idMenu
        self.namaMenu = namaMenu
        self.harga = harga
        self.jumlah = jumlah
        self.totalHarga = totalHarga
    
    def setIdMenu(self):
        pass

    def getIdMenu(self):
        pass

    def setNamaMenu(self):
        pass

    def getNamaMenu(self):
        pass

    def setHarga(Self):
        pass

    def getHarga(self):
        pass

    def setJumlah(self):
        pass

    def getJumlah(self):
        pass

    def setTotalHarga(self):
        pass

    def getTotalHarga(self):
        pass

class CetakStruk():
    def cetakStruk(self):
        pass


class Main:
    def main():
        pass

    def uiLogin():
        pass

    def uiMenu():
        pass

    def uiHitungPembayaran():
        pass

    def uiCetakStruk():
        pass

class LoginKasir():
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def validasiLogin(self):
        pass

    def logout(self):
        pass

class KoneksiDatabase():
    def __init__(self, host, database, userName, password):
        self.host = host
        self.database = database   
        self.userName = userName
        self.password = password

    def membukaKoneksi(self):
        pass

    def eksekusiQuerySelect(self):
        pass

    def eksekusiQueryInsert(self):
        pass

    def eksekusiQueryUpdate(self):
        pass

    def eksekusiQueryDelete(self):
        pass

    def tutupKoneksi(self):
        pass

class TcetakStruk:
    def __init__(self, noStruk, totalHarga):
        self.noStruk = noStruk
        self.totalHarga = totalHarga

class TabelPembayaranByCard:
    def __init__(self, idCard, jenisCard, namaBank, totalHarga):
        self.idCard = idCard
        self.jenisCard = jenisCard
        self.namaBank = namaBank
        self.totalHarga = totalHarga

    def setIdCard(self):
        pass    

    def getIdCard(self):
        pass

    def setJenisCard(self):
        pass

    def getJenisCard(self):
        pass

    def setNamaBank(self):
        pass

    def getNamaBank(self):
        pass

    def setTotalHarga(self):
        pass
    
    def getTotalHarga(self):

        pass


obj_hitung = HitungPembayaran("M001", "Nasi Goreng", 20000, 2, 40000)
print("HitungPembayaran:", obj_hitung.__dict__)


obj_tunai = pembayaranTunai("M002", "Ayam Bakar", 25000, 1, 25000)
print("pembayaranTunai:", obj_tunai.__dict__)


obj_card = pembayaranByCard("M003", "Es Teh Manis", 5000, 3, 15000)
print("pembayaranByCard:", obj_card.__dict__)


obj_tabelHitung = TabelHitungPembayaran("M004", "Mie Ayam", 12000, 2, 24000)
print("TabelHitungPembayaran:", obj_tabelHitung.__dict__)


obj_cetakStruk = CetakStruk()
print("CetakStruk:", obj_cetakStruk.__dict__)


obj_main = Main()
print("Main:", obj_main.__dict__)


obj_login = LoginKasir("admin", "1234")
print("LoginKasir:", obj_login.__dict__)


obj_koneksi = KoneksiDatabase("localhost", "dbKasir", "root", "password")
print("KoneksiDatabase:", obj_koneksi.__dict__)


obj_tcetak = TcetakStruk("S001", 60000)
print("TcetakStruk:", obj_tcetak.__dict__)


obj_tabelCard = TabelPembayaranByCard("C001", "Debit", "BCA", 150000)
print("TabelPembayaranByCard:", obj_tabelCard.__dict__)
