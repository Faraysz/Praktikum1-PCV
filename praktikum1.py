import cv2
import matplotlib.pyplot as plt

# baca file gambar
image = cv2.imread('tulip.jpg')

# konversi warna ke RGB
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# tampilkan gambar
plt.imshow(image)
plt.axis('off')
plt.show()