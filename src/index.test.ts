import { describe, expect, it } from "vitest";
import { handleRequest, resolveLegacyRedirect } from "./index";

describe("chipcom-ryusei2 legacy query redirects", () => {
  it("returns 410 Gone for 2chテンプレ.html", () => {
    const res = resolveLegacyRedirect(
      new URL("https://chipcom.org/ryusei2/?2ch%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC.html")
    );
    expect(res?.status).toBe(410);
  });

  it("redirects FAQ query regardless of tilde encoding", () => {
    const res1 = resolveLegacyRedirect(
      new URL("https://chipcom.org/ryusei2/?FAQ%EF%BD%9E%E3%82%88%E3%81%8F%E3%81%82%E3%82%8B%E8%B3%AA%E5%95%8F.html")
    );
    const res2 = resolveLegacyRedirect(
      new URL("https://chipcom.org/ryusei2/?FAQ%E3%80%9C%E3%82%88%E3%81%8F%E3%81%82%E3%82%8B%E8%B3%AA%E5%95%8F.html")
    );
    const expected = encodeURI("https://chipcom.org/ryusei2/docs/FAQ-よくある質問/");
    expect(res1?.status).toBe(301);
    expect(res1?.headers.get("Location")).toBe(expected);
    expect(res2?.status).toBe(301);
    expect(res2?.headers.get("Location")).toBe(expected);
  });

  it.each([1, 2, 3, 4, 5, 7, 8])("redirects story episode %i with tilde and middle dot", (ep) => {
    const res = resolveLegacyRedirect(
      new URL(
        `https://chipcom.org/ryusei2/?%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AA%E3%83%BC%E6%94%BB%E7%95%A5/%E7%AC%AC${ep}%E8%A9%B1%EF%BD%9E%E3%83%9C%E3%82%B9%E3%83%BB%E6%88%A6.html`
      )
    );
    expect(res?.status).toBe(301);
    expect(res?.headers.get("Location")).toBe(
      `https://chipcom.org/ryusei2/docs/%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AA%E3%83%BC%E6%94%BB%E7%95%A5/%E7%AC%AC${ep}%E8%A9%B1-%E3%83%9C%E3%82%B9-%E6%88%A6/`
    );
  });

  it("redirects story episode 6 (tilde only, no middle dot)", () => {
    const res = resolveLegacyRedirect(
      new URL(
        "https://chipcom.org/ryusei2/?%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AA%E3%83%BC%E6%94%BB%E7%95%A5/%E7%AC%AC6%E8%A9%B1%EF%BD%9E%E3%83%96%E3%83%A9%E3%82%A4%E6%88%A6.html"
      )
    );
    expect(res?.status).toBe(301);
    expect(res?.headers.get("Location")).toBe(
      "https://chipcom.org/ryusei2/docs/%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AA%E3%83%BC%E6%94%BB%E7%95%A5/%E7%AC%AC6%E8%A9%B1-%E3%83%96%E3%83%A9%E3%82%A4%E6%88%A6/"
    );
  });

  it("redirects generic *.html query to /ryusei2/docs/<name>/", () => {
    const res = resolveLegacyRedirect(
      new URL("https://chipcom.org/ryusei2/?%E3%82%A6%E3%82%A4%E3%83%AB%E3%82%B9.html")
    );
    expect(res?.status).toBe(301);
    expect(res?.headers.get("Location")).toBe(
      "https://chipcom.org/ryusei2/docs/%E3%82%A6%E3%82%A4%E3%83%AB%E3%82%B9/"
    );
  });

  it("passes non-matching requests to ASSETS", async () => {
    const mockAssets = {
      fetch: async () => new Response("OK", { status: 200 }),
    };

    const res = await handleRequest(new Request("https://chipcom.org/ryusei2/"), mockAssets);
    expect(res.status).toBe(200);
  });
});
