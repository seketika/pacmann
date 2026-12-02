#Object Oriented Programming II: Live Class
""" Menghitung pendapatan kendaraan umum yang memiliki
"""
#buat Class Kendaraan
class Kendaraan():
    def __init__(self, kapasitas):
        self.kapasitas = kapasitas

#buat Class Child Mikrolet
class Mikrolet(Kendaraan):
        def __init__ (self, tarif, kapasitas):
            super().__init__(kapasitas)
            self.tarif = tarif

         #Method Untuk Mencari Keuntungan
        def pendapatan(self):
            total = self.kapasitas * self.tarif
            return total
        
#Instance
user1 = Mikrolet(10, 2000)
user1.pendapatan()


