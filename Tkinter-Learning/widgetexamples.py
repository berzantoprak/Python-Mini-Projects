import os

os.environ["TCL_LIBRARY"] = (
    r"C:\Users\berza\AppData\Local\Programs\Python\Python313\tcl\tcl8.6"
)
os.environ["TK_LIBRARY"] = (
    r"C:\Users\berza\AppData\Local\Programs\Python\Python313\tcl\tk8.6"
)

from tkinter import *          # Tkinter kütüphanesindeki tüm sınıf ve fonksiyonları içe aktarır.

window = Tk()                  # Ana uygulama penceresini oluşturur.

window.title("Tkinter Python") # Pencerenin üst kısmında görünen başlığı belirler.

window.minsize(width=600, height=600)   # Pencerenin minimum boyutunu 600x600 piksel yapar.

window.config(padx=20, pady=20) # Pencerenin kenarlarından içeride 20 piksel boşluk bırakır.

# label
label = Label(text="my label") # "my label" yazısını içeren bir Label (etiket) oluşturur.

label.config(bg="black")        # Label'ın arka plan rengini siyah yapar.

label.config(fg="white")        # Label'ın yazı rengini beyaz yapar.

label.config(padx=10, pady=10)  # Label'ın içindeki yazının etrafına 10 piksel iç boşluk ekler.

label.pack()                    # Label'ı pencereye yerleştirir ve görünmesini sağlar.

# button
#def button_clicked():           # Butona basıldığında çalışacak fonksiyonu tanımlar.
    #print("button clicked")     # Terminale "button clicked" yazdırır.
def button_clicked():
    print("button clicked")
    print(text.get("1.0",END))

button = Button(
    text="button",              # Butonun üzerinde görünecek yazıyı belirler.
    command=button_clicked      # Butona basıldığında çağrılacak fonksiyonu belirtir.
)

button.config(padx=10, pady=10) # Butonun içindeki yazının etrafına boşluk ekler.

button.pack()                   # Butonu pencereye yerleştirir.


# entry

entry = Entry(width=20)        # Tek satırlık veri giriş kutusu (Entry) oluşturur.
                               # width=20 kutunun yaklaşık 20 karakter genişliğinde olmasını sağlar.

entry.pack()                   # Entry kutusunu pencereye yerleştirir ve görünmesini sağlar.

# multiline
text = Text(width=30)          # Çok satırlı yazı giriş alanı (Text) oluşturur.
                               # width=30 yaklaşık 30 karakterlik genişlik verir.

text.pack()        # Text kutusunu pencereye yerleştirir ve görünmesini sağlar.



# scale
def scale_selected(value):      # Scale (kaydırma çubuğu) hareket ettirildiğinde çalışacak fonksiyonu tanımlar.
    print(value)                # Seçilen değeri terminale yazdırır.

my_scale = Scale(
    from_=0,                    # Scale'ın başlangıç değeri.
    to=50,                      # Scale'ın ulaşabileceği en yüksek değer.
    command=scale_selected      # Scale hareket ettirildiğinde scale_selected() fonksiyonunu çağırır.
)

my_scale.pack()                 # Scale'ı pencereye yerleştirir ve görünmesini sağlar.

# spinbox

def spinbox_selected():          # Spinbox değeri değiştirildiğinde çalışacak fonksiyonu tanımlar.
    print(my_spinbox.get())     # Spinbox'ta seçili olan değeri alır ve terminale yazdırır.

my_spinbox=Spinbox(from_=0,to=50,command=spinbox_selected)  # 0 ile 50 arasında değer seçilebilen bir Spinbox oluşturur.

my_spinbox.pack()               # Spinbox'ı pencereye yerleştirir ve görünmesini sağlar.

window.mainloop()               # Pencereyi sürekli açık tutar ve kullanıcı etkileşimlerini dinler.
