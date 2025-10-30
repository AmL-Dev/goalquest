import { NextResponse } from "next/server";

const BACKEND_URL = process.env.BACKEND_URL || "http://localhost:8000";

export async function POST(
  req: Request,
  { params }: { params: Promise<{ goalId: string }> }
) {
  try {
    const { goalId } = await params;

    try {
      const response = await fetch(
        `${BACKEND_URL}/api/goal/${goalId}/generate-plan`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
        }
      );

      if (!response.ok) {
        const error = await response.json().catch(() => ({
          detail: "Failed to generate plan",
        }));
        return NextResponse.json(
          { error: error.detail || "Failed to generate plan" },
          { status: response.status }
        );
      }

      const result = await response.json();
      return NextResponse.json(result);
    } catch (fetchError: any) {
      console.error("Backend connection error:", fetchError);
      return NextResponse.json(
        { 
          error: "Cannot connect to backend server",
          detail: fetchError.message 
        },
        { status: 503 }
      );
    }
  } catch (error) {
    console.error("Error generating plan:", error);
    return NextResponse.json(
      { error: "Internal server error" },
      { status: 500 }
    );
  }
}

