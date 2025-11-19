import webbrowser
import urllib.parse

def search_meaning(term: str):
    """ Deschide o fereastra de browser cu cautarea Google pt sensul unui cuvant."""

    # Asiguram encodarea corecta a termenului

    encoded_term = urllib.parse.quote(term)
    url = f"https://www.google.com/search?q={encoded_term}+meaning"
    webbrowser.open(url)

def search_bedeutung(term: str):
    encoded_term = urllib.parse.quote(term)
    url = f"https://www.google.com/search?q={encoded_term}+Bedeutung"
    webbrowser.open(url)

# Exemplu de utilizare:

if __name__ == "__main__":
    search_meaning("cat")

