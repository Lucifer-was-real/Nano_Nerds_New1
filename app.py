from flask import Flask, render_template, request, redirect, flash
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email_validator import validate_email, EmailNotValidError

app = Flask(__name__)
app.secret_key = 'paneer'  # Required for flashing messages

# SMTP configuration
SMTP_SERVER = 'pro.turbo-smtp.com'
SMTP_PORT = 587
EMAIL_ADDRESS = 'clashxterminator@gmail.com'
EMAIL_PASSWORD = 'zKSRKYrO'  # Use environment variables for production security

# Route for the HTML form
@app.route('/')
def index():
    return render_template('index.html')

# Route for form submission
@app.route('/submit_form', methods=['POST'])
def submit_form():
    try:
        # Get the form data
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        # Validate the email
        try:
            valid = validate_email(email)  # Validate and get email object
            email = valid.email  # Replace with the normalized email
        except EmailNotValidError as e:
            flash(f"Invalid email address: {e}")
            return redirect('/')

        # Create the email content
        subject = f"Form Submission from {name}"
        body = f"Name: {name}\nEmail: {email}\nMessage: {message}"

        # Send the email
        send_email(subject, body)

        flash('Your message has been sent successfully!', 'success')
        return redirect('/')
    except Exception as e:
        flash(f"An error occurred: {e}", 'error')
        return redirect('/')

def send_email(subject, body):
    msg = MIMEMultipart()
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = 'souradipdas806@gmail.com'  # The recipient's email
    msg['Subject'] = subject

    # Attach the body of the email to the MIMEText object
    msg.attach(MIMEText(body, 'plain'))

    # Send the email using SMTP
    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()  # Secure the connection
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.sendmail(EMAIL_ADDRESS, 'souradipdas806@gmail.com', msg.as_string())
        server.quit()
        print("Email sent successfully!")
    except Exception as e:
        print(f"Failed to send email: {e}")

if __name__ == '__main__':
    app.run(debug=True)
