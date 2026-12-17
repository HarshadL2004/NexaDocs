import { useState, useRef, useEffect } from "react";
import axios from "axios";
import MessageBubble from "./MessageBubble";
import { FiSend, FiFileText, FiArrowUpRight } from "react-icons/fi";

const API = import.meta.env.VITE_API_URL;

export default function ChatWindow({ sessionId, hasDocuments }) {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const bottomRef = useRef(null);

  useEffect(() => { bottomRef.current?.scrollIntoView({ behavior: "smooth" }); }, [messages]);

  const send = async () => {
    if (!input.trim() || loading) return;
    const userMsg = { role: "user", content: input };
    setMessages((prev) => [...prev, userMsg]);
    setInput("");
    setLoading(true);

    try {
      const { data } = await axios.post(`${API}/api/chat/`, {
        session_id: sessionId,
        message: userMsg.content,
        history: messages,
      });
      setMessages((prev) => [...prev, { role: "assistant", content: data.answer, sources: data.sources }]);
    } catch {
      setMessages((prev) => [...prev, { role: "assistant", content: "Error getting response. Check API keys." }]);
    }
    setLoading(false);
  };

  return (
    <div className="chat-window">
      <div className="messages">
        {messages.length === 0 && (
          <div className="empty-state">
            <div className="empty-icon">{hasDocuments ? <FiArrowUpRight /> : <FiFileText />}</div>
            <span className="eyebrow">{hasDocuments ? "Ready to explore" : "Start with a document"}</span>
            <h2>{hasDocuments ? "What would you like to know?" : "Turn documents into answers"}</h2>
            <p>{hasDocuments ? "Ask for summaries, insights, comparisons, or key details." : "Upload a PDF, DOCX, or TXT file to begin your conversation."}</p>
            {hasDocuments && (
              <button className="suggestion" onClick={() => setInput("Summarize the key points from my document.")}>
                Summarize the key points <FiArrowUpRight />
              </button>
            )}
          </div>
        )}
        {messages.map((msg, i) => <MessageBubble key={i} message={msg} />)}
        {loading && (
          <div className="message-row assistant">
            <div className="assistant-avatar">N</div>
            <div className="typing"><span /><span /><span /></div>
          </div>
        )}
        <div ref={bottomRef} />
      </div>

      <form className="composer" onSubmit={(e) => { e.preventDefault(); send(); }}>
        <textarea
          rows="1"
          placeholder={hasDocuments ? "Ask about your documents..." : "Upload a document first"}
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter" && !e.shiftKey) {
              e.preventDefault();
              send();
            }
          }}
          disabled={!hasDocuments}
        />
        <button
          type="submit"
          disabled={!hasDocuments || loading}
          className="send-button"
          aria-label="Send message"
        >
          <FiSend />
        </button>
      </form>
    </div>
  );
}
