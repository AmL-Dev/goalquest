import Image from "next/image";
import { GoalInput } from "./components/GoalInput";

export default function Home() {
  return (
    <div className="relative flex min-h-screen items-center justify-center bg-gradient-to-b from-white via-white to-zinc-50 px-4 py-12 dark:from-zinc-950 dark:via-zinc-950 dark:to-zinc-900 sm:px-6 lg:px-8">
      <main className="w-full max-w-3xl space-y-12">
        {/* Header */}
        <div className="space-y-4 text-center">
          <div className="mb-2 flex justify-center">
            <Image
              src="/logo_without_text.png"
              alt="GoalQuest Logo"
              width={72}
              height={72}
              className="h-auto opacity-90"
              priority
            />
          </div>
          <h1 className="bg-gradient-to-r from-indigo-600 via-violet-600 to-fuchsia-600 bg-clip-text text-3xl font-semibold tracking-tight text-transparent sm:text-4xl">
            GoalQuest
          </h1>
          <p className="text-sm font-light tracking-wide text-zinc-500 dark:text-zinc-400">
            Transform ambitions into structured objectives
          </p>
        </div>

        {/* Main Content */}
        <div className="rounded-2xl border border-zinc-200 bg-white p-8 shadow-xl shadow-violet-100/30 dark:border-zinc-800 dark:bg-zinc-950 dark:shadow-none">
          <GoalInput />
        </div>

        {/* Footer */}
        <div className="text-center">
          <p className="text-xs font-light tracking-wide text-zinc-400 dark:text-zinc-500">
            AI-powered planning
          </p>
        </div>
      </main>
    </div>
  );
}
