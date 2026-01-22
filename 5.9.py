import tkinter as tk

# Buat window
window = tk.Tk()
window.title("Hello World")

# Atur margin (padding di dalam window)
frame = tk.Frame(window, padx=100, pady=50)
frame.pack()

# Jalankan event loop
window.mainloop()