import cv2

cap=cv2.VideoCapture(0)
cap2=cv2.VideoCapture(1)

while True:
    ret, frame=cap.read()
    #just filming but not showing

    cv2.imshow("LAPTOP camera", frame)

    if cv2.waitKey(1)==113:
        break

#camera is still used so need to stop using it
cap.release()
cv2.destroyAllWindows()