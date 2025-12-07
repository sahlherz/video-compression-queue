import time 
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from compressor import compress_video
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path="config.env") #This lets us access the values in config.env

#These lines just define variables for the values in config.env
INPUT_FOLDER = os.environ.get("INPUT_FOLDER", "to_compress") #in each case, the second argument is the default value
OUTPUT_FOLDER = os.environ.get("OUTPUT_FOLDER", "compressed")
CRF = os.environ.get("CRF", "30")
PRESET = os.environ.get("PRESET", "slow")
CODEC = os.environ.get("CODEC", "libx265")


class VideoHandler(FileSystemEventHandler): #this class lets us "handle" the files created in a folder, we will use it for the input folder
    def on_created(self, event): #when a file is created
        if not event.is_directory and event.src_path.lower().endswith((".mp4", ".mov", "m4v")): #if it isn't a directory and has one of these common video file extensions
            infile = event.src_path #then we take its source path and store it 
            outfile = infile.replace(INPUT_FOLDER, OUTPUT_FOLDER) #and make the output's source path and store it

            print(f"Compressing with CRF = {CRF}, preset = {PRESET}, codec = {CODEC}!")
            compress_video(infile, outfile, crf=CRF, preset=PRESET, codec=CODEC) #then we compress the video with our arguments
            print("Compression complete!")
            

def start_watcher(): #this function starts and manages our actual processes
    os.makedirs(INPUT_FOLDER, exist_ok=True) #Here we make input and output and output folders if they don't already exist
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    observer = Observer() #Then we initialize our observer, which is what watches the folder 
    observer.schedule(VideoHandler(), INPUT_FOLDER, recursive=False) #We set the observer to watch the input folder, and use VideoHandler when dealing with files in it
    observer.start() #Starting the observer's task, creating a thread
    try:
        while True:
            time.sleep(1) #If the python script reached the end of its instructions, everything would terminate, so we loop a sleep timer. The timer's interval doesn't actually affect the observer, which just runs whenever it gets notified of an event
    except KeyboardInterrupt: #If we do ctrl+c in the terminal it stops the observer
        observer.stop()
    observer.join() #These makes sure the main thread doesn't stop until the observer has stopped 


if __name__ == "__main__": #we run start_watcher if this script is called directly
    start_watcher()

