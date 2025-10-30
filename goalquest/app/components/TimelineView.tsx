"use client";

import type { Milestone } from "../lib/types";

interface TimelineViewProps {
  milestones: Milestone[];
}

export function TimelineView({ milestones }: TimelineViewProps) {
  if (milestones.length === 0) {
    return (
      <div className="rounded-lg border border-dashed border-zinc-300 bg-zinc-50 p-8 text-center dark:border-zinc-700 dark:bg-zinc-900">
        <p className="text-zinc-600 dark:text-zinc-400">
          No milestones yet. Plan is being generated...
        </p>
      </div>
    );
  }

  const formatDate = (dateString: string) => {
    try {
      const date = new Date(dateString);
      return {
        short: date.toLocaleDateString("en-US", { month: "short", day: "numeric" }),
        long: date.toLocaleDateString("en-US", { 
          month: "short", 
          day: "numeric", 
          year: "numeric" 
        })
      };
    } catch {
      return { short: dateString, long: dateString };
    }
  };

  return (
    <div className="relative">
      {/* Timeline line */}
      <div className="absolute left-0 top-8 h-[calc(100%-2rem)] w-1 bg-gradient-to-b from-indigo-300 via-violet-300 to-fuchsia-300 dark:from-indigo-700 dark:via-violet-700 dark:to-fuchsia-700" />
      
      <div className="space-y-8 pl-12">
        {milestones.map((milestone, index) => {
          const { short, long } = formatDate(milestone.due_date);
          
          return (
            <div key={milestone.id} className="relative transition-transform duration-300 hover:-translate-y-1">
              {/* Timeline dot */}
              <div className="absolute -left-12 top-1">
                <div className="relative">
                  <div className="h-4 w-4 rounded-full border-2 border-white bg-gradient-to-br from-indigo-500 to-fuchsia-600 shadow-md transition-all group-hover:scale-110 group-hover:shadow-lg dark:border-zinc-900" />
                  <div className="absolute inset-0 h-4 w-4 animate-ping rounded-full border border-fuchsia-500 opacity-0 transition-opacity group-hover:opacity-30" />
                </div>
              </div>

              {/* Milestone Card */}
              <div className="group cursor-pointer rounded-xl border border-zinc-200 bg-white p-6 shadow-sm transition-all duration-300 hover:border-zinc-300 hover:shadow-lg dark:border-zinc-800 dark:bg-zinc-950 dark:hover:border-zinc-700">
                {/* Header */}
                <div className="flex items-start justify-between gap-6 border-b border-zinc-200 pb-4 dark:border-zinc-800">
                  <div className="flex-1">
                    <div className="flex items-center gap-4">
                      <span className="text-xs font-medium text-zinc-400 transition-colors group-hover:text-zinc-600 dark:text-zinc-500 dark:group-hover:text-zinc-400">
                        {String(index + 1).padStart(2, '0')}
                      </span>
                      <h3 className="text-lg font-semibold text-zinc-900 transition-colors group-hover:text-indigo-700 dark:text-zinc-100 dark:group-hover:text-indigo-300">
                        {milestone.title}
                      </h3>
                    </div>
                    {milestone.description && (
                      <p className="ml-12 mt-2 text-sm font-light leading-relaxed text-zinc-700 dark:text-zinc-300">
                        {milestone.description}
                      </p>
                    )}
                  </div>
                  
                  <div className="rounded-lg bg-gradient-to-br from-sky-100 to-indigo-100 px-4 py-3 shadow-sm transition-all group-hover:shadow-md dark:from-sky-900 dark:to-indigo-900">
                    {milestone.xp && (
                      <div className="mb-2">
                        <span className="rounded-full bg-gradient-to-r from-fuchsia-600 to-pink-600 px-2 py-0.5 text-[10px] font-bold uppercase tracking-wide text-white">
                          +{milestone.xp} XP
                        </span>
                      </div>
                    )}
                    <div>
                      <p className="text-xs font-semibold text-indigo-700 dark:text-indigo-300">
                        {short}
                      </p>
                      <p className="text-xs font-light text-indigo-600/90 dark:text-indigo-200/80">
                        {long}
                      </p>
                    </div>
                  </div>
                </div>

                <div className="space-y-4 pt-4">
                  {/* Deliverable */}
                  {milestone.deliverable && (
                    <div className="rounded-lg border-l-4 border-emerald-500/70 bg-emerald-50 px-4 py-3 transition-all group-hover:border-emerald-600 group-hover:bg-emerald-100 dark:border-emerald-600/70 dark:bg-emerald-950/40">
                      <p className="text-xs font-semibold uppercase tracking-wide text-emerald-700 dark:text-emerald-300">
                        Deliverable
                      </p>
                      <p className="mt-1.5 text-sm font-normal text-emerald-900 dark:text-emerald-100">
                        {milestone.deliverable}
                      </p>
                    </div>
                  )}

                  {/* Resources */}
                  {milestone.resources && milestone.resources.length > 0 && (
                    <div>
                      <p className="mb-3 text-xs font-semibold uppercase tracking-wide text-violet-700 dark:text-violet-300">
                        Resources
                      </p>
                      <div className="flex flex-wrap gap-2">
                        {milestone.resources.map((resource, idx) => (
                          <a
                            key={idx}
                            href={resource.url}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="group/link inline-flex items-center gap-1.5 rounded-md border border-violet-300 bg-violet-50/40 px-3 py-1.5 text-xs font-medium text-violet-800 transition-all hover:border-violet-500 hover:bg-violet-100 hover:text-violet-900 dark:border-violet-700 dark:bg-violet-950/40 dark:text-violet-200 dark:hover:border-violet-500 dark:hover:bg-violet-900"
                          >
                            <span>{resource.title}</span>
                            <span className="opacity-0 transition-all group-hover/link:translate-x-0.5 group-hover/link:opacity-100">
                              →
                            </span>
                          </a>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}

