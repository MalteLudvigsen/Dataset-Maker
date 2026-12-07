import cv2

alphabet = ["A","B","C","D","E","F","G","H","I","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","AE"]
i=0


currentPerson = "p9" #Change this for each person 

for i in range (len(alphabet)):
    currentLetter = alphabet[i]
    vid = cv2.VideoCapture(f"Videos\\Alphabet Dataset\\Alphabet - {currentPerson}\\{currentLetter}.mp4")

    folder = f"Outputs\\Image DataSet\\{currentLetter}\\"
    
    print(i)

    count, success = 0, True
    while success:
        success, image = vid.read() # Read frame
        if success: 
            cv2.imwrite(f"{folder}{currentPerson}_{currentLetter}{count}.jpg", image) # Save frame
            count += 1
            

vid.release()
print(f"{currentPerson}, Job Done")