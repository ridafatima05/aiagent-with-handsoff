from agents import function_tool

@function_tool
def addition(n1:int,n2:int)-> str:
    """This is Addition function
    arg:
    n1: init
    n2: init
    return str

"""
    print("Addition tool fire...")
    return f"your answer is {n1+n2}"
    