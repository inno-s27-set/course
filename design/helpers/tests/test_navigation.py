"""Exercise the editor behavior of the checked-in registry with Nickel's LSP."""
import asyncio
import json
from shutil import which
import unittest

from plans import HELPERS


ROOT = HELPERS.parents[1]
EXERCISE = ROOT / "labs/lab-01/lab/exercises/exercise-01/exercise.ncl"


@unittest.skipUnless(which("nls") and EXERCISE.is_file(), "requires nls and the labs checkout")
class NavigationTests(unittest.IsolatedAsyncioTestCase):
    async def test_shell_session(self):
        server = await asyncio.create_subprocess_exec(
            "nls", cwd=ROOT, stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
        )

        async def send(method, params, request_id=None):
            message = {"jsonrpc": "2.0", "method": method, "params": params}
            if request_id is not None:
                message["id"] = request_id
            body = json.dumps(message).encode()
            server.stdin.write(f"Content-Length: {len(body)}\r\n\r\n".encode() + body)
            await server.stdin.drain()
            # Diagnostics can arrive before the requested response.
            while request_id is not None:
                header = await server.stdout.readuntil(b"\r\n\r\n")
                length = int(header.splitlines()[0].split(b":")[1])
                response = json.loads(await server.stdout.readexactly(length))
                if response.get("id") == request_id:
                    self.assertNotIn("error", response)
                    return response["result"]

        source = EXERCISE.read_text()
        document = {"uri": EXERCISE.as_uri()}
        try:
            async with asyncio.timeout(30):
                await send("initialize", {"rootUri": ROOT.as_uri(), "capabilities": {}}, 1)
                await send("initialized", {})
                await send("textDocument/didOpen", {"textDocument": {
                    **document, "languageId": "nickel", "version": 1, "text": source,
                }})
                line, text = next((i, row) for i, row in enumerate(source.splitlines())
                                  if "r.concepts.shell-session" in row)
                position = {"line": line, "character": text.index("shell-session") + 1}
                location = {"textDocument": document, "position": position}
                hover = await send("textDocument/hover", location, 2)
                definition = await send("textDocument/definition", location, 3)
                await send("shutdown", None, 4)
                await send("exit", None)
                self.assertEqual(await server.wait(), 0)
        finally:
            if server.returncode is None:
                server.kill()
                await server.wait()

        self.assertIn({"language": "nickel", "value": "TermSource"}, hover["contents"])
        wiki = ROOT / "wiki/shell.ncl"
        self.assertEqual(definition["uri"], wiki.as_uri())
        start = definition["range"]["start"]
        declaration = wiki.read_text().splitlines()[start["line"]]
        self.assertTrue(declaration[start["character"]:].startswith("shell-session"))
