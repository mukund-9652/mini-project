import os
import smtplib
department_lib={"water":os.environ.get("WATER_DEPT_EMAIL"),"EB":os.environ.get("EB_DEPT_EMAIL")}
#department_name="current"
#message="No current in my area."

def mail_to_department(department,number,message):
    try: 
        #Create your SMTP session 
        smtp = smtplib.SMTP('smtp.gmail.com', 587) 

    #Use TLS to add security 
        smtp.starttls() 

        #User Authentication m
        smtp.login(os.environ["MAIL_USERNAME"], os.environ["MAIL_PASSWORD"])

        #Defining The Message 
        message = "Respect Sir,\nThere has been a complaint \nMobile:"+number+"\nComplaint: "+message+".\nKindly do the needfull within 3 days.\n\nRegards,\nAutomated-Mail"

        #Sending the Email
        smtp.sendmail(os.environ["MAIL_USERNAME"], department_lib[department], message)

        #Terminating the session 
        smtp.quit() 
        print ("Email sent successfully!") 

    except Exception as ex: 
        print("Something went wrong....",ex)
