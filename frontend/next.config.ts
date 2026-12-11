import type { NextConfig } from "next";

// Where the FastAPI backend lives. Locally it's uvicorn on :8000; on Vercel set
// BACKEND_URL (Project → Settings → Environment Variables) to the deployed API,
// e.g. https://gridsense-api.onrender.com — then redeploy so the rewrite picks it up.
const BACKEND_URL = (process.env.BACKEND_URL || "http://127.0.0.1:8000").replace(/\/+$/, "");

const nextConfig: NextConfig = {
  allowedDevOrigins: ["127.0.0.1", "localhost"],
  async rewrites() {
    // Proxy /api/* to the backend so the browser only ever talks to one origin
    // (no CORS setup needed in production).
    return [{ source: "/api/:path*", destination: `${BACKEND_URL}/api/:path*` }];
  },
};

export default nextConfig;
