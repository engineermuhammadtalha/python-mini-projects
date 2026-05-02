import time
import datetime
import pygame

def play_alarm(sound_file):
    pygame.mixer.init()
    try:
        pygame.mixer.music.load(sound_file)
        pygame.mixer.music.play(-1)  # loop until stopped
        print("⏰ Alarm ringing! Press Ctrl+C to stop.")
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        pygame.mixer.music.stop()
        print("Alarm stopped.")
    except Exception as e:
        print(f"Error playing sound: {e}")

def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}")
    try:
        alarm_24 = datetime.datetime.strptime(alarm_time, "%I:%M %p").strftime("%H:%M")
    except ValueError:
        print("Invalid format. Use hh:mm AM/PM (e.g., 07:30 PM).")
        return
    
    while True:
        now = datetime.datetime.now().strftime("%H:%M")
        if now == alarm_24:
            play_alarm("alarm.mp3")  # put alarm.mp3 or alarm.wav in the same folder
            break
        time.sleep(10)

if __name__ == "__main__":
    alarm_time_ = input("Enter alarm time (hh:mm AM/PM): ")
    set_alarm(alarm_time_)
