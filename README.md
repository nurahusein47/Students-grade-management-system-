Student Grade Management System

A Python-based program designed to manage student academic records by collecting marks, calculating averages, and assigning grades using a structured grading system from A+ to F.

Objective

This project is designed to manage student academic records by collecting marks, calculating averages, and assigning grades using a structured grading system (A+ to F). It demonstrates programming logic, data handling, and basic analytical thinking.

Features

· Input multiple students dynamically
· Collect marks for 5 subjects (Math, Physics, Chemistry, Biology, English)
· Calculate average score
· Assign academic grade (A+ to F system)
· Store student data using lists and dictionaries
· Display clean, formatted reports

Tech Stack

· Python 3.x
· Command-line interface

Installation

1. Make sure Python 3 is installed on your system.
2. Save the code file as student_grade_manager.py.
3. Run the script:
  
   python student_grade_manager.py
   
Usage

1. Launch the program.
2. Enter the number of students you want to process.
3. For each student, enter:
   · Student name
   · Marks for 5 subjects (Math, Physics, Chemistry, Biology, English)
4. The program calculates the average and assigns a grade.
5. At the end, a formatted report displays all student records.

Grading System

Average Score Grade
90 and above A+
85 – 89 A
80 – 84 A-
75 – 79 B+
70 – 74 B
65 – 69 B-
60 – 64 C+
50 – 59 C
45 – 49 C-
40 – 44 D
Below 40 F

Sample Output

Enter number of students: 2

========================================
Student 1
========================================
Enter student name: Nura
Enter Math mark: 90
Enter Physics mark: 83
Enter Chemistry mark: 90
Enter Biology mark: 84
Enter English mark: 90

========================================
Student 2
========================================
Enter student name: Ali
Enter Math mark: 40
Enter Physics mark: 45
Enter Chemistry mark: 50
Enter Biology mark: 35
Enter English mark: 30

========================================
     STUDENT FINAL REPORT
========================================

Name : Nura
Average : 87.40
Grade : A

Name : Ali
Average : 40.00
Grade : D

Concepts Used

· Variables
· Input/Output handling
· Loops (for)
· Conditional statements (if / elif / else)
· Lists and dictionaries
· Formatted strings (f-strings)
· Basic data processing

Algorithm

1. Create an empty list to store all student records
2. Ask user how many students they want to enter
3. Loop once for each student:
   · Input student name
   · Input marks for 5 subjects (Math, Physics, Chemistry, Biology, English)
   · Calculate average of all subjects
   · Assign grade based on average score using the grading system
   · Store all student information in a dictionary
   · Add the dictionary to the students list
4. Display the final report with all student results

What I Learned

· How to process multiple inputs using loops
· How to apply conditional logic for decision making
· How to structure data using lists and dictionaries
· How to format output professionally using f-strings
· How to build a complete mini data management system

Future Improvements

· Add GPA calculation system
· Save data to file (CSV/TXT)
· Add ranking system (1st, 2nd, 3rd)
· Allow dynamic subject input
· Build graphical interface version

Conclusion

This project demonstrates my ability to design structured programming solutions using Python. It reflects foundational skills in data processing, logic building, and problem-solving, which are essential for studying Applied Mathematics and Artificial Intelligence.

The Author

Nura Husein
Student / Beginner Python Developer

This project was developed as part of a learning exercise to strengthen programming fundamentals. Passionate about building small, useful tools and gradually moving into real-world applications.


· GitHub: nurahusein47
· Goal: Continue improving and building more interactive systems with databases and GUIs.


Acknowledgments

· Inspired by the need to manage student academic records efficiently.
· Thanks to Python practice projects that helped build this system.


Version

v1.0 – Basic student grade management with 5 subjects and A+ to F grading system (command-line based)


License

This project is for educational purposes only.
