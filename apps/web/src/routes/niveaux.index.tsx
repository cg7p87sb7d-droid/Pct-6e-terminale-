import { createFileRoute, Link } from "@tanstack/react-router";

const LEVEL_CARDS: { id: string; label: string; hint: string }[] = [
  { id: "6e", label: "6e", hint: "Matière, lumière, eau" },
  { id: "5e", label: "5e", hint: "Solutions, électricité" },
  { id: "4e", label: "4e", hint: "Atomes, gravitation" },
  { id: "3e", label: "3e", hint: "Forces, loi d'Ohm, BEP" },
  { id: "2nde", label: "2nde", hint: "Chute libre, mole" },
  { id: "1ere", label: "1ère", hint: "Nucléaire, organique" },
  { id: "tle", label: "Terminale", hint: "Quantique, équilibre, Bac" },
];

const Levels = () => (
  <main className="mx-auto flex min-h-full max-w-2xl flex-col gap-4 p-6">
    <header className="flex items-center justify-between">
      <h1 className="text-2xl font-semibold">Choisissez votre niveau</h1>
      <Link to="/solve" className="rounded-full bg-blue-600 px-4 py-2 text-sm text-white">
        📷 Résoudre un exercice
      </Link>
    </header>
    <div className="grid grid-cols-2 gap-3 sm:grid-cols-3">
      {LEVEL_CARDS.map((level) => (
        <Link
          key={level.id}
          to="/niveaux/$level"
          params={{ level: level.id }}
          className="rounded-xl border p-4 hover:bg-gray-50"
        >
          <p className="text-xl font-semibold">{level.label}</p>
          <p className="text-sm text-gray-500">{level.hint}</p>
        </Link>
      ))}
    </div>
    <Link to="/admin" className="self-center text-xs text-gray-400 underline">
      Espace vendeur
    </Link>
  </main>
);

export const Route = createFileRoute("/niveaux/")({
  component: Levels,
});
