import { createFileRoute, Link } from "@tanstack/react-router";
import { useEffect, useState } from "react";

import { listContent } from "@/api/generated";
import type { ContentItem } from "@/api/generated";
import { unwrap } from "@/api/unwrap";

const ItemPage = () => {
  const { level, itemId } = Route.useParams();
  const [item, setItem] = useState<ContentItem | null>(null);
  const [showAnswer, setShowAnswer] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;
    unwrap(listContent({ query: { level }, throwOnError: true }))
      .then((reply) => {
        if (!cancelled) {
          setItem(reply.items.find((entry) => String(entry.id) === itemId) ?? null);
        }
      })
      .catch((cause: unknown) => {
        if (!cancelled) setError(cause instanceof Error ? cause.message : "Chargement impossible.");
      });
    return () => {
      cancelled = true;
    };
  }, [level, itemId]);

  return (
    <main className="mx-auto flex min-h-full max-w-2xl flex-col gap-4 p-6">
      <Link to="/niveaux/$level" params={{ level }} className="text-sm text-blue-600 underline">
        ← Retour au niveau
      </Link>
      {error && (
        <p className="rounded-lg bg-red-50 px-3 py-2 text-sm text-red-700" role="alert">
          {error}
        </p>
      )}
      {!item && !error && <p className="text-gray-400">Chargement…</p>}
      {item && (
        <article className="flex flex-col gap-3">
          <p>
            <span className="mr-2 rounded bg-gray-100 px-2 py-0.5 text-xs">
              {item.kind === "fiche" ? "Cours" : "Exercice"}
            </span>
            <span className="text-xs text-gray-500">{item.chapter}</span>
          </p>
          <h1 className="text-2xl font-semibold">{item.title}</h1>
          <div className="whitespace-pre-wrap rounded-xl bg-white p-4 leading-relaxed">{item.body}</div>
          {item.kind === "exercise" && (
            <div className="flex flex-col gap-2">
              <button
                type="button"
                onClick={() => setShowAnswer((shown) => !shown)}
                className="self-start rounded-lg bg-green-600 px-4 py-2 text-sm text-white"
              >
                {showAnswer ? "Cacher la correction" : "Voir la correction"}
              </button>
              {showAnswer && (
                <div className="whitespace-pre-wrap rounded-xl bg-green-50 p-4 leading-relaxed">
                  {item.answer}
                </div>
              )}
            </div>
          )}
        </article>
      )}
    </main>
  );
};

export const Route = createFileRoute("/niveaux/$level/$itemId")({
  component: ItemPage,
});
