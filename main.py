import customtkinter as ctk
from tkinter import filedialog, messagebox
import os
from PyPDF2 import PdfReader, PdfWriter


# Main Application
class PDFSplitterApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("PDF Splitter")
        self.geometry("500x350")
        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("blue")

        # Variables
        self.pdf_path = None
        self.dest_folder = None

        # Select PDF Button
        self.btn_select_pdf = ctk.CTkButton(self, text="Select PDF", command=self.select_pdf)
        self.btn_select_pdf.pack(pady=10)

        # Selected File Label
        self.label_pdf = ctk.CTkLabel(self, text="No file selected")
        self.label_pdf.pack()

        # Start Page
        self.start_page_label = ctk.CTkLabel(self, text="Start Page:")
        self.start_page_label.pack(pady=5)
        self.start_page_entry = ctk.CTkEntry(self, width=100)
        self.start_page_entry.pack()

        # End Page
        self.end_page_label = ctk.CTkLabel(self, text="End Page:")
        self.end_page_label.pack(pady=5)
        self.end_page_entry = ctk.CTkEntry(self, width=100)
        self.end_page_entry.pack()

        # Output Filename
        self.filename_label = ctk.CTkLabel(self, text="Output File Name:")
        self.filename_label.pack(pady=5)
        self.filename_entry = ctk.CTkEntry(self, width=200)
        self.filename_entry.pack()

        # Select Destination Button
        self.btn_select_dest = ctk.CTkButton(self, text="Select Destination Folder", command=self.select_dest_folder)
        self.btn_select_dest.pack(pady=10)

        # Destination Label
        self.label_dest = ctk.CTkLabel(self, text="No folder selected")
        self.label_dest.pack()

        # Split Button
        self.btn_split = ctk.CTkButton(self, text="Split PDF", command=self.split_pdf)
        self.btn_split.pack(pady=20)

    def select_pdf(self):
        path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
        if path:
            self.pdf_path = path
            self.label_pdf.configure(text=os.path.basename(path))

    def select_dest_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.dest_folder = folder
            self.label_dest.configure(text=folder)

    def split_pdf(self):
        if not self.pdf_path:
            messagebox.showerror("Error", "Please select a PDF file.")
            return

        if not self.dest_folder:
            messagebox.showerror("Error", "Please select a destination folder.")
            return

        try:
            start_page = int(self.start_page_entry.get()) - 1  # zero-based index
            end_page = int(self.end_page_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Start and End pages must be integers.")
            return

        if start_page < 0 or end_page <= start_page:
            messagebox.showerror("Error", "Invalid page range.")
            return

        output_filename = self.filename_entry.get().strip()
        if not output_filename:
            messagebox.showerror("Error", "Please enter an output file name.")
            return

        output_path = os.path.join(self.dest_folder, output_filename + ".pdf")

        try:
            reader = PdfReader(self.pdf_path)
            writer = PdfWriter()

            total_pages = len(reader.pages)
            if end_page > total_pages:
                messagebox.showerror("Error", f"PDF has only {total_pages} pages.")
                return

            for i in range(start_page, end_page):
                writer.add_page(reader.pages[i])

            with open(output_path, "wb") as f:
                writer.write(f)

            messagebox.showinfo("Success", f"PDF split successfully!\nSaved to: {output_path}")

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")


if __name__ == "__main__":
    app = PDFSplitterApp()
    app.mainloop()
