# Q36: Dictionary of student details
def main():
    student = {"roll_number": 250000101034, "name": "Divyansh Kharayat", "marks": 88.5}
    print("Student details:", student)
    for key, value in student.items():
        print(key, ":", value)


if __name__ == "__main__":
    main()
