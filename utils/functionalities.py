import random, os, pyttsx3

def screenshot(elem):
    # Getting a unique path
    saving_path = get_new_path("./temp/screenshots", "Temp-screenee", "png")

    # Screenshoting...
    elem.screenshot(saving_path)
    return saving_path

def get_voice(text):
    saving_path = get_new_path("./temp/audios", "Temp-audio", "mp3")

    engine = pyttsx3.init()
    
    # Good Voices: 0, 7, 10, 11 (scary?), 32, 37 (frensh), 
    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[7].id)
    
    engine.save_to_file(text, saving_path)
    engine.runAndWait()

    return saving_path

def get_new_path(directory = '', name="", extension="txt"):
    if not os.path.exists(directory):
        if directory.startswith("./"):
            directory = directory[2:len(directory)]

        new_dir = "."
        for dir in directory.split('/'):
            new_dir += "/"+dir
            if not os.path.exists(new_dir):
                os.mkdir(new_dir)

    saving_path = 0
    while not saving_path and os.path.exists(saving_path):
        saving_path = f"{directory}/{name}  #{random.randint(-9999999999999, 99999999999999)}.{extension}"

    return saving_path


if __name__ == "__main__":
    get_new_path("./output/testing/audio/hi/", "deving here", "qsdf")
