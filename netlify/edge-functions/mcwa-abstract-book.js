const bookId = '1CeKrn6SpfCN8onKMkfjxlCjOeefc1-x_';
const sourcePdf = `https://drive.usercontent.google.com/download?id=${bookId}&export=view`;
const sourceViewer = `https://drive.google.com/file/d/${bookId}/view`;

export const config = { path: '/assets/mcwa-2025-abstract-book.pdf' };

export default async function serveAbstractBook(request) {
  if (request.method !== 'GET' && request.method !== 'HEAD') {
    return new Response(null, { status: 405, headers: { Allow: 'GET, HEAD' } });
  }

  const headers = new Headers();
  const range = request.headers.get('range');
  if (request.method === 'GET' && range && /^bytes=(?:\d+-\d*|-\d+)$/.test(range)) {
    headers.set('range', range);
  }

  let source;
  try {
    source = await fetch(sourcePdf, { method: request.method, headers, redirect: 'error' });
  } catch {
    return Response.redirect(sourceViewer, 302);
  }

  const contentRange = source.headers.get('content-range');
  if (source.status === 416 && contentRange) {
    return new Response(null, { status: 416, headers: { 'Content-Range': contentRange } });
  }

  // Drive marks the original PDF for download. Serve the same bytes inline so browsers can honor #page.
  const contentType = source.headers.get('content-type');
  if (!source.ok || !['application/octet-stream', 'application/pdf'].includes(contentType)) {
    await source.body?.cancel();
    return Response.redirect(sourceViewer, 302);
  }

  const responseHeaders = new Headers({
    'Content-Type': 'application/pdf',
    'Content-Disposition': 'inline; filename="MCWA-2025-Abstract-Book.pdf"',
    'Cache-Control': 'public, max-age=3600',
    'X-Robots-Tag': 'noindex',
  });
  for (const header of ['accept-ranges', 'content-length', 'content-range', 'etag', 'last-modified']) {
    const value = source.headers.get(header);
    if (value) responseHeaders.set(header, value);
  }
  return new Response(source.body, { status: source.status, headers: responseHeaders });
}
