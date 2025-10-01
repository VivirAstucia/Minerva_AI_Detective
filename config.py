import os

class Config:
    def __init__(self, project_root=None):
        if project_root is None:
            project_root = os.path.dirname(__file__)
        
        self.project_root = project_root
        self.audio_dir_path = os.path.join(project_root, 'data/audio')
        self.transcribed_path = os.path.join(project_root, 'transcribed.txt')
        self.json_path = os.path.join(project_root, 'PrelimsSubmission.json')
        self.whisper_model = 'medium.en'
        self.ollama_model = 'gpt-oss:20b'
        self.supported_audio_formats = ('.mp3', '.wav', '.m4a', '.flac', '.aac', '.ogg', '.wma')