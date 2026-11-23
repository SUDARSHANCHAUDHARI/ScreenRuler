#!/usr/bin/env python3
"""
screen_ruler.py — ScreenRuler (SudarshanTechLabs)   [UNVERIFIED — needs Tk]

A draggable, resizable translucent overlay that reports its own pixel width × height —
measure any UI element on screen against a spec. Uses Tkinter (ships with python.org /
Homebrew python; the macOS system python3 may lack it — install python-tk if so).

Usage:
  python3 screen_ruler.py
  python3 screen_ruler.py --about

Resize from the bottom-right grip; drag the body to move; press Esc/Q to quit.
"""
import sys

ABOUT = ("\n  ScreenRuler v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    try:
        import tkinter as tk
    except ImportError:
        print("Tkinter not available. Install a python with Tk (e.g. `brew install python-tk`).")
        sys.exit(1)

    root = tk.Tk()
    root.title("ScreenRuler")
    root.attributes("-alpha", 0.35)
    root.attributes("-topmost", True)
    root.geometry("300x200+200+200")
    root.configure(bg="#7c6cfc")

    label = tk.Label(root, text="", fg="white", bg="#3b2fae", font=("SF Pro", 14, "bold"))
    label.place(relx=0.5, rely=0.5, anchor="center")

    def update(_=None):
        label.config(text=f"{root.winfo_width()} × {root.winfo_height()} px")
    root.bind("<Configure>", update)

    # drag to move: bound on the window so the body and the label both drag;
    # screen coordinates keep the offset right whichever widget was clicked
    drag = {"x": 0, "y": 0}
    def start(e): drag["x"], drag["y"] = e.x_root - root.winfo_x(), e.y_root - root.winfo_y()
    def move(e):
        root.geometry(f"+{e.x_root-drag['x']}+{e.y_root-drag['y']}")
    root.bind("<Button-1>", start)
    root.bind("<B1-Motion>", move)

    root.bind("<Escape>", lambda e: root.destroy())
    root.bind("q", lambda e: root.destroy())
    root.bind("Q", lambda e: root.destroy())
    update()
    root.mainloop()


if __name__ == "__main__":
    main()
