"use client";

import { useState } from "react";
import { generatePlan } from "../lib/api";
import { LoadingSpinner } from "./LoadingSpinner";
import { PlanDisplay } from "./PlanDisplay";

interface SMARTObjectiveProps {
  objective: string;
  goalId: string;
}

export function SMARTObjective({ objective, goalId }: SMARTObjectiveProps) {
  const [loading, setLoading] = useState(false);
  const [plan, setPlan] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);
  const [generating, setGenerating] = useState(false);

  const handleGeneratePlan = async () => {
    setError(null);
    setGenerating(true);

    try {
      const data = await generatePlan(goalId);
      console.log("Plan data:", data);
      setPlan(data.plan);
      setGenerating(false);
    } catch (err) {
      console.error("Error generating plan:", err);
      setError(err instanceof Error ? err.message : "An error occurred");
      setGenerating(false);
    }
  };

  // Extract a clean SMART objective (remove any preamble the model might include)
  const cleanObjective = (() => {
    const text = objective.trim();
    // Prefer the first quoted block if present
    const quoted = text.match(/"([\s\S]*?)"/);
    const core = quoted ? quoted[1] : text;
    return core
      .replace(/\*\*(.*?)\*\*/g, "$1") // Remove bold markers
      .replace(/\*(.*?)\*/g, "$1") // Remove italic markers
      .replace(/^\- /gm, "") // Remove list markers
      .replace(/☑/g, "✓")
      .replace(/^(The SMART objective.*?:\s*)/i, "")
      .replace(/(Would you like to refine.*)$/i, "")
      .trim();
  })();

  return (
    <div className="space-y-8">
      <div className="border-t border-zinc-200 pt-8 dark:border-zinc-800">
        <p className="mb-6 text-xs font-normal uppercase tracking-wider text-zinc-500 dark:text-zinc-400">
          Your SMART Objective
        </p>
        <div className="whitespace-pre-wrap text-sm leading-relaxed text-zinc-700 dark:text-zinc-300">
          {cleanObjective}
        </div>
      </div>

      {!plan && !generating && (
        <button
          onClick={handleGeneratePlan}
          className="group w-full border border-zinc-900 bg-transparent px-6 py-4 text-sm font-normal tracking-wide text-zinc-900 transition-colors hover:bg-zinc-900 hover:text-white focus:outline-none dark:border-zinc-300 dark:text-zinc-100 dark:hover:bg-zinc-300 dark:hover:text-zinc-900"
        >
          <span className="inline-flex items-center gap-2">
            Generate Action Plan
            <span className="opacity-0 transition-all group-hover:translate-x-1 group-hover:opacity-100">→</span>
          </span>
        </button>
      )}

      {generating && (
        <div className="border-t border-zinc-200 pt-12 dark:border-zinc-800">
          <div className="flex flex-col items-center space-y-8">
            {/* Premium loading animation */}
            <div className="relative flex items-center justify-center">
              {/* Outer spinning ring */}
              <div className="absolute h-16 w-16 animate-spin rounded-full border-2 border-zinc-200 border-t-zinc-900 dark:border-zinc-800 dark:border-t-zinc-300" />
              
              {/* Inner pulsing dot */}
              <div className="h-12 w-12 animate-pulse rounded-full bg-zinc-900/10 dark:bg-zinc-300/10" />
              
              {/* Center indicator */}
              <div className="absolute h-2 w-2 rounded-full bg-zinc-900 dark:bg-zinc-300" />
            </div>
            
            <div className="space-y-2 text-center">
              <p className="text-sm font-normal tracking-wide text-zinc-900 dark:text-zinc-100">
                Generating your action plan
              </p>
              <p className="text-xs font-light tracking-wide text-zinc-500 dark:text-zinc-400">
                This may take 30-60 seconds
              </p>
            </div>
          </div>
          
          {/* Elegant progress indicator */}
          <div className="relative mt-12 flex items-center justify-center gap-2">
            <div className="h-px w-8 bg-zinc-300 dark:bg-zinc-700" />
            <div className="h-1 w-1 animate-pulse rounded-full bg-zinc-900 dark:bg-zinc-300" />
            <div className="h-px w-24 bg-zinc-200 dark:bg-zinc-800" />
            <div className="h-1 w-1 animate-pulse rounded-full bg-zinc-900 dark:bg-zinc-300" />
            <div className="h-px w-24 bg-zinc-200 dark:bg-zinc-800" />
            <div className="h-1 w-1 animate-pulse rounded-full bg-zinc-900 dark:bg-zinc-300" />
            <div className="h-px w-8 bg-zinc-300 dark:bg-zinc-700" />
          </div>
        </div>
      )}

      {error && (
        <div className="border-l-2 border-red-500 bg-red-50/50 py-3 pl-4 text-sm text-red-700 dark:bg-red-950/20 dark:text-red-400">
          <p className="font-normal">{error}</p>
        </div>
      )}

      {plan && (
        <div className="space-y-8">
          <div className="border-l-2 border-zinc-300 bg-zinc-50/50 py-2 pl-4 text-sm dark:border-zinc-700 dark:bg-zinc-900/50">
            <p className="font-normal text-zinc-700 dark:text-zinc-300">
              Plan generated successfully
            </p>
          </div>
          <PlanDisplay plan={plan} smartObjective={objective} />
        </div>
      )}
    </div>
  );
}

