import cv2
import matplotlib.pyplot as plt

image_path="AiStudioCode/Computer Vision/kame-house-elmira-klocko copy.jpg"

image=cv2.imread(image_path)

#BGR to RGB
image_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB) 


#Get image Dimensions
height,width, _ = image_rgb.shape

#Circle 1:

rect_width,rect_height=150,150
top_left=(20,20)    #Fixed 20 pixels padding from top left
bottom_right=(top_left[0] + rect_width,top_left[1] + rect_height)
top_left2=(100,100)
rect_width2,rect_height2=200,100
center1_x=top_left[0] + rect_width//2
center1_y=top_left[1] + rect_height//2
center2_x=top_left2[0] + rect_width2//2
center2_y=top_left2[1] + rect_height2//2
cv2.circle(image_rgb,(center1_x,center1_y),50,(0,255,0),-1) 
cv2.circle(image_rgb,(center2_x,center2_y),50,(0,255,0),-1) 



plt.figure(figsize=(12,8))
plt.imshow(image_rgb)
plt.title("Rectangle Image")
plt.axis("off")
plt.show()
