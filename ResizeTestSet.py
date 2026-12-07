import glob
from os import listdir
import splitfolders

alphabet = ["A", "AE", "B","C","D","E","F","G","H","I","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y"]
i = 0

testSetList = glob.glob("Test\\*")
print(testSetList)

listOfImageNum = []

for i in range(len(alphabet)):
    print(len(glob.glob(f"{testSetList[i]}\\*")))
    listOfImageNum.append((len(glob.glob(f"{testSetList[i]}\\*"))))

print(listOfImageNum)    

print(min(listOfImageNum))

def splitTest (originalData,dataSetFolder):
    input_folder = originalData #Enter Input Folder
    output = dataSetFolder #Enter Output Folder

    splitfolders.fixed(input_folder, output=output, seed=23421, fixed=(min(listOfImageNum)), shuffle=True)


for i in range(len(alphabet)):

    currentLetter = alphabet[i]
    originalData = (f"Test\\{currentLetter}")
    dataSetFolder = (f"Outputs\\Sorted Image DataSet\\{currentLetter}")

    splitTest(originalData, dataSetFolder)
    
    print (i)
print ("DataSet Done Being Split")

for i in range(len(alphabet)):
    print(len(glob.glob(f"Outputs\\Sorted Image DataSet\\{alphabet[i]}\\val\\*")))
   


"""
for x in len(testSetList):
    currentFile = x
    testSetListIndex.append(x)

print(testSetList.index(min(testSetList)))
"""