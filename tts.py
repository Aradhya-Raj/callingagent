from gtts import gTTS
import os
from playsound import playsound

def text_to_speech_gtts(text, language='en', filename='speech.mp3'):
    """
    Converts a text string to speech and saves it as an MP3 file using gTTS,
    then plays the audio file.

    Args:
        text (str): The text to be spoken.
        language (str): The language of the text (e.g., 'en' for English).
        filename (str): The name for the output audio file.
    """
    try:
        print("Connecting to Google's Text-to-Speech service...")
        
        # Create a gTTS object
        # text: The text to be spoken.
        # lang: The language (ISO 639-1 code).
        # slow: Set to False for normal speed, True for slower speed.
        speech_obj = gTTS(text=text, lang=language, slow=False)

        print(f"Saving audio to '{filename}'...")
        # Save the converted audio to a file
        speech_obj.save(filename)

        # Get the absolute path for a clear message
        absolute_path = os.path.abspath(filename)
        print(f"Audio file saved successfully at: {absolute_path}")

        # Play the audio file
        print("Playing audio...")
        playsound(filename)
        print("Playback finished.")

        # Optional: Clean up by removing the file after playing
        # os.remove(filename)
        # print(f"Cleaned up and removed '{filename}'.")

    except Exception as e:
        print(f"An error occurred: {e}")
        print("Please check your internet connection and ensure the library is installed correctly.")


def main():
    """Main function to run the demo."""
    sentence = "have a nice day"
    text_to_speech_gtts(sentence)

if __name__ == "__main__":
    main()
