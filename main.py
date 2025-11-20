import cv2
import numpy as np
import matplotlib.pyplot as plt

#image = cv2.imread('imagen.jpg')
#image_gray= cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

#Mostrar  imágen
#cv2.imshow('Original Image', image)

#Guardar la imagen en escala de grises
#cv2.imwrite('imagen_gris.jpg', image_gray)


#cv2.waitKey(0)      
#cv2.destroyAllWindows()

# Crear imágen negra
black_image = np.zeros((512, 512, 3), dtype=np.uint8)
rectangle = cv2.rectangle(black_image, (10, 10), (40, 40), (255, 0, 0), -1)
circle = cv2.circle(black_image, (60, 60), 20, (0, 255, 0), -1)
plt.imshow(black_image)
plt.show()
