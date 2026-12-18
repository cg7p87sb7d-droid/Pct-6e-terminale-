import { createFileRoute, redirect, useNavigate } from "@tanstack/react-router";
import { useState } from "react";

import { activateAccessCode } from "@/api/generated";
import { unwrap } from "@/api/unwrap";
import { getAccessCode, normaliseCode, setAccessCode } from "@/access";

const LEVELS = ["6e", "5e", "4e", "3e", "2nde", "1ère", "Terminale"];

const Gate = () => {
  const navigate = useNavigate();
  const [code, setCode] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [message, setMessage] = useState<string | null>(null);

  if (typeof window !== "undefined" && getAccessCode()) {
    // Kept for direct visits after activation: beforeLoad already redirects, this guards a stale render.
    void navigate({ to: "/niveaux" });
  }

  const enter = async (event: React.FormEvent) => {
    event.preventDefault();
    const cleaned = normaliseCode(code);
    if (!cleaned) return;
    setBusy(true);
    setError(null);
    try {
      const reply = await unwrap(
        activateAccessCode({ body: { code: cleaned }, throwOnError: true })
      );
      setAccessCode(cleaned);
      setMessage(reply.message);
      void navigate({ to: "/niveaux" });
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Code refusé.");
      setBusy(false);
    }
  };

  return (
    <main className="mx-auto flex min-h-full max-w-md flex-col justify-center gap-4 p-8">
      <h1 className="text-3xl font-semibold text-center">Physique-Chimie</h1>
      <p className="text-center text-gray-500">Cours et exercices corrigés, de la 6e à la Terminale.</p>
      <form onSubmit={enter} className="flex flex-col gap-3">
        <input
          type="text"
          value={code}
          onChange={(event) => setCode(event.target.value)}
          placeholder="Votre code d'accès (ex. PCT-XXXX-XXXX)"
          className="rounded-lg border px-4 py-3 text-center tracking-widest uppercase"
          autoFocus
        />
        <button
          type="submit"
          disabled={busy}
          className="rounded-lg bg-blue-600 px-4 py-3 font-medium text-white disabled:opacity-50"
        >
          {busy ? "Vérification…" : "Entrer"}
        </button>
      </form>
      {error && (
        <p className="rounded-lg bg-red-50 px-3 py-2 text-sm text-red-700" role="alert">
          {error}
        </p>
      )}
      {message && <p className="text-center text-sm text-green-700">{message}</p>}
      <p className="text-center text-xs text-gray-400">
        Pas de code ? Contactez votre vendeur : les codes se vendent par Mobile Money.
      </p>
      <p className="text-center text-xs text-gray-400">
        Niveaux couverts : {LEVELS.join(" · ")}
      </p>
    </main>
  );
};

export const Route = createFileRoute("/")({
  beforeLoad: () => {
    if (typeof window !== "undefined" && getAccessCode()) {
      // oxlint-disable-next-line typescript/only-throw-error -- TanStack Router's redirect is thrown, by design
      throw redirect({ to: "/niveaux" });
    }
  },
  component: Gate,
});
