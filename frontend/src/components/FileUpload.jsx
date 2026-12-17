import { useCallback, useState } from "react";
import { useDropzone } from "react-dropzone";
import axios from "axios";
import { FiUploadCloud, FiLoader } from "react-icons/fi";

const API = import.meta.env.VITE_API_URL;

export default function FileUpload({ onUpload }) {
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState(null);

  const onDrop = useCallback(async (files) => {
    setUploading(true);
    setError(null);
    for (const file of files) {
      const form = new FormData();
      form.append("file", file);
      try {
        const { data } = await axios.post(`${API}/api/upload/`, form);
        onUpload(data);
      } catch (e) {
        setError(e.response?.data?.detail || "Upload failed");
      }
    }
    setUploading(false);
  }, [onUpload]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: { "application/pdf": [], "text/plain": [], "application/vnd.openxmlformats-officedocument.wordprocessingml.document": [] },
  });

  return (
    <div
      {...getRootProps()}
      className={`upload-zone ${isDragActive ? "dragging" : ""}`}
    >
      <input {...getInputProps()} />
      <div className="upload-icon">
        {uploading ? <FiLoader className="spin" /> : <FiUploadCloud />}
      </div>
      {uploading ? (
        <><strong>Indexing document...</strong><small>Please wait a moment</small></>
      ) : (
        <>
          <strong>{isDragActive ? "Drop it here" : "Add a document"}</strong>
          <small>PDF, DOCX or TXT · up to 20 MB</small>
        </>
      )}
      {error && <p className="upload-error">{error}</p>}
    </div>
  );
}
