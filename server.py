import os
from datetime import datetime, timezone, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse
import html


# ============================================================
# SETTINGS
# ============================================================

# The Advent calendar is for 2026.
YEAR = 2026

# TEMPORARY PREVIEW MODE
# True = every door is unlocked for testing
# False = normal calendar dates are used
PREVIEW_MODE = False

# Port used locally.
# When we put this online, the hosting service can provide its
# own port automatically.
PORT = int(os.environ.get("PORT", "8000"))

# France is UTC+1 during December.
# This means the calendar unlocks at midnight in France,
# regardless of where the server is physically located.
FRANCE_TIMEZONE = timezone(timedelta(hours=1))

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(BASE_DIR, "images")


# ============================================================
# DOOR IMAGES
# ============================================================

DOOR_IMAGES = {
    1: "door-one.png",
    2: "door-two.png",
    3: "door-three.png",
    4: "door-four.png",
    5: "door-five.png",
    6: "door-six.png",
    7: "door-seven.png",
    8: "door-eight.png",
    9: "door-nine.png",
    10: "door-ten.png",
    11: "door-eleven.png",
    12: "door-twelve.png",
    13: "door-thirteen.png",
    14: "door-fourteen.png",
    15: "door-fifteen.png",
    16: "door-sixteen.png",
    17: "door-seventeen.png",
    18: "door-eighteen.png",
    19: "door-nineteen.png",
    20: "door-twenty.png",
    21: "door-twenty-one.png",
    22: "door-twenty-two.png",
    23: "door-twenty-three.png",
    24: "door-twenty-four.png",
    25: "door-twenty-five.png",
}


# ============================================================
# CONTENT
# ============================================================
#
# THIS is the main section you will personalize.
#
# Replace every TO-FILL-HERE with your own text.
#
# You can use normal HTML inside the content.
#
# For example:
#
# <h2>Hello!</h2>
# <p>This is my message.</p>
#
# ============================================================

CONTENT = {

    # --------------------------------------------------------
    # DAY 1
    # --------------------------------------------------------

    1: """
    <div class="day-content">

        <div class="emoji-title">💌</div>

        <h1>December 1st</h1>

        <h2>Little letter for you ^^</h2>

        <p>
            My love, I just want you to know how much you mean to me.
        </p>

        <p>
            You make my days brighter just by being in them, and I’m so grateful for every moment we share.
        </p>

        <p>
            I love you more than words can explain, and I’m so lucky to have you. ♥  Love you always ♥ ♥ 
        </p>

        <div class="special-message">
            I Love You so so so so so so so so so so so MUCHHHHHHHHHHHHHHHHH My Sweet Lovely Adorable Arek, please never change how you are, you're the best ^^ 
        </div>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 2
    # --------------------------------------------------------

    2: """
    <div class="day-content">

        <div class="emoji-title">🎮</div>

        <h1>December 2nd</h1>

        <h2>Little Question Timeeeeee</h2>

        <p>
            Easy, have three options, choose the right one ^^
        </p>

        <div class="game-box">

            <h2>What kind of gift would make me happiest?</h2>

            <button onclick="gameAnswer('Eh-? nah ;w;')">
                Jewelry
            </button>

            <button onclick="gameAnswer('Eh-? nah ;w;')">
                CHOCOLATE
            </button>

            <button onclick="gameAnswer('Hehehehehe ^^')">
                Something handmade
            </button>

        </div>

        <p id="game-result"></p>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 3
    # --------------------------------------------------------

    3: """
    <div class="day-content">

        <div class="emoji-title">🎨</div>

        <h1>December 3th</h1>

        <h2>A Little Drawing For You</h2>

        <p>
            Something little I've done for you ^^ (hihihihi)
        </p>

        <div class="drawing-box">

        <h2>A little something for you 🎨</h2>

        <img src="/images/day3-drawing.png"
        class="surprise-drawing">

        </div>

        <p>
            I hope you like it ♥
        </p>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 4
    # --------------------------------------------------------

    4: """
    <div class="day-content">

        <div class="emoji-title">😂</div>

        <h1>December 4th</h1>

        <h2>Our Inside Joke</h2>

        <p>
            We basically have two type of humor most of the time :p
        </p>

        <div class="joke-box">

            <h2>The 'Windows ☕️' when something happens, and the dirty one, even if, this one remain my favorite one </h2>

            <p>
                (thanks again for all those time of helping me with me pc ^^)
            </p>

        </div>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 5
    # --------------------------------------------------------

    5: """
    <div class="day-content">

        <div class="emoji-title">🎙️</div>

        <h1>December 5th</h1>

        <h2>A Little Message</h2>

        <p>
            Little surprise ^^ (careful on the volume before listening tho :p )
        </p>

        <div class="audio-box">

            <p>
                🎧 Listen to this:
            </p>

            <audio controls>
                <source
                    src="/images/day5-audio.mp3"
                    type="audio/mpeg">
                
                Your browser does not support audio.
            </audio>

        </div>

        <p>
            Hope to make your start / end of day better ^^ 
        </p>
        
        <button onclick="showSecret()">
            Need the text? it's here ^^
        </button>

        <p id="secret-message"></p>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 6
    # --------------------------------------------------------

    6: """
    <div class="day-content">

        <div class="emoji-title">🎬</div>

        <h1>December 6th</h1>

        <h2>Movie Night</h2>

        <p>
            You Need SO MUCH to see some movies !! 
        </p>

        <div class="special-message">
            🎬 Tonight's movie: You either choose one or we watch rapunzel ^^
        </div>

        <p>
            Hehehehehehehehehehe ^^ ♥
        </p>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 7
    # --------------------------------------------------------

    7: """
    <div class="day-content">

        <div class="emoji-title">❤️</div>

        <h1>December 7th</h1>

        <h2>7 Things I Love About You</h2>

        <ol class="love-list">

            <li>Your Sweet Good Heart ^^</li>
            <li>YOUR VOICEEEEE hehe, I meannnnn :3</li>
            <li>I love your SMILE HCJZDEOIUHFAREKHCJZDKAIJDHU</li>
            <li>I Love you everything feels natural with you ^^</li>
            <li>I love how you bring SUCH HAPPINESS in my life ♥</li>
            <li>I love your qualities like your faults :p </li>
            <li>I Love You Simply Because You Are You ^^ ♥ ♥ ♥ ♥</li>

        </ol>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 8
    # --------------------------------------------------------

    8: """
    <div class="day-content">

        <div class="emoji-title">🧩</div>

        <h1>December 8th</h1>

        <h2>Mini Puzzle</h2>

        <p>
            Little clue of the gift :p
        </p>

        <div class="puzzle-box">

            <h2>Good Luckkkkk ^^</h2>

            <p>
                Related to what exactly ? 
            </p>

            <button onclick="revealPuzzle()">
                Reveal the answer
            </button>

            <p id="puzzle-answer" class="hidden-answer">
                Maybeeee a little something i'm on since a little whileeeee that you knowwww ^^
            </p>

        </div>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 9
    # --------------------------------------------------------

    9: """
    <div class="day-content">

        <div class="emoji-title">📍</div>

        <h1>December 9th</h1>

        <h2>Guess the memory</h2>

        <p>
            Ya, good luck because it's very precise ^^
        </p>

        <div class="game-box">

            <h2>The day I was on the beach and got VERY red ?</h2>

            <button onclick="gameAnswer('You think so?')">
                June 21
            </button>

            <button onclick="gameAnswer('You think so?')">
                July 21
            </button>

            <button onclick="gameAnswer('You think so?')">
                June 12
            </button>

        </div>

        <p id="game-result"></p>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 10
    # --------------------------------------------------------

    10: """
    <div class="day-content">

        <div class="emoji-title">🎧️</div>

        <h1>December 10th</h1>

        <h2>A Little Audio ^^</h2>

        <p>
            Just a little something
        </p>

        <div class="audio-box">

            <audio controls>
                <source
                    src="/images/day10-audio.mp3"
                    type="audio/mpeg">
                
                Your browser does not support audio.
            </audio>

        </div>

        <p>
            Hope it will make you smile ^^
        </p>
        
        <button onclick="showSecrett()">
            Need the text? it's here ^^
        </button>

        <p id="secret-message"></p>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 11
    # --------------------------------------------------------

    11: """
    <div class="day-content">

        <div class="emoji-title">🎧</div>

        <h1>December 11th</h1>

        <h2>An Audio Surprise</h2>

        <p>
            Again? Lucky you ^^ 
        </p>

        <div class="audio-box">

            <audio controls>
                <source
                    src="/images/day11-audio.mp3"
                    type="audio/mpeg">
                
                Your browser does not support audio.
            </audio>

        </div>

        <p>
            I Love you too ^^
        </p>
        
        <button onclick="showSecrettt()">
            Need the text? it's here ^^
        </button>

        <p id="secret-message"></p>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 12
    # --------------------------------------------------------

    12: """
    <div class="day-content">

        <div class="emoji-title">💌</div>

        <h1>December 12th</h1>

        <h2>Love Poem</h2>

        <p>
            Little poem ^^
        </p>

        <div class="letter-box">

            <h2>Love Like A Candle</h2>

            <p>
                Love is like a candle, glowing softly in the night, A little flame of tenderness that fills the world with light. It shines through all the darkness, giving warmth to every heart, A beautiful and precious gift that keeps two souls from being apart. Like a candle standing bravely against the cold and endless breeze, Love gives us hope and comfort, bringing troubled hearts to peace. Its gentle light reminds us that even in our darkest days, There is always someone special who can brighten up our ways.
            </p>

            <hr>

            <p>
                A candle does not ask for much; it only needs a spark, Just as love begins so gently, with a feeling in the heart. It starts with little moments, with a smile or tender touch, And slowly grows into something that can mean so very much. Like the candle's tiny flame that dances beautifully in the air, Love grows through every moment, through affection and through care. It may begin so quietly, almost too small to see, Yet it can become a powerful light that sets two spirits free.
            </p>
            
            <hr>

            <p>
                Love is like a candle because both can give their warmth away, Even when the world is freezing and the skies are turning grey. A candle sacrifices wax to keep its flame alive, And love makes sacrifices so that two hearts can truly thrive. It teaches us to give without expecting something in return, To understand, forgive, and cherish all the lessons that we learn. For love is not just taking; it is giving from the soul, Like a candle sharing brightness, making broken spirits whole.
            </p>
            
            <hr>

            <p>
                But just like a candle, love can flicker in the wind, When misunderstandings enter and the arguments begin. Sometimes the flame grows weaker when the storms of life appear, And hearts that once were close together become distant through their fear. Yet a candle can be sheltered, protected from the rain, And love can also flourish when two hearts choose to remain. For true love is not perfect, nor is it free from pain, But it finds the strength to rise and shine through every storm again.
            </p>
            
            <hr>

            <p>
                A candle slowly melts away as it continues giving light, And love sometimes requires patience through the longest, darkest night. It asks us to be selfless, to be gentle and sincere, To hold the ones we treasure close and make their burdens disappear. Though time may leave its marks upon the people that we are, True love keeps shining brightly like a beautiful guiding star. For even when the candle's wax is falling to the ground, The warmth it once provided is a treasure that is found.
            </p>
            
            <hr>

            <p>
                And when a candle loses flame, the darkness fills the room, Just as the absence of a loved one can make a heart feel gloom. We realize how much their presence meant when they are far away, How their laughter was our sunshine and their love our brightest day. Sometimes we take for granted all the light that someone brings, Until their absence teaches us the value of little things. For love, like candlelight, is precious, fragile, and divine, A blessing that deserves our care throughout our precious time.
            </p>
            
            <hr>

            <p>
                Yet even when one candle fades, another can be lit, And love can find new beginnings when we choose to believe in it. One little flame can light another without losing its own glow, Just as love becomes much greater the more we let it grow. It spreads from heart to heart, creating warmth along the way, And turns the coldest winter into a bright and golden day. For love is not diminished by the kindness that we share, Like candlelight, it multiplies whenever we show care.
            </p>
            
            <hr>

            <p>
                So let our love be like a candle, burning beautifully and bright, A symbol of devotion shining through the darkest night. May it never lose its purpose, may it never cease to glow, And may its warmth remind us of the beautiful love we know. For candles may eventually burn out, and their flames may disappear, But the memories of their brightness can remain throughout the years. And if love is truly candlelight, then let our hearts be the flame, Burning with endless devotion, never loving just for fame. For the greatest kind of love is not the brightest flame we see, But the one that keeps on shining through eternity.
            </p>

        </div>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 13
    # --------------------------------------------------------

    13: """
    <div class="day-content">

        <div class="emoji-title">🎨</div>

        <h1>December 13th</h1>

        <h2>A Little Drawing</h2>

        <p>
            Something little I've done for you ^^ (it might me you and me, who knows? ^^)
        </p>

        <div class="drawing-box">

        <h2>A little something for you 🎨</h2>

        <img src="/images/day13-drawing.png"
        class="surprise-drawing">

        </div>

        <p>
            I hope you like it ❤
        </p>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 14
    # --------------------------------------------------------

    14: """
    <div class="day-content">

        <div class="emoji-title">📸</div>

        <h1>December 14th</h1>

        <h2>My Favourite Memory</h2>

        <p>
            Imagine a day of just you and me and nothing else
        </p>

        <div class="memory-box">

            <h2>Talking about future, things that happened to us before (bad and good) To do only of you want to</h2>

            <p>
                Could be a wonderful day ^^
            </p>

        </div>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 15
    # --------------------------------------------------------

    15: """
    <div class="day-content">

        <div class="emoji-title">🎮</div>

        <h1>December 15th</h1>

        <h2>Game Night</h2>

        <p>
            Hehehe, two choice here ^^
        </p>

        <div class="game-box">

            <h2>Tonight's game:</h2>

            <p>
                🎮 MINECRAFT
            </p>

            <p>
                Orrrr anything you want but you have to tell me thennnnnn ^^ 
            </p>

        </div>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 16
    # --------------------------------------------------------

    16: """
    <div class="day-content">

        <div class="emoji-title">🧠</div>

        <h1>December 16th</h1>

        <h2>How Well Do You Know Me?</h2>

        <p>
            Ya another one ^^
        </p>

        <div class="game-box">

            <h2>Question ^^</h2>

            <p>
                What do I wanna eat THE MOST?
            </p>

            <button onclick="gameAnswer('Yea again but still not ^^')">
                CHOCOLATE
            </button>

            <button onclick="gameAnswer('Maybeeeeeeeeeeeeee')">
                You
            </button>

            <button onclick="gameAnswer('Lovely choice but i do not crave it right now')">
                Cherry
            </button>

            <p id="game-result"></p>

        </div>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 17
    # --------------------------------------------------------

    17: """
    <div class="day-content">

        <div class="emoji-title">🎶</div>

        <h1>December 17th</h1>

        <h2>Favorite Memory</h2>

        <p>
            I could say every single time with you ^^
        </p>

        <div class="playlist-box">

            <p>But some random moments where we just stop thinking and just acts crazy</p>
            <p>They will remain my favorite ones ^^</p>
            <p>(I will beat you one day at this bow war, I promise !!)</p>

        </div>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 18
    # --------------------------------------------------------

    18: """
    <div class="day-content">

        <div class="emoji-title">💭</div>

        <h1>December 18th</h1>

        <h2>A Letter</h2>

        <p>
            I LOVE TO YAP, you know? so let's go again ^^
        </p>

        <div class="letter-box">

            <p>
                Dear you,
            </p>

            <p>
                I don't think words will ever be enough to explain how much you mean to me, but I want to try. Ever since you came into my life, you've given me so many reasons to smile. You make my days brighter, my heart happier, and my world a lot more beautiful. I hope you know how special you are to me and how grateful I am to have you.
            </p>

            <p>
                I love everything about you, even the little things you might not notice about yourself. I love your smile, your laugh, the way you make me feel, and even the simplest moments we share. You have a way of making me feel loved, safe, and appreciated just by being yourself. I know we're not perfect, and we might have difficult days, misunderstandings, or moments when things aren't easy. But I want you to know that I choose you, not just on the good days, but on the hard ones too. I want to grow with you, learn with you, laugh with you, and create beautiful memories together. I hope I can make you feel as loved as you make me feel. I hope I can be your comfort when life gets heavy, your biggest supporter when you chase your dreams, and the person you can always count on. If there's one thing I want you to never forget, it's that you are loved. So deeply, so genuinely, and more than I could ever put into words.
            </p>

            <p>
                Thank you for being you, for coming into my life, and for giving my heart someone so special to love. I don't need a perfect love story. I just want ours, with you, over and over again.
                <br>
                I love you My Sweet Lovely Soul, more than words could ever explain ❤️
            </p>

        </div>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 19
    # --------------------------------------------------------

    19: """
    <div class="day-content">

        <div class="emoji-title">❓</div>

        <h1>December 19th</h1>

        <h2>Mystery</h2>

        <p>
            What is hiding here?
        </p>

        <div class="mystery-box">

            <h2>???</h2>

            <p>
                Ummmmmm, try to guess
            </p>

            <button onclick="revealPuzzle()">
                Reveal
            </button>

            <p id="puzzle-answer" class="hidden-answer">
                Good question, isn't it ^^
            </p>

        </div>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 20
    # --------------------------------------------------------

    20: """
    <div class="day-content">

        <div class="emoji-title">☕</div>

        <h1>December 20th</h1>

        <h2>Cozy Night</h2>

        <p>
            A night to do ^^
        </p>

        <div class="cozy-box">

            <h2>Tonight's plan</h2>

            <p>
                🧸 Cozy somewhere warm
            </p>

            <p>
                🎬 Watching RE:ZERO
            </p>

            <p>
                🎵 While in a call with you, for hours ^^
            </p>

        </div>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 21
    # --------------------------------------------------------

    21: """
    <div class="day-content">

        <div class="emoji-title">🔐</div>

        <h1>December 21st</h1>

        <h2>Secret Page</h2>

        <p>
            What is here? Secrettttt :p
        </p>

        <div class="secret-box">

            <h2>🔒 Secret</h2>

        </div>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 22
    # --------------------------------------------------------

    22: """
    <div class="day-content">

        <div class="emoji-title">🫶</div>

        <h1>December 22nd</h1>

        <h2>Little Things</h2>

        <p>
            Those might me what I want to do in the future with you ^^
        </p>

        <ul class="little-things">

            <li>Travel ? I know you don't like to move much but could be nice ^^</li>
            <li>A dream day we both share</li>
            <li>Annoy you for a FULL day ^^</li>
            <li>Give you my full focus and lot of love for a whole day :3</li>
            <li>Be able to work together (only if you agree on this)</li>
            <li>Live together would be crazy btw</li>

        </ul>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 23
    # --------------------------------------------------------

    23: """
    <div class="day-content">

        <div class="emoji-title">💗</div>

        <h1>December 23rdth</h1>

        <h2>A Big Letter</h2>

        <div class="letter-box">

            <p>
                My love, I honestly don’t even know where to start because there are so many things I want to say to you. I just want you to know how much you mean to me and how grateful I am to have you in my life. You make my days brighter just by being in them, and even the smallest moments with you mean so much to me.
            </p>

            <p>
                I love the way you make me smile, the way you make me feel cared for, and just being able to talk to you about anything. You’ve become such an important part of my life, and I genuinely can’t imagine my days without you. I know I might not always know the perfect words to say, but I hope you always know that my feelings for you are real.
            </p>

            <p>
                I appreciate you more than you probably realize, and I’m so thankful for every memory we’ve made together and all the little moments that make us who we are. No matter what happens, I’ll always be grateful that I got to meet you and have you in my life.
            </p>

            <p>
                You mean so much to me, and I hope I can make you feel as loved and appreciated as you make me feel.
            </p>

            <p>
                I love you more than words can explain, and I’m so lucky to call you mine ♥
            </p>

        </div>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 24
    # --------------------------------------------------------

    24: """
    <div class="day-content">

        <div class="emoji-title">👀</div>

        <h1>December 24th</h1>

        <h2>Hehe :3</h2>

        <div class="tomorrow-box">

            <h2>🎄 Happy Christmas To Youuuuuu ^^</h2>

            <p>
                Hehehe, you gift is tommorow and you will wait for me to open itttttt cus only I have the access to it (for now) :p
            </p>

            <p>
                Have a wonderful day and see you later, I Love Youuuuu ^^ 
            </p>

            <p>
                <strong>See you tomorrowwwww</strong>
            </p>

        </div>

    </div>
    """,


    # --------------------------------------------------------
    # DAY 25
    # --------------------------------------------------------

    25: """
    <div class="day-content finale">

        <div class="emoji-title">🎄</div>

        <h1>December 25th</h1>

        <h2>IT'S TODAYYYYYYYYY</h2>

        <div class="finale-box">

            <h2>The famous day waited</h2>

            <p>
                Happy everything at this point :p
            </p>

            <p>
                Nah, just kidding, hehe ^^ I love you too ^^
            </p>

            <p>
                You waiting for the gift ? ^^ 
            </p>

            <div class="big-heart">
                ♡
            </div>

            <p>
                Me have it readyyyyyy ^^ (but who will give it first? you or me? ^^)
            </p>

        </div>

    </div>
    """,
}


# ============================================================
# TIME FUNCTIONS
# ============================================================

def current_time():
    """
    Returns the current time in France.

    This comes from the SERVER, not the visitor's computer.
    """
    return datetime.now(timezone.utc).astimezone(FRANCE_TIMEZONE)


def unlock_time(day):
    """
    Returns the exact time when a particular door unlocks.
    """
    return datetime(
        YEAR,
        12,
        day,
        0,
        0,
        0,
        tzinfo=FRANCE_TIMEZONE
    )


def is_unlocked(day):
    """
    Checks whether a day has unlocked yet.
    """

    if PREVIEW_MODE:
        return True

    return current_time() >= unlock_time(day)


# ============================================================
# HTML HELPERS
# ============================================================

def page_start(title):
    """
    Starts the HTML document.
    """

    return f"""<!DOCTYPE html>
<html lang="en">

<head>

    <meta charset="UTF-8">

    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <title>{html.escape(title)}</title>

    <style>

        * {{
            box-sizing: border-box;
        }}

        body {{
            margin: 0;
            padding: 0;

            min-height: 100vh;

            font-family:
                Georgia,
                "Times New Roman",
                serif;

            color: #4b1f27;

            background-color: #f7e8e8;

            background-image:
                url("/images/background.png");

            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}

        body::before {{
            content: "";
            position: fixed;
            inset: 0;

            background:
                rgba(255, 245, 245, 0.25);

            pointer-events: none;

            z-index: -1;
        }}

        a {{
            color: inherit;
        }}

        .page {{
            width: 100%;
            max-width: 1200px;

            margin: 0 auto;

            padding: 35px 20px 70px;
        }}

        .header {{
            text-align: center;

            background:
                rgba(255, 250, 250, 0.88);

            border-radius: 25px;

            padding: 25px;

            margin-bottom: 30px;

            box-shadow:
                0 8px 30px rgba(80, 20, 30, 0.15);
        }}

        .header h1 {{
            margin: 0;

            font-size: clamp(2rem, 5vw, 4rem);

            color: #8f263b;
        }}

        .header p {{
            margin-bottom: 0;

            font-size: 1.1rem;
        }}

        .calendar {{
            display: grid;

            grid-template-columns:
                repeat(auto-fit, minmax(150px, 1fr));

            gap: 22px;

            width: 100%;
        }}

        .door {{
            position: relative;

            min-height: 210px;

            border-radius: 20px;

            overflow: hidden;

            background:
                rgba(255, 255, 255, 0.7);

            border: 2px solid
                rgba(143, 38, 59, 0.25);

            box-shadow:
                0 8px 20px
                rgba(70, 20, 30, 0.15);

            transition:
                transform 0.2s ease,
                box-shadow 0.2s ease;
        }}

        .door.unlocked:hover {{
            transform: translateY(-7px) scale(1.02);

            box-shadow:
                0 14px 30px
                rgba(70, 20, 30, 0.25);
        }}

        .door a {{
            display: block;

            width: 100%;
            height: 100%;

            text-decoration: none;
        }}

        .door img {{
            display: block;

            width: 100%;
            height: 100%;

            min-height: 210px;

            object-fit: cover;
        }}

        .door-number {{
            position: absolute;

            top: 10px;
            left: 10px;

            min-width: 42px;
            min-height: 42px;

            padding: 8px;

            display: flex;
            align-items: center;
            justify-content: center;

            border-radius: 50%;

            background:
                rgba(255, 250, 250, 0.93);

            color: #8f263b;

            font-size: 1.1rem;
            font-weight: bold;

            box-shadow:
                0 3px 10px rgba(0, 0, 0, 0.12);
        }}

        .locked {{
            filter: grayscale(0.45);

            opacity: 0.65;
        }}

        .locked-overlay {{
            position: absolute;

            inset: 0;

            display: flex;
            align-items: center;
            justify-content: center;

            flex-direction: column;

            background:
                rgba(70, 20, 30, 0.45);

            color: white;

            text-align: center;

            padding: 15px;
        }}

        .lock {{
            font-size: 2rem;

            margin-bottom: 8px;
        }}

        .locked-overlay span {{
            font-size: 0.9rem;
        }}

        .day-page {{
            max-width: 850px;

            margin: 0 auto;
        }}

        .content-card {{
            background:
                rgba(255, 250, 250, 0.93);

            border-radius: 30px;

            padding:
                clamp(25px, 6vw, 60px);

            box-shadow:
                0 12px 40px
                rgba(70, 20, 30, 0.18);

            text-align: center;
        }}

        .day-content h1 {{
            color: #8f263b;

            font-size:
                clamp(2rem, 6vw, 3.5rem);

            margin-top: 5px;
        }}

        .day-content h2 {{
            color: #a43a50;
        }}

        .day-content p,
        .day-content li {{
            font-size: 1.08rem;

            line-height: 1.8;
        }}

        .emoji-title {{
            font-size: 4rem;

            margin-bottom: 5px;
        }}

        .special-message,
        .game-box,
        .song-box,
        .joke-box,
        .audio-box,
        .puzzle-box,
        .map-box,
        .letter-box,
        .drawing-box,
        .memory-box,
        .playlist-box,
        .mystery-box,
        .cozy-box,
        .secret-box,
        .tomorrow-box,
        .finale-box {{
            margin: 30px auto;

            max-width: 650px;

            padding: 25px;

            border-radius: 20px;

            background:
                rgba(255, 238, 241, 0.9);

            border:
                2px solid
                rgba(143, 38, 59, 0.15);
        }}

        button,
        .pretty-button {{
            display: inline-block;

            border: none;

            border-radius: 999px;

            padding: 12px 22px;

            margin: 7px;

            background: #8f263b;

            color: white;

            font-family: inherit;

            font-size: 1rem;

            cursor: pointer;

            text-decoration: none;

            transition:
                transform 0.15s ease,
                background 0.15s ease;
        }}

        button:hover,
        .pretty-button:hover {{
            transform: translateY(-2px);

            background: #a43a50;
        }}

        audio {{
            width: min(100%, 500px);
        }}

        .signature {{
            font-size: 2rem !important;
        }}

        .love-list {{
            text-align: left;

            max-width: 600px;

            margin:
                25px auto;
        }}

        .love-list li {{
            margin: 12px 0;
        }}

        .hidden-answer {{
            display: none;

            margin-top: 20px;

            font-weight: bold;

            color: #8f263b;
        }}

        .back-button {{
            display: inline-block;

            margin-top: 30px;

            padding: 12px 22px;

            border-radius: 999px;

            text-decoration: none;

            background: #8f263b;

            color: white;

            transition:
                transform 0.15s ease;
        }}

        .back-button:hover {{
            transform: translateY(-2px);
        }}

        .finale {{
            padding-bottom: 20px;
        }}

        .finale-box {{
            padding: 40px 25px;

            background:
                linear-gradient(
                    135deg,
                    rgba(255, 232, 238, 0.95),
                    rgba(255, 247, 230, 0.95)
                );
        }}

        .big-heart {{
            font-size: 5rem;

            margin: 20px 0;

            color: #a43a50;
        }}

        .small-note {{
            opacity: 0.75;

            font-size: 0.9rem !important;
        }}

        hr {{
            border: 0;

            border-top:
                1px solid
                rgba(143, 38, 59, 0.2);

            margin: 25px 0;
        }}

        @media (max-width: 600px) {{
            .page {{
                padding:
                    20px 12px 50px;
            }}

            .calendar {{
                grid-template-columns:
                    repeat(2, 1fr);

                gap: 12px;
            }}

            .door {{
                min-height: 170px;
            }}

            .door img {{
                min-height: 170px;
            }}

            .content-card {{
                padding: 25px 18px;
            }}
        }}

    </style>

</head>

<body>

<div class="page">
"""


def page_end():
    """
    Ends the HTML document.
    """

    return """
</div>

<script>

function revealPuzzle() {

    const answers =
        document.querySelectorAll(".hidden-answer");

    answers.forEach(function(answer) {

        if (answer.style.display === "block") {

            answer.style.display = "none";

        } else {

            answer.style.display = "block";

        }

    });

}


function showSecret() {

    const message =
        document.getElementById("secret-message");

    if (message) {

        message.textContent =
            "You know, sometimes I find myself thinking about love. Not necessarily about a particular person or a particular moment, but just about love itself. About how something that seems so simple can actually be one of the most complicated, beautiful, and meaningful things we can experience. I mean, think about it for a second. We use the same three words to describe so many different feelings, yet somehow, those three words can carry an entire world of emotions behind them. And I think that's what makes love so special. It's not just about saying that you love someone. It's about everything that comes with those words. It's about caring, understanding, appreciating, respecting, and wanting the best for someone, even when you don't necessarily know how to put all those feelings into sentences. To me, love is in the little details. It's remembering someone's favourite things, noticing when something is bothering them, wanting to hear about their day, and genuinely caring about the smallest things happening in their life. It's also about being able to be yourself around someone. Not having to pretend, not having to hide every little imperfection, and not feeling like you need to be someone else just to be appreciated. And I think that's incredibly important, because nobody is perfect. We all have our own insecurities, our own complicated thoughts, our own moments of doubt, and our own ways of dealing with things. But love isn't about ignoring those things or pretending they don't exist. It's about understanding that they're part of being human. I also believe that love can be found in the most unexpected places. Sometimes it's in a conversation that lasts much longer than you planned. Sometimes it's in a smile, a laugh, a simple message, or even in the comfort of knowing that someone is there. And honestly, I think that's one of the most wonderful things about it. Love can make ordinary days feel special without needing anything extraordinary to happen. It can make you appreciate things you might have overlooked before. It can make you look forward to little moments, give you reasons to smile, and remind you that there are things in life that are worth being grateful for. And perhaps that's what I find most beautiful about love. It's not necessarily about having the perfect story, the perfect circumstances, or the perfect moments. It's about finding meaning in the imperfect ones. It's about choosing to care, choosing to understand, choosing to appreciate, and making someone feel that their existence genuinely matters. Because at the end of the day, I don't think love needs to be perfect to be beautiful. Sometimes, all it needs to be is genuine.";

    }

}

function showSecrett() {

    const message =
        document.getElementById("secret-message");

    if (message) {

        message.textContent =
            "You know, there's something I really love about the idea of creating memories with someone. It's interesting when you think about it, because we never really know which moments will become important to us. Sometimes, we're just living an ordinary day, having an ordinary conversation, laughing about something completely ridiculous, and without even realising it, we're creating a memory that we'll probably remember for a very long time. And I think that's beautiful. Because not every meaningful moment has to be planned. Not every special day needs to be celebrated, and not every beautiful memory needs to involve something extraordinary. Sometimes, the best moments are the ones that happen naturally. The unexpected conversations, the random jokes, the little surprises, the times when you laugh so much that you forget what you were even laughing about in the first place. I think there's something particularly special about being able to share those moments with someone. Someone with whom you can be completely yourself, someone who understands your humour, someone who can make you smile even when you weren't particularly expecting to. And it's not even always about doing something together. Sometimes, simply talking is enough. Sharing thoughts, telling stories, discussing random things, or just asking each other how the day went. It's funny how something so simple can become something you genuinely look forward to. I sometimes wish we could take little pieces of those moments and keep them somewhere safe. Not necessarily to live in the past, but simply to have something to look back on whenever we need a reason to smile. Imagine being able to revisit a random afternoon, a conversation that made you laugh, or a moment when you felt genuinely happy, and experiencing that warmth all over again. And the best part is that there are always more memories waiting to be made. There are still conversations we haven't had, jokes we haven't laughed at, stories we haven't shared, and places we haven't discovered. There are so many little experiences that we haven't even imagined yet. And I think that's something worth being excited about. I don't want to appreciate only the big occasions or the moments that everyone considers important. I want to appreciate the ordinary days too. The quiet ones, the silly ones, the unexpected ones, and even the days when absolutely nothing particularly interesting happens. Because sometimes, those are the moments that make you realise how lucky you are. And if there's something I hope we never forget, it's that we don't need a special occasion to make a moment special. We just need a reason to appreciate it. So here's to all the little memories, the spontaneous laughter, the conversations that go on forever, and all the beautiful moments that are still waiting for us. Because one day, some of today's ordinary moments might become tomorrow's favourite memories.";

    }

}

function showSecrettt() {

    const message =
        document.getElementById("secret-message");

    if (message) {

        message.textContent =
            "There's something I've been wanting to tell you, and even though I might have said it before, I don't think I'll ever get tired of reminding you. I love you. And I know those are just three words, words that we hear and say quite often, but I really wish you could understand everything I mean when I say them. Because to me, loving you isn't just about having affection for you. It's about how much I appreciate having you in my life, how much I care about the person you are, and how genuinely happy I am that our paths crossed. I love all those little things that make you who you are. The things you might not even notice about yourself, the little habits, the way you express your thoughts, the way you laugh, and all those tiny details that make you different from everyone else. And I hope you never feel that you have to change those things to be worthy of love. You don't have to be perfect. You don't have to be happy every day. You don't have to constantly find the right words or pretend that everything is okay when it isn't. You're allowed to have difficult days. You're allowed to feel tired, overwhelmed, confused, or simply not be in the mood for anything. And I hope that during those moments, you remember that your worth doesn't depend on how well your day is going or how much happiness you can give to other people. You deserve to be appreciated simply for being yourself. I wish I could somehow show you how I see you, because I think sometimes we can be a little too hard on ourselves. We notice our mistakes, our flaws, and all the things we wish we could change, while forgetting that there are so many beautiful things about us that other people genuinely appreciate. And I hope you can see those beautiful things in yourself too. I want to celebrate your happiness, be proud of your achievements, listen to your stories, and be someone with whom you can share both the exciting and the difficult parts of life. I don't want you to feel that you have to earn my affection by doing something extraordinary. You don't need to prove anything to deserve kindness, attention, or appreciation. I simply want you to know that you matter to me. And perhaps I won't always find the most beautiful words to express everything I feel. Perhaps sometimes I'll stumble over my sentences, repeat myself, or struggle to explain exactly what's going through my mind. But even then, I hope you'll understand the most important part. I'm grateful for you. I'm happy that you're here. And I genuinely hope you never underestimate how much you mean to me. So, if there's one thing I want you to take away from this little voice message, it's this: You are appreciated, you are important, and you are loved. And I really, really love you.";

    }

}

function gameAnswer(message) {

    const result =
        document.getElementById("game-result");

    if (result) {

        result.textContent = message;

    }

}

</script>

</body>
</html>
"""


# ============================================================
# CALENDAR PAGE
# ============================================================

def calendar_page():

    now = current_time()

    unlocked_count = 0

    for day in range(1, 26):

        if is_unlocked(day):
            unlocked_count += 1

    html_page = page_start("Our Christmas Calendar")

    html_page += """
    <div class="header">

        <h1>🎄 Our Christmas Calendar 🎄</h1>

        <p>
            A little something for every day.
        </p>

    </div>

    <div class="calendar">
    """

    for day in range(1, 26):

        image_name = DOOR_IMAGES[day]

        if is_unlocked(day):

            html_page += f"""
            <div class="door unlocked">

                <a href="/day/{day}">

                    <img
                        src="/images/{image_name}"
                        alt="Day {day}">

                    <div class="door-number">
                        {day}
                    </div>

                </a>

            </div>
            """

        else:

            unlock = unlock_time(day)

            unlock_text = unlock.strftime(
                "%B %d at midnight"
            )

            html_page += f"""
            <div class="door locked">

                <img
                    src="/images/{image_name}"
                    alt="Locked day {day}">

                <div class="door-number">
                    {day}
                </div>

                <div class="locked-overlay">

                    <div class="lock">
                        🔒
                    </div>

                    <span>
                        Opens {unlock_text}
                    </span>

                </div>

            </div>
            """

    html_page += """
    </div>
    """

    html_page += f"""
    <div class="header" style="margin-top: 30px;">

        <p>
            {unlocked_count} / 25 doors unlocked
        </p>

        <p style="font-size: 0.85rem;">
            Server time:
            {now.strftime("%d %B %Y, %H:%M")}
        </p>

    </div>
    """

    html_page += page_end()

    return html_page


# ============================================================
# DAY PAGE
# ============================================================

def day_page(day):

    if day not in CONTENT:

        return error_page(
            "That day doesn't exist."
        )

    if not is_unlocked(day):

        unlock = unlock_time(day)

        return locked_page(
            day,
            unlock
        )

    html_page = page_start(
        f"Day {day} — Our Christmas Calendar"
    )

    html_page += """
    <div class="day-page">

        <div class="content-card">
    """

    html_page += CONTENT[day]

    html_page += """
        </div>

        <a
            href="/"
            class="back-button">
            ← Back to the calendar
        </a>

    </div>
    """

    html_page += page_end()

    return html_page


# ============================================================
# LOCKED PAGE
# ============================================================

def locked_page(day, unlock):

    unlock_text = unlock.strftime(
        "%B %d at 00:00"
    )

    html_page = page_start(
        f"Day {day} — Locked"
    )

    html_page += f"""
    <div class="day-page">

        <div class="content-card">

            <div class="emoji-title">
                🔒
            </div>

            <h1>
                Day {day}
            </h1>

            <h2>
                Not yet...
            </h2>

            <p>
                This door unlocks on:
            </p>

            <div class="special-message">

                <strong>
                    {unlock_text}
                </strong>

            </div>

            <p>
                Come back then. ♡
            </p>

            <a
                href="/"
                class="back-button">
                ← Back to the calendar
            </a>

        </div>

    </div>
    """

    html_page += page_end()

    return html_page


# ============================================================
# ERROR PAGE
# ============================================================

def error_page(message):

    html_page = page_start("Oops!")

    html_page += f"""
    <div class="day-page">

        <div class="content-card">

            <div class="emoji-title">
                🎄
            </div>

            <h1>
                Oops!
            </h1>

            <p>
                {html.escape(message)}
            </p>

            <a
                href="/"
                class="back-button">
                ← Back to the calendar
            </a>

        </div>

    </div>
    """

    html_page += page_end()

    return html_page


# ============================================================
# WEB SERVER
# ============================================================

class AdventHandler(BaseHTTPRequestHandler):

    def send_html(self, content, status=200):

        encoded = content.encode("utf-8")

        self.send_response(status)

        self.send_header(
            "Content-Type",
            "text/html; charset=utf-8"
        )

        self.send_header(
            "Content-Length",
            str(len(encoded))
        )

        self.send_header(
            "Cache-Control",
            "no-store"
        )

        self.end_headers()

        self.wfile.write(encoded)


    def send_image(self, filepath):

        if not os.path.isfile(filepath):

            self.send_error(
                404,
                "Image not found"
            )

            return

        extension = os.path.splitext(
            filepath
        )[1].lower()

        content_types = {

            ".png": "image/png",

            ".jpg": "image/jpeg",

            ".jpeg": "image/jpeg",

            ".gif": "image/gif",

            ".webp": "image/webp",

            ".mp3": "audio/mpeg",

        }

        content_type = content_types.get(
            extension,
            "application/octet-stream"
        )

        with open(filepath, "rb") as file:

            data = file.read()

        self.send_response(200)

        self.send_header(
            "Content-Type",
            content_type
        )

        self.send_header(
            "Content-Length",
            str(len(data))
        )

        self.send_header(
            "Cache-Control",
            "no-store"
        )

        self.end_headers()

        self.wfile.write(data)


    def do_GET(self):

        parsed = urlparse(self.path)

        path = parsed.path

        # ----------------------------------------
        # HOME
        # ----------------------------------------

        if path == "/":

            self.send_html(
                calendar_page()
            )

            return


        # ----------------------------------------
        # DAY PAGES
        # ----------------------------------------

        if path.startswith("/day/"):

            day_text = path[
                len("/day/"):
            ]

            try:

                day = int(day_text)

            except ValueError:

                self.send_html(
                    error_page(
                        "Invalid day."
                    ),
                    404
                )

                return

            if day < 1 or day > 25:

                self.send_html(
                    error_page(
                        "That day doesn't exist."
                    ),
                    404
                )

                return

            self.send_html(
                day_page(day)
            )

            return


        # ----------------------------------------
        # IMAGES / AUDIO
        # ----------------------------------------

        if path.startswith("/images/"):

            filename = path[
                len("/images/"):
            ]

            # Prevent someone from using ../
            # to access files outside images/
            if (
                "/" in filename
                or "\\" in filename
                or ".." in filename
            ):

                self.send_error(
                    403,
                    "Forbidden"
                )

                return

            filepath = os.path.join(
                IMAGES_DIR,
                filename
            )

            self.send_image(filepath)

            return


        # ----------------------------------------
        # EVERYTHING ELSE
        # ----------------------------------------

        self.send_html(
            error_page(
                "Page not found."
            ),
            404
        )


# ============================================================
# START SERVER
# ============================================================

if __name__ == "__main__":

    # 0.0.0.0 is important for online hosting.
    # It also allows another device on your network
    # to connect during local testing.

    server = ThreadingHTTPServer(
        ("0.0.0.0", PORT),
        AdventHandler
    )

    print()
    print("======================================")
    print("🎄 ADVENT CALENDAR IS RUNNING 🎄")
    print("======================================")
    print()
    print(
        f"Local address: http://127.0.0.1:{PORT}"
    )
    print()
    print(
        "Press Ctrl+C to stop the server."
    )
    print()

    try:

        server.serve_forever()

    except KeyboardInterrupt:

        print()
        print("Server stopped.")

    finally:

        server.server_close()
