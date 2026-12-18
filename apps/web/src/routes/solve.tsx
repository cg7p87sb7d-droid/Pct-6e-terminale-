import { createFileRoute, Link } from "@tanstack/react-router";
import { useEffect, useRef, useState } from "react";

import { solveFile, solveHistory, solveImage } from "@/api/generated";
import type { HistoryReply } from "@/api/generated";
import { unwrap } from "@/api/unwrap";
import { forgetAccessCode } from "@/access";

const SolvePage = () => {
  const [resolution, setResolution] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [preview, setPreview] = useState<string | null>(null);
  const [history, setHistory] = useState<HistoryReply[]>([]);
  const photoInput = useRef<HTMLInputElement | null>(null);
  const fileInput = useRef<HTMLInputElement | null>(null);

  const loadHistory = () => {
    unwrap(solveHistory({ throwOnError: true }))
      .then(setHistory)
      .catch(() => setHistory([]));
  };

  useEffect(loadHistory, []);

  const send = async (kind: "image" | "pdf", file: File) => {
    setBusy(true);
    setError(null);
    setResolution(null);
    setPreview(kind === "image" ? URL.createObjectURL(file) : null);
    try {
      const reply =
        kind === "image"
          ? await unwrap(solveImage({ body: { image: file }, throwOnError: true }))
          : await unwrap(solveFile({ body: { file }, throwOnError: true }));
      setResolution(reply.resolution);
      loadHistory();
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "La résolution a échoué.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <main className="mx-auto flex min-h-full max-w-2xl flex-col gap-4 p-6">
      <header className="flex items-center justify-between">
        <Link to="/niveaux" className="text-sm text-blue-600 underline">
          ← Niveaux
        </Link>
        <button
          type="button"
          onClick={() => {
            forgetAccessCode();
            window.location.href = "/";
          }}
          className="text-xs text-gray-400 underline"
        >
          Quitter
        </button>
      </header>
      <h1 className="text-2xl font-semibold">Résoudre un exercice</h1>
      <p className="text-sm text-gray-500">
        Photographiez l'exercice ou importez un PDF : la résolution complète arrive en quelques secondes.
      </p>

      <div className="flex flex-wrap gap-3">
        <button
          type="button"
          disabled={busy}
          onClick={() => photoInput.current?.click()}
          className="rounded-lg bg-blue-600 px-4 py-3 font-medium text-white disabled:opacity-50"
        >
          📷 Photographier
        </button>
        <button
          type="button"
          disabled={busy}
          onClick={() => fileInput.current?.click()}
          className="rounded-lg border px-4 py-3 font-medium disabled:opacity-50"
        >
          📄 Importer un PDF
        </button>
        <input
          ref={photoInput}
          type="file"
          accept="image/*"
          capture="environment"
          hidden
          onChange={(event) => {
            const file = event.target.files?.[0];
            if (file) void send("image", file);
            event.target.value = "";
          }}
        />
        <input
          ref={fileInput}
          type="file"
          accept="application/pdf"
          hidden
          onChange={(event) => {
            const file = event.target.files?.[0];
            if (file) void send("pdf", file);
            event.target.value = "";
          }}
        />
      </div>

      {busy && <p className="text-gray-400">Lecture de l'énoncé et résolution…</p>}
      {error && (
        <p className="rounded-lg bg-red-50 px-3 py-2 text-sm text-red-700" role="alert">
          {error}
        </p>
      )}
      {preview && <img src={preview} alt="Énoncé envoyé" className="max-h-64 self-start rounded-xl" />}
      {resolution && (
        <section className="whitespace-pre-wrap rounded-xl border bg-white p-4 leading-relaxed">
          {resolution}
        </section>
      )}

      {history.length > 0 && (
        <section className="flex flex-col gap-2">
          <h2 className="text-lg font-medium">Vos dernières résolutions</h2>
          {history.map((entry) => (
            <details key={entry.id} className="rounded-xl border p-3">
              <summary className="cursor-pointer text-sm text-gray-600">
                {entry.source === "image" ? "📷 Photo" : "📄 PDF"} ·{" "}
                {new Date(entry.created_at).toLocaleString("fr-FR")}
              </summary>
              <div className="mt-2 whitespace-pre-wrap text-sm leading-relaxed">{entry.resolution}</div>
            </details>
          ))}
        </section>
      )}
    </main>
  );
};

export const Route = createFileRoute("/solve")({
  component: SolvePage,
});
