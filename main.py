import customtkinter as ctk
import subprocess
from tkinter import messagebox

# ================== UI SETTINGS ==================
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

APP_BG = "#1a1a1a"
CARD_BG = "#242424"
CARD_ACTIVE_BG = "#2c2c2c"
ACCENT = "#3b8ed0"
TEXT_MUTED = "#aaaaaa"
SUCCESS = "#50fa7b"
ERROR = "#ff5555"

# ================== USERS ==================
USERS = [
    {"name": "Yehuda Rothstein", "email": "yehudarothstein@gmail.com"},
    {"name": "Azriel Saar", "email": "azrielsaar@gmail.com"},
    {"name": "Yedidya Berdugo", "email": "yedidya.berdugo@gmail.com"},
    {"name": "Eitan Gottlieb", "email": "eitangottlieb1@gmail.com"},
    {"name": "Ori Siminovski", "email": "orisimin@gmail.com"},
    {"name": "Eliyah Ben Lulu", "email": "eliyahbl2008@gmail.com"},
    {"name": "General Account", "email": "excalibur@ybalm.co.il"},
    {"name": "Yair Edri", "email": "yair.edri20@gmail.com"},
    {"name": "Elad Cohen", "email": "eladco20102@gmail.com"},
]

# ================== GIT HELPERS ==================
def run_git(command):
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip()
    except FileNotFoundError:
        messagebox.showerror("Git Not Found", "Git is not installed or not in PATH.")
    except subprocess.CalledProcessError as e:
        messagebox.showerror("Git Error", e.stderr.strip())
    return None


def get_current_git_user():
    name = run_git("git config --global user.name")
    email = run_git("git config --global user.email")
    return name, email


def set_git_user(name, email):
    run_git(f'git config --global user.name "{name}"')
    run_git(f'git config --global user.email "{email}"')


# ================== UI COMPONENT ==================
class UserCard(ctk.CTkFrame):
    def __init__(self, master, user, active, on_click):
        super().__init__(
            master,
            corner_radius=14,
            fg_color=CARD_ACTIVE_BG if active else CARD_BG,
            border_width=2,
            border_color=ACCENT if active else "#333333",
        )

        self.user = user

        self.name_label = ctk.CTkLabel(
            self,
            text=user["name"],
            font=("Segoe UI", 16, "bold"),
        )
        self.name_label.pack(anchor="w", padx=18, pady=(14, 2))

        self.email_label = ctk.CTkLabel(
            self,
            text=user["email"],
            font=("Consolas", 12),
            text_color=TEXT_MUTED,
        )
        self.email_label.pack(anchor="w", padx=18, pady=(0, 10))

        if active:
            self.badge = ctk.CTkLabel(
                self,
                text="ACTIVE",
                font=("Segoe UI", 10, "bold"),
                text_color=SUCCESS,
            )
            self.badge.pack(anchor="e", padx=18, pady=(0, 10))

        for w in (self, self.name_label, self.email_label):
            w.bind("<Button-1>", lambda e: on_click(self.user))
            w.configure(cursor="hand2")


# ================== MAIN APP ==================
class GitSwitcherApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Git Profile Switcher")
        self.geometry("460x560")
        self.configure(fg_color=APP_BG)
        self.resizable(False, False)

        # ===== Header =====
        self.header = ctk.CTkLabel(
            self,
            text="Git Profile Switcher",
            font=("Segoe UI", 26, "bold"),
        )
        self.header.pack(pady=(28, 6))

        self.sub = ctk.CTkLabel(
            self,
            text="Click a profile to switch Git identity",
            font=("Segoe UI", 13),
            text_color=TEXT_MUTED,
        )
        self.sub.pack(pady=(0, 16))

        # ===== Scrollable area =====
        self.scroll_frame = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            width=380,
            height=360,
        )
        self.scroll_frame.pack(fill="both", expand=True, padx=30)

        # ===== Status bar =====
        self.status = ctk.CTkLabel(self, text="", font=("Segoe UI", 12))
        self.status.pack(pady=16)

        self.render()

    def render(self):
        for child in self.scroll_frame.winfo_children():
            child.destroy()

        current_name, current_email = get_current_git_user()

        for user in USERS:
            active = (
                current_email
                and user["email"].lower() == current_email.lower()
            )

            card = UserCard(
                self.scroll_frame,
                user,
                active,
                self.switch_user,
            )
            card.pack(fill="x", pady=8)

        if current_email:
            self.status.configure(
                text=f"● Active: {current_name} <{current_email}>",
                text_color=SUCCESS,
            )
        else:
            self.status.configure(
                text="○ No Git user configured",
                text_color=ERROR,
            )

    def switch_user(self, user):
        current_name, current_email = get_current_git_user()

        if (
            current_email
            and current_email.lower() == user["email"].lower()
        ):
            return  # already active

        set_git_user(user["name"], user["email"])
        self.render()


# ================== RUN ==================
if __name__ == "__main__":
    app = GitSwitcherApp()
    app.mainloop()
