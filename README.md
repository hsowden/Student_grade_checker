
# Student Grade Tracker

A command-line application for managing student grades, calculating averages, and converting numeric grades to letter grades.

## Features

- **Add Students** - Create new student records
- **Add Grades** - Record grades for existing students
- **Calculate Average** - Compute the average grade for a student
- **Find Highest Grade** - Identify the best grade for a student
- **Convert to Letter Grade** - Convert numeric grades (0-100) to letter grades (A-F)
- **Save Grades** - Export student data to a file
- **Load Grades** - Import student data from a file

## Installation

Requires Python 3.6+

## Usage

Run the program:
```bash
python Student_Grade_Tracker.py
```

A menu will appear with the following options:

### 1. Add Student
Enter a student's name to create a new record.

### 2. Add Grade
Select a student and enter a numeric grade (0-100).

### 3. Calculate Average
View the average grade for a student based on all their recorded grades.

### 4. Find Highest Grade
Display the highest grade a student has received.

### 5. Convert to Letter Grade
Convert a numeric grade to its letter equivalent:
- 90-100: A
- 80-89: B
- 70-79: C
- 60-69: D
- Below 60: F

### 6. Save Grades
Export all student records and grades to a text file. Grades are stored in the format:
```
Name:grade1,grade2,grade3
```

### 7. Load Grades
Import student records from a previously saved file.

### 8. Exit
Quit the application.

## Example Workflow

```
1. Add student
2. Add grade
3. Calculate average
4. Find highest grade
5. Convert to letter grade
6. Save grades
7. Load grades
8. Exit
Enter your choice: 1
Enter student name: Alice
> Student added

Enter your choice: 2
Enter student name: Alice
Enter grade: 95
> Grade added

Enter your choice: 3
Enter student name: Alice
Average grade for Alice: 95.0

Enter your choice: 8
> Exiting...
```

## File Format

When saving grades, files are created in the format:
```
John:85,90,88
Sarah:92,95,91
```

Each line contains a student's name followed by a colon and their grades separated by commas.

## Notes

- Grade values should be numeric (integers or decimals)
- Student names are case-sensitive
- Empty grade lists return an average of 0
- If a student is not found, the program will display an error message
