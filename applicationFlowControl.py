from datetime import datetime

print("miccru0585 Spreadsheet Automation Meni")
print("Choose a number from the following options")

menu_options = ["Input Data", "View Current Data", "Generate Report"]

for i in range(len(menu_options)):
    print(i + 1, menu_options[i])

choice = input()

if choice in ["1", "2", "3"]:
    print("You selected", choice, "at", datetime.now())
else:
    print("Error: invalid choice selected")
