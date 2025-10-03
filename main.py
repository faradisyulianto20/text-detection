import os
import cv2 as cv
print(cv.__version__)
print(hasattr(cv, "imread"))

# from PIL import Image
from easyocr import Reader

# image_path = os.path.join('.','assets','test.jpg')
# img = cv.imread(image_path)
reader = Reader(['en'])
# gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
# _, thresh = cv.threshold(gray, 150, 255, cv.THRESH_BINARY)

# cv.imwrite("preprocessed.jpg", thresh)

text = ''
# results = reader.readtext(thresh)
# for result in results:
  # text += result[1] + ' '

text = text[:-1]

print(text)

# for res in results:
    # print(res[1])

cap = cv.VideoCapture(0)

while True:
    ret, frame = cap.read()
    # if not ret:
    #     break
    frame_resized = cv.resize(frame, (640, 480))
    results = reader.readtext(frame_resized)
    
    for (bbox, text, prob) in results:
      (top_left, top_right, bottom_right, bottom_left) = bbox
      top_left = tuple(map(int, top_left))
      bottom_right = tuple(map(int, bottom_right))
      cv.rectangle(frame, top_left, bottom_right, (0,255,0), 2)
      cv.putText(frame, text, (top_left[0], top_left[1]-10), 
                cv.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

    
    cv.imshow("frame", frame)
    
    if cv.waitKey(20) & 0xFF == ord('q'):
        break
    
cap.release()
cv.destroyAllWindows()