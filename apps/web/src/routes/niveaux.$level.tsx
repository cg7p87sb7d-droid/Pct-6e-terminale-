import { createFileRoute, Link } from "@tanstack/react-router";
import { useEffect, useState } from "react";

import { listContent } from "@/api/generated";
import type { ContentItem } from "@/api/generated";
import { unwrap } from "@/api/unwrap";
import { forgetAccessCode } from "@/access";

const LevelPage = () => {
  const { level } = Route.useParams();
  const [items, setItems] = useState<ContentItem[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let cancelled = false;
    setLoading(true);
    unwrap(listContent({ query: { level }, throwOnError: true }))
      .then((reply) => {
        if (!cancelled) setItems(reply.items);
      })
      .catch((cause: unknown) => {
        if (!cancelled) setError(cause instanceof Error ? cause.message : "Chargement impossible.");
      })
      .finally(() => {
        if (!cancelled) setLoading(false);
      });
    return () => {
      cancelled = true;
    };
  }, [level]);

  const chapters = [...new Set(items.map((item) => item.chapter))];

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
      <h1 className="text-2xl font-semibold capitalize">{level}</h1>
      {loading && <p className="text-gray-400">Chargement…</p>}
      {error && (
        <p className="rounded-lg bg-red-50 px-3 py-2 text-sm text-red-700" role="alert">
          {error}
        </p>
      )}
      {!loading && chapters.length === 0 && !error && (
        <p className="text-gray-400">Aucun contenu pour ce niveau pour l'instant.</p>
      )}
      {chapters.map((chapter) => (
        <section key={chapter} className="flex flex-col gap-2">
          <h2 className="text-lg font-medium">{chapter}</h2>
          {items
            .filter((item) => item.chapter === chapter)
            .map((item) => (
              <Link
                key={item.id}
                to="/niveaux/$level/$itemId"
                params={{ level, itemId: String(item.id) }}
                className="rounded-xl border p-3 hover:bg-gray-50"
              >
                <p className="text-sm">
                  <span className="mr-2 rounded bg-gray-100 px-2 py-0.5 text-xs">
                    {item.kind === "fiche" ? "Cours" : "Exercice"}
                  </span>
                  {item.title}
                </p>
              </Link>
            ))}
        </section>
      ))}
    </main>
  );
};

export const Route = createFileRoute("/niveaux/$level")({
  component: LevelPage,
});
