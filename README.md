Final project from course: "Programming in Python" - BMI CALCULATOR - by Bartłomiej Gorczyca  

Project Description: 

The project consists of creating an interactive application based on the Tkinter library that allows the user to calculate their Body Mass Index (BMI) based on data entered regarding height and weight. The program aims to provide the user with quick information about their weight status in relation to the BMI indicator.

Application Scope:

- User interface with text fields for entering weight (in kilograms) and height (in centimeters).

- Validation of input data by checking the correctness of entered numbers.

- Calculation of BMI index based on correct input data.

- Display of BMI result and assignment to one of the categories:

    Starvation

    Emaciation
    
    Underweight
    
    Normal weight
    
    Overweight
    
    Obesity degree I, II, III

Informing the user about potential errors (e.g., missing data, incorrect data) using messages and appropriate labels.

Expected Results:

The user enters their data (height and weight), and the program calculates the BMI index and presents the result in a clear manner.
Based on the calculated BMI, the user receives a visual and textual message about their weight category (label background color depends on the category).
In case of entering incorrect data, the program informs the user about the required correction, preventing incorrect calculations.

Testing: 

The pytest and pytest-html libraries were used for the performed tests (to generate a report).