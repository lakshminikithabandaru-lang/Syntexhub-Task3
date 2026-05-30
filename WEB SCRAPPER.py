import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import requests
from bs4 import BeautifulSoup
import pandas as pd
import json


class NewsScraperApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Web Scraper for Headlines")
        self.root.geometry("900x600")
        self.root.configure(bg="#f4f4f4")

        self.headlines = []

        title = tk.Label(
            root,
            text="Web Scraper for Headlines",
            font=("Arial", 20, "bold"),
            bg="#f4f4f4",
            fg="#2c3e50"
        )
        title.pack(pady=15)

        # Website URL
        frame1 = tk.Frame(root, bg="#f4f4f4")
        frame1.pack(pady=5)

        tk.Label(
            frame1,
            text="Website URL:",
            bg="#f4f4f4"
        ).grid(row=0, column=0)

        self.url_entry = tk.Entry(frame1, width=60)
        self.url_entry.grid(row=0, column=1, padx=10)

        self.url_entry.insert(
            0,
            "https://news.ycombinator.com"
        )

        # Keyword Filter
        frame2 = tk.Frame(root, bg="#f4f4f4")
        frame2.pack(pady=5)

        tk.Label(
            frame2,
            text="Keyword Filter:",
            bg="#f4f4f4"
        ).grid(row=0, column=0)

        self.keyword_entry = tk.Entry(frame2, width=30)
        self.keyword_entry.grid(row=0, column=1)

        # Buttons
        frame3 = tk.Frame(root, bg="#f4f4f4")
        frame3.pack(pady=10)

        tk.Button(
            frame3,
            text="Scrape Headlines",
            bg="#3498db",
            fg="white",
            command=self.scrape_news
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            frame3,
            text="Save CSV",
            bg="#27ae60",
            fg="white",
            command=self.save_csv
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            frame3,
            text="Save JSON",
            bg="#9b59b6",
            fg="white",
            command=self.save_json
        ).grid(row=0, column=2, padx=5)

        # Table
        columns = ("Title", "URL")

        self.tree = ttk.Treeview(
            root,
            columns=columns,
            show="headings",
            height=15
        )

        self.tree.heading("Title", text="Headline")
        self.tree.heading("URL", text="URL")

        self.tree.column("Title", width=450)
        self.tree.column("URL", width=350)

        self.tree.pack(fill="both", padx=10, pady=10)

        # Log Area
        tk.Label(
            root,
            text="Logs",
            bg="#f4f4f4",
            font=("Arial", 11, "bold")
        ).pack()

        self.log_text = tk.Text(root, height=8)
        self.log_text.pack(fill="x", padx=10)

    def log(self, msg):
        self.log_text.insert(tk.END, msg + "\n")
        self.log_text.see(tk.END)

    def scrape_news(self):

        self.tree.delete(*self.tree.get_children())
        self.headlines.clear()

        url = self.url_entry.get().strip()
        keyword = self.keyword_entry.get().lower().strip()

        try:
            self.log(f"Connecting to {url}")

            headers = {
                "User-Agent":
                "Mozilla/5.0"
            }

            response = requests.get(
                url,
                headers=headers,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            links = soup.find_all("a")

            count = 0

            for link in links:

                title = link.get_text(strip=True)
                href = link.get("href")

                if not title or not href:
                    continue

                if keyword:
                    if keyword not in title.lower():
                        continue

                self.headlines.append({
                    "title": title,
                    "url": href
                })

                self.tree.insert(
                    "",
                    tk.END,
                    values=(title, href)
                )

                count += 1

            self.log(
                f"{count} headlines collected."
            )

        except Exception as e:
            self.log(f"Error: {e}")
            messagebox.showerror(
                "Error",
                str(e)
            )

    def save_csv(self):

        if not self.headlines:
            messagebox.showwarning(
                "Warning",
                "No data available."
            )
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv"
        )

        if file_path:

            pd.DataFrame(
                self.headlines
            ).to_csv(
                file_path,
                index=False
            )

            self.log(
                f"Saved CSV: {file_path}"
            )

    def save_json(self):

        if not self.headlines:
            messagebox.showwarning(
                "Warning",
                "No data available."
            )
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".json"
        )

        if file_path:

            with open(
                file_path,
                "w",
                encoding="utf-8"
            ) as f:

                json.dump(
                    self.headlines,
                    f,
                    indent=4,
                    ensure_ascii=False
                )

            self.log(
                f"Saved JSON: {file_path}"
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = NewsScraperApp(root)
    root.mainloop()