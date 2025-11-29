import tkinter as tk
from tkinter import ttk, filedialog, scrolledtext
import sys
import os
import threading
import queue

# Ensure subdirectories are in path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'ffmpegFrameExtract'))

# Import functions from existing scripts
# We import them late or inside functions to avoid freezing the GUI startup if imports are heavy
# but here we'll import them globally for simplicity, assuming env is set up.
try:
    from ffmpegFrameExtract.extract_frames import extract_frames
    from Batch_process import process_images
    from resize_images import resize_images
except ImportError as e:
    print(f"Error importing modules: {e}")
    # We will continue, but buttons might fail if dependencies aren't met.

class ConsoleRedirector:
    def __init__(self, text_widget, tag="stdout"):
        self.text_widget = text_widget
        self.tag = tag

    def write(self, str):
        self.text_widget.after(0, self._write, str)

    def _write(self, str):
        self.text_widget.configure(state='normal')
        self.text_widget.insert(tk.END, str, (self.tag,))
        self.text_widget.see(tk.END)
        self.text_widget.configure(state='disabled')

    def flush(self):
        pass

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Tex's Animated Favicon Creation Tool and Guide")
        self.geometry("600x700")

        # Styling
        style = ttk.Style()
        style.theme_use('clam')

        # Notebook for tabs
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(expand=True, fill='both', padx=10, pady=10)

        # Tabs
        self.create_extract_tab()
        self.create_rembg_tab()
        self.create_resize_tab()

        # Console Output
        self.create_console_area()

    def create_extract_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="1. Extract Frames")

        frame = ttk.LabelFrame(tab, text="Video to Frames", padding=10)
        frame.pack(fill='x', padx=10, pady=10)

        # Video File
        ttk.Label(frame, text="Input Video File:").grid(row=0, column=0, sticky='w', pady=5)
        self.video_path_var = tk.StringVar(value=os.path.join("ffmpegFrameExtract", "input_video.mp4"))
        ttk.Entry(frame, textvariable=self.video_path_var, width=40).grid(row=0, column=1, pady=5)
        ttk.Button(frame, text="Browse", command=self.browse_video).grid(row=0, column=2, padx=5)

        # Output Folder
        ttk.Label(frame, text="Output Folder:").grid(row=1, column=0, sticky='w', pady=5)
        self.extract_output_var = tk.StringVar(value=os.path.join("ffmpegFrameExtract", "output"))
        ttk.Entry(frame, textvariable=self.extract_output_var, width=40).grid(row=1, column=1, pady=5)
        ttk.Button(frame, text="Browse", command=lambda: self.browse_folder(self.extract_output_var)).grid(row=1, column=2, padx=5)

        # Interval
        ttk.Label(frame, text="Frame Interval:").grid(row=2, column=0, sticky='w', pady=5)
        self.interval_var = tk.IntVar(value=6)
        ttk.Entry(frame, textvariable=self.interval_var, width=10).grid(row=2, column=1, sticky='w', pady=5)

        # Run Button
        ttk.Button(tab, text="Extract Frames", command=self.run_extract).pack(pady=10)

    def create_rembg_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="2. Remove Background")

        frame = ttk.LabelFrame(tab, text="Background Removal (rembg)", padding=10)
        frame.pack(fill='x', padx=10, pady=10)

        # Input Folder
        ttk.Label(frame, text="Input Folder:").grid(row=0, column=0, sticky='w', pady=5)
        self.rembg_input_var = tk.StringVar(value=os.path.join("ffmpegFrameExtract", "output"))
        ttk.Entry(frame, textvariable=self.rembg_input_var, width=40).grid(row=0, column=1, pady=5)
        ttk.Button(frame, text="Browse", command=lambda: self.browse_folder(self.rembg_input_var)).grid(row=0, column=2, padx=5)

        # Output Folder
        ttk.Label(frame, text="Output Folder:").grid(row=1, column=0, sticky='w', pady=5)
        self.rembg_output_var = tk.StringVar(value="output")
        ttk.Entry(frame, textvariable=self.rembg_output_var, width=40).grid(row=1, column=1, pady=5)
        ttk.Button(frame, text="Browse", command=lambda: self.browse_folder(self.rembg_output_var)).grid(row=1, column=2, padx=5)

        # Run Button
        ttk.Button(tab, text="Remove Backgrounds", command=self.run_rembg).pack(pady=10)

    def create_resize_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="3. Resize")

        frame = ttk.LabelFrame(tab, text="Resize Images", padding=10)
        frame.pack(fill='x', padx=10, pady=10)

        # Input Folder
        ttk.Label(frame, text="Input Folder:").grid(row=0, column=0, sticky='w', pady=5)
        self.resize_input_var = tk.StringVar(value="output")
        ttk.Entry(frame, textvariable=self.resize_input_var, width=40).grid(row=0, column=1, pady=5)
        ttk.Button(frame, text="Browse", command=lambda: self.browse_folder(self.resize_input_var)).grid(row=0, column=2, padx=5)

        # Output Folder
        ttk.Label(frame, text="Output Folder:").grid(row=1, column=0, sticky='w', pady=5)
        self.resize_output_var = tk.StringVar(value="Fav")
        ttk.Entry(frame, textvariable=self.resize_output_var, width=40).grid(row=1, column=1, pady=5)
        ttk.Button(frame, text="Browse", command=lambda: self.browse_folder(self.resize_output_var)).grid(row=1, column=2, padx=5)

        # Size
        ttk.Label(frame, text="Size (WxH):").grid(row=2, column=0, sticky='w', pady=5)
        self.size_x_var = tk.IntVar(value=32)
        self.size_y_var = tk.IntVar(value=32)
        size_frame = ttk.Frame(frame)
        size_frame.grid(row=2, column=1, sticky='w', pady=5)
        ttk.Entry(size_frame, textvariable=self.size_x_var, width=5).pack(side='left')
        ttk.Label(size_frame, text="x").pack(side='left', padx=2)
        ttk.Entry(size_frame, textvariable=self.size_y_var, width=5).pack(side='left')

        # Run Button
        ttk.Button(tab, text="Resize Images", command=self.run_resize).pack(pady=10)

    def create_console_area(self):
        frame = ttk.LabelFrame(self, text="Console Output", padding=10)
        frame.pack(expand=True, fill='both', padx=10, pady=10)

        self.console_text = scrolledtext.ScrolledText(frame, state='disabled', height=10, font=('Consolas', 9))
        self.console_text.pack(expand=True, fill='both')

        # Redirect stdout/stderr
        sys.stdout = ConsoleRedirector(self.console_text, "stdout")
        sys.stderr = ConsoleRedirector(self.console_text, "stderr")

    # --- Helpers ---
    def browse_video(self):
        filename = filedialog.askopenfilename(filetypes=[("Video files", "*.mp4;*.avi;*.mov"), ("All files", "*.*")])
        if filename:
            self.video_path_var.set(filename)

    def browse_folder(self, var):
        foldername = filedialog.askdirectory()
        if foldername:
            var.set(foldername)

    def run_in_thread(self, func, *args):
        # Disable buttons or show loading? For now just run.
        thread = threading.Thread(target=func, args=args)
        thread.start()

    # --- Actions ---
    def run_extract(self):
        video = self.video_path_var.get()
        out = self.extract_output_var.get()
        interval = self.interval_var.get()
        print(f"--- Starting Extraction: {video} -> {out} (Every {interval} frames) ---")
        self.run_in_thread(extract_frames, video, out, interval)

    def run_rembg(self):
        inp = self.rembg_input_var.get()
        out = self.rembg_output_var.get()
        print(f"--- Starting Background Removal: {inp} -> {out} ---")
        self.run_in_thread(process_images, inp, out)

    def run_resize(self):
        inp = self.resize_input_var.get()
        out = self.resize_output_var.get()
        sx = self.size_x_var.get()
        sy = self.size_y_var.get()
        print(f"--- Starting Resize: {inp} -> {out} ({sx}x{sy}) ---")
        self.run_in_thread(resize_images, inp, out, (sx, sy))

if __name__ == "__main__":
    app = App()
    app.mainloop()
