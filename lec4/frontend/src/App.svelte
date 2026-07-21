<script>
    import { streamChat } from "./lib/api.js";

    let input = "";
    let answer = "";
    let loading = false;

    async function send() {
        if (!input.trim() || loading) return;

        answer = "";
        loading = true;

        const messages = [
            {
                role: "user",
                content: input
            }
        ];

        try {
            await streamChat(messages, (token) => {
                answer += token;
            });
        } catch (error) {
            answer = "เกิดข้อผิดพลาด: " + error.message;
        } finally {
            loading = false;
        }
    }
</script>

<main>
    <h1>AI Chat</h1>

    <textarea
        bind:value={input}
        placeholder="พิมพ์ข้อความที่นี่..."
        rows="5"
    ></textarea>

    <button onclick={send} disabled={loading}>
        {loading ? "กำลังตอบ..." : "Send"}
    </button>

    <div class="answer">
        <h2>AI Response</h2>
        <p>{answer}</p>
    </div>
</main>

<style>
    main {
        max-width: 700px;
        margin: 50px auto;
        font-family: Arial, sans-serif;
    }

    textarea {
        width: 100%;
        padding: 12px;
        box-sizing: border-box;
        font-size: 16px;
    }

    button {
        margin-top: 10px;
        padding: 10px 24px;
        cursor: pointer;
    }

    .answer {
        margin-top: 30px;
        padding: 20px;
        border: 1px solid #ccc;
        border-radius: 8px;
        min-height: 100px;
    }

    .answer p {
        white-space: pre-wrap;
    }
</style>
