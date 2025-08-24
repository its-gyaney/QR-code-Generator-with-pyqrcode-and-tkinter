import pyqrcode
import tkinter as tk
from tkinter import filedialog, messagebox

def generate_qr():
	url = entry.get()
	if not url:
		messagebox.showwarning("Input Error", "Please enter a URL or text.")
		return
	try:
		qr = pyqrcode.create(url)
		file_path = filedialog.asksaveasfilename(defaultextension=".svg", filetypes=[("SVG files", "*.svg")], title="Save QR Code as SVG")
		if file_path:
			qr.svg(file_path, scale=8)
			messagebox.showinfo("Success", f"QR code saved to {file_path}")
	except Exception as e:
		messagebox.showerror("Error", f"Failed to generate QR code: {e}")

root = tk.Tk()
root.title("QR Code Generator")
root.geometry("400x150")

label = tk.Label(root, text="Enter URL or text:")
label.pack(pady=10)

entry = tk.Entry(root, width=50)
entry.pack(pady=5)

generate_btn = tk.Button(root, text="Generate QR Code", command=generate_qr)
generate_btn.pack(pady=15)

root.mainloop()