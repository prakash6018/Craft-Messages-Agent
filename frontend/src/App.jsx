// App.jsx — Full-screen workspace. Two states:
// 1. Welcome — hero input with sample topics
// 2. Dashboard — compact input bar + full-width results grid

import { useState, useEffect } from "react";
import Header from "./components/Header";
import InputSection from "./components/InputSection";
import ResultsDashboard from "./components/ResultsDashboard";
import SampleTopics from "./components/SampleTopics";
import LoadingOverlay from "./components/LoadingOverlay";
import ErrorBanner from "./components/ErrorBanner";
import { generateMessages, generateFromAudio, fetchSamples } from "./api";
import "./App.css";

export default function App() {
  const [result, setResult] = useState(null);   // latest agent output (8 fields)
  const [topic, setTopic] = useState("");        // the topic that produced the result
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [samples, setSamples] = useState(null);

  useEffect(() => {
    fetchSamples().then(setSamples).catch(() => {});
  }, []);

  const handleSend = async (text) => {
    setError(null);
    setTopic(text);
    setLoading(true);
    try {
      const data = await generateMessages(text);
      setResult(data);
    } catch (err) {
      setError(err.message || "Something went wrong. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const handleAudioSend = async (audioFile, label) => {
    setError(null);
    setTopic(label);
    setLoading(true);
    try {
      const data = await generateFromAudio(audioFile);
      setTopic(data.transcript);
      const { transcript, ...agentData } = data;
      setResult(agentData);
    } catch (err) {
      setError(err.message || "Something went wrong. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const handleNewTopic = () => {
    setResult(null);
    setTopic("");
    setError(null);
  };

  const hasResult = result !== null;

  return (
    <div className="app">
      <Header onNewTopic={hasResult ? handleNewTopic : null} />

      <ErrorBanner message={error} onDismiss={() => setError(null)} />

      {!hasResult && !loading && (
        <main className="welcome">
          <div className="welcome__bg">
            {/* Ambient glow layer */}
            <div className="welcome__glow welcome__glow--1" />
            <div className="welcome__glow welcome__glow--2" />
            <div className="welcome__grid" />
          </div>
          <div className="welcome__content">
            <div className="welcome__badge">
              <span className="welcome__badge-dot" />
              AI-Powered Outreach Engine
            </div>
            <h1 className="welcome__title">
              Speak once.<br />
              <span className="welcome__title-accent">Reach every audience.</span>
            </h1>
            <p className="welcome__desc">
              Craft tailored emails, social posts & investor updates
              for four audiences — written and ready in seconds.
            </p>
            <div className="welcome__pills">
              <span className="welcome__pill">Customers</span>
              <span className="welcome__pill">Partners</span>
              <span className="welcome__pill">Community</span>
              <span className="welcome__pill">Investors</span>
            </div>
            <InputSection
              onSend={handleSend}
              onAudioSend={handleAudioSend}
              disabled={loading}
              variant="hero"
            />
            <SampleTopics samples={samples} onSelect={handleSend} disabled={loading} />
          </div>
        </main>
      )}

      {loading && <LoadingOverlay />}

      {hasResult && !loading && (
        <ResultsDashboard data={result} topic={topic} />
      )}
    </div>
  );
}
