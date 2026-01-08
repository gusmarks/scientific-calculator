#calculaor version 2. 
import tkinter
import calcEval as CE
def InsertInInputTxtBox(string):
    inputText_box.config(state=tkinter.NORMAL)
    inputText_box.insert(tkinter.END,string)
    inputText_box.config(state=tkinter.DISABLED)
def evalWraper(inputString):
	result =CE.evaluate(inputString)
	outputText_box.config(state=tkinter.NORMAL)
	outputText_box.insert(tkinter.END,result)
	outputText_box.config(state=tkinter.DISABLED)

#mainscreen position and style details
mainscreen = tkinter.Tk()
mainscreen.title("calculaor")
mainscreen.geometry("500x500")
mainscreen.configure(bg='#90ee90')
#add three frames, each holding diferant elements. one for buttons, one for input, one for output
buttonFrame = tkinter.Frame(mainscreen)
intputFrame = tkinter.Frame(mainscreen)
outputFrame = tkinter.Frame(mainscreen)
#add frames to mainscreen, and specify positionand style details
buttonFrame.pack(padx=20, pady=10,fill = "x",expand = True)
intputFrame.pack(padx=20, pady=10,fill = "x",expand = True)
outputFrame.pack(padx=20, pady=10,fill = "x",expand = True)
#input frame holds a text box for the input and a button for evaluating
inputText_box = tkinter.Text(intputFrame, wrap="word",state=tkinter.DISABLED, height=1, width=40)
#evalueate button using the evaluate wraper to retuve the return value
evaluateButton=tkinter.Button(intputFrame, text="Evaluate", command =lambda:evalWraper(inputText_box.get("1.0", "end-1c")))

inputText_box.pack(padx=10,pady=10)
evaluateButton.pack(padx=10,pady=10)
#output frame holds just a textbox for the output
outputText_box = tkinter.Text(outputFrame, wrap="word",state=tkinter.DISABLED, height=1, width=10)
outputText_box.pack(padx=10,pady=10)
#add all three frames to the main screen


#buttons for the mathmatical symbols
plusButton = tkinter.Button(buttonFrame, text="+",width=3, command=lambda:InsertInInputTxtBox("+"))
minButton = tkinter.Button(buttonFrame, text="-",width=3, command=lambda:InsertInInputTxtBox("-"))
divideButton = tkinter.Button(buttonFrame, text="/",width=3, command=lambda:InsertInInputTxtBox("/"))
multiplyButton = tkinter.Button(buttonFrame, text="*",width=3, command=lambda:InsertInInputTxtBox("*"))
ExponantButton = tkinter.Button(buttonFrame, text="^",width=3, command=lambda:InsertInInputTxtBox("^"))
sinButton = tkinter.Button(buttonFrame, text="sin",width=3, command=lambda:InsertInInputTxtBox("sin("))
cosButton = tkinter.Button(buttonFrame, text="cos",width=3, command=lambda:InsertInInputTxtBox("cos("))
tanButton = tkinter.Button(buttonFrame, text="tan",width=3, command=lambda:InsertInInputTxtBox("tan("))
openPButton = tkinter.Button(buttonFrame, text="(",width=3, command=lambda:InsertInInputTxtBox("("))
ClosePButton = tkinter.Button(buttonFrame, text=")",width=3, command=lambda:InsertInInputTxtBox(")"))
factoralButton= tkinter.Button(buttonFrame, text="!",width=3, command=lambda:InsertInInputTxtBox("!"))

#buttons 0-9
zeroButton = tkinter.Button(buttonFrame, text="0",width=3, command=lambda:InsertInInputTxtBox("0"))
oneButton = tkinter.Button(buttonFrame, text="1",width=3, command=lambda:InsertInInputTxtBox("1"))
twoButton = tkinter.Button(buttonFrame, text="2",width=3, command=lambda:InsertInInputTxtBox("2"))
threeButton = tkinter.Button(buttonFrame, text="3",width=3, command=lambda:InsertInInputTxtBox("3"))
fourButton = tkinter.Button(buttonFrame, text="4",width=3, command=lambda:InsertInInputTxtBox("4"))
fiveButton = tkinter.Button(buttonFrame, text="5",width=3, command=lambda:InsertInInputTxtBox("5"))
sixButton = tkinter.Button(buttonFrame, text="6",width=3, command=lambda:InsertInInputTxtBox("6"))
sevenButton = tkinter.Button(buttonFrame, text="7",width=3, command=lambda:InsertInInputTxtBox("7"))
eightButton = tkinter.Button(buttonFrame, text="8",width=3, command=lambda:InsertInInputTxtBox("8"))
nineButton = tkinter.Button(buttonFrame, text="9",width=3, command=lambda:InsertInInputTxtBox("9"))

plusButton.grid(row="1",column="1")
minButton.grid(row="2",column="1")
divideButton.grid(row="3",column="1")
multiplyButton.grid(row="4",column="1")
ExponantButton.grid(row="5",column="1")
sinButton.grid(row="1",column="2")
cosButton.grid(row="2",column="2")
tanButton.grid(row="3",column="2")
openPButton.grid(row="4",column="2")
ClosePButton.grid(row="5",column="2")
factoralButton.grid(row="1",column="6")

oneButton.grid(row="1",column="3")
twoButton.grid(row="2",column="3")
threeButton.grid(row="3",column="3")
fourButton.grid(row="4",column="3")
fiveButton.grid(row="5",column="3")
sixButton.grid(row="1",column="4")
sevenButton.grid(row="2",column="4")
eightButton.grid(row="3",column="4")
nineButton.grid(row="4",column="4")
zeroButton.grid(row="5",column="4")

mainscreen.mainloop()
