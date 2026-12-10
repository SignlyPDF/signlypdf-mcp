// Minimal SignlyPDF MCP client for Node 18+ (no dependencies).
// SIGNLY_TOKEN=xxx node client.mjs
const URL_ = 'https://signlypdf.com/mcp';
let id = 0;

async function rpc(method, params) {
  const res = await fetch(URL_, {
    method: 'POST',
    headers: { Authorization: `Bearer ${process.env.SIGNLY_TOKEN}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ jsonrpc: '2.0', id: ++id, method, params }),
  });
  return res.json();
}

await rpc('initialize', { protocolVersion: '2025-06-18', capabilities: {}, clientInfo: { name: 'example', version: '1' } });
const tools = (await rpc('tools/list')).result.tools;
console.log(`${tools.length} tools:`, tools.map((t) => t.name).join(', '));
console.log(JSON.stringify((await rpc('tools/call', { name: 'list_templates', arguments: {} })).result, null, 2));
