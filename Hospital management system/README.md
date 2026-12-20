# 🏥 City Hospital - Patient Manager

This is one of my early Python projects. I made it in **September** 2026.

It is a small program that works in the terminal (the command line). It helps to keep a list of patients in a hospital.

> This is a practice project. Please do not enter real patient information.

## What it can do

When you run the program, you see a menu:

```
---CITY HOSPITAL---

1.Add Patient
2.Show Patients
3.Search Patient
4.Remove Patient
5.Exit
```

| Choice | What it does |
|--------|--------------|
| 1 - Add Patient | Adds a new patient with name, age and disease. It does not allow the same name twice. |
| 2 - Show Patients | Shows the full list of patients. |
| 3 - Search Patient | Looks for a patient by name and shows their age and disease. It does not matter if you use capital or small letters. |
| 4 - Remove Patient | Removes a patient from the list. |
| 5 - Exit | Closes the program. |

If you type a wrong choice, the program says "Invalid choice" and shows the menu again.

The program starts with a few example patients, so you can try it right away.

## How to run it

You need [Python 3](https://www.python.org/downloads/) on your computer.

Open a terminal in this folder and run:

```bash
python hospital_management.py
```

> Change `hospital_management.py` to the real name of your file.

## Example

```
---CITY HOSPITAL---

1.Add Patient
2.Show Patients
3.Search Patient
4.Remove Patient
5.Exit

Enter your Choice: 3
Enter name: ali
Yes! patient is in list.. Age: 21, Disease: Fever
```

## What I learned from this project

- Keeping data in a **list** of **dictionaries** (name, age and disease for each patient)
- Using a **tuple** for the menu
- Writing my own **functions** with `def` to keep the code clean
- Using `for` loops to look through the list
- Making a menu that keeps running with a `while True` loop
- Comparing text without worrying about capital letters, using `.lower()`
- Adding and removing items with `.append()` and `.remove()`
- Stopping a function early with `return`, and stopping a loop with `break`
- Printing neat messages with f-strings

## Ideas to make it better (for the future)

- [ ] Make "Remove Patient" ignore capital and small letters, like the search does
- [ ] Stop the program from crashing if someone types letters for the age
- [ ] Save the patients in a file, so the list is not lost when the program closes
- [ ] Let the user edit a patient's details
- [ ] Add a patient ID number

## About me

Made by **Safina Usman**, as part of my coding journey. I am learning step by step, one project at a time. 🚀
