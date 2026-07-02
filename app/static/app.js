// ===============================
// DOM Elements
// ===============================

const chatContainer = document.getElementById("chatContainer");
const messageInput = document.getElementById("messageInput");
const sendBtn = document.getElementById("sendBtn");

const loading = document.getElementById("loading");

const recommendationSection = document.getElementById(
    "recommendationSection"
);

const recommendationCards = document.getElementById(
    "recommendationCards"
);

// ===============================
// Conversation History
// ===============================

let messages = [];

// ===============================
// Event Listeners
// ===============================

sendBtn.addEventListener(
    "click",
    sendMessage
);

messageInput.addEventListener(
    "keypress",
    function (event) {

        if (event.key === "Enter" && !event.shiftKey) {

            event.preventDefault();

            sendMessage();

        }

    }
);

// ===============================
// Send Message
// ===============================

async function sendMessage() {

    const text = messageInput.value.trim();

    if (text === "") return;

    addMessage(text, "user");

    messages.push({

        role: "user",

        content: text

    });

    messageInput.value = "";

    showLoading();

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                messages: messages

            })

        });

        if (!response.ok) {

            throw new Error("Server Error");

        }

        const data = await response.json();

        hideLoading();

        addMessage(data.reply, "bot");

        messages.push({

            role: "assistant",

            content: data.reply

        });

        if (

            data.recommendations &&

            data.recommendations.length > 0

        ) {

            renderRecommendations(

                data.recommendations

            );

        }
        else {

            recommendationSection.classList.add(
                "hidden"
            );

        }

    }

    catch (error) {

        hideLoading();

        addMessage(

            "Something went wrong while contacting the server.",

            "bot"

        );

        console.error(error);

    }

}

// ===============================
// Loading
// ===============================

function showLoading() {

    loading.classList.remove("hidden");

}

function hideLoading() {

    loading.classList.add("hidden");

}

/* ===========================================
   Render Chat Messages
=========================================== */

function addMessage(text, sender) {

    const message = document.createElement("div");

    message.classList.add("message");
    message.classList.add(sender);

    if (sender === "bot") {

        message.innerHTML = `
            <div class="avatar">
                <i class="fa-solid fa-robot"></i>
            </div>

            <div class="bubble">
                ${formatMessage(text)}
            </div>
        `;

    } else {

        message.innerHTML = `
            <div class="bubble">
                ${formatMessage(text)}
            </div>
        `;

    }

    chatContainer.appendChild(message);

    autoScroll();

}


/* ===========================================
   Format Assistant Text
=========================================== */

function formatMessage(text) {

    if (!text) return "";

    return text
        .replace(/\n/g, "<br>")
        .replace(
            /\*\*(.*?)\*\*/g,
            "<strong>$1</strong>"
        );

}


/* ===========================================
   Recommendation Cards
=========================================== */

function renderRecommendations(recommendations) {

    recommendationCards.innerHTML = "";

    recommendationSection.classList.remove("hidden");

    recommendations.forEach((assessment) => {

        recommendationCards.appendChild(

            createRecommendationCard(assessment)

        );

    });

}


/* ===========================================
   Create Recommendation Card
=========================================== */

function createRecommendationCard(assessment) {

    const card = document.createElement("div");

    card.className = "card";

    card.innerHTML = `

        <h4>

            ${assessment.name || "Unknown Assessment"}

        </h4>

        <p>

            <strong>Type:</strong>

            ${assessment.test_type || "N/A"}

        </p>

        <a

            href="${assessment.url}"

            target="_blank"

        >

            View Assessment

        </a>

    `;

    return card;

}


/* ===========================================
   Clear Recommendations
=========================================== */

function clearRecommendations() {

    recommendationCards.innerHTML = "";

    recommendationSection.classList.add("hidden");

}


/* ===========================================
   Auto Scroll
=========================================== */

function autoScroll() {

    chatContainer.scrollTop =

        chatContainer.scrollHeight;

}


/* ===========================================
   Initial Focus
=========================================== */

window.onload = () => {

    messageInput.focus();

};


/* ===========================================
   Optional Reset Conversation
=========================================== */

function resetConversation() {

    messages = [];

    clearRecommendations();

    chatContainer.innerHTML = `

        <div class="message bot">

            <div class="avatar">

                <i class="fa-solid fa-robot"></i>

            </div>

            <div class="bubble">

                👋 Welcome!

                <br><br>

                Tell me about the role you're hiring for.

            </div>

        </div>

    `;

}


/* ===========================================
   Debug Helper
=========================================== */

console.log("SHL Assessment Agent Loaded Successfully");