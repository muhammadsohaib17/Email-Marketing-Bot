import pandas as pd
import smtplib


memail="msk1734811@gmail.com"
app_pass= "gpcyuhixmtdppnrc"

data= pd.read_excel("Book1.xlsx")

emails=data['Emails'].values

# print(emails)

server=smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(memail, app_pass)

sub= "Demo mail"
message= "Hi, How are you, who is it going (job/Study)"

body= f"Subject {sub}\n\n{message}"

for email in emails:
    server.sendmail(memail, email, body)
server.quit()
print("All done")