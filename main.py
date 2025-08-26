from pyscript import document

def Operation(event):

    num1 = float(document.getElementById("num1").value)
    num2 = float(document.getElementById("num2").value)

    # Computes the average of the two numbers
    result = (num1 + num2) / 2

    # Shows the result in the HTML element with ID 'result'
    document.getElementById("result").innerText = "Average: " + str (result)