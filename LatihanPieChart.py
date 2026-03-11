import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("tips.csv")

# Menghitung jumlah (frekuensi) masing-masing jenis kelamin
gender_counts = data['sex'].value_counts()

# Membuat Pie Chart
plt.figure(figsize=(6, 6))
plt.pie(gender_counts,
        labels=gender_counts.index,
        autopct='%1.1f%%',
        startangle=90,
        colors=['#66b3ff', '#ff9999'])

plt.title("Persentase Laki-laki dan Perempuan yang Memberikan Tips")

plt.savefig('visualisasi_tips.png')

plt.show()