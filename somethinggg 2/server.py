import os
from datetime import datetime
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


# ============================================================
# SETTINGS
# ============================================================

PORT = 8000
YEAR = 2026

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

IMAGES_DIR = os.path.join(BASE_DIR, "images")
STATIC_DIR = os.path.join(BASE_DIR, "static")
UPLOADS_DIR = os.path.join(BASE_DIR, "uploads")


# ============================================================
# YOUR 25 DOORS
# ============================================================

DOOR_IMAGES = [
    "door-one.png",
    "door-two.png",
    "door-three.png",
    "door-four.png",
    "door-five.png",
    "door-six.png",
    "door-seven.png",
    "door-eight.png",
    "door-nine.png",
    "door-ten.png",
    "door-eleven.png",
    "door-twelve.png",
    "door-thirteen.png",
    "door-fourteen.png",
    "door-fifteen.png",
    "door-sixteen.png",
    "door-seventeen.png",
    "door-eighteen.png",
    "door-nineteen.png",
    "door-twenty.png",
    "door-twenty-one.png",
    "door-twenty-two.png",
    "door-twenty-three.png",
    "door-twenty-four.png",
    "door-twenty-five.png",
]


# ============================================================
# CALENDAR CONTENT
# ============================================================

CONTENT = {
    1: """
    <div class="day-content">
        <h1>💌 December 1st</h1>

        <h2>For you ♡</h2>

        <p>
            Welcome to your little Christmas calendar!
        </p>

        <p>
            I wanted to make you something that we could share
            even from far away, so every day theres a little
            surprise waiting for you here.
        </p>

        <p>
            This is only the beginning...
        </p>

        <p class="signature">
            ♡
        </p>
    </div>
    """,

    2: """
    <div class="day-content">
        <h1>🎮 Day 2 — Little Game</h1>

        <p>
            Okay, time for a tiny challenge.
        </p>

        <p>
            Answer this:
        </p>

        <h2>What do you think is my favourite thing about you?</h2>

        <div class="game-options">
            <button onclick="alert('Hmmmm... maybe 👀')">
                Your personality
            </button>

            <button onclick="alert('That is definitely a good answer ♡')">
                Your sense of humour
            </button>

            <button onclick="alert('You might be onto something...')">
                Everything
            </button>
        </div>

        <p>
            There may or may not be a correct answer...
        </p>
    </div>
    """,

    3: """
    <div class="day-content">
        <h1>🎵 Day 3 — Our Song</h1>

        <p>
            Today's surprise is a song that makes me think of us.
        </p>

        <div class="song-card">
            <h2>🎶 [PUT YOUR SONG HERE]</h2>

            <p>
                This song reminds me of you because...
            </p>

            <p>
                [WRITE YOUR LITTLE MESSAGE HERE]
            </p>
        </div>

        <p>
            Press play and listen to it while thinking of us. ♡
        </p>
    </div>
    """,

    4: """
    <div class="day-content">
        <h1>😂 Day 4 — Our Inside Joke</h1>

        <p>
            You already know what this means...
        </p>

        <div class="joke-card">
            <h2>[YOUR INSIDE JOKE HERE]</h2>

            <p>
                I still can't believe this became one of
                our things.
            </p>

            <p>
                And somehow it still makes me laugh. ♡
            </p>
        </div>

        <button onclick="alert('You know exactly what I mean 😂')">
            Click if you know
        </button>
    </div>
    """,

    5: """
    <div class="day-content">
        <h1>🎙️ Day 5 — A Little Message</h1>

        <p>
            Today you get something you can actually hear.
        </p>

        <p>
            I recorded a little voice message for you. ♡
        </p>

        <audio controls>
            <source src="/uploads/day5-voice-message.mp3" type="audio/mpeg">
            Your browser does not support audio.
        </audio>

        <p class="small-note">
            Put your headphones on first. :)
        </p>
    </div>
    """,

    # Days 6–25 will go here later.
}


# ============================================================
# TIME
# ============================================================

def current_time():
    return datetime.now()


def unlock_time(day):
    return datetime(
        YEAR,
        12,
        day,
        0,
        0,
        0
    )


def is_unlocked(day):
    return current_time() >= unlock_time(day)


# ============================================================
# HTML ESCAPING
# ============================================================

def escape_html(text):
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#039;")
    )


# ============================================================
# MAIN CALENDAR HTML
# ============================================================

def calendar_html():

    cards = ""

    for day in range(1, 26):

        if is_unlocked(day):
            status = "UNLOCKED"
            css_class = "unlocked"
        else:
            status = "LOCKED"
            css_class = "locked"

        image = DOOR_IMAGES[day - 1]

        cards += f"""
        <a href="/day/{day}" class="door-card {css_class}">

            <div class="door-number">
                {day}
            </div>

            <img
                src="/images/{image}"
                class="door-image"
                alt="Door {day}"
            >

            <div class="door-status">
                {status}
            </div>

        </a>
        """

    return f"""
<!DOCTYPE html>

<html lang="en">

<head>

<meta charset="UTF-8">

<meta
name="viewport"
content="width=device-width, initial-scale=1.0"
>

<title>Our Christmas Advent Calendar</title>

<link
rel="stylesheet"
href="/static/style.css"
>

</head>


<body>

<div class="page">


<header class="main-header">

<p class="small-title">
A little Christmas surprise
</p>

<h1>
🎄 Our Advent Calendar 🎄
</h1>

<p class="subtitle">
December {YEAR}
</p>

<p class="instruction">
Come back every day to unlock another door ❤️
</p>

</header>


<main class="calendar">

{cards}

</main>


<footer>

<p>
Made with ❤️
</p>

</footer>


</div>

<script src="/static/script.js"></script>

</body>

</html>
"""


# ============================================================
# DAY PAGE
# ============================================================

def day_html(day):

    if not is_unlocked(day):

        unlock = unlock_time(day)

        return f"""
<!DOCTYPE html>

<html>

<head>

<meta charset="UTF-8">

<meta
name="viewport"
content="width=device-width, initial-scale=1.0"
>

<title>Not Yet...</title>

<link
rel="stylesheet"
href="/static/style.css"
>

</head>

<body>

<div class="locked-page">

<div class="locked-box">

<div class="big-lock">
🔒
</div>

<h1>
Sneaky...
</h1>

<p>
Day {day} isn't ready yet.
</p>

<p>
It unlocks on:
</p>

<strong>
{unlock.strftime("%d December %Y at %H:%M")}
</strong>

<br>

<a href="/" class="big-button">
Back to the calendar
</a>

</div>

</div>

</body>

</html>
"""


    data = CONTENT[day]

    title = escape_html(
        data["title"]
    )

    content = data["content"]

    content_type = data["type"]

    if content_type == "message":

        content_html = f"""
<div class="content-box">

<div class="message-text">

{escape_html(content).replace(chr(10), "<br>")}

</div>

</div>
"""

    elif content_type == "letter":

        content_html = f"""
<div class="letter">

<div class="letter-content">

{escape_html(content).replace(chr(10), "<br>")}

</div>

</div>
"""

    elif content_type == "image":

        content_html = f"""
<div class="content-box">

<img
src="/uploads/{escape_html(content)}"
class="main-content-image"
>

</div>
"""

    elif content_type == "audio":

        content_html = f"""
<div class="content-box">

<h2>🎧 A little surprise</h2>

<audio controls class="audio-player">

<source src="/uploads/{escape_html(content)}">

</audio>

</div>
"""

    elif content_type == "video":

        content_html = f"""
<div class="content-box">

<video controls class="main-video">

<source src="/uploads/{escape_html(content)}">

</video>

</div>
"""

    elif content_type == "link":

        content_html = f"""
<div class="content-box">

<h2>🔗 Your surprise</h2>

<a
href="{escape_html(content)}"
target="_blank"
class="big-button"
>
Open it ❤️
</a>

</div>
"""

    elif content_type == "puzzle":

        content_html = f"""
<div class="content-box">

<h2>🧩 Puzzle</h2>

<p>
{escape_html(content).replace(chr(10), "<br>")}
</p>

<button
onclick="revealPuzzle()"
class="big-button"
>
Reveal
</button>

<div
id="puzzle-answer"
class="hidden-answer"
>
✨ Surprise! ✨
</div>

</div>
"""

    elif content_type == "game":

        content_html = f"""
<div class="content-box">

<h2>❤️ Little Game</h2>

<p>
{escape_html(content).replace(chr(10), "<br>")}
</p>

<button
id="heart-button"
onclick="clickHeart()"
class="heart-button"
>
❤️
</button>

<p>
Hearts:
<span id="heart-count">0</span>
</p>

</div>
"""

    else:

        content_html = """
<div class="content-box">
Nothing here yet ❤️
</div>
"""

    return f"""
<!DOCTYPE html>

<html lang="en">

<head>

<meta charset="UTF-8">

<meta
name="viewport"
content="width=device-width, initial-scale=1.0"
>

<title>{title}</title>

<link
rel="stylesheet"
href="/static/style.css"
>

</head>

<body>

<div class="page day-page">

<a href="/" class="back-button">
← Back to the calendar
</a>

<main class="day-content">

<div class="day-number-big">
{day}
</div>

<h1>
{title}
</h1>

{content_html}

</main>

<footer>
🎄 ❤️ 🎄
</footer>

</div>

<script src="/static/script.js"></script>

</body>

</html>
"""


