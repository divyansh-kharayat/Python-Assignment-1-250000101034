# Q48: print() with multiple variables and formatted output
def main():
    name = "Divyansh"
    roll = 250000101034
    marks = 88.5
    print("Name:", name, "Roll:", roll, "Marks:", marks)
    print("Name: {} | Roll: {} | Marks: {}".format(name, roll, marks))
    print(f"Name: {name} | Roll: {roll} | Marks: {marks}")


if __name__ == "__main__":
    main()
