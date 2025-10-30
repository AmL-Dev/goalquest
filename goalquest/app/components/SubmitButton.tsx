"use client";

import { LoadingSpinner } from "./LoadingSpinner";

interface SubmitButtonProps {
  loading: boolean;
}

export function SubmitButton({ loading }: SubmitButtonProps) {
  return (
    <div className="w-full space-y-3">
      <button
        type="submit"
        disabled={loading}
        className="group relative w-full overflow-hidden rounded-full bg-gradient-to-r from-indigo-600 to-violet-600 px-6 py-4 text-base font-semibold text-white shadow-lg transition-all hover:from-indigo-500 hover:to-violet-500 focus:outline-none focus:ring-2 focus:ring-violet-400 focus:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50 dark:from-indigo-500 dark:to-violet-500"
      >
        <span className="relative flex items-center justify-center gap-3">
          {loading && (
            <span className="h-1 w-1 animate-pulse rounded-full bg-zinc-900 dark:bg-zinc-300" />
          )}
          <span>
            {loading ? "Processing..." : "Create Goal Plan"}
          </span>
          {!loading && (
            <span className="opacity-0 transition-opacity group-hover:opacity-100">→</span>
          )}
        </span>
      </button>
      
      {loading && (
        <p className="text-center text-xs font-light tracking-wide text-zinc-500 dark:text-zinc-400">
          This may take up to a minute...
        </p>
      )}
    </div>
  );
}

