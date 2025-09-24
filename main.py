import tkinter as tk
from controllers.user_controller import UserController

def main():
    root = tk.Tk()
    app = UserController(root)
    root.mainloop()

if __name__ == "__main__":
    main()