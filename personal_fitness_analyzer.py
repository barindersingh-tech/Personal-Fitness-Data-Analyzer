import tkinter as tk
from tkinter import messagebox, filedialog
import numpy as np
import matplotlib.pyplot as plt
import csv
import os

# -------------------- FITNESS APP --------------------
class FitnessApp:
    def __init__(self, root, username, account_type):
        self.root = root
        self.username = username
        self.account_type = account_type
        self.root.title("Personal Fitness Data Analyzer")
        self.root.geometry("750x580")
        self.root.config(bg="#e6f2ff")

        self.data = []

        tk.Label(root, text=f"Welcome, {self.username} ({self.account_type} User)",
                 font=("Times New Roman", 16, "bold"),
                 bg="#99ccff", fg="black", relief="ridge").pack(fill="x", pady=10)

        frame = tk.Frame(root, bg="#e6f2ff")
        frame.pack(pady=10)

        tk.Label(frame, text="Height (cm):", bg="#e6f2ff").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(frame, text="Weight (kg):", bg="#e6f2ff").grid(row=1, column=0, padx=5, pady=5)
        tk.Label(frame, text="Calories Burned:", bg="#e6f2ff").grid(row=2, column=0, padx=5, pady=5)
        tk.Label(frame, text="Workout Duration (mins):", bg="#e6f2ff").grid(row=3, column=0, padx=5, pady=5)

        self.height_entry = tk.Entry(frame)
        self.weight_entry = tk.Entry(frame)
        self.calories_entry = tk.Entry(frame)
        self.duration_entry = tk.Entry(frame)

        self.height_entry.grid(row=0, column=1, padx=5, pady=5)
        self.weight_entry.grid(row=1, column=1, padx=5, pady=5)
        self.calories_entry.grid(row=2, column=1, padx=5, pady=5)
        self.duration_entry.grid(row=3, column=1, padx=5, pady=5)

        button_frame = tk.Frame(root, bg="#e6f2ff")
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Calculate BMI", command=self.calculate_bmi,
                  bg="#4da6ff", fg="white", width=15).grid(row=0, column=0, padx=10, pady=5)
        tk.Button(button_frame, text="Add Entry", command=self.add_entry,
                  bg="#4da6ff", fg="white", width=15).grid(row=0, column=1, padx=10, pady=5)
        tk.Button(button_frame, text="Plot Calories", command=self.plot_calories,
                  bg="#4da6ff", fg="white", width=15).grid(row=0, column=2, padx=10, pady=5)
        tk.Button(button_frame, text="Plot Duration", command=self.plot_duration,
                  bg="#4da6ff", fg="white", width=15).grid(row=0, column=3, padx=10, pady=5)

        tk.Button(button_frame, text="Save CSV", command=self.save_csv,
                  bg="#3385ff", fg="white", width=15).grid(row=1, column=1, padx=10, pady=5)
        tk.Button(button_frame, text="Load CSV", command=self.load_csv,
                  bg="#3385ff", fg="white", width=15).grid(row=1, column=2, padx=10, pady=5)

        # Premium-only buttons
        if self.account_type.lower() == "premium":
            tk.Button(button_frame, text="Avg Calories", command=self.avg_calories,
                      bg="#00b33c", fg="white", width=15).grid(row=2, column=1, padx=10, pady=5)
            tk.Button(button_frame, text="Avg Duration", command=self.avg_duration,
                      bg="#00b33c", fg="white", width=15).grid(row=2, column=2, padx=10, pady=5)
            tk.Button(button_frame, text="Export Report", command=self.export_report,
                      bg="#00b33c", fg="white", width=15).grid(row=2, column=3, padx=10, pady=5)

        self.text_area = tk.Text(root, width=85, height=10, wrap="word")
        self.text_area.pack(pady=10)

    # -------------------- FUNCTIONS --------------------
    def calculate_bmi(self):
        try:
            h = float(self.height_entry.get()) / 100
            w = float(self.weight_entry.get())
            bmi = round(w / (h ** 2), 2)
            status = self.get_bmi_status(bmi)
            messagebox.showinfo("BMI Result", f"Your BMI is {bmi} ({status})")
        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid height and weight!")

    def get_bmi_status(self, bmi):
        if bmi < 18.5:
            return "Underweight"
        elif 18.5 <= bmi < 25:
            return "Normal"
        elif 25 <= bmi < 30:
            return "Overweight"
        else:
            return "Obese"

    def add_entry(self):
        try:
            height = float(self.height_entry.get())
            weight = float(self.weight_entry.get())
            calories = float(self.calories_entry.get())
            duration = float(self.duration_entry.get())

            entry = (height, weight, calories, duration)
            self.data.append(entry)
            self.text_area.insert(tk.END, f"Height: {height} | Weight: {weight} | Calories: {calories} | Duration: {duration}\n")
        except ValueError:
            messagebox.showerror("Input Error", "Please fill all fields correctly!")

    def plot_calories(self):
        if not self.data:
            messagebox.showerror("No Data", "Add some entries first!")
            return
        calories = np.array([d[2] for d in self.data])
        plt.figure(figsize=(6,4))
        plt.plot(calories, marker='o', linestyle='-', color='b')
        plt.title("Calories Burned Over Time")
        plt.xlabel("Workout Session")
        plt.ylabel("Calories")
        plt.grid(True)
        plt.show()

    def plot_duration(self):
        if not self.data:
            messagebox.showerror("No Data", "Add some entries first!")
            return
        duration = np.array([d[3] for d in self.data])
        plt.figure(figsize=(6,4))
        plt.bar(range(len(duration)), duration, color='orange')
        plt.title("Workout Duration Over Time")
        plt.xlabel("Workout Session")
        plt.ylabel("Duration (minutes)")
        plt.grid(True)
        plt.show()

    def avg_calories(self):
        if not self.data:
            messagebox.showerror("No Data", "Add entries first!")
            return
        calories = [d[2] for d in self.data]
        avg = np.mean(calories)
        messagebox.showinfo("Average Calories", f"Average Calories Burned: {avg:.2f}")

    def avg_duration(self):
        if not self.data:
            messagebox.showerror("No Data", "Add entries first!")
            return
        duration = [d[3] for d in self.data]
        avg = np.mean(duration)
        messagebox.showinfo("Average Duration", f"Average Workout Duration: {avg:.2f} minutes")

    def export_report(self):
        if not self.data:
            messagebox.showerror("No Data", "Add some data first!")
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")])
        if not file_path:
            return
        with open(file_path, "w") as f:
            f.write(f"Fitness Report for {self.username} ({self.account_type} User)\n")
            f.write("-" * 50 + "\n")
            for d in self.data:
                f.write(f"Height: {d[0]} cm | Weight: {d[1]} kg | Calories: {d[2]} | Duration: {d[3]} mins\n")
        messagebox.showinfo("Exported", "Report exported successfully!")

    def save_csv(self):
        if not self.data:
            messagebox.showerror("No Data", "Add some entries first!")
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")])
        if not file_path:
            return
        with open(file_path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Height", "Weight", "Calories", "Duration"])
            writer.writerows(self.data)
        messagebox.showinfo("Saved", "Data saved successfully!")

    def load_csv(self):
        file_path = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
        if not file_path:
            return
        with open(file_path, "r") as f:
            reader = csv.reader(f)
            next(reader)
            self.data = [tuple(map(float, row)) for row in reader]
        self.text_area.delete("1.0", tk.END)
        for d in self.data:
            self.text_area.insert(tk.END, f"Height: {d[0]} | Weight: {d[1]} | Calories: {d[2]} | Duration: {d[3]}\n")
        messagebox.showinfo("Loaded", "Data loaded successfully!")

# -------------------- LOGIN PAGE --------------------
class LoginPage:
    def __init__(self, root):
        self.root = root
        self.root.title("Login - Personal Fitness Data Analyzer")
        self.root.geometry("400x350")
        self.root.config(bg="#cce6ff")

        tk.Label(root, text="Login Page", font=("Times New Roman", 18, "bold"), bg="#99ccff").pack(fill="x", pady=10)

        frame = tk.Frame(root, bg="#cce6ff")
        frame.pack(pady=20)

        tk.Label(frame, text="Username:", bg="#cce6ff").grid(row=0, column=0, pady=10)
        tk.Label(frame, text="Password:", bg="#cce6ff").grid(row=1, column=0, pady=10)

        self.username_entry = tk.Entry(frame)
        self.password_entry = tk.Entry(frame, show="*")
        self.username_entry.grid(row=0, column=1, pady=10)
        self.password_entry.grid(row=1, column=1, pady=10)

        tk.Button(root, text="Login", bg="#4da6ff", fg="white", width=15, command=self.check_login).pack(pady=5)
        tk.Button(root, text="Create Account", bg="#3385ff", fg="white", width=15, command=self.open_signup).pack(pady=5)

    def check_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not os.path.exists("users.csv"):
            messagebox.showerror("Error", "No accounts found. Please create one first.")
            return

        with open("users.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if row and row[0] == username and row[1] == password:
                    account_type = row[2] if len(row) > 2 else "Free"
                    messagebox.showinfo("Login Successful", f"Welcome, {username}!")
                    self.root.destroy()
                    main_window(username, account_type)
                    return
        messagebox.showerror("Login Failed", "Invalid username or password!")

    def open_signup(self):
        self.root.destroy()
        signup_window()

# -------------------- SIGNUP PAGE --------------------
def signup_window():
    signup = tk.Tk()
    signup.title("Create Account - Personal Fitness Data Analyzer")
    signup.geometry("450x600")
    signup.config(bg="#cce6ff")

    tk.Label(signup, text="Create Account", font=("Times New Roman", 18, "bold"), bg="#99ccff").pack(fill="x", pady=10)

    frame = tk.Frame(signup, bg="#cce6ff")
    frame.pack(pady=10)

    tk.Label(frame, text="New Username:", bg="#cce6ff").grid(row=0, column=0, pady=10)
    tk.Label(frame, text="New Password:", bg="#cce6ff").grid(row=1, column=0, pady=10)
    tk.Label(frame, text="Account Type:", bg="#cce6ff").grid(row=2, column=0, pady=10)

    username_entry = tk.Entry(frame)
    password_entry = tk.Entry(frame, show="*")
    username_entry.grid(row=0, column=1, pady=10)
    password_entry.grid(row=1, column=1, pady=10)

    # Account type selection
    account_type = tk.StringVar(value="Free")
    tk.Radiobutton(frame, text="Free", variable=account_type, value="Free", bg="#cce6ff").grid(row=2, column=1, sticky="w")
    tk.Radiobutton(frame, text="Premium", variable=account_type, value="Premium", bg="#cce6ff").grid(row=3, column=1, sticky="w")

    # Frame for premium details (hidden until selected)
    premium_frame = tk.Frame(signup, bg="#e6f2ff", relief="ridge", bd=2)
    premium_frame.pack(pady=10, fill="x", padx=20)
    premium_frame.pack_forget()

    # Label for benefits
    benefits_label = tk.Label(premium_frame, text="", bg="#e6f2ff", fg="green", justify="left", font=("Arial", 10, "italic"))
    benefits_label.pack(pady=5)

    # Premium plan and payment selection
    tk.Label(premium_frame, text="Choose Plan:", bg="#e6f2ff", font=("Arial", 10, "bold")).pack(pady=3)
    plan_var = tk.StringVar(value="Monthly")
    tk.Radiobutton(premium_frame, text="Monthly - ₹199", variable=plan_var, value="Monthly", bg="#e6f2ff").pack(anchor="w", padx=20)
    tk.Radiobutton(premium_frame, text="Yearly - ₹999", variable=plan_var, value="Yearly", bg="#e6f2ff").pack(anchor="w", padx=20)

    tk.Label(premium_frame, text="Payment Method:", bg="#e6f2ff", font=("Arial", 10, "bold")).pack(pady=3)
    payment_var = tk.StringVar(value="UPI")
    payment_menu = tk.OptionMenu(premium_frame, payment_var, "UPI", "Credit/Debit Card", "PayPal")
    payment_menu.pack(pady=3)

    price_label = tk.Label(premium_frame, text="", bg="#e6f2ff", fg="blue", font=("Arial", 10, "bold"))
    price_label.pack(pady=5)

    # Function to update benefits and show premium options
    def show_premium_details():
        if account_type.get() == "Premium":
            premium_frame.pack(pady=10, fill="x", padx=20)
            benefits_label.config(
                text="🌟 Premium Benefits:\n"
                     "• Track & Analyze Advanced Stats\n"
                     "• View Average Calories Burned\n"
                     "• View Average Workout Duration\n"
                     "• Export Detailed Fitness Reports"
            )
            update_price()
        else:
            premium_frame.pack_forget()

    # Update price dynamically
    def update_price(*args):
        if account_type.get() == "Premium":
            plan = plan_var.get()
            price = 199 if plan == "Monthly" else 999
            price_label.config(text=f"💰 Total Price: ₹{price}")
        else:
            price_label.config(text="")

    plan_var.trace_add("write", update_price)

    # When account type changes
    tk.Radiobutton(frame, text="Free", variable=account_type, value="Free",
                   bg="#cce6ff", command=show_premium_details).grid(row=2, column=1, sticky="w")
    tk.Radiobutton(frame, text="Premium", variable=account_type, value="Premium",
                   bg="#cce6ff", command=show_premium_details).grid(row=3, column=1, sticky="w")

    # Account creation logic
    def create_account():
        username = username_entry.get()
        password = password_entry.get()
        acc_type = account_type.get()

        if username == "" or password == "":
            messagebox.showerror("Error", "All fields are required!")
            return

        if acc_type == "Premium":
            plan = plan_var.get()
            payment = payment_var.get()
            price = 199 if plan == "Monthly" else 999
            confirm = messagebox.askyesno("Confirm Payment",
                                          f"Confirm your {plan} Premium Plan for ₹{price} using {payment}?")
            if not confirm:
                return

        # Save account to CSV
        with open("users.csv", "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([username, password, acc_type])

        messagebox.showinfo("Success", f"Account ({acc_type}) created successfully!")
        signup.destroy()
        start_login()

    tk.Button(signup, text="Create Account", bg="#4da6ff", fg="white", width=15, command=create_account).pack(pady=10)
    signup.mainloop()

# -------------------- MAIN FUNCTION --------------------
def main_window(username, account_type):
    root = tk.Tk()
    app = FitnessApp(root, username, account_type)
    root.mainloop()

def start_login():
    login_root = tk.Tk()
    login_app = LoginPage(login_root)
    login_root.mainloop()

# -------------------- START PROGRAM --------------------
if __name__ == "__main__":
    start_login()
