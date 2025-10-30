"use client";

import { useState } from "react";
import { submitGoal } from "../lib/api";
import type { GoalResponse } from "../lib/types";
import { SubmitButton } from "./SubmitButton";

interface GoalFormProps {
  onSuccess: (response: GoalResponse) => void;
}

export function GoalForm({ onSuccess }: GoalFormProps) {
  const [goal, setGoal] = useState("");
  const [timeframe, setTimeframe] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setLoading(true);

    try {
      const data = await submitGoal(goal.trim(), timeframe.trim());
      onSuccess(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "An error occurred");
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-8">
      <div className="space-y-1">
        <label
          htmlFor="goal"
          className="block text-sm font-normal tracking-wide text-zinc-900 dark:text-zinc-100"
        >
          What is your goal?
        </label>
        <textarea
          id="goal"
          value={goal}
          onChange={(e) => setGoal(e.target.value)}
          rows={4}
          required
          placeholder="E.g., Learn GenAI agents for work, Launch a local recycling drive..."
          className="mt-2 w-full border-0 border-b border-zinc-300 bg-transparent px-0 py-3 text-base text-zinc-900 placeholder-zinc-400 transition-colors focus:border-violet-600 focus:outline-none dark:border-zinc-700 dark:text-zinc-100 dark:placeholder-zinc-500 dark:focus:border-violet-400"
        />
      </div>

      <div className="space-y-1">
        <label
          htmlFor="timeframe"
          className="block text-sm font-normal tracking-wide text-zinc-900 dark:text-zinc-100"
        >
          Timeframe <span className="font-light text-zinc-400">(Optional)</span>
        </label>
        <input
          id="timeframe"
          type="text"
          value={timeframe}
          onChange={(e) => setTimeframe(e.target.value)}
          placeholder="3 months, 6 weeks, 1 year..."
          className="mt-2 w-full border-0 border-b border-zinc-300 bg-transparent px-0 py-3 text-base text-zinc-900 placeholder-zinc-400 transition-colors focus:border-violet-600 focus:outline-none dark:border-zinc-700 dark:text-zinc-100 dark:placeholder-zinc-500 dark:focus:border-violet-400"
        />
      </div>

      {error && (
        <div className="border-l-2 border-red-500 bg-red-50/50 py-3 pl-4 text-sm text-red-700 dark:bg-red-950/20 dark:text-red-400">
          <p className="font-normal">{error}</p>
        </div>
      )}

      <SubmitButton loading={loading} />
    </form>
  );
}

