import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("diabetes_prediction_dataset.csv")

# Ubah teks jadi angka
data_angka = pd.get_dummies(data, drop_first=True)

# Hitung korelasi dengan 'diabetes' & urutkan
korelasi = data_angka.corr()['diabetes'].sort_values(ascending=False)

# Hapus target 'diabetes' dari hasil
korelasi = korelasi.drop('diabetes')

# Buat Bar Chart Horizontal
plt.figure(figsize=(10, 8))
korelasi.plot(kind='barh', color='#ff9999', edgecolor='black')

# Atur label
plt.title("Faktor Paling Berpengaruh Terhadap Diabetes")
plt.xlabel("Nilai Korelasi")
plt.ylabel("Faktor Kesehatan")

# Urutkan dari yang terbesar di atas
plt.gca().invert_yaxis()

# Tampilkan grafik
plt.tight_layout()

plt.savefig('visualisasi_diabetes.png')

plt.show()