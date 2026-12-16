from mutagen.easyid3 import EasyID3
import pygame
from tkinter.filedialog import *
from tkinter import *
pygame.init()

class FrameApp(Frame):
    
    def __init__(self, master):
        super(FrameApp, self).__init__(master)
        self.grid()
        self.musicPlayer = MusicPlayer()
        self.song_label = Label(self, fg='Black',font=('Helvetica 12 bold italic',10),bg='ivory2')
        self.song_label.grid(row=6,column=0)
        self.songs_display = Text(self,wrap=WORD,width=60)
        self.songs_display.grid(row=8,column=0)

        BUTTONS = [("PLAY SONG", self.play_song_btn, 2),
           ("PREVIOUS SONG", self.prev_song_btn, 4),
           ("PAUSE/UNPAUSE", self.pause_btn, 3),
           ("NEXT SONG", self.next_song_btn, 5),
           ("ADD TO LIST", self.add_songs_btn, 1)]

        for text, command, row in BUTTONS:
            self.create_btn(text, command, row)


    def create_btn(self, text: str, command, row: int):
        btn = Button(self, text=text, command=command, bg='AntiqueWhite1', width=40)
        btn.grid(row=row, column=0)

    def update_songs_display(self, songs_list: list):
        try:
            self.songs_display.delete(0.0, END)
        
            for key, item in enumerate(songs_list):
                song_data = self.musicPlayer.song_data(key)
                self.songs_display.insert(END, song_data + '\n')
        except:
            self.songs_display.insert(END, "error - file details are not provided")
            pass

    def add_songs_btn(self):
        self.musicPlayer.add_songs()
        self.update_songs_display(self.musicPlayer.songs_list)

    def play_song_btn(self):
        try:
            self.musicPlayer.play_song()
            self.song_label['text'] = "Now playing: Nr:" + \
                self.musicPlayer.song_data(self.musicPlayer.curr_song)
        except:
            pass

    def next_song_btn(self):
        try:
            self.musicPlayer.set_curr_song(self.musicPlayer.get_next_song())
            self.play_song_btn()
        except:
            pass

    def prev_song_btn(self):
        try:
            self.musicPlayer.set_curr_song(self.musicPlayer.get_previous_song())
            self.play_song_btn()
        except:
            pass

    def pause_btn(self):
        self.musicPlayer.toggle_pause()

    def auto_next_song(self):
        try:
            if self.musicPlayer.check_music():
                self.play_song_btn()
        except:
            pass

#################################################################################
#################################################################################
class MusicPlayer:
    def __init__(self):
        self.songs_list = list()
        self.is_paused = False
        self.curr_song = 0
        self.SONG_END = pygame.USEREVENT + 1

    def set_curr_song(self, song_index):
        try:
            if 0 <= song_index < len(self.songs_list):
                self.curr_song = song_index
        except:
            pass

    def check_music(self) -> bool:
        try:
            for event in pygame.event.get():
                if event.type == self.SONG_END:
                    self.curr_song = self.get_next_song()
                    return True

            return False
        except:
            pass

    def play_song(self):
        try:
            directory = self.songs_list[self.curr_song]
            pygame.mixer.music.load(directory)
            pygame.mixer.music.play(1, 0.0)
            pygame.mixer.music.set_endevent(self.SONG_END)
            self.is_paused = False
        except:
            pass

    def toggle_pause(self):
        try:
            if self.is_paused:
                pygame.mixer.music.unpause()
            else:
                pygame.mixer.music.pause()

            self.is_paused = not self.is_paused
        except:
            pass

    def get_next_song(self):
        try:
            if self.curr_song + 1 < len(self.songs_list):
                return self.curr_song + 1
            else:
                return 0
        except:
            pass

    
    def get_previous_song(self):
        try:
            if self.curr_song - 1 >= 0:
                return self.curr_song - 1
            else:
                return len(self.songs_list) - 1
        except:
            pass
    

    def add_songs(self):
        try:
            directory = askopenfilenames()
            for song_dir in directory:
                print(song_dir)
                self.songs_list.append(song_dir)
        except:
            pass

    def song_data(self, song_index):
            try:
                song = EasyID3(self.songs_list[song_index])
                song_data = str(song_index + 1) + " " + \
                            str(song['title'][0]) + " - " + str(song['artist'][0])
                return song_data
            except:
                pass

            
#################################################################################
window = Tk()
window.geometry("500x500")
window.title("MP3 Music Player")
#################################################################################
app = FrameApp(window)
#################################################################################
while True:
    # runs mainloop of program
    app.auto_next_song()
    app.update()
