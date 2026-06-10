import os;
from pydub import AudioSegment;

#convert all wav files in a folder to mp3, including subfolders
def convert_wav_to_mp3(folder):
    main_filecount = 0
    for el in os.listdir(folder):
        if el.lower().endswith(".wav"):
            wav_path = os.path.join(folder, el)
            filename = el.split(".")[0]
            audio = AudioSegment.from_wav(wav_path)
            audio.export(os.path.join(folder, filename + ".mp3"), format="mp3")
            main_filecount += 1
    print(f"Converted {main_filecount} WAV files in {folder}")
    list_subfolders = [f.path for f in os.scandir(folder) if f.is_dir()]
    for subfolder in list_subfolders:
        subfolder_filecount = 0
        for file in os.listdir(subfolder):
            if file.lower().endswith(".wav"):
                wav_path = os.path.join(os.path.join(folder, subfolder), file)
                filename = file.split(".")[0]
                audio = AudioSegment.from_wav(wav_path)
                audio.export(os.path.join(folder, subfolder, filename + ".mp3"), format="mp3")
                subfolder_filecount += 1
        print(f"Converted {subfolder_filecount} WAV files in {os.path.join(folder, subfolder)}")
samples_folder = "C:\\Users\\laney\\Documents\\GitHub\\tl_tool_online\\public\\impulse-responses"
try:
    convert_wav_to_mp3(samples_folder)
except Exception as e:
    print(f"An error occurred: {e}")