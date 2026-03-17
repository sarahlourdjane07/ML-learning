import cv2

cap=cv2.VideoCapture(0)
cap2=cv2.VideoCapture(1)

while True:
    ret, frame=cap.read()
    #just filming but not showing

    (cv2.rectangle (frame, (100,100), (800,800), (20,125,34),10))
    (cv2.rectangle (frame, (200,200), (700,700), (80,500,10),-1))
    (cv2.rectangle (frame, (300,300), (600,600), (300,80,600),-1))
    (cv2.rectangle (frame, (400,400), (500,500), (70,12,70),-1))
    #-1 is to fill int the square
       # pt1=(100,100),
       # pt2=(400,400)
       # color=(34,56,90),

    cv2.imshow("LAPTOP camera", frame)

    if cv2.waitKey(1)==113:
        break

#camera is still used so need to stop using it
cap.release()
cv2.destroyAllWindows()