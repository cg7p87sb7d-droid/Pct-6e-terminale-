import { env } from "@/env";

import { getAccessCode, getAdminCode } from "@/access";
import type { CreateClientConfig } from "./generated/client.gen";

// Called by the generated hey-api client on init (via `runtimeConfigPath` in
// apps/web/openapi-ts.config.ts). Generated paths already include /api, so the
// base URL defaults to same-origin and only needs overriding for remote development.
export const createClientConfig: CreateClientConfig = (config) => ({
  ...config,
  baseUrl: env.VITE_API_URL.replace(/\/+$/u, ""),
  headers: {
    ...(config.headers ?? {}),
    ...(getAccessCode() ? { "x-access-code": getAccessCode() } : {}),
    ...(getAdminCode() ? { "x-admin-code": getAdminCode() } : {}),
  },
});
