__author__ = "Priyanshu Raj"

from analysis import analyze
from transcribe import transcribe_subject
import re
from utils import *
import os,sys

log = logger()

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from config import Config
configuration = Config()

with open(configuration.transcribed_path, 'w', encoding='utf-8') as f: f.write('')
with open(configuration.json_path, 'w', encoding='utf-8') as f: f.write('[')

def get_audios(audio_dir_path=configuration.audio_dir_path) -> dict:
    subject_audios = {}
    pattern = re.compile(rf'(\w+_\d+)_(\d+)\.({'|'.join(fmt[1:] for fmt in configuration.supported_audio_formats)})$')
    for file in os.listdir(audio_dir_path):
        match = pattern.match(file)
        if match:
            subject_id, _, _ = match.groups()
            if subject_id in subject_audios: subject_audios[subject_id].add(file)
            else: subject_audios[subject_id] = set([file])
    return subject_audios

res_json = []
def write_json(output, path=configuration.json_path):
    print(c_text(output, 'yellow'), end='\n\n\n')
    global res_json
    res_json.append(output)

try:
    if __name__ == "__main__":
        log(f'Starting Minerva with project root: {configuration.project_root}', 'green')
        logo()
        subject_audios = get_audios()
        log(f'Found {len(subject_audios)} subjects to process.', 'cyan')
        for subject_id, audio_files in subject_audios.items():
            log(f'Processing subject: {subject_id} with {len(audio_files)} audio files.', 'yellow')
            audio_paths = set(os.path.join(configuration.audio_dir_path, file) for file in audio_files)
            testimonies = transcribe_subject(subject_id, audio_paths, configuration.whisper_model, configuration.transcribed_path)
            json_output = analyze(subject_id, testimonies, configuration.ollama_model)
            write_json(json_output)
            
except Exception as e: log(f'Error: {e}', 'red')
finally:
    if res_json:
        with open(configuration.json_path, 'a', encoding='utf-8') as f: f.write(','.join(res_json)+']')
        