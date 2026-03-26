from django.shortcuts import render, redirect
from . models import DetectedSafety
from . forms import UserPersonalForm, UserRegisterForm
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
import numpy as np
import joblib


def Landing_1(request):
    return render(request, '1_Landing.html')

def Register_2(request):
    form = UserRegisterForm()
    if request.method =='POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            user = form.cleaned_data.get('username')
            messages.success(request, 'Account was successfully created. ' + user)
            return redirect('Login_3')

    context = {'form':form}
    return render(request, '2_Register.html', context)


def Login_3(request):
    if request.method =='POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('Home_4')
        else:
            messages.info(request, 'Username OR Password incorrect')

    context = {}
    return render(request,'3_Login.html', context)

def Home_4(request):
    return render(request, '4_Home.html')

def Teamates_5(request):
    return render(request,'5_Teamates.html')

def Domain_Result_6(request):
    return render(request,'6_Domain_Result.html')

def Problem_Statement_7(request):
    return render(request,'7_Problem_Statement.html')
    

def Per_Info_8(request):
    if request.method == 'POST':
        fieldss = ['firstname','lastname','age','address','phone','city','state','country']
        form = UserPersonalForm(request.POST)
        if form.is_valid():
            print('Saving data in Form')
            form.save()
        return render(request, '4_Home.html', {'form':form})
    else:
        print('Else working')
        form = UserPersonalForm(request.POST)    
        return render(request, '8_Per_Info.html', {'form':form})

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(data):
    sender_email = "uu5276570@gmail.com"
    receiver_email = "uu5276570@gmail.com"
    password = "bcfu wvmu yxpz ebwi"

    subject = f" Detected: {A}"
    body = f"The  '{A}' has been detected.Fine:'{b}"

    # Create the email message
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = subject

    msg.attach(MIMEText(body, 'plain'))

    try:
        # Connect to the Gmail server
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, password)

        # Send the email
        server.sendmail(sender_email, receiver_email, msg.as_string())
        print(f"Email sent for {data}")
        server.quit()

    except Exception as e:
        print(f"Error sending email: {e}")
    
from django.shortcuts import render
import numpy as np
import pyttsx3



def Deploy_9(request):
    if request.method == 'POST':
        from ultralytics import YOLO
        import cvzone
        import cv2
        import math
        from APP.models import DetectedSafety
        import serial
        import time

        # Running real-time from webcam
        cap = cv2.VideoCapture(0)

        model = YOLO('APP/best.pt')
        
        # Reading the classes
        classnames = ['helmet','head','person']
        frame_number = 0
        while True:
            ret, frame = cap.read()
            frame = cv2.resize(frame, (640, 480))
            result = model(frame, stream=True)
            s1 = 0

            # Getting bbox, confidence, and class names information to work with
            for info in result:
                boxes = info.boxes
                for box in boxes:
                    confidence = box.conf[0]
                    confidence = math.ceil(confidence * 100)
                    Class = int(box.cls[0])
                    if confidence > 50:
                        x1, y1, x2, y2 = box.xyxy[0]
                        x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
                        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 5)
                        cvzone.putTextRect(frame, f'{classnames[Class]} {confidence}%', [x1 + 8, y1 + 100],
                                        scale=1.5, thickness=2)

                        
                        if classnames[Class] == "helmet":
                            A = "WEARED HELMET"
                       
                            engine = pyttsx3.init()
                            engine.say(A)
                            engine.runAndWait()
                            frame_number += 1
                            coordinates = f'({x1}, {y1}) to ({x2}, {y2})'
                            detected_safety = DetectedSafety(
                                frame_number=frame_number,
                                class_name=classnames[Class],
                                confidence=confidence,
                                coordinates=coordinates
                            )
                            detected_safety.save()

                            # Print status
                            print(f"Detected: {classnames[Class]}, Confidence: {confidence}, Coordinates: {coordinates}")
                            
                        elif classnames[Class] == "head":
                            A = "NOT WEARED HELMET"
                            b="FINE AMOUNT : 1000"
                            send_email(A)
                            engine = pyttsx3.init() 
                            engine.say(b)
                            engine.runAndWait()
                            frame_number += 1
                            frame_number += 1
                            coordinates = f'({x1}, {y1}) to ({x2}, {y2})'
                            detected_safety = DetectedSafety(
                                frame_number=frame_number,
                                class_name=classnames[Class],
                                confidence=confidence,
                                coordinates=coordinates
                            )
                            detected_safety.save()

                            # Print status
                            print(f"Detected: {classnames[Class]}, Confidence: {confidence}, Coordinates: {coordinates}")
                            
                        elif classnames[Class] == "person":
                            A = "person"
                            engine = pyttsx3.init()
                            engine.say(A)
                            engine.runAndWait()
                            frame_number += 1
                            frame_number += 1
                            coordinates = f'({x1}, {y1}) to ({x2}, {y2})'
                            detected_safety = DetectedSafety(
                                frame_number=frame_number,
                                class_name=classnames[Class],
                                confidence=confidence,
                                coordinates=coordinates
                            )
                            detected_safety.save()

                            # Print status
                            print(f"Detected: {classnames[Class]}, Confidence: {confidence}, Coordinates: {coordinates}")
                            
                        
                        
                            
                            
                        else:
                            print("No Data")
                            
                    else:
                            print("No Data")
                            

            cv2.imshow('frame', frame)
            k = cv2.waitKey(1)
            if k == 27:
                break
        cv2.destroyAllWindows()
        saved_Safety = DetectedSafety.objects.all()

        return render(request, '9_Deploy.html', {"PREDICTION":cv2.imshow('frame', frame),"saved_Safety": saved_Safety})
    
    else:
        return render(request, '9_Deploy.html')
    

    
