import os
import shutil

extensions = {"images" : [".png", ".jpg", ".jpeg", ".webp"], 
              "docs" : [".pdf", ".docx"], 
              "media" : [".wav", ".mp4", ".mp3"], 
              "scripts": [".php", ".js", ".py", ".html", ".css", ".cpp"]
              }

def move_file(file):
    if os.path.isfile(file):
        _, file_suffix = os.path.splitext(file)
        file_suffix = file_suffix.lower()
        file_category = ""
        for category in extensions.keys():
            if file_suffix in extensions[category]:
                file_category = category
                break

        if not file_category:
            return
        
        if not os.path.exists(f"./{file_category}/{file}"):
            os.makedirs(f"./{file_category}", exist_ok=True)
            shutil.move(file, f"./{file_category}")
        
    
folder_content = os.listdir('.')
for file in folder_content:
    move_file(file)