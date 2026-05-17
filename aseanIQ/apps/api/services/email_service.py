from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail


def send_email(to_email, subject, html_content):
    message = Mail(
        from_email="alerts@construction-ai.com",
        to_emails=to_email,
        subject=subject,
        html_content=html_content
    )

    sg = SendGridAPIClient("SENDGRID_API_KEY")
    sg.send(message)
