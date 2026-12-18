import { describe, expect, test } from "bun:test";

import { normaliseCode } from "./access";

describe("normaliseCode", () => {
  test("trims, uppercases and removes inner spaces", () => {
    expect(normaliseCode("  pct-ab12-cd34 ")).toBe("PCT-AB12-CD34");
    expect(normaliseCode("PCT AB12 CD34")).toBe("PCTAB12CD34");
  });

  test("keeps an already clean code as it is", () => {
    expect(normaliseCode("PCT-AB12-CD34")).toBe("PCT-AB12-CD34");
  });
});
