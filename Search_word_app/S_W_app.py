import FreeSimpleGUI as sg
import webbrowser
import time

sg.theme("Black")

clock = sg.Text('', key="clock")

label1 = sg.Text("Enter a word in english.")
input_box1 = sg.InputText(tooltip="Enter a word.", key="word")
search_button1 = sg.Button("Search", size=6, tooltip="Search", key="Search")

label2 = sg.Text("Enter a word in german.")
input_box2 = sg.InputText(tooltip="Enter a word.", key="wort")
search_button2 = sg.Button("Search", size=6, tooltip="suchen", key="suchen")


exit_button = sg.Button("Exit")

window = sg.Window("Search_Word_App",
                   layout=[[clock],
                           [label1],
                           [input_box1, search_button1],
                           [label2],
                           [input_box2, search_button2],
                           [exit_button]],
                   font=('Helvetica', 11))

while True:
    event, values = window.read(timeout=200)

    if event in (sg.WIN_CLOSED, "Exit"):
        break

    window["clock"].update(value=time.strftime("                                                                          "
                                               "%b %d, %Y %H:%M:%S"))

    if event =="Search":
        term = values["word"]
        webbrowser.open("https://www.google.com/search?q=" + term + " meaning")
        if term.strip():
            sg.popup(f"You search for: {term}", font=("Helvetica", 11))
        else:
            sg.popup("Please enter a search term.", font=("Helvetica", 11))

    # "https://www.youtube.com/results?search_query="

    elif event == "suchen":
        term = values["wort"]
        webbrowser.open("https://www.google.com/search?q=" + term + " Bedeutung")
        if term.strip():
            sg.popup(f"You search for: {term}", font=("Helvetica, 11"))
        else:
            sg.popup("Please enter a search term.", font=("Helvetica", 11))

window.close()

