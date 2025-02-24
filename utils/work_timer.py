import time
import sys
import os
import threading


def play_sound(sound_file):
    """Play the sound file in a loop until the stop event is set."""
    backoff_time = 1  # Initial sleep time in seconds
    while not stop_event.is_set():  # Keep playing until stop_event is set
        os.system(f'afplay {sound_file}')
        time.sleep(backoff_time)  # Adjust the interval between plays as needed

        # Increase backoff time, but reset if it gets too high
        backoff_time = min(backoff_time * 1.5, 30)  # Cap max backoff time to 30 seconds


def countdown_timer(duration_seconds, label):
    """Display a countdown timer in the terminal."""
    while duration_seconds > 0:
        mins, secs = divmod(duration_seconds, 60)
        time_left = f"{mins:02}:{secs:02}"
        print(f"\r{label} Timer: {time_left}", end="")
        time.sleep(1)
        duration_seconds -= 1
    print("\r" + " " * 20, end="")  # Clear the line after countdown is done


# Create an event to control the sound thread
sound_file = '/System/Library/PrivateFrameworks/ScreenReader.framework/Versions/A/Resources/Sounds/AlertRepeat.aiff'
stop_event = threading.Event()

def work_timer(work_duration, break_duration):
    global stop_event
    one_min = 60
    try:
        while True:
            print(f"\nStarting work timer for {work_duration} minutes...\n")
            countdown_timer(work_duration * one_min, "Work")  # Work period countdown
            sound_thread = threading.Thread(target=play_sound, args=(sound_file,))
            sound_thread.start()  # Start the sound playback thread
            input("Press Enter to stop the alarm...")  # Wait for Enter to stop the sound
            stop_event.set()  # Signal the sound thread to stop
            sound_thread.join()  # Wait for the sound thread to finish
            stop_event.clear()

            print(f"\nStarting break timer for {break_duration} minutes...\n")
            countdown_timer(break_duration * one_min, "Break")  # Break period countdown
            sound_thread = threading.Thread(target=play_sound, args=(sound_file,))
            sound_thread.start()  # Start the sound playback thread
            input("Press Enter to stop the alarm...")  # Wait for Enter to stop the sound
            stop_event.set()  # Signal the sound thread to stop
            sound_thread.join()  # Wait for the sound thread to finish
            stop_event.clear()
    except KeyboardInterrupt:
        print("\nTimer stopped.")
        stop_event.set()  # Signal the sound thread to stop


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python work_timer.py <work_duration_in_minutes> <break_duration_in_minutes>")
        sys.exit(1)

    work_duration = int(sys.argv[1])
    break_duration = int(sys.argv[2])

    work_timer(work_duration, break_duration)
