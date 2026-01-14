import math
import re
safe_dict = {
    'sin': math.sin,
    'cos': math.cos,
    'tan': math.tan,
    'pi': math.pi,
	'sqrt': math.sqrt,
	'log': math.log10,
	'ln': math.log,
	'e': math.e,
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
    
def evalComplexSymbols(inputlist):
	for i in range(len(inputlist)):
		if "!" in inputlist[i]:
			factoralstr=inputlist[i].replace("!", "")
			inputlist[i]=factoral(factoralstr)
		elif "%" in inputlist[i]:
			percentstr=inputlist[i].replace("%", "")
			result = int(percentstr)/100
			inputlist[i]=result
	return inputlist
	
def evaluate(userInput):
	userInput=userInput.replace("^","**")
	userInput=evalComplexSymbols(makelistofExpresions(userInput))
	userInput=''.join(str(item) for item in userInput)
	return(eval(userInput, globals=safe_dict))