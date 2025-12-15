from pathlib import Path
from pprint import pprint
import shutil

class Manager(Path):
    def __init__(self, *args):
        super().__init__(*args)
        
    @property
    def dirs(self):
        return [f for f in self.iterdir() if f.is_dir()]
    
    @property
    def files(self):
        return [f for f in self.iterdir() if f.is_file()]

    def getElements(self):
        return [{
            'name':f.name,
            'path':str(f),
            'is_file':f.is_file()
        } for f in self.iterdir()]
    
    def getFormatedElements(self):
        return {
            'name':self.name,
            'path':str(self),
            'file_length':len(self.files),
            'folder_length': len(self.dirs),
            'elements':self.getElements()
        }
    
    
    
    

 

