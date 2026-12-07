import cv2
import glob
import os
import shutil
import numpy as np
import splitfolders
alphabet = ["A","B","C","D","E","F","G","H","I","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","AE"]
i=0



def splitTest (originalData,dataSetFolder):
    input_folder = originalData #Enter Input Folder
    output = dataSetFolder #Enter Output Folder

    splitfolders.ratio(input_folder, output=output, seed=23421, ratio=(0.8,0.2), shuffle=True)



for i in range(len(alphabet)):

    currentLetter = alphabet[i]
    originalData = (f"Outputs\\Image DataSet\\{currentLetter}")
    dataSetFolder = (f"Outputs\\Sorted Image DataSet\\{currentLetter}")

    splitTest(originalData, dataSetFolder)
    
    print (i)
print ("DataSet Done Being Split")


