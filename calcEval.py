import math
import re
safe_dict = {
    'sin': math.sin,
    'cos': math.cos,
    'tan': math.tan,
    'pi': math.pi,
}
def factoral(n):
	n=int(n)
	
	if n ==0 or n ==1:
		return 1
	elif n>1:
		return n *factoral(n-1)
	else:
		print("error n cannot be negitave")

def makelistofExpresions(inputString):
    delimiters_pattern = r'([+-/*()])'
    result = re.split(delimiters_pattern, inputString)
    return list(filter(None, result))
    
def evalfactorals(inputlist):
	for i in range(len(inputlist)):
		if "!" in inputlist[i]:
			factoralstr=inputlist[i].replace("!", "")
			inputlist[i]=factoral(factoralstr)
	return inputlist
	
def evaluate(userInput):
	#userInput = inputText_box.get("1.0", "end-1c")
	userInput=userInput.replace("^","**")
	userInput=evalfactorals(makelistofExpresions(userInput))
	userInput=''.join(str(item) for item in userInput)
	return(eval(userInput, globals=safe_dict))