import cv2

cap=cv2.VideoCapture(0)
cap2=cv2.VideoCapture(1)

while True:
    ret, frame=cap.read()
    #just filming but not showing
    grey = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    #cvt convert
    #in cv2 it is not RGB it is instead BGR


    edges=cv2.Canny(grey, 30, 60) #every 10 pixels it will look for edges and changes in colour
    edges2=cv2.Canny(grey, 100, 200)

    cv2.imshow("LAPTOP camera", edges)
    cv2.imshow("LAPTOPTWO camera", edges2)

    if cv2.waitKey(1)==113:
        break

#camera is still used so need to stop using it
cap.release()
cv2.destroyAllWindows()
