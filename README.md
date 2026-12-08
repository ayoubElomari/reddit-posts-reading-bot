# Reddit posts reading bot

My first go at making videos automatically, in 2023. It picks one of the day's top posts on r/AskReddit, takes a screenshot of the post and of a comment you choose, has a text to speech voice read both, and joins everything into an MP4.

Finding tools like MoviePy slow and clunky is part of why I later started [Rendr](https://github.com/ayoubElomari/rendr-beta-v1.3.1).

## How it works

1. `main.py` fetches the top posts and skips the ones marked over 18.
2. `utils/scraper.py` opens the post in Chrome with Selenium and takes the screenshots.
3. `utils/functionalities.py` turns the text into speech with pyttsx3.
4. `utils/output.py` puts images and audio together with MoviePy.

## Running it

```
pip install -r requirements.txt
python main.py
```

You are asked which comment to read. The video is written to an `output` folder two levels above the project. The voice is picked by its position in your system's list (`voices[7]`), so change it if you have fewer voices.

## Status

Old and not maintained. It reads Reddit's page structure as it was then, and I have not run it recently.
