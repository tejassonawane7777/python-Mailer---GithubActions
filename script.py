import smtplib
from email.mine.text import MIMEText # MIMEText  is class for generating text/plain MIME documents
from email.mime.multipart import MIMEMultipart # MIMEMultipart is class that represents  the email message which can contain multiple parts
import os # for accessing environment variables

def send_email(workflow_name, repo_name,workflow_run_id):
    # Email details
    sender_email = os.getenv('SENDER_EMAIL')
    sender_password = os.getenv('SENDER_PASSWORD')
    reciver_email = os.getenv('RECIVER_EMAIL')


    #Email message
    subject = f"Workflow {workflow_name} in repository {repo_name} has completed"

    body = f"Hi, the workflow {workflow_name} failed in the repository {repo_name}. Please check the logs for more details.\n More details:\nRun ID:{workflow_run_id}"


    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = reciver_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    try:
        # Connect to the SMTP server
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls() # Upgrade the connection to a secure encrypted SSL/TLS connection
        server.login(sender_email, sender_password)

        # Send the email
        server.send_message(msg)
        print("Email sent successfully!")
    except Exception as e:
        print(f"failed to send email: {e}")

send_email(os.getenv('WORKFLOW_NAME'), os.getenv('REPO_NAME'), os.getenv('WORKFLOW_RUN_ID'))