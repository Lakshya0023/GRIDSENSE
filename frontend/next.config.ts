import type { NextConfig } from "next";

// Where the FastAPI backend lives.
// - Local dev: uvicorn on :8000.
// - Vercel builds (VERCEL=1): the Render deployment, unless BACKEND_URL overrides it.
const LOCAL_BACKEND = "http://127.0.0.1:8000";
const HOSTED_BACKEND = "https://gridsense-api-4n4m.onrender.com";

function resolveBackendUrl(): string {
  const fallback = process.env.VERCEL ? HOSTED_BACKEND : LOCAL_BACKEND;
  // Tolerate common slips in the env value: whitespace, trailing "/" or "/api".
  const configured = (process.env.BACKEND_URL || "").trim().replace(/\/+$/, "").replace(/\/api$/, "");
  if (!/^https?:\/\//.test(configured)) return fallback;
  return configured;
}

const BACKEND_URL = resolveBackendUrl();

const nextConfig: NextConfig = {
  allowedDevOrigins: ["127.0.0.1", "localhost"],
  async rewrites() {
    // Proxy /api/* to the backend so the browser only ever talks to one origin
    // (no CORS setup needed in production).
    return [{ source: "/api/:path*", destination: `${BACKEND_URL}/api/:path*` }];
  },
};

export default nextConfig;
