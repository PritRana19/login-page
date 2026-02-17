import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk


# ================== MAIN APP ================== #
class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Login System")
        self.geometry("600x650")
        self.resizable(False, False)

        self.current_user = None

        # ---- Background Image ----
        self.bg_image = Image.open("bg.jpg")  # change name if needed
        self.bg_image = self.bg_image.resize((600, 650))
        self.bg_photo = ImageTk.PhotoImage(self.bg_image)

        self.bg_label = tk.Label(self, image=self.bg_photo)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        container = tk.Frame(self)
        container.place(relwidth=1, relheight=1)

        self.frames = {}

        for F in (LoginPage, SignUpPage, DashboardPage):
            frame = F(container, self)
            self.frames[F] = frame
            frame.place(relwidth=1, relheight=1)

        self.show_frame(LoginPage)

    def show_frame(self, page):
        frame = self.frames[page]
        frame.tkraise()
        self.fade_in()

    def fade_in(self, alpha=0):
        if alpha < 1:
            alpha += 0.05
            self.attributes("-alpha", alpha)
            self.after(20, lambda: self.fade_in(alpha))
        else:
            self.attributes("-alpha", 1)


# ================== LOGIN PAGE ================== #
class LoginPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#1f2235")

        self.controller = controller

        card = tk.Frame(self, bg="#2c2f4a")
        card.place(relx=0.5, rely=0.5, anchor="center",
                   width=400, height=420)

        # Title changed to only Login
        tk.Label(card, text="Login",
                 bg="#2c2f4a", fg="white",
                 font=("Segoe UI", 22, "bold")).pack(pady=30)

        # Email Label + Entry
        tk.Label(card, text="Email",
                 bg="#2c2f4a", fg="white",
                 font=("Segoe UI", 11)).pack(anchor="w", padx=50)

        self.email = tk.Entry(card, width=30, font=("Segoe UI", 12))
        self.email.pack(pady=8, ipady=6)

        # Password Label + Entry
        tk.Label(card, text="Password",
                 bg="#2c2f4a", fg="white",
                 font=("Segoe UI", 11)).pack(anchor="w", padx=50, pady=(10, 0))

        self.password = tk.Entry(card, show="*", width=30, font=("Segoe UI", 12))
        self.password.pack(pady=8, ipady=6)

        tk.Button(card, text="Login",
                  bg="#7b2ff7", fg="white",
                  font=("Segoe UI", 12, "bold"),
                  bd=0, width=20, height=2,
                  command=self.login).pack(pady=25)

        tk.Button(card, text="Create Account",
                  bg="#2c2f4a", fg="#00c6ff",
                  bd=0,
                  command=lambda: controller.show_frame(SignUpPage)).pack()

    def login(self):
        if self.email.get() and self.password.get():
            self.controller.current_user = self.email.get()
            self.controller.show_frame(DashboardPage)
        else:
            messagebox.showerror("Error", "Please fill all fields")


# ================== SIGNUP PAGE ================== #
class SignUpPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#1f2235")

        self.controller = controller

        card = tk.Frame(self, bg="#2c2f4a")
        card.place(relx=0.5, rely=0.5, anchor="center",
                   width=400, height=470)

        tk.Label(card, text="Sign Up",
                 bg="#2c2f4a", fg="white",
                 font=("Segoe UI", 22, "bold")).pack(pady=25)

        tk.Label(card, text="Username",
                 bg="#2c2f4a", fg="white",
                 font=("Segoe UI", 11)).pack(anchor="w", padx=50)

        self.username = tk.Entry(card, width=30, font=("Segoe UI", 12))
        self.username.pack(pady=8, ipady=6)

        tk.Label(card, text="Email",
                 bg="#2c2f4a", fg="white",
                 font=("Segoe UI", 11)).pack(anchor="w", padx=50)

        self.email = tk.Entry(card, width=30, font=("Segoe UI", 12))
        self.email.pack(pady=8, ipady=6)

        tk.Label(card, text="Password",
                 bg="#2c2f4a", fg="white",
                 font=("Segoe UI", 11)).pack(anchor="w", padx=50)

        self.password = tk.Entry(card, show="*", width=30, font=("Segoe UI", 12))
        self.password.pack(pady=8, ipady=6)

        tk.Button(card, text="Sign Up",
                  bg="#00c6ff", fg="white",
                  font=("Segoe UI", 12, "bold"),
                  bd=0, width=20, height=2,
                  command=self.register).pack(pady=20)

        tk.Button(card, text="Back to Login",
                  bg="#2c2f4a", fg="#7b2ff7",
                  bd=0,
                  command=lambda: controller.show_frame(LoginPage)).pack()

    def register(self):
        if self.username.get() and self.email.get() and self.password.get():
            messagebox.showinfo("Success", "Account Created Successfully!")
            self.controller.show_frame(LoginPage)
        else:
            messagebox.showerror("Error", "All fields required")


# ================== DASHBOARD ================== #
class DashboardPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#1f2235")

        self.controller = controller

        card = tk.Frame(self, bg="#2c2f4a")
        card.place(relx=0.5, rely=0.5, anchor="center",
                   width=450, height=300)

        self.welcome_label = tk.Label(card,
                                      bg="#2c2f4a",
                                      fg="white",
                                      font=("Segoe UI", 18, "bold"))
        self.welcome_label.pack(pady=40)

        tk.Button(card, text="Logout",
                  bg="#ff4b5c", fg="white",
                  font=("Segoe UI", 12, "bold"),
                  bd=0, width=15, height=2,
                  command=lambda: controller.show_frame(LoginPage)).pack()

    def tkraise(self, aboveThis=None):
        user = self.controller.current_user
        self.welcome_label.config(text=f"Welcome, {user} 👋")
        super().tkraise(aboveThis)


# ================== RUN ================== #
if __name__ == "__main__":
    app = App()
    app.attributes("-alpha", 0)
    app.mainloop()
