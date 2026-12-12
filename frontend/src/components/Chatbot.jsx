
import React, { useState } from "react";
import { sendChatMessage } from "../services/aiService";
import "./Chatbot.css";

function Chatbot() {

    const [question, setQuestion] = useState("");
    const [messages, setMessages] = useState([
        {
            role: "assistant",
            text: "Hello! Welcome to SkyDawn AI. How can I help you?"
        }
    ]);

    const [loading, setLoading] = useState(false);

    const handleSend = async () => {

        if (!question.trim() || loading) {
            return;
        }

        const userMessage = {
            role: "user",
            text: question
        };

        setMessages(prev => [...prev, userMessage]);

        const currentQuestion = question;

        setQuestion("");
        setLoading(true);

        try {

            const result = await sendChatMessage(currentQuestion);

            setMessages(prev => [
                ...prev,
                {
                    role: "assistant",
                    text: result.answer
                }
            ]);

        } catch (error) {

            setMessages(prev => [
                ...prev,
                {
                    role: "error",
                    text: error.message
                }
            ]);

        } finally {
            setLoading(false);
        }
    };

    return (

        <div className="chatbot-container">

            <div className="chatbot-header">
                <h2>SkyDawn AI Assistant</h2>
                <p>Intelligent Logistics Assistant</p>
            </div>

            <div className="chatbot-messages">

                {messages.map((message, index) => (

                    <div
                        key={index}
                        className={`message ${message.role}`}
                    >
                        {message.text}
                    </div>

                ))}

                {loading && (
                    <div className="message assistant">
                        SkyDawn AI is thinking...
                    </div>
                )}

            </div>

            <div className="chatbot-input">

                <input
                    type="text"
                    placeholder="Ask something about logistics..."
                    value={question}
                    onChange={(e) => setQuestion(e.target.value)}
                    onKeyDown={(e) => {
                        if (e.key === "Enter") {
                            handleSend();
                        }
                    }}
                    disabled={loading}
                />

                <button
                    onClick={handleSend}
                    disabled={loading || !question.trim()}
                >
                    Send
                </button>

            </div>

        </div>

    );
}

export default Chatbot;
