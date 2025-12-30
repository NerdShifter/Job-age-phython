age = 0
Has_job_application = None

while Has_job_application is None:
    Has_job_application = input("Do you want a job application? Respond with 'Yes' or 'No' ")
    if Has_job_application == "Yes":
        Has_job_application = True
    elif Has_job_application == "No":
        Has_job_application = False
    else:
        Has_job_application = None
        print("Respond with Yes or No")

option = 1

while age < 18:
    try:
        age_input = input("How old are you??? ")
        age = int(age_input)
        print("Your age is ", age)
    except:
        print("ENTER A NUMBER")
        continue

    if age < 18 and Has_job_application:
        Option = 2
        break
    elif age < 18 and not Has_job_application:
        Option = 3
        break

if option == 1 and Has_job_application:
	print("YOU ARE READY FOR A JOB!!!!!")
elif option == 2:
	print("Sorry you cant work yet.")
elif option == 3:
	print("Don't worry about a job yet!")
else:
	print("You're still ready to be employed.")
