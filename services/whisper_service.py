import whisper


class WhisperService:

    @staticmethod
    def transcribe(audio_path, model_name, language):

        model = whisper.load_model(model_name)

        result = model.transcribe(audio_path, language=language)

        text = result["text"]

        if not text.strip():

            raise ValueError("Empty transcription.")

        return text
