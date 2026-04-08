import smtplib

# Define the sender and recipient email address (sending to self in this case)
email = "example@gmail.com"

subject = input("subject: \n")
message = input("body: \n")

text = f"Subject: {subject}\n\n{message}"
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()

# Authenticate with the server using your email and a generated Google App Password
server.login(email, "secret")

server.sendmail(email, email, text)
server.quit()

print("email sent")
