Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
==== No Subprocess ====

WARNING: Running IDLE without a Subprocess is deprecated
and will be removed in a later version. See Help/IDLE Help
for details.

>>> try: 
... numerator = float(input("Enter numerator: ")) 
... denominator = float(input("Enter denominator: ")) 
... result = numerator / denominator   
... print(f"Result: {result}") 
... except ZeroDivisionError: 
... print("Error: Division by zero is not allowed!") 
... except ValueError: 
... print("Error: Please enter valid numbers.") 
... finally: 
