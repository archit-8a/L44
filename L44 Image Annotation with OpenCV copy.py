import cv2
import matplotlib.pyplot as plt

image_path="AiStudioCode/Computer Vision/kame-house-elmira-klocko copy.jpg"

image=cv2.imread(image_path)

#BGR to RGB
image_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB) 


#Get image Dimensions
height,width, _ = image_rgb.shape

#Rectangle 1:
rect_width,rect_height=150,150
top_left=(20,20)    #Fixed 20 pixels padding from top left
bottom_right=(top_left[0] + rect_width,top_left[1] + rect_height)
cv2.rectangle(image_rgb,top_left,bottom_right,(4, 0, 26),10)#

plt.figure(figsize=(12,8))
plt.imshow(image_rgb)
plt.title("Rectangle Image")
plt.axis("off")
plt.show()
