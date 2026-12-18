/**
 * The access code the student bought, and the seller's admin code, kept in
 * `localStorage` and sent on every API call (see `client-config.ts`).
 */

const ACCESS_KEY = "pct_access_code";
const ADMIN_KEY = "pct_admin_code";

export const getAccessCode = (): string =>
  typeof localStorage === "undefined" ? "" : (localStorage.getItem(ACCESS_KEY) ?? "");

export const setAccessCode = (code: string): void => {
  localStorage.setItem(ACCESS_KEY, code.trim().toUpperCase());
};

export const forgetAccessCode = (): void => {
  localStorage.removeItem(ACCESS_KEY);
};

export const getAdminCode = (): string =>
  typeof localStorage === "undefined" ? "" : (localStorage.getItem(ADMIN_KEY) ?? "");

export const setAdminCode = (code: string): void => {
  localStorage.setItem(ADMIN_KEY, code.trim());
};

export const normaliseCode = (code: string): string =>
  code.trim().toUpperCase().replace(/\s+/gu, "");
