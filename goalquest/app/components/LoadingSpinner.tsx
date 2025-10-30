export function LoadingSpinner() {
  return (
    <div className="relative flex items-center justify-center">
      {/* Outer glow effect */}
      <div className="absolute h-12 w-12 animate-pulse rounded-full bg-zinc-200/40 blur-xl dark:bg-zinc-800/40" />
      
      {/* Inner rotating ring */}
      <svg
        className="h-6 w-6 animate-spin"
        xmlns="http://www.w3.org/2000/svg"
        fill="none"
        viewBox="0 0 24 24"
      >
        <circle
          cx="12"
          cy="12"
          r="10"
          stroke="currentColor"
          strokeWidth="1.5"
          strokeDasharray="24"
          strokeDashoffset="12"
          strokeLinecap="round"
          className="text-zinc-400 dark:text-zinc-600"
        />
      </svg>
    </div>
  );
}

