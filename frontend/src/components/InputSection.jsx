// InputSection.jsx — Dual-mode input: "hero" (large, centered) and "compact" (top bar).
// Supports text, audio upload, and mic recording.
import { useState, useRef, useEffect, useCallback } from "react";
import "./InputSection.css";

export default function InputSection({ onSend, onAudioSend, disabled, variant = "hero" }) {
  const [text, setText] = useState("");
  const [isRecording, setIsRecording] = useState(false);
  const [recordingTime, setRecordingTime] = useState(0);
  const [liveTranscript, setLiveTranscript] = useState("");

  const mediaRecorderRef = useRef(null);
  const chunksRef = useRef([]);
  const timerRef = useRef(null);
  const fileInputRef = useRef(null);
  const recognitionRef = useRef(null);
  const transcriptRef = useRef(null);

  useEffect(() => {
    return () => {
      clearInterval(timerRef.current);
      if (mediaRecorderRef.current?.state === "recording") {
        mediaRecorderRef.current.stop();
      }
      if (recognitionRef.current) {
        recognitionRef.current.abort();
      }
    };
  }, []);

  // Auto-scroll transcript to bottom
  useEffect(() => {
    if (transcriptRef.current) {
      transcriptRef.current.scrollTop = transcriptRef.current.scrollHeight;
    }
  }, [liveTranscript]);

  const handleSubmit = (e) => {
    e.preventDefault();
    const trimmed = text.trim();
    if (!trimmed || disabled) return;
    onSend(trimmed);
    setText("");
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSubmit(e);
    }
  };

  const handleFileSelect = (e) => {
    const file = e.target.files?.[0];
    if (!file || disabled) return;
    onAudioSend(file, `Uploaded: ${file.name}`);
    e.target.value = "";
  };

  const startSpeechRecognition = useCallback(() => {
    const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SR) return;
    const recognition = new SR();
    recognition.continuous = true;
    recognition.interimResults = true;
    recognition.lang = "en-US";

    let finalText = "";
    recognition.onresult = (e) => {
      let interim = "";
      for (let i = e.resultIndex; i < e.results.length; i++) {
        const t = e.results[i][0].transcript;
        if (e.results[i].isFinal) {
          finalText += t + " ";
        } else {
          interim += t;
        }
      }
      setLiveTranscript(finalText + interim);
    };
    recognition.onerror = () => {};
    recognition.onend = () => {};
    recognition.start();
    recognitionRef.current = recognition;
  }, []);

  const startRecording = useCallback(async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      const mimeType = ["audio/webm", "audio/ogg", "audio/mp4"]
        .find((t) => MediaRecorder.isTypeSupported(t)) || "";
      const mediaRecorder = new MediaRecorder(stream, mimeType ? { mimeType } : {});
      chunksRef.current = [];

      mediaRecorder.ondataavailable = (e) => {
        if (e.data.size > 0) chunksRef.current.push(e.data);
      };
      mediaRecorder.onstop = () => {
        stream.getTracks().forEach((t) => t.stop());
        const recorded = mediaRecorder.mimeType;
        const ext = recorded.includes("webm") ? ".webm" : recorded.includes("mp4") ? ".mp4" : ".ogg";
        const blob = new Blob(chunksRef.current, { type: recorded });
        const file = new File([blob], `recording${ext}`, { type: recorded });
        onAudioSend(file, "Voice Recording");
      };

      mediaRecorderRef.current = mediaRecorder;
      mediaRecorder.start();
      setIsRecording(true);
      setRecordingTime(0);
      setLiveTranscript("");
      timerRef.current = setInterval(() => setRecordingTime((p) => p + 1), 1000);
      startSpeechRecognition();
    } catch {
      alert("Microphone access is required for voice recording.");
    }
  }, [onAudioSend, startSpeechRecognition]);

  const stopRecording = useCallback(() => {
    if (mediaRecorderRef.current?.state === "recording") mediaRecorderRef.current.stop();
    if (recognitionRef.current) {
      recognitionRef.current.stop();
      recognitionRef.current = null;
    }
    setIsRecording(false);
    setLiveTranscript("");
    clearInterval(timerRef.current);
  }, []);

  const fmtTime = (s) => `${Math.floor(s / 60)}:${(s % 60).toString().padStart(2, "0")}`;

  const isHero = variant === "hero";

  // ── Recording UI ──
  if (isRecording) {
    return (
      <div className={`input ${isHero ? "input--hero" : "input--compact"}`}>
        <div className="input__rec-panel">
          <div className="input__rec-header">
            <span className="input__rec-badge">
              <span className="input__rec-dot" />
              REC
            </span>
            <span className="input__rec-timer">{fmtTime(recordingTime)}</span>
            <button type="button" className="input__rec-stop" onClick={stopRecording}
              aria-label="Stop recording" title="Stop recording">
              <svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor">
                <rect x="6" y="6" width="12" height="12" rx="2" />
              </svg>
              Stop
            </button>
          </div>
          {liveTranscript ? (
            <div className="input__rec-transcript" ref={transcriptRef}>
              {liveTranscript}
            </div>
          ) : (
            <div className="input__rec-listening">
              <span className="input__rec-wave">
                <span /><span /><span /><span /><span />
              </span>
              Listening...
            </div>
          )}
        </div>
      </div>
    );
  }

  // ── Normal input UI ──
  return (
    <form className={`input ${isHero ? "input--hero" : "input--compact"}`} onSubmit={handleSubmit}>
      <input ref={fileInputRef} type="file" accept="audio/*" onChange={handleFileSelect} hidden />

      <div className="input__row">
        <button type="button" className="input__icon" onClick={() => fileInputRef.current?.click()}
          disabled={disabled} aria-label="Upload audio" title="Upload audio file">
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor"
               strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
            <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
            <polyline points="17 8 12 3 7 8" />
            <line x1="12" y1="3" x2="12" y2="15" />
          </svg>
        </button>

        <button type="button" className="input__icon" onClick={startRecording}
          disabled={disabled}
          aria-label="Record" title="Record voice">
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor"
               strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
            <path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z" />
            <path d="M19 10v2a7 7 0 0 1-14 0v-2" />
            <line x1="12" y1="19" x2="12" y2="23" />
            <line x1="8" y1="23" x2="16" y2="23" />
          </svg>
        </button>

        <textarea className="input__field"
          value={text}
          onChange={(e) => setText(e.target.value)}
          onKeyDown={handleKeyDown} rows={1}
          placeholder={isHero ? "What should we talk about today?" : "Try something else..."}
          disabled={disabled} aria-label="Message" />

        <button className="input__send" type="submit"
          disabled={disabled || !text.trim()} aria-label="Generate">
          {disabled ? (
            <svg className="input__spinner" viewBox="0 0 24 24" width="18" height="18">
              <circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" strokeWidth="3" strokeDasharray="31 31" />
            </svg>
          ) : (
            <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor"
                 strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <path d="M5 12h14M12 5l7 7-7 7" />
            </svg>
          )}
        </button>
      </div>
    </form>
  );
}
