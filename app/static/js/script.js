// ========================================
// UPLOAD PAGE
// ========================================

const dropZone = document.getElementById("dropZone");

if (dropZone) {

    const fileInput = document.getElementById("paper");
    const filename = document.getElementById("filename");
    const form = document.getElementById("uploadForm");
    const loading = document.getElementById("loading");
    const loadingText = document.getElementById("loadingText");

    dropZone.addEventListener("click", () => {
        fileInput.click();
    });

    fileInput.addEventListener("change", () => {
        if (fileInput.files.length) {
            filename.innerHTML = "📄 " + fileInput.files[0].name;
        }
    });

    dropZone.addEventListener("dragover", (e) => {
        e.preventDefault();
        dropZone.classList.add("drag");
    });

    dropZone.addEventListener("dragleave", () => {
        dropZone.classList.remove("drag");
    });

    dropZone.addEventListener("drop", (e) => {
        e.preventDefault();
        dropZone.classList.remove("drag");

        fileInput.files = e.dataTransfer.files;

        if (fileInput.files.length) {
            filename.innerHTML = "📄 " + fileInput.files[0].name;
        }
    });

    if (form) {

        form.addEventListener("submit", () => {

            if (!loading) return;

            loading.style.display = "flex";

            const messages = [
                "📄 Uploading PDF...",
                "📖 Extracting text...",
                "🧠 Understanding paper...",
                "⚙️ Analyzing methodology...",
                "✨ Generating summary...",
                "🚀 Preparing dashboard..."
            ];

            let i = 0;

            loadingText.innerHTML = messages[0];

            setInterval(() => {
                i = (i + 1) % messages.length;
                loadingText.innerHTML = messages[i];
            }, 1700);

        });

    }

}



// ========================================
// AI CHAT
// ========================================

const chatForm = document.getElementById("chatForm");

if (chatForm) {

    const input = document.getElementById("question");
    const chatBox = document.getElementById("chatBox");
    const button = chatForm.querySelector("button");

    chatForm.addEventListener("submit", async function (e) {

        e.preventDefault();

        const question = input.value.trim();

        if (!question) return;

        // --------------------
        // User Bubble
        // --------------------

        chatBox.innerHTML += `
            <div class="user-msg">
                <strong>🧑 You</strong><br><br>
                ${question}
            </div>
        `;

        input.value = "";

        // --------------------
        // AI Typing Bubble
        // --------------------

        const aiBubble = document.createElement("div");

        aiBubble.className = "ai-msg";

        aiBubble.innerHTML = `
            <strong>🤖 AI Assistant</strong>
            <br><br>
            ⏳ Thinking...
        `;

        chatBox.appendChild(aiBubble);

        chatBox.scrollTop = chatBox.scrollHeight;

        button.disabled = true;
        button.innerHTML = "Thinking...";

        try {

            const formData = new FormData();
            formData.append("question", question);

            const response = await fetch("/chat", {
                method: "POST",
                body: formData
            });

            if (!response.ok) {
                throw new Error("Server returned " + response.status);
            }

            const data = await response.json();

            const answer = data.answer || "No response received.";

            aiBubble.innerHTML = `
                <div class="chat-header">
                    🤖 AI Assistant
                </div>

                <div class="chat-content">
                    ${typeof marked !== "undefined"
                        ? marked.parse(answer)
                        : answer.replace(/\n/g, "<br>")}
                </div>

                <button class="copy-btn">
                    📋 Copy
                </button>
            `;

            const copyBtn = aiBubble.querySelector(".copy-btn");

            copyBtn.addEventListener("click", () => {

                navigator.clipboard.writeText(answer);

                copyBtn.innerHTML = "✅ Copied";

                setTimeout(() => {
                    copyBtn.innerHTML = "📋 Copy";
                }, 2000);

            });

        }

        catch (err) {

            console.error(err);

            aiBubble.innerHTML = `
                <strong>🤖 AI Assistant</strong>
                <br><br>
                ⚠️ Sorry, something went wrong while contacting the AI.
            `;

        }

        finally {

            button.disabled = false;
            button.innerHTML = "Send 🚀";

            chatBox.scrollTop = chatBox.scrollHeight;

        }

    });

    // Press Enter to send
    input.addEventListener("keydown", function (e) {

        if (e.key === "Enter" && !e.shiftKey) {

            e.preventDefault();

            chatForm.requestSubmit();

        }

    });

}