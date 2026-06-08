import threading
from tkinter import filedialog, messagebox

import customtkinter as ctk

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

        self.textbox = ctk.CTkTextbox(self, width=850, height=350)
        self.textbox.pack(padx=20, pady=20, fill="both", expand=True)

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

        AudioService.plot_waveform(self.audio_path)

    def start_transcription(self):

        if not self.audio_path:
            messagebox.showwarning("Warning", "Select an audio file.")
            return

        self.btn_transcribe.configure(state="disabled")

        self.progress.start()

        thread = threading.Thread(target=self.transcribe)

        thread.daemon = True
        thread.start()

    def transcribe(self):

        try:

            model = self.model_combo.get()
            language = self.language_combo.get()

            text = WhisperService.transcribe(self.audio_path, model, language)

            with open("outputs/transcription.txt", "w", encoding="utf-8") as file:

                file.write(text)

            self.after(0, lambda: self.update_textbox(text))

            self.after(
                0, lambda: messagebox.showinfo("Success", "Transcription completed.")
            )

        except Exception as error:

            self.after(0, lambda: messagebox.showerror("Error", str(error)))

        finally:

            self.after(0, self.finish_transcription)

    def update_textbox(self, text):

        self.textbox.delete("1.0", "end")

        self.textbox.insert("1.0", text)

    def finish_transcription(self):

        self.progress.stop()
        self.progress.pack_forget()

        self.btn_transcribe.configure(state="normal")


if __name__ == "__main__":

    ctk.set_appearance_mode("dark")

    ctk.set_default_color_theme("green")

    app = MainWindow()

    app.mainloop()
