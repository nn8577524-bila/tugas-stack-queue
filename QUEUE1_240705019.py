class Queue: 
    def __init__(self):
        self.qlist = list()

    def is_empty(self):
        return len(self) == 0
    
    def __len__(self):
        return len(self.qlist)
    
    def enqueue(self, data):
        self.qlist.append(data)

    def dequeue(self):
        if self.is_empty():
            print("Queue kosong, tidak ada data yang dapat di-dequeue")   
        else:
            return self.qlist.pop(0)    

    def display(self):
            if self.is_empty():
                print("Queue kosong. Tidak ada yang ditampilkan")
            else:
                for item in self.qlist:
                    print(item, end=" ")
        
    def delete(self):
            while not self.is_empty():
                self.dequeue()

#Create Queue 
myqueue = Queue()

cek = True

while cek:
    print()
    print('--------Masukkan Pilihan Anda--------')
    print('1. Tambahkan Elemen ke Queue')
    print('2. Tampilkan Elemen dalam Queue')
    print('3. Hapus Elemen dalam Queue')
    print('4. Hapus seluruh data dalam Queue')
    print('--------------------------------------')
    print('0. Keluar')
    print()
    
    pilihan = int(input('Masukkan pilihan Anda: '))

    if pilihan == 1:
        jumlah = int(input('Masukkan jumlah data yang ingin diimputkan: '))
        if jumlah > 0:
            i = 1
            while i <= jumlah:
                data = input('Masukkan data yang ingin diinput:')
                myqueue.enqueue(data)
                i += 1
        else:
            print('Jumlah data minimal 1 !!')
    elif pilihan == 2:
        print('Isi Queue: ')
        myqueue.display()
    elif pilihan == 3:
        myqueue.dequeue()
        print('data telah dihapus')
    elif pilihan == 4:
        myqueue.deleteall()
        print('Seluruh data telah dihapus')
    elif pilihan == 0:
        print("Bye troopers...\n")
        pilihan = False
        break
    else:
        print('Pilihan tidak ada')