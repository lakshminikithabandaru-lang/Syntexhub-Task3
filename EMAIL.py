import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import smtplib
import csv
import os
from email.message import EmailMessage

# Global variables
csv_file_path = ""
attachment_path = ""


def browse_csv():
    global csv_file_path
    csv_file_path = filedialog.askopenfilename(
        filetypes=[("CSV Files", "*.csv")]
    )
    csv_label.config(text=os.path.basename(csv_file_path))


def browse_attachment():
    global attachment_path
    attachment_path = filedialog.askopenfilename()
    attachment_label.config(text=os.path.basename(attachment_path))


def log_message(msg):
    log_area.insert(tk.END, msg + "\n")
    log_area.see(tk.END)
    root.update()


def send_emails():
    sender_email = email_entry.get()
    app_password = password_entry.get()
    subject = subject_entry.get()
    message_body = message_text.get("1.0", tk.END)

    if not sender_email or not app_password:
        messagebox.showerror("Error", "Enter Email and App Password")
        return

    if not csv_file_path:
        messagebox.showerror("Error", "Select CSV File")
        return

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, app_password)

        sent_count = 0

        with open(csv_file_path, newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            for row in reader:
                recipient_name = row["name"]
                recipient_email = row["email"]

                msg = EmailMessage()
                msg["From"] = sender_email
                msg["To"] = recipient_email
                msg["Subject"] = subject

                personalized_message = (
                    f"Hello {recipient_name},\n\n"
                    f"{message_body}\n\n"
                    "Regards"
                )

                msg.set_content(personalized_message)

                # Add attachment
                if attachment_path:
                    with open(attachment_path, "rb") as f:
                        file_data = f.read()
                        file_name = os.path.basename(attachment_path)

                    msg.add_attachment(
                        file_data,
                        maintype="application",
                        subtype="octet-stream",
                        filename=file_name
                    )

                try:
                    server.send_message(msg)
                    sent_count += 1
                    log_message(f"✓ Sent to {recipient_email}")

                except Exception as e:
                    log_message(f"✗ Failed: {recipient_email} - {e}")

        server.quit()

        messagebox.showinfo(
            "Success",
            f"Emails sent successfully: {sent_count}"
        )

    except Exception as e:
        messagebox.showerror("SMTP Error", str(e))


# ---------------- GUI ----------------

root = tk.Tk()
root.title("Email Sender Bot")
root.geometry("700x650")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Email Sender Bot",
    font=("Arial", 20, "bold")
)
title.pack(pady=10)

# Email
tk.Label(root, text="Gmail Address").pack()
email_entry = tk.Entry(root, width=50)
email_entry.pack(pady=5)

# Password
tk.Label(root, text="Gmail App Password").pack()
password_entry = tk.Entry(root, width=50, show="*")
password_entry.pack(pady=5)

# Subject
tk.Label(root, text="Email Subject").pack()
subject_entry = tk.Entry(root, width=50)
subject_entry.pack(pady=5)

# Message
tk.Label(root, text="Message").pack()
message_text = tk.Text(root, width=60, height=10)
message_text.pack(pady=5)

# CSV File
csv_btn = tk.Button(
    root,
    text="Select CSV File",
    command=browse_csv
)
csv_btn.pack(pady=5)

csv_label = tk.Label(root, text="No CSV Selected")
csv_label.pack()

# Attachment
attach_btn = tk.Button(
    root,
    text="Select Attachment",
    command=browse_attachment
)
attach_btn.pack(pady=5)

attachment_label = tk.Label(root, text="No Attachment Selected")
attachment_label.pack()

# Send Button
send_btn = tk.Button(
    root,
    text="Send Emails",
    bg="green",
    fg="white",
    font=("Arial", 12, "bold"),
    command=send_emails
)
send_btn.pack(pady=15)

# Log Area
tk.Label(root, text="Logs").pack()

log_area = scrolledtext.ScrolledText(
    root,
    width=80,
    height=12
)
log_area.pack(pady=10)

root.mainloop()