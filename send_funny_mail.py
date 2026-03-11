import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import getpass
import os

def send_funny_mail(sender_email, sender_password, receiver_email, website_url):
    # Set up the MIME
    message = MIMEMultipart("alternative")
    message["Subject"] = "I need your expert opinion on something... 🤔"
    message["From"] = sender_email
    message["To"] = receiver_email

    # Plain text fallback
    text = f"""
    Hey!
    
    I've been thinking about some really important questions and I need your opinion.
    Because regular emails are boring, I built something interactive for you.
    
    Click here to see them: {website_url}
    
    Cheers!
    """

    # Attractive HTML email body
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
    </head>
    <body style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f4f4f5; margin: 0; padding: 40px 0;">
        <table align="center" border="0" cellpadding="0" cellspacing="0" width="100%" max-width="600" style="max-width: 600px; background-color: #ffffff; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px rgba(0,0,0,0.1); margin: auto;">
            <tr>
                <td style="padding: 40px; text-align: center; background: linear-gradient(135deg, #a855f7, #ec4899);">
                    <h1 style="color: #ffffff; margin: 0; font-size: 28px;">Hey! I have some questions... 🤔</h1>
                </td>
            </tr>
            <tr>
                <td style="padding: 40px; color: #3f3f46; font-size: 16px; line-height: 1.6;">
                    <p>I was just sitting here thinking about the mysteries of the universe, and I realized I desperately need your expert opinion on a few highly critical things.</p>
                    <p>Because regular emails are boring, I built something interactive just for you!</p>
                    
                    <div style="text-align: center; margin-top: 40px; margin-bottom: 20px;">
                        <!-- Standard 'http' or 'https' URLs are universally clickable in emails -->
                        <a href="{website_url}" target="_blank" style="background: linear-gradient(135deg, #a855f7, #ec4899); color: #ffffff; text-decoration: none; padding: 16px 32px; border-radius: 30px; font-weight: bold; font-size: 18px; display: inline-block;">Unlock the Mysteries 🚀</a>
                    </div>
                </td>
            </tr>
            <tr>
                <td style="padding: 20px; text-align: center; background-color: #fafafa; border-top: 1px solid #e4e4e7; color: #a1a1aa; font-size: 14px;">
                    <p style="margin: 0;">Prepare to have your mind blown. 🤯</p>
                </td>
            </tr>
        </table>
    </body>
    </html>
    """

    message.attach(MIMEText(text, "plain"))
    message.attach(MIMEText(html, "html"))

    try:
        print("\nConnecting to email server...")
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()  # Secure the connection
        
        print("Logging in...")
        server.login(sender_email, sender_password)
        
        print("Sending email...")
        server.sendmail(sender_email, receiver_email, message.as_string())
        
        server.quit()
        print("✅ Email sent successfully! 🎉")
    except smtplib.SMTPAuthenticationError:
        print("❌ Authentication Error: Failed to login. Did you use the 16-letter App Password?")
    except Exception as e:
        print(f"❌ Failed to send email. Error: {e}")

if __name__ == "__main__":
    print("========================================")
    print("       Funny Mail Sender Script 🚀      ")
    print("========================================\n")
    print("IMPORTANT: If you are using Gmail, you MUST use an 'App Password' instead of your regular password.")
    
    sender_email = input("Enter your email address (e.g., your_email@gmail.com): ")
    sender_password = getpass.getpass("Enter your 16-letter App Password (input will be hidden): ")
    receiver_email = input("Enter your friend's email address: ")
    website_url = input("Enter the hosted URL of the Q/A game (e.g. your tiiny.host link): ")

    if not website_url.strip():
        website_url = "https://example.com"
        print("No URL provided, defaulting to https://example.com")

    send_funny_mail(sender_email, sender_password, receiver_email, website_url)
