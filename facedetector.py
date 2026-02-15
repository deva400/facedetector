import cv2
import cv2.data

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

#read the image and convert it to grayscale

# Try common locations for the example image
possible_paths = ['./image/image3.jpg', './image3.jpg']
img = None
selected_path = None
for p in possible_paths:
    img = cv2.imread(p)
    if img is not None:
        selected_path = p
        break
    # fallback: try Pillow + numpy if OpenCV can't decode the file
    try:
        from PIL import Image
        import numpy as np
        pil_img = Image.open(p)
        img = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
        selected_path = p
        break
    except Exception:
        img = None
        continue
if img is None:
    raise FileNotFoundError(f"Image not found or unreadable in any of: {possible_paths}")

#detect faces in the image

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

#detect faces in the image

# detect faces in the image
faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

print(f"Using image: {selected_path}")
print(f"Faces detected: {len(faces)}")

#draw rectangles around the detected faces

for (x,y,w,h) in faces:
    cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)


output_path = 'output_result.jpg'
cv2.imwrite(output_path, img)
print(f"Wrote output image to: {output_path}")

#display the output image (optional)
try:
    cv2.imshow('img', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
except Exception:
    pass
