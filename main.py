
"""
Main entry point for Rock Paper Scissors.
"""

import tkinter as tk

from ui import SmartRPSApp


def main():

    root = tk.Tk()

    app = SmartRPSApp(root)

    root.mainloop()


if __name__ == "__main__":
    main()
