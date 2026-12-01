
numberInput = 30
pathForInput = "/inputFiles"

inputName = "input"
inputExtension = ".txt"
fileName = "Problem"
fileExtension = ".py"
destinationPath = "inputFiles"
for number in range(1,numberInput):

    file = fileName + str(number) + fileExtension
    inputFile = inputName + str(number) + inputExtension
    print(file, inputFile)
    writeProgramFile = open(file, "w")
    boilerPlateCode = """with open("{}", "r") as inputFile:
    parsedInput = inputFile.readlines()""".format(inputFile)

    writeProgramFile.write(boilerPlateCode)
    writeProgramFile.close()
    writeInputFile = open(destinationPath + "/" + inputFile, "w")