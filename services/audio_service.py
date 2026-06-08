import librosa
import matplotlib.pyplot as plt


class AudioService:

    @staticmethod
    def plot_waveform(audio_path):

        signal, sample_rate = librosa.load(audio_path, sr=None)

        plt.figure(figsize=(12, 4))

        plt.plot(signal)

        plt.title("Audio Waveform")

        plt.xlabel("Samples")

        plt.ylabel("Amplitude")

        plt.tight_layout()

        plt.show()
