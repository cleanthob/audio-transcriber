import librosa
import matplotlib.pyplot as plt


import librosa
import matplotlib.pyplot as plt


class AudioService:

    @staticmethod
    def plot_waveform(audio_path):

        signal, sample_rate = librosa.load(audio_path, sr=None)

        signal = signal[::100]

        plt.figure(figsize=(12, 4))

        plt.plot(signal)

        plt.title("Audio Waveform")

        plt.tight_layout()

        plt.savefig("outputs/waveform.png")

        plt.close()