def Deploy_10(request):
    if request.method == 'POST':
        from ultralytics import YOLO
        import cvzone
        import cv2
        import math
        from APP.models import DetectedSafety
        import pyttsx3
        import os

        # Handle uploaded video file
        uploaded_file = request.FILES['video']
        video_path = f'APP/static/uploads/{uploaded_file.name}'  # Save to static folder

        # Ensure directory exists
        os.makedirs(os.path.dirname(video_path), exist_ok=True)

        with open(video_path, 'wb+') as destination:
            for chunk in uploaded_file.chunks():
                destination.write(chunk)

        cap = cv2.VideoCapture(video_path)
        model = YOLO('APP/best.pt')
        classnames = ['helmet', 'head', 'person']
        frame_number = 2

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            frame = cv2.resize(frame, (640, 480))
            result = model(frame, stream=True)

            for info in result:
                boxes = info.boxes
                for box in boxes:
                    confidence = box.conf[0]
                    confidence = math.ceil(confidence * 100)
                    Class = int(box.cls[0])
                    if confidence > 50:
                        x1, y1, x2, y2 = map(int, box.xyxy[0])
                        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 5)
                        cvzone.putTextRect(frame, f'{classnames[Class]} {confidence}%', [x1 + 8, y1 + 100],
                                           scale=1.5, thickness=2)

                        A = ""
                        if classnames[Class] == "helmet":
                            A = "WEARED HELMET"
                        elif classnames[Class] == "head":
                            A = "NOT WEARED HELMET"
                        elif classnames[Class] == "person":
                            A = "PERSON DETECTED"

                        if A:
                            engine = pyttsx3.init()
                            engine.say(A)
                            engine.runAndWait()
                            frame_number += 1
                            coordinates = f'({x1}, {y1}) to ({x2}, {y2})'
                            detected_safety = DetectedSafety(
                                frame_number=frame_number,
                                class_name=classnames[Class],
                                confidence=confidence,
                                coordinates=coordinates
                            )
                            detected_safety.save()
                            print(f"Detected: {classnames[Class]}, Confidence: {confidence}, Coordinates: {coordinates}")

            cv2.imshow('frame', frame)
            if cv2.waitKey(1) & 0xFF == 27:
                break

        cap.release()
        cv2.destroyAllWindows()
        saved_Safety = DetectedSafety.objects.all()

        return render(request, '10_Deploy.html', {"saved_Safety": saved_Safety, "video_path": video_path})
    else:
        return render(request, '10_Deploy.html')
from django.shortcuts import render
import numpy as np
import pyttsx3


import cv2
import pytesseract

def Deploy_11(request):
    if request.method == 'POST':
         

        cap = cv2.VideoCapture(0)
        noPlateCascade = cv2.CascadeClassifier('C:/Users/sarat/Music/B4173/Deploy/PROJECT/haarcascade_russian_plate_number.xml')
        pytesseract.pytesseract.tesseract_cmd = r'C:\Users\sarat\Music\B4173\Deploy\PROJECT\Tesseract-OCR\tesseract.exe'

        while True:
            success, img = cap.read()
            imgGray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
            nPlates = noPlateCascade.detectMultiScale(imgGray,1.1,3)
            for (x, y, w, h) in nPlates:
                area = w*h
                if area > 500:
                    cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),4)
                    imgRoi = img[y:y+h,x:x+w]
                    img_rgb = cv2.cvtColor(imgRoi, cv2.COLOR_BGR2RGB)
                    numberPlate = pytesseract.image_to_string(img_rgb)
                    if len(numberPlate)>=7:
                        print(numberPlate)
                    cv2.putText(img,'Number Plate',(x,y-5),cv2.FONT_HERSHEY_COMPLEX_SMALL,1,(0,255,0),2)
                    cv2.imshow('ROI',imgRoi)
            cv2.imshow('Number Plate Detection',img)
            if cv2.waitKey(1) & 0xff==ord('q'):
                break
        
        
        return render(request, '11_Deploy.html', {"PREDICTION":cv2.imshow('img', img)})
    
    else:
        return render(request, '11_Deploy.html')
        
def Per_Database_10(request):
    models = DetectedSafety.objects.all()
    return render(request, '10_Per_Database.html', {'models':models})

def Logout(request):
    logout(request)
    return redirect('Login_3')
