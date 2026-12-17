import ReactMarkdown from "react-markdown";

export default function MessageBubble({ message }) {
  const isUser = message.role === "user";
  return (
    <div className={isUser ? "message-row user" : "message-row assistant"}>
      {!isUser && <div className="assistant-avatar">N</div>}
      <div className={isUser ? "message-bubble user" : "message-bubble assistant"}>
        <ReactMarkdown>{message.content}</ReactMarkdown>
        {message.sources?.length > 0 && (
          <div className="source-list">
            <p>Sources</p>
            {message.sources.map((s, i) => (
              <span key={i}>{s.document}{s.page ? ` · Page ${s.page}` : ""}</span>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
