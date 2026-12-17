import { useState } from "react";
import FileUpload from "./components/FileUpload";
import ChatWindow from "./components/ChatWindow";
import { FiBookOpen, FiLayers } from "react-icons/fi";

export default function App() {
  const [uploadedFiles, setUploadedFiles] = useState([]);
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [sessionId] = useState(() => crypto.randomUUID());

  return (
    <div className="app-shell">
      <header className="topbar">
        <div className="brand">
          <div className="brand-mark"><FiBookOpen /></div>
          <div>
            <h1>NexaDocs</h1>
            <p>Intelligent document workspace</p>
          </div>
        </div>
        <div className="header-actions">
          <div className="status-pill">
            <span className={uploadedFiles.length ? "status-dot active" : "status-dot"} />
            {uploadedFiles.length ? `${uploadedFiles.length} document${uploadedFiles.length === 1 ? "" : "s"} ready` : "No documents"}
          </div>
          <button className="sidebar-toggle" onClick={() => setSidebarOpen(true)} aria-label="Open documents">
            <FiLayers />
          </button>
        </div>
      </header>

      <div className="workspace">
        {sidebarOpen && <button className="sidebar-backdrop" onClick={() => setSidebarOpen(false)} aria-label="Close documents" />}
        <aside className={sidebarOpen ? "sidebar open" : "sidebar"}>
          <div className="sidebar-heading">
            <div>
              <span className="eyebrow">Knowledge base</span>
              <h2>Your documents</h2>
            </div>
            <button className="sidebar-close" onClick={() => setSidebarOpen(false)} aria-label="Close">×</button>
          </div>
          <FileUpload onUpload={(f) => setUploadedFiles((prev) => [...prev, f])} />
          <div className="file-list">
            {uploadedFiles.map((f, i) => (
              <div className="file-card" key={i}>
                <div className="file-icon">DOC</div>
                <div className="file-details">
                  <span title={f.filename}>{f.filename}</span>
                  <small>{f.chunks_indexed ?? 0} sections indexed</small>
                </div>
                <span className="ready-dot" title="Ready" />
              </div>
            ))}
          </div>
        </aside>

        <main className="chat-area">
          <ChatWindow sessionId={sessionId} hasDocuments={uploadedFiles.length > 0} />
        </main>
      </div>
    </div>
  );
}