# ============================================================
# SERVER
# ============================================================

class AdventHandler(SimpleHTTPRequestHandler):

    def do_GET(self):

        path = self.path.split("?")[0]

        # HOME
        if path == "/" or path == "/index.html":

            self.send_html(
                calendar_html()
            )

            return

        # DAY
        if path.startswith("/day/"):

            try:
                day = int(
                    path.split("/")[-1]
                )

            except ValueError:

                self.send_error(404)
                return

            if day < 1 or day > 25:

                self.send_error(404)
                return

            self.send_html(
                day_html(day)
            )

            return

        # IMAGES
        if path.startswith("/images/"):

            filename = os.path.basename(
                path[len("/images/"):]
            )

            self.send_file(
                os.path.join(
                    IMAGES_DIR,
                    filename
                )
            )

            return

        # STATIC
        if path.startswith("/static/"):

            filename = os.path.basename(
                path[len("/static/"):]
            )

            self.send_file(
                os.path.join(
                    STATIC_DIR,
                    filename
                )
            )

            return

        # UPLOADS
        if path.startswith("/uploads/"):

            filename = os.path.basename(
                path[len("/uploads/"):]
            )

            self.send_file(
                os.path.join(
                    UPLOADS_DIR,
                    filename
                )
            )

            return

        self.send_error(404)


    def send_html(self, html):

        data = html.encode("utf-8")

        self.send_response(200)

        self.send_header(
            "Content-Type",
            "text/html; charset=utf-8"
        )

        self.send_header(
            "Content-Length",
            str(len(data))
        )

        self.end_headers()

        self.wfile.write(data)


    def send_file(self, path):

        if not os.path.isfile(path):

            self.send_error(404)
            return

        with open(path, "rb") as file:

            data = file.read()

        extension = os.path.splitext(
            path
        )[1].lower()

        mime_types = {

            ".png": "image/png",
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".gif": "image/gif",
            ".webp": "image/webp",

            ".css": "text/css",

            ".js": "application/javascript",

            ".mp3": "audio/mpeg",
            ".wav": "audio/wav",
            ".ogg": "audio/ogg",

            ".mp4": "video/mp4",
            ".webm": "video/webm"
        }

        mime = mime_types.get(
            extension,
            "application/octet-stream"
        )

        self.send_response(200)

        self.send_header(
            "Content-Type",
            mime
        )

        self.send_header(
            "Content-Length",
            str(len(data))
        )

        self.end_headers()

        self.wfile.write(data)


# ============================================================
# START
# ============================================================

def main():

    server = ThreadingHTTPServer(
        ("127.0.0.1", PORT),
        AdventHandler
    )

    print()
    print("==========================================")
    print("🎄 CHRISTMAS ADVENT CALENDAR 🎄")
    print("==========================================")
    print()
    print("SERVER IS RUNNING!")
    print()
    print("Open Firefox and go to:")
    print()
    print("http://127.0.0.1:8000")
    print()
    print("Keep this window running.")
    print()
    print("Press Ctrl+C to stop.")
    print("==========================================")
    print()

    server.serve_forever()


if __name__ == "__main__":
    main()