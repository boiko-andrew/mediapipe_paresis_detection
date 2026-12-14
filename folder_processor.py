from pathlib import Path


class FolderProcessor:
    folder_path: str
    patients: []

    def __init__(self, folder_path):
        self.folder_path = folder_path
        self.patients = []

    def get_all_patient_names(self):
        path = Path(self.folder_path)
        print(f'path is: {path}')
        patient_names = [item.name for item in path.iterdir() if item.is_dir()]
        return patient_names
