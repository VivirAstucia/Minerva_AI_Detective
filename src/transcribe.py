__author__ = "Priyanshu Raj"

import re
import whisper
import logging
from utils import c_text, logger
log = logger()


def transcript_audio(path, model = 'medium.en'):
    """Transcribe audio files to text. 
        Uses Whisper medium.en model.
        FFmpeg must be installed and in PATH.

    Args:
        path (str): audio file path

    Returns:
        str: transcribed string
    """
    
    t_model = whisper.load_model(model)
    result = t_model.transcribe(path)
    return (result["text"])

def write_transcribed(subject_id, testimonies, path):
    """Write transcribed testimonies to a file.

    Args:
        subject_id (str): The ID of the subject.
        testimonies (list): The list of transcribed testimonies.
        path (str, optional): The file path to write the transcriptions. Defaults to transcribed_path.
    """
    with open(path, 'a', encoding='utf-8') as f:
        for i, testimony in enumerate(testimonies, 1):
            testimony = testimony.lower()
            testimony = re.sub(r'[^a-z]', ' ', testimony)
            testimony = re.sub(r'\s+', ' ', testimony).strip()
            f.write(f'{subject_id}_{i}.mp4: {testimony}\n')

def transcribe_subject(subject_id, audio_paths, model, transcribed_path) -> list:
    """Transcribe all audio files of a given subject and write to a file.
    """
    print(c_text('Start', 'green'), c_text(subject_id, 'cyan'))
    log('Starting Transcription', 'green')
    testimonies = [transcript_audio(audio_path, model) for audio_path in sorted(audio_paths)]
    log('Transcription finished', 'cyan')
    print('\n', *[c_text(testimony, 'yellow') for testimony in testimonies], sep='\n---\n', end='\n\n')
    write_transcribed(subject_id, testimonies, transcribed_path)
    log('Transcription Written', 'green')
    return testimonies
