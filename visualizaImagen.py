#Este es un ejemplo para visualizar una imagen con openCV
import cv2

img = cv2.imread(s.argv[1])
cv2.imshow("Imagen",img)

cv2.waitKey(0)
cv2.destroyAllWindows()
