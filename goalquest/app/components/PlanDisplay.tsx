"use client";

import type { Milestone } from "../lib/types";
import { TimelineView } from "./TimelineView";

interface PlanDisplayProps {
  plan: any;
  smartObjective: string;
}

export function PlanDisplay({ plan, smartObjective }: PlanDisplayProps) {
  // Handle both object format and array format
  const milestones: Milestone[] = Array.isArray(plan?.milestones) 
    ? plan.milestones 
    : [];

  const formatDate = (dateString: string) => {
    try {
      const date = new Date(dateString);
      return date.toLocaleDateString("en-US", {
        month: "short",
        day: "numeric",
        year: "numeric",
      });
    } catch {
      return dateString;
    }
  };

  return (
    <div className="space-y-10">
      {/* Plan Header */}
      <div className="border-t border-zinc-200 pt-8 dark:border-zinc-800">
        <p className="mb-8 text-xs font-semibold uppercase tracking-wider text-zinc-700 dark:text-zinc-300">
          Action Plan
        </p>
        
        {plan?.total_xp && (
          <div className="rounded-xl border border-zinc-200 bg-gradient-to-br from-zinc-50/80 to-white p-8 shadow-sm dark:border-zinc-800 dark:from-zinc-900/80 dark:to-zinc-950">
            <div className="grid grid-cols-3 gap-8">
              <div className="text-center">
                <p className="text-xs font-semibold uppercase tracking-wider text-zinc-600 dark:text-zinc-400">
                  Total XP
                </p>
                <p className="mt-3 text-4xl font-light text-zinc-900 dark:text-zinc-100">
                  {plan.total_xp}
                </p>
              </div>
              {plan?.estimated_completion && (
                <div className="text-center">
                  <p className="text-xs font-semibold uppercase tracking-wider text-zinc-600 dark:text-zinc-400">
                    Target Date
                  </p>
                  <p className="mt-3 text-2xl font-light text-zinc-900 dark:text-zinc-100">
                    {formatDate(plan.estimated_completion)}
                  </p>
                </div>
              )}
              <div className="text-center">
                <p className="text-xs font-semibold uppercase tracking-wider text-zinc-600 dark:text-zinc-400">
                  Milestones
                </p>
                <p className="mt-3 text-4xl font-light text-zinc-900 dark:text-zinc-100">
                  {milestones.length}
                </p>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Timeline View */}
      {milestones.length > 0 ? (
        <TimelineView milestones={milestones} />
      ) : (
        <div className="border-t border-zinc-200 py-16 text-center dark:border-zinc-800">
          <div className="mx-auto mb-4 h-12 w-12">
            <div className="h-full w-full animate-pulse rounded-full border-2 border-dashed border-zinc-300 dark:border-zinc-700"></div>
          </div>
          <p className="text-sm font-normal text-zinc-600 dark:text-zinc-400">
            Generating plan...
          </p>
        </div>
      )}
    </div>
  );
}
