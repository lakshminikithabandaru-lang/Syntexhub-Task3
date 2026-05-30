import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import pandas as pd
import os


class CSVToExcelApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CSV → Excel Converter")
        self.root.geometry("700x500")
        self.root.configure(bg="#f4f4f4")

        title = tk.Label(
            root,
            text="CSV → Excel Converter",
            font=("Arial", 20, "bold"),
            bg="#f4f4f4",
            fg="#2c3e50"
        )
        title.pack(pady=15)

        # CSV File Selection
        frame1 = tk.Frame(root, bg="#f4f4f4")
        frame1.pack(pady=10)

        tk.Label(frame1, text="CSV File:", bg="#f4f4f4").grid(row=0, column=0)

        self.csv_path = tk.Entry(frame1, width=50)
        self.csv_path.grid(row=0, column=1, padx=5)

        tk.Button(
            frame1,
            text="Browse",
            command=self.select_csv
        ).grid(row=0, column=2)

        # Output File Selection
        frame2 = tk.Frame(root, bg="#f4f4f4")
        frame2.pack(pady=10)

        tk.Label(frame2, text="Excel File:", bg="#f4f4f4").grid(row=0, column=0)

        self.excel_path = tk.Entry(frame2, width=50)
        self.excel_path.grid(row=0, column=1, padx=5)

        tk.Button(
            frame2,
            text="Save As",
            command=self.select_excel
        ).grid(row=0, column=2)

        # Rename Column
        frame3 = tk.Frame(root, bg="#f4f4f4")
        frame3.pack(pady=10)

        tk.Label(frame3, text="Old Column Name").grid(row=0, column=0)
        self.old_col = tk.Entry(frame3, width=20)
        self.old_col.grid(row=0, column=1, padx=5)

        tk.Label(frame3, text="New Column Name").grid(row=0, column=2)
        self.new_col = tk.Entry(frame3, width=20)
        self.new_col.grid(row=0, column=3, padx=5)

        # Missing Value Option
        frame4 = tk.Frame(root, bg="#f4f4f4")
        frame4.pack(pady=10)

        tk.Label(frame4, text="Fill Missing Values With:").pack(side=tk.LEFT)

        self.fill_value = tk.Entry(frame4, width=20)
        self.fill_value.pack(side=tk.LEFT, padx=10)

        # Convert Button
        tk.Button(
            root,
            text="Convert CSV to Excel",
            bg="#27ae60",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.convert_file
        ).pack(pady=15)

        # Log Area
        tk.Label(
            root,
            text="Logs",
            bg="#f4f4f4",
            font=("Arial", 12, "bold")
        ).pack()

        self.log_box = scrolledtext.ScrolledText(
            root,
            width=80,
            height=12
        )
        self.log_box.pack(pady=10)

    def log(self, message):
        self.log_box.insert(tk.END, message + "\n")
        self.log_box.see(tk.END)

    def select_csv(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("CSV Files", "*.csv")]
        )
        if file_path:
            self.csv_path.delete(0, tk.END)
            self.csv_path.insert(0, file_path)

    def select_excel(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel Files", "*.xlsx")]
        )
        if file_path:
            self.excel_path.delete(0, tk.END)
            self.excel_path.insert(0, file_path)

    def convert_file(self):
        csv_file = self.csv_path.get()
        excel_file = self.excel_path.get()

        if not csv_file or not excel_file:
            messagebox.showerror(
                "Error",
                "Please select input and output files."
            )
            return

        try:
            self.log("Reading CSV file...")
            df = pd.read_csv(csv_file)

            self.log(f"Rows Loaded: {len(df)}")

            # Fill Missing Values
            fill_val = self.fill_value.get().strip()
            if fill_val:
                df.fillna(fill_val, inplace=True)
                self.log(
                    f"Missing values filled with '{fill_val}'"
                )

            # Rename Column
            old_name = self.old_col.get().strip()
            new_name = self.new_col.get().strip()

            if old_name and new_name:
                if old_name in df.columns:
                    df.rename(
                        columns={old_name: new_name},
                        inplace=True
                    )
                    self.log(
                        f"Column renamed: {old_name} → {new_name}"
                    )
                else:
                    self.log(
                        f"Column '{old_name}' not found."
                    )

            # Date Parsing
            for col in df.columns:
                try:
                    df[col] = pd.to_datetime(
                        df[col],
                        errors="ignore"
                    )
                except:
                    pass

            self.log("Exporting Excel file...")

            df.to_excel(excel_file, index=False)

            self.log("Conversion completed successfully!")

            messagebox.showinfo(
                "Success",
                "Excel file created successfully."
            )

        except Exception as e:
            self.log(f"Error: {str(e)}")
            messagebox.showerror(
                "Conversion Failed",
                str(e)
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = CSVToExcelApp(root)
    root.mainloop()