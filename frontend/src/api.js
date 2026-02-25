// api.js — Thin wrapper around the FastAPI backend.
// Centralises the base URL and error handling so components stay clean.

const API_BASE = "http://localhost:8000";

/**
 * Run the agent pipeline for a given topic.
 * Returns the structured result or throws on failure.
 */
export async function generateMessages(topic) {
  const res = await fetch(`${API_BASE}/generate`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ topic }),
  });

  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || `Request failed (${res.status})`);
  }

  return res.json();
}

/**
 * Send an audio file to the backend for transcription + pipeline.
 * Returns { transcript, ...agentResponse } or throws on failure.
 */
export async function generateFromAudio(audioFile) {
  const form = new FormData();
  form.append("file", audioFile);

  const res = await fetch(`${API_BASE}/generate-from-audio`, {
    method: "POST",
    body: form,
    // Do NOT set Content-Type — browser sets it with the correct boundary
  });

  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || `Request failed (${res.status})`);
  }

  return res.json();
}

/**
 * Fetch the built-in sample topics for the quick-start buttons.
 */
export async function fetchSamples() {
  const res = await fetch(`${API_BASE}/samples`);
  if (!res.ok) throw new Error("Failed to load sample topics");
  return res.json();
}
