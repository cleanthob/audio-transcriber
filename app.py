import threading
from tkinter import filedialog, messagebox

import customtkinter as ctk
from PIL import Image

from services.audio_service import AudioService
from services.whisper_service import WhisperService


class MainWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Audio Transcription Studio")
        self.after(0, lambda: self.wm_state("zoomed"))

        self.audio_path = None

        self.create_widgets()

    def create_widgets(self):

        title = ctk.CTkLabel(
            self, text="Audio Transcription Studio", font=("Arial", 28, "bold")
        )
        title.pack(pady=20)

        self.btn_select = ctk.CTkButton(
            self, text="Select Audio", command=self.select_audio
        )
        self.btn_select.pack(pady=10)

        self.lbl_file = ctk.CTkLabel(self, text="No audio selected")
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

        self.progress = ctk.CTkProgressBar(self, width=500, mode="indeterminate")

        self.progress.pack(pady=10)
        self.progress.pack_forget()

        self.waveform_label = ctk.CTkLabel(self, text="")

        self.waveform_label.pack(padx=20, pady=20, fill="both", expand=True)

    def select_audio(self):

        file_path = filedialog.askopenfilename(
            filetypes=[("Audio Files", "*.mp3 *.wav *.m4a *.ogg")]
        )

        if file_path:
            self.audio_path = file_path
            self.lbl_file.configure(text=file_path)

    def show_waveform(self):

        if not self.audio_path:
            messagebox.showwarning("Warning", "Select an audio file first.")
            return

        self.progress.pack(pady=10)
        self.progress.start()

        thread = threading.Thread(target=self.generate_waveform, daemon=True)

        thread.start()

    def generate_waveform(self):

        try:

            AudioService.plot_waveform(self.audio_path)

            image = ctk.CTkImage(Image.open("waveform.png"), size=(1000, 300))

            self.after(0, lambda: self.update_waveform(image))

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

        self.btn_transcribe.configure(state="disabled")

        self.progress.pack(pady=10)
        self.progress.start()

        thread = threading.Thread(target=self.transcribe, daemon=True)

        thread.start()

    def transcribe(self):

        try:

            model = self.model_combo.get()
            language = self.language_combo.get()

            text = WhisperService.transcribe(self.audio_path, model, language)

            with open("outputs/transcription.txt", "w", encoding="utf-8") as file:

                file.write(text)

            self.after(
                0,
                lambda: messagebox.showinfo(
                    "Success",
                    "Transcription completed.\n\nSaved in outputs/transcription.txt",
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
