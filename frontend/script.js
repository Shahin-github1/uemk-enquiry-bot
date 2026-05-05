// Theme Toggle Logic
const themeToggleBtn = document.getElementById('theme-toggle');
const body = document.body;

// Check local storage for theme preference
const savedTheme = localStorage.getItem('theme');
if (savedTheme === 'dark') {
    body.classList.add('dark-mode');
    themeToggleBtn.textContent = '☀️';
} else {
    themeToggleBtn.textContent = '🌙';
}

themeToggleBtn.addEventListener('click', () => {
    body.classList.toggle('dark-mode');
    if (body.classList.contains('dark-mode')) {
        localStorage.setItem('theme', 'dark');
        themeToggleBtn.textContent = '☀️';
    } else {
        localStorage.setItem('theme', 'light');
        themeToggleBtn.textContent = '🌙';
    }
});

// Add event listener to the input field
document.getElementById("user-input").addEventListener("keypress", function(event) {
    if (event.key === "Enter") {
        event.preventDefault(); // Prevent newline in the input
        sendQuery();
    }
});
let isVoiceInput = false; // Flag to track if input is voice
const greetings = ["hello", "hi", "hey", "good morning", "good evening", "good afternoon"];

function isGreeting(input) {
    // Convert input to lowercase and check if it contains any greeting
    input = input.toLowerCase();
    return greetings.some(greeting => input.includes(greeting));
}


async function sendQuery() {
    const userInput = document.getElementById('user-input').value;
    if (userInput.trim() === '') return;
    // Clear input field immediately
    document.getElementById('user-input').value = '';

    // Display user query in the chat
    displayMessage(userInput, 'user');

    // Check if input is a greeting
    if (isGreeting(userInput)) {
        const greetingResponse = "Hello! I am UEM college enquiry chatbot. How can I assist you today?";
        displayMessage(greetingResponse, 'chatbot');
        
        // Conditionally trigger speak function if it’s a voice input
        if (isVoiceInput) {
            speak(greetingResponse);
            isVoiceInput = false; // Reset the flag
        }
        return;
    }

    // Clear input field
    document.getElementById('user-input').value = '';
    

    try {
        const response = await fetch('http://127.0.0.1:5000/chat', {
            method: 'POST',
            mode: 'cors',
            cache: 'no-cache',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ query: userInput }),
        });

        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }

        const data = await response.json();
        const chatbotResponse = data.response;

        // Display chatbot response in the chat
        displayMessage(chatbotResponse, 'chatbot');

        // Conditionally trigger speak function
        if (isVoiceInput) {
            speak(chatbotResponse);
            isVoiceInput = false; // Reset the flag after speaking
        }
    } catch (error) {
        console.error('Error:', error);
    }
}

function startVoiceInput() {
    isVoiceInput = true; // Set the flag for voice input
    const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
    recognition.lang = 'en-US';
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;

    recognition.onresult = function(event) {
        const voiceInput = event.results[0][0].transcript;
        document.getElementById('user-input').value = voiceInput;
        sendQuery(); // Automatically send the query after voice input
    };

    recognition.onerror = function(event) {
        console.error('Speech recognition error:', event.error);
    };

    recognition.start();
}

// Speak function
function speak(text) {
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.lang = 'en-US';
    window.speechSynthesis.speak(utterance);
}

function displayMessage(message, sender) {
    const chatDisplay = document.getElementById('chat-display');
    const messageElement = document.createElement('div');
    const timestamp = new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
    messageElement.className = sender === 'user' ? 'user-message' : 'chatbot-message';
    messageElement.textContent = `[${timestamp}] ${message}`;
    chatDisplay.appendChild(messageElement);
    
    // Auto-scroll to bottom
    chatDisplay.scrollTop = chatDisplay.scrollHeight;
}

