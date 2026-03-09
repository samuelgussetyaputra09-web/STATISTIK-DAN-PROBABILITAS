# Data harga keyboard
data = [128, 100, 180, 150, 200, 90, 340, 105, 85, 270,
        200, 65, 230, 150, 150, 120, 130, 80, 230, 200,
        110, 126, 170, 132, 140, 112, 90, 340, 170, 190]

# Menampilkan nilai minimum
print("Nilai minimum:", min(data))

# Menampilkan nilai maksimum
print("Nilai maksimum:", max(data))

# Import library
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Histogram menggunakan matplotlib
plt.hist(data, bins=7)
plt.xlabel("Harga")
plt.ylabel("Frekuensi")
plt.title("Histogram Harga Keyboard")
plt.show()

# Histogram kumulatif
plt.hist(data, bins=7, cumulative=True)
plt.xlabel("Harga")
plt.ylabel("Frekuensi")
plt.title("Histogram Kumulatif")
plt.show()

# Histogram menggunakan seaborn
sns.set(color_codes=False)
sns.histplot(data, bins=7)

plt.xlabel("Harga Keyboard")
plt.title("Distribusi Harga Keyboard")
plt.show()