import pyqrcode
import tkinter as tk
from tkinter import messagebox, filedialog

window = tk.Tk()
window.geometry('380x500')
window.title('QR Code Generator')

tk.Label(window, text="Let's Create a QR Code", font='arial 15').pack(pady=10)

s = tk.StringVar()
tk.Entry(window, textvariable=s, font='arial 13', width=28).pack(pady=5)

current_qr = None      # stores the last generated QR code
preview_image = None   # keeps a reference so the image doesn't disappear

preview_label = tk.Label(window)
status = tk.Label(window, text='', fg='green')

def create_qrcode():
    global current_qr, preview_image
    text = s.get().strip()
    if not text:
        messagebox.showwarning('Empty', 'Please enter a URL or text.')
        return
    current_qr = pyqrcode.create(text)
    data = current_qr.png_as_base64_str(scale=6)
    preview_image = tk.PhotoImage(data=data)
    preview_label.config(image=preview_image)
    status.config(text='QR Code created! Click Save to keep it.', fg='green')

def save_qrcode():
    if current_qr is None:
        messagebox.showinfo('Nothing to save', 'Create a QR Code first.')
        return
    path = filedialog.asksaveasfilename(
        defaultextension='.png',
        filetypes=[('PNG image', '*.png')],
        initialfile='myqr.png')
    if path:
        current_qr.png(path, scale=6)
        status.config(text='Saved successfully!', fg='green')

def clear_all():
    global current_qr, preview_image
    s.set('')
    current_qr = None
    preview_image = None
    preview_label.config(image='')
    status.config(text='')

buttons = tk.Frame(window)
buttons.pack(pady=10)
tk.Button(buttons, text='Create', bg='pink', width=8, command=create_qrcode).grid(row=0, column=0, padx=4)
tk.Button(buttons, text='Save', bg='lightgreen', width=8, command=save_qrcode).grid(row=0, column=1, padx=4)
tk.Button(buttons, text='Clear', bg='lightgray', width=8, command=clear_all).grid(row=0, column=2, padx=4)

preview_label.pack(pady=10)
status.pack()

window.mainloop()