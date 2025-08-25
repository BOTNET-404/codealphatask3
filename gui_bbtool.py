import requests
from bs4 import BeautifulSoup
import time
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog


# =========================
# Crawler Core
# =========================
class Crawler:
    def __init__(self, url, max_pages=20, depth=2, delay=1):
        self.url = url.rstrip("/")
        self.max_pages = max_pages
        self.depth = depth
        self.delay = delay
        self.visited = set()
        self.findings = {}

    def crawl(self):
        self._crawl(self.url, 0)
        return self.findings

    def _crawl(self, url, depth):
        if depth > self.depth or len(self.visited) >= self.max_pages:
            return

        if url in self.visited:
            return

        self.visited.add(url)

        page_data = {"forms": [], "scripts": [], "errors": []}

        try:
            r = requests.get(url, timeout=5)
            html = r.text
        except Exception as e:
            page_data["errors"].append(str(e))
            self.findings[url] = page_data
            return

        soup = BeautifulSoup(html, "html.parser")

        # Collect forms
        for form in soup.find_all("form"):
            page_data["forms"].append(str(form)[:200] + "...")  # show snippet

        # Collect scripts
        for script in soup.find_all("script"):
            snippet = script.get("src") if script.get("src") else str(script)[:100]
            page_data["scripts"].append(snippet)

        self.findings[url] = page_data

        # Follow links
        for link in soup.find_all("a", href=True):
            new_url = link["href"]
            if new_url.startswith("/"):
                new_url = self.url + new_url
            if new_url.startswith("http"):
                self._crawl(new_url, depth + 1)

        time.sleep(self.delay)


# =========================
# Report Renderer
# =========================
def render_html(findings, target, settings):
    html = f"""
    <html>
    <head>
        <title>Bug Bounty Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1 {{ color: #333; }}
            h2 {{ margin-top: 20px; }}
            ul {{ margin-left: 20px; }}
            .error {{ color: red; }}
        </style>
    </head>
    <body>
        <h1>Bug Bounty Report</h1>
        <p><b>Target:</b> {target}</p>
        <p><b>Settings:</b> {settings}</p>
        <hr>
    """

    for url, data in findings.items():
        html += f"<h2>Page: {url}</h2>"

        if data["forms"]:
            html += "<h3>Forms Found:</h3><ul>"
            for f in data["forms"]:
                html += f"<li><pre>{f}</pre></li>"
            html += "</ul>"

        if data["scripts"]:
            html += "<h3>Scripts Found:</h3><ul>"
            for s in data["scripts"]:
                html += f"<li>{s}</li>"
            html += "</ul>"

        if data["errors"]:
            html += "<h3 class='error'>Errors:</h3><ul>"
            for e in data["errors"]:
                html += f"<li>{e}</li>"
            html += "</ul>"

    html += "</body></html>"
    return html


# =========================
# GUI
# =========================
class BugBountyGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Bug Bounty Tool")
        self.root.geometry("800x600")

        # Input fields
        ttk.Label(root, text="Target URL:").pack(pady=5)
        self.url_entry = ttk.Entry(root, width=70)
        self.url_entry.pack(pady=5)

        ttk.Label(root, text="Max Pages:").pack()
        self.max_pages = ttk.Entry(root, width=10)
        self.max_pages.insert(0, "10")
        self.max_pages.pack()

        ttk.Label(root, text="Depth:").pack()
        self.depth = ttk.Entry(root, width=10)
        self.depth.insert(0, "2")
        self.depth.pack()

        ttk.Label(root, text="Delay (seconds):").pack()
        self.delay = ttk.Entry(root, width=10)
        self.delay.insert(0, "1")
        self.delay.pack()

        # Buttons
        ttk.Button(root, text="Start Scan", command=self.start_scan).pack(pady=10)
        ttk.Button(root, text="Save Report", command=self.save_report).pack(pady=5)

        # Results box
        ttk.Label(root, text="Scan Results:").pack()
        self.result_box = scrolledtext.ScrolledText(root, width=95, height=20)
        self.result_box.pack(pady=10)

        self.findings = {}

    def start_scan(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a target URL")
            return

        try:
            crawler = Crawler(
                url,
                max_pages=int(self.max_pages.get()),
                depth=int(self.depth.get()),
                delay=int(self.delay.get())
            )
            self.findings = crawler.crawl()

            self.result_box.delete(1.0, tk.END)
            for page, data in self.findings.items():
                self.result_box.insert(tk.END, f"\n=== Page: {page} ===\n")
                if data["forms"]:
                    self.result_box.insert(tk.END, "  Forms:\n")
                    for f in data["forms"]:
                        self.result_box.insert(tk.END, f"   • {f}\n")
                if data["scripts"]:
                    self.result_box.insert(tk.END, "  Scripts:\n")
                    for s in data["scripts"]:
                        self.result_box.insert(tk.END, f"   • {s}\n")
                if data["errors"]:
                    self.result_box.insert(tk.END, "  Errors:\n")
                    for e in data["errors"]:
                        self.result_box.insert(tk.END, f"   • {e}\n")
                self.result_box.insert(tk.END, "\n")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def save_report(self):
        if not self.findings:
            messagebox.showwarning("Warning", "No findings to save.")
            return

        file_path = filedialog.asksaveasfilename(defaultextension=".html",
                                                 filetypes=[("HTML files", "*.html")])
        if file_path:
            settings = {
                "max_pages": self.max_pages.get(),
                "depth": self.depth.get(),
                "delay": self.delay.get()
            }
            html_report = render_html(self.findings, self.url_entry.get(), settings)
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(html_report)
            messagebox.showinfo("Saved", f"Report saved to {file_path}")


# =========================
# Run GUI
# =========================
if __name__ == "__main__":
    root = tk.Tk()
    app = BugBountyGUI(root)
    root.mainloop()
