# We will deploy using Netlify Serverless Functions (Python)

import os
import json
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from urllib.parse import parse_qs

def handler(event, context):
    """
    This is the serverless function that Netlify runs when our form is submitted.
    """
    
    # Ensure it's a POST request
    if event['httpMethod'] != 'POST':
        return {
            'statusCode': 405,
            'body': 'Method Not Allowed'
        }

    try:
        # Parse the incoming JSON body
        body = json.loads(event['body'])
        receiver_email = body.get('email')

        if not receiver_email:
            return {
                'statusCode': 400,
                'body': json.dumps({'error': 'Email address is required'})
            }

        # 1. We get these secrets from Netlify Environment Variables
        # This keeps your password completely safe!
        sender_email = os.environ.get('SENDER_EMAIL')
        sender_password = os.environ.get('SENDER_APP_PASSWORD')
        # The URL where this site is hosted (e.g. https://my-funny-mail.netlify.app)
        site_url = os.environ.get('URL', '') 

        if not sender_email or not sender_password:
            print("Missing Env Vars - Email:", sender_email)
            return {
                'statusCode': 500,
                'body': json.dumps({'error': 'Server configuration missing. Contact the owner.'})
            }

        # 2. Setup the Email
        message = MIMEMultipart("alternative")
        message["Subject"] = "I need your expert opinion on something... 🤔"
        message["From"] = sender_email
        message["To"] = receiver_email

        # The interactive Q/A link points to the qa.html file on the same Netlify site
        qa_link = f"{site_url}/qa_website.html"

        html_body = f"""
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
                            <a href="{qa_link}" target="_blank" style="background: linear-gradient(135deg, #a855f7, #ec4899); color: #ffffff; text-decoration: none; padding: 16px 32px; border-radius: 30px; font-weight: bold; font-size: 18px; display: inline-block;">Unlock the Mysteries 🚀</a>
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

        message.attach(MIMEText(html_body, "html"))

        # 3. Send the Email via SMTP
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, receiver_email, message.as_string())
        server.quit()

        # Return success to the frontend
        return {
            'statusCode': 200,
            'body': json.dumps({'message': 'Magic sent successfully!'})
        }

    except smtplib.SMTPAuthenticationError:
        return {
            'statusCode': 401,
            'body': json.dumps({'error': 'Server failed to authenticate with Gmail.'})
        }
    except Exception as e:
        print(f"Error: {e}")
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
