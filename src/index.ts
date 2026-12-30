export interface AssetFetcher {
  fetch(input: RequestInfo | URL, init?: RequestInit): Promise<Response>;
}

const GONE_PATTERN = /^2ch%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC\.html$/i;

const FAQ_PATTERN = /^FAQ.*%E3%82%88%E3%81%8F%E3%81%82%E3%82%8B%E8%B3%AA%E5%95%8F\.html$/i;
const FAQ_TARGET = encodeURI("/ryusei2/docs/FAQ-よくある質問/");

const STORY_WITH_DOT_PATTERN =
  /^(%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AA%E3%83%BC%E6%94%BB%E7%95%A5\/%E7%AC%AC[1234578]%E8%A9%B1)%EF%BD%9E(.+?)%E3%83%BB(.+?)\.html$/i;

const STORY_EP6_PATTERN =
  /^(%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AA%E3%83%BC%E6%94%BB%E7%95%A5\/%E7%AC%AC6%E8%A9%B1)%EF%BD%9E(.+?)\.html$/i;

const GENERIC_HTML_PATTERN = /^(.+?)\.html$/;

function redirect301(origin: string, path: string): Response {
  return Response.redirect(new URL(path, origin).toString(), 301);
}

export function resolveLegacyRedirect(url: URL): Response | null {
  if (url.pathname !== "/ryusei2/" || !url.search) {
    return null;
  }

  const rawQuery = url.search.slice(1);
  if (!rawQuery) {
    return null;
  }

  if (GONE_PATTERN.test(rawQuery)) {
    return new Response("Gone", { status: 410 });
  }

  if (FAQ_PATTERN.test(rawQuery)) {
    return redirect301(url.origin, FAQ_TARGET);
  }

  const storyDotMatch = rawQuery.match(STORY_WITH_DOT_PATTERN);
  if (storyDotMatch) {
    const [, chapter, part2, part3] = storyDotMatch;
    return redirect301(url.origin, `/ryusei2/docs/${chapter}-${part2}-${part3}/`);
  }

  const storyEp6Match = rawQuery.match(STORY_EP6_PATTERN);
  if (storyEp6Match) {
    const [, chapter, part2] = storyEp6Match;
    return redirect301(url.origin, `/ryusei2/docs/${chapter}-${part2}/`);
  }

  const genericMatch = rawQuery.match(GENERIC_HTML_PATTERN);
  if (genericMatch) {
    return redirect301(url.origin, `/ryusei2/docs/${genericMatch[1]}/`);
  }

  return null;
}

export async function handleRequest(request: Request, assets: AssetFetcher): Promise<Response> {
  const url = new URL(request.url);
  const redirectResponse = resolveLegacyRedirect(url);
  if (redirectResponse) {
    return redirectResponse;
  }
  return assets.fetch(request);
}

export default {
  async fetch(request, env): Promise<Response> {
    return handleRequest(request, env.ASSETS);
  },
} satisfies ExportedHandler<Env>;
