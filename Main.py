from pyscript import display, document

def adding_numbers(e): #put e for the event handler.
        
    num1  = float(document.getElementById("input1").value) #get the value of input1
        
    num2 = float(document.getElementById("input2").value) #get the value of input2
        
    sum = num1 + num2 #add the two numbers

    avg = sum / 2 #find the average of the two numbers

    if avg >= 75: #if the average is greater than or equal to 75

        document.getElementById("output1").innerHTML = f"Your average is {avg}, you passed!" #display the average in output1

    else: #if the average is less than 75

        document.getElementById("output1").innerHTML = f"Your average is {avg}, you failed..." #display the average in output1
        
    e.preventDefault() #prevent the page from reloading after clicking the button