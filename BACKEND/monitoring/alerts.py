import smtplib
from email.mime.text import MIMEText

def send_email_alert(subject, message):

    sender = "sharmilaveeramalla@gmail.com"
    receiver ="sharmilaveeramalla@gmail.com"   
    password = "yxoh smpz kajv ztpe"

    msg = MIMEText(message)
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = receiver

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender, password)
    server.sendmail(sender, receiver, msg.as_string())
    server.quit()

    print("Email sent successfully!")