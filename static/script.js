// ==========================================================
// ADVENT CALENDAR JAVASCRIPT
// ==========================================================


// ----------------------------------------------------------
// PUZZLE
// ----------------------------------------------------------

function revealPuzzle() {

    const answer =
        document.getElementById("puzzle-answer");

    if (!answer) {
        return;
    }

    answer.classList.add("show");
}


// ----------------------------------------------------------
// HEART GAME
// ----------------------------------------------------------

let heartCount = 0;


function clickHeart() {

    heartCount++;

    const counter =
        document.getElementById("heart-count");

    if (counter) {
        counter.textContent = heartCount;
    }

    const heart =
        document.getElementById("heart-button");

    if (heart) {

        heart.style.transform =
            "scale(1.3)";

        setTimeout(function () {

            heart.style.transform =
                "scale(1)";

        }, 100);
    }
}


// ----------------------------------------------------------
// DOOR CLICK EFFECT
// ----------------------------------------------------------

document.addEventListener(
    "DOMContentLoaded",
    function () {

        const doors =
            document.querySelectorAll(".door-card");

        doors.forEach(function (door) {

            door.addEventListener(
                "click",
                function () {

                    door.style.transform =
                        "scale(0.97)";

                }
            );

        });

    }
);