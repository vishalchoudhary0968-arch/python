import webbrowser
import time
import pyautogui

while True:
    choice = input("Type Anything: ")

    if "hi" in choice:
        print("Hello By Assistant")

    elif "search" in choice:
        query = choice[7:]
        webbrowser.open("https://www.google.com/search?q=" + query)

    elif "play" in choice:
        query = choice[5:]
        webbrowser.open("https://www.youtube.com/results?search_query=" + query)
        time.sleep(4)
        pyautogui.moveTo(400, 450)
        pyautogui.click()

    elif "bye" in choice:
        print("Bye")
        exit()