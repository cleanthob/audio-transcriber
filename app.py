import textwrap
import threading
import time
from pathlib import Path
from tkinter import filedialog, messagebox

import customtkinter as ctk
import librosa
from PIL import Image

from services.audio_service import AudioService
from services.whisper_service import WhisperService


class MainWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Audio Transcription Studio")
        self.after(0, lambda: self.wm_state("zoomed"))
        self.minsize(800, 500)

        self.audio_path = None

        self.create_widgets()

    def format_estimate(self, seconds):

        if seconds >= 60:
            minutes = round(seconds / 60, 1)
            return f"~{minutes} min"

        return f"~{int(seconds)} s"

    def get_output_dir(self):

        audio_name = Path(self.audio_path).stem

        output_dir = Path("outputs") / audio_name

        output_dir.mkdir(parents=True, exist_ok=True)

        return output_dir

    def create_widgets(self):

        title = ctk.CTkLabel(
            self, text="Audio Transcription Studio", font=("Arial", 28, "bold")
        )
        title.pack(pady=20)

        self.btn_select = ctk.CTkButton(
            self, text="Select Audio", command=self.select_audio
        )
        self.btn_select.pack(pady=10)

        self.lbl_file = ctk.CTkLabel(
            self, text="No audio selected", wraplength=1000, justify="left"
        )
        self.lbl_file.pack()

        self.model_combo = ctk.CTkComboBox(
            self, values=["tiny", "base", "small", "medium", "large"]
        )

        self.model_combo.set("base")
        self.model_combo.pack(pady=10)

        self.language_combo = ctk.CTkComboBox(
            self, values=["pt", "en", "es", "fr", "de"]
        )

        self.language_combo.set("pt")
        self.language_combo.pack(pady=10)

        self.btn_graph = ctk.CTkButton(
            self, text="Show Waveform", command=self.show_waveform
        )
        self.btn_graph.pack(pady=10)

        self.btn_transcribe = ctk.CTkButton(
            self, text="Transcribe", command=self.start_transcription
        )
        self.btn_transcribe.pack(pady=10)

        self.status_label = ctk.CTkLabel(self, text="")

        self.status_label.pack()

        self.waveform_label = ctk.CTkLabel(self, text="")

        self.waveform_label.pack()

        self.progress = ctk.CTkProgressBar(self, width=300, mode="indeterminate")

        self.progress.pack()
        self.progress.pack_forget()

    def select_audio(self):

        file_path = filedialog.askopenfilename(
            filetypes=[("Audio Files", "*.mp3 *.wav *.m4a *.ogg")]
        )

        if file_path:
            self.audio_path = file_path
            self.lbl_file.configure(text=Path(file_path).name)

    def show_waveform(self):

        if not self.audio_path:
            messagebox.showwarning("Warning", "Select an audio file first.")
            return

        duration = librosa.get_duration(path=self.audio_path)

        estimated_time = max(1, int(duration / 120))

        self.status_label.configure(
            text=f"Generating waveform... ({self.format_estimate(estimated_time)})"
        )

        self.progress.pack(pady=10)
        self.progress.start()

        thread = threading.Thread(target=self.generate_waveform, daemon=True)

        thread.start()

    def generate_waveform(self):

        start_time = time.time()

        try:

            output_dir = self.get_output_dir()

            AudioService.plot_waveform(self.audio_path, output_dir)

            image = ctk.CTkImage(Image.open("waveform.png"), size=(1000, 300))

            elapsed = time.time() - start_time

            self.after(0, lambda: self.update_waveform(image))

            self.after(
                0,
                lambda: self.status_label.configure(
                    text=f"Waveform generated in {elapsed:.1f}s"
                ),
            )

        except Exception as error:

            self.after(0, lambda: messagebox.showerror("Error", str(error)))

        finally:

            self.after(0, self.finish_progress)

    def update_waveform(self, image):

        self.waveform_label.configure(image=image, text="")

        self.waveform_label.image = image

    def start_transcription(self):

        if not self.audio_path:
            messagebox.showwarning("Warning", "Select an audio file.")
            return

        duration = librosa.get_duration(path=self.audio_path)

        model = self.model_combo.get()

        factors = {
            "tiny": 0.15,
            "base": 0.25,
            "small": 0.5,
            "medium": 1.0,
            "large": 2.0,
        }

        estimate = int(duration * factors.get(model, 1))

        self.status_label.configure(
            text=f"Transcribing... ({self.format_estimate(estimate)})"
        )

        self.btn_transcribe.configure(state="disabled")

        self.progress.pack(pady=10)
        self.progress.start()

        thread = threading.Thread(target=self.transcribe, daemon=True)

        thread.start()

    def transcribe(self):

        start_time = time.time()

        try:

            model = self.model_combo.get()
            language = self.language_combo.get()

            text = WhisperService.transcribe(self.audio_path, model, language)

            formatted_text = "\n\n".join(
                textwrap.fill(paragraph, width=100) for paragraph in text.split("\n")
            )

            output_dir = self.get_output_dir()

            transcription_file = output_dir / "transcription.txt"

            with open(transcription_file, "w", encoding="utf-8") as file:
                file.write(formatted_text)

            elapsed = time.time() - start_time

            self.after(
                0,
                lambda: self.status_label.configure(
                    text=f"Transcription completed in {elapsed:.1f}s"
                ),
            )

            self.after(
                0,
                lambda: messagebox.showinfo(
                    "Success",
                    f"Transcription completed in {elapsed:.1f} seconds.\n\nSaved in {transcription_file}",
                ),
            )

        except Exception as error:

            self.after(0, lambda: messagebox.showerror("Error", str(error)))

        finally:

            self.after(0, self.finish_transcription)

    def finish_progress(self):

        self.progress.stop()
        self.progress.pack_forget()

    def finish_transcription(self):

        self.progress.stop()
        self.progress.pack_forget()

        self.btn_transcribe.configure(state="normal")


if __name__ == "__main__":

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    app = MainWindow()
    app.mainloop()
