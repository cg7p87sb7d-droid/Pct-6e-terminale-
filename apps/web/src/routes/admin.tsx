import { createFileRoute, Link } from "@tanstack/react-router";
import { useEffect, useState } from "react";

import { createAccessCodes, listAccessCodes, revokeAccessCode, usageStats } from "@/api/generated";
import type { CodeReply, StatsReply } from "@/api/generated";
import { unwrap } from "@/api/unwrap";
import { getAdminCode, setAdminCode } from "@/access";

const AdminPage = () => {
  const [code, setCode] = useState(getAdminCode());
  const [signedIn, setSignedIn] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [stats, setStats] = useState<StatsReply | null>(null);
  const [codes, setCodes] = useState<CodeReply[]>([]);
  const [count, setCount] = useState(5);
  const [days, setDays] = useState(30);
  const [label, setLabel] = useState("");
  const [copied, setCopied] = useState<string | null>(null);

  const load = () => {
    unwrap(listAccessCodes({ throwOnError: true }))
      .then(setCodes)
      .catch((cause: unknown) => setError(cause instanceof Error ? cause.message : "Chargement impossible."));
    unwrap(usageStats({ throwOnError: true }))
      .then(setStats)
      .catch(() => setStats(null));
  };

  useEffect(() => {
    if (signedIn) load();
  }, [signedIn]);

  const enter = (event: React.FormEvent) => {
    event.preventDefault();
    setAdminCode(code);
    setError(null);
    setSignedIn(true);
  };

  const generate = async () => {
    setError(null);
    try {
      const created = await unwrap(
        createAccessCodes({ body: { count, days, label }, throwOnError: true })
      );
      setCodes((previous) => [...created, ...previous]);
      load();
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Génération impossible.");
    }
  };

  const revoke = async (code: string) => {
    setError(null);
    try {
      const updated = await unwrap(revokeAccessCode({ path: { code }, throwOnError: true }));
      setCodes((previous) => previous.map((entry) => (entry.code === code ? updated : entry)));
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Retrait impossible.");
    }
  };

  const copy = async (code: string) => {
    await navigator.clipboard.writeText(code);
    setCopied(code);
    setTimeout(() => setCopied(null), 1500);
  };

  return (
    <main className="mx-auto flex min-h-full max-w-2xl flex-col gap-4 p-6">
      <Link to="/niveaux" className="text-sm text-blue-600 underline">
        ← Application
      </Link>
      <h1 className="text-2xl font-semibold">Espace vendeur</h1>

      {!signedIn && (
        <form onSubmit={enter} className="flex flex-col gap-3">
          <input
            type="password"
            value={code}
            onChange={(event) => setCode(event.target.value)}
            placeholder="Code administrateur (PCT_ADMIN_CODE)"
            className="rounded-lg border px-4 py-3"
            autoFocus
          />
          <button type="submit" className="rounded-lg bg-gray-900 px-4 py-3 text-white">
            Entrer
          </button>
        </form>
      )}

      {signedIn && (
        <>
          {error && (
            <p className="rounded-lg bg-red-50 px-3 py-2 text-sm text-red-700" role="alert">
              {error}
            </p>
          )}
          {stats && (
            <p className="rounded-xl bg-gray-50 p-3 text-sm text-gray-600">
              {stats.content_count} contenus · {stats.codes_total} codes ({stats.codes_active} actifs) ·{" "}
              {stats.solves_total} résolutions
            </p>
          )}

          <section className="flex flex-col gap-2 rounded-xl border p-4">
            <h2 className="font-medium">Générer des codes à vendre</h2>
            <div className="flex flex-wrap items-center gap-2">
              <label className="text-sm">
                Nombre
                <input
                  type="number"
                  min={1}
                  max={50}
                  value={count}
                  onChange={(event) => setCount(Number(event.target.value))}
                  className="ml-2 w-20 rounded border px-2 py-1"
                />
              </label>
              <label className="text-sm">
                Durée (jours)
                <input
                  type="number"
                  min={1}
                  max={365}
                  value={days}
                  onChange={(event) => setDays(Number(event.target.value))}
                  className="ml-2 w-24 rounded border px-2 py-1"
                />
              </label>
              <input
                type="text"
                value={label}
                onChange={(event) => setLabel(event.target.value)}
                placeholder="Élève (optionnel)"
                className="w-40 rounded border px-2 py-1 text-sm"
              />
              <button
                type="button"
                onClick={() => void generate()}
                className="rounded-lg bg-blue-600 px-4 py-2 text-sm text-white"
              >
                Générer
              </button>
            </div>
          </section>

          <section className="flex flex-col gap-2">
            <h2 className="font-medium">Codes</h2>
            {codes.length === 0 && <p className="text-sm text-gray-400">Aucun code encore généré.</p>}
            {codes.map((entry) => (
              <div key={entry.code} className="flex items-center justify-between rounded-xl border p-3 text-sm">
                <div>
                  <p className="font-mono font-medium">{entry.code}</p>
                  <p className="text-xs text-gray-500">
                    {entry.label || "sans nom"} · {entry.duration_days} j ·{" "}
                    {entry.revoked
                      ? "retiré"
                      : entry.activated_at
                        ? `activé le ${new Date(entry.activated_at).toLocaleDateString("fr-FR")}`
                        : "non activé"}
                  </p>
                </div>
                <div className="flex gap-2">
                  <button
                    type="button"
                    onClick={() => void copy(entry.code)}
                    className="rounded border px-3 py-1 text-xs"
                  >
                    {copied === entry.code ? "copié ✓" : "copier"}
                  </button>
                  {!entry.revoked && (
                    <button
                      type="button"
                      onClick={() => void revoke(entry.code)}
                      className="rounded border border-red-200 px-3 py-1 text-xs text-red-600"
                    >
                      retirer
                    </button>
                  )}
                </div>
              </div>
            ))}
          </section>
        </>
      )}
    </main>
  );
};

export const Route = createFileRoute("/admin")({
  component: AdminPage,
});
