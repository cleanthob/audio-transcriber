import librosa
import matplotlib.pyplot as plt


class AudioService:

    @staticmethod
    def plot_waveform(audio_path, output_dir):

        signal, sample_rate = librosa.load(audio_path, sr=None)

        signal = signal[::100]

        plt.figure(figsize=(12, 4))

        plt.plot(signal)

        plt.title("Audio Waveform")

        plt.tight_layout()

        waveform_file = output_dir / "waveform.png"

        plt.savefig(waveform_file)

        plt.close()
