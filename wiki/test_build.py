import contextlib
import io
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import build


class WikiTest(unittest.TestCase):
    def setUp(self):
        self.spec = build.load()

    def checkout(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        for name in ("build.py", "wiki.ncl", "README.ncl", "contracts.ncl", "catalog.ncl",
                     "CONTRIBUTING.md", *(e["page"].replace(".md", ".ncl") for e in self.spec["examples"]),
                     *(topic + ".ncl" for topic in self.spec["articles"])):
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(build.ROOT / name, root / name)
        return root

    def test_title_change_keeps_bindings_and_guide_heading(self):
        _, original = build.render(self.spec)
        root = self.checkout()
        shell = root / "shell.ncl"
        shell.write_text(shell.read_text().replace(
            'title = "PATH",\n      aliases = ["search path"]',
            'title = "Command search", aliases = ["PATH", "search path"]'))
        with patch.object(build, "ROOT", root):
            pages, bindings = build.render(build.load())
        self.assertEqual(original, bindings)
        (root / "registry.ncl").write_text(bindings)
        term = build.nickel(bindings, root)["concepts"]["shell"]["path"]
        self.assertEqual(term["id"], "CONCEPT@TOPIC:shell//path")
        self.assertEqual(term["title"], "Command search")
        self.assertIn("[Command search](shell.md#path) (PATH, search path)", pages["README.md"])
        self.assertIn("## PATH\n", pages["shell.md"])
        self.assertIn("[Command search](shell.md#path)", pages["python.md"])
        build.student_files(self.spec, pages)

    def test_generated_headers(self):
        pages, bindings = build.render(self.spec)
        for name, page in pages.items():
            source = "wiki/wiki.ncl" if name == "examples/README.md" else "wiki/" + name[:-3] + ".ncl"
            self.assertTrue(page.startswith("<!--\nThis file is generated. Do not edit it directly.\nEdit " + source), name)
            self.assertIn("Regenerate with build.py.\n-->\n\n#", page, name)
        self.assertTrue(bindings.startswith(
            "# This file is generated. Do not edit it directly.\n"
            "# Edit wiki/wiki.ncl, wiki/**/*.ncl or their imports instead.\n"
            "# Regenerate with build.py.\n{"))

    def test_registry_and_examples(self):
        pages, bindings = build.render(self.spec)
        registry = build.nickel(bindings, build.ROOT)
        self.assertEqual(registry, self.spec["registry"])
        self.assertEqual(registry["concepts"]["containers/storage"]["bind-mount"]["id"],
                         "CONCEPT@TOPIC:containers/storage//bind-mount")
        self.assertEqual(registry["principles"]["containers/storage"]["replacement-reuses-mounted-data"]["id"],
                         "PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data")
        self.assertEqual(registry["tools"]["python"]["uv"]["id"],
                         "TOOL@TOPIC:python//uv")
        self.assertIn("./records:/data", pages["containers/storage.md"])
        self.assertIn("Mount an empty volume", pages["containers/storage.md"])
        self.assertIn("uv --version", pages["python.md"])
        self.assertIn("(../README.md#concepts)", pages["containers/storage.md"])
        self.assertEqual(set(registry["concepts"]["ssh"]), {"ssh-keys"})
        self.assertNotIn("permission-denied", registry["concepts"]["ssh"])

    def test_inline_examples(self):
        root = self.checkout()
        article = root / "architecture.ncl"
        source = """
            {
              id = "TOPIC:architecture",
              concepts.server = {title = "Web server", id = "CONCEPT@TOPIC:architecture//server", key = "server", kind = "concept",
                 definition = "A server responds to requests.",
                 continue-paragraph = true,
                 body = "Subsequent explanation."},
              article = {title = "Architecture", sections = [{title = "Client"}, concepts.server]},
            }
        """
        article.write_text(source)
        before, registry = build.render(build.load(root))
        self.assertIn("## Client\n\n", before["architecture.md"])
        self.assertIn("requests.\nSubsequent explanation.", before["architecture.md"])
        article.write_text(source.replace("continue-paragraph", """
      examples = [
        {body = m%"
          First paragraph.
          Another line.

          - One
          - Two

          ```text
          output
          ```
        "%},
        {context = "Lecture Polls", body = "Ana votes."},
      ],
      continue-paragraph"""))
        pages, updated = build.render(build.load(root))
        self.assertEqual(updated, registry)
        expected = before["architecture.md"].replace("\nSubsequent explanation.", """

> **Example.**
> First paragraph.
> Another line.
>
> - One
> - Two
>
> ```text
> output
> ```

> **Example — Lecture Polls.**
> Ana votes.

Subsequent explanation.""")
        self.assertEqual(pages, {**before, "architecture.md": expected})
        self.assertIn('id="server"', expected)
        self.assertIn("> **Example.**\n> Look for lines like these.", pages["ssh.md"])
        self.assertIn("> ```\n\n1. Compare", pages["ssh.md"])

    def test_inline_example_starting_with_markdown_block(self):
        for body in ("```sh\npwd\n```", "~~~text\noutput\n~~~", "- One\n- Two",
                     "1. First\n2. Second", "  * Indented", "    code", "> Quote"):
            with self.subTest(body=body):
                quoted = "\n".join("> " + line for line in body.splitlines())
                self.assertEqual(build.inline_example({"body": body}),
                                 "> **Example.**\n>\n" + quoted)
        self.assertEqual(build.inline_example({"body": "`pwd` prints the directory."}),
                         "> **Example.**\n> `pwd` prints the directory.")

    def test_topic_membership(self):
        pages, _ = build.render(self.spec)
        topics = {t["id"]: t["members"] for t in self.spec["topics"]}
        registry = self.spec["registry"]["topics"]
        self.assertEqual(registry["devshell"]["id"], "TOPIC:devshell")
        self.assertEqual(registry["containers/storage"]["id"], "TOPIC:containers/storage")
        self.assertIn("CONCEPT@TOPIC:devshell//devshell", topics["TOPIC:devshell"])
        self.assertIn("TOOL@TOPIC:devshell//nix", topics["TOPIC:devshell"])
        self.assertEqual(topics["TOPIC:architecture"], ["CONCEPT@TOPIC:architecture//server"])
        self.assertIn("[Nix devShell](devshell.md)", pages["README.md"])
        self.assertIn("[Where containers store data](containers/storage.md)", pages["README.md"])
        self.assertIn("[Published port](../networking.md#published-port)", pages["containers/storage.md"])
        root = self.checkout()
        storage = root / "containers/storage.ncl"
        storage.write_text(storage.read_text().replace(
            "members = [", 'members = [r.concepts."containers/storage".bind-mount.id, '
            "r.concepts.networking.published-port.id, "))
        updated = build.load(root)["topics"]
        members = next(t["members"] for t in updated if t["id"] == "TOPIC:containers/storage")
        self.assertEqual(members, topics["TOPIC:containers/storage"])
        self.assertEqual(members.count("CONCEPT@TOPIC:containers/storage//bind-mount"), 1)
        self.assertEqual(members.count("CONCEPT@TOPIC:networking//published-port"), 1)
        self.assertIn("PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data", members)
        self.assertNotIn("CONCEPT@TOPIC:networking//loopback-address", members)

    def test_investigation_links(self):
        pages, bindings = build.render(self.spec)
        key = "data-loss-after-redeployment"
        ref = build.nickel(f"let r = {bindings} in r.examples.{key}", build.ROOT)
        self.assertEqual(ref, build.nickel(f'import "examples/{key}.ncl"', build.ROOT))
        self.assertEqual(ref["title"], "Data loss after redeployment")
        self.assertNotIn("examples", self.spec["registry"]["topics"])
        self.assertIn("(examples/README.md)", pages["README.md"])
        self.assertIn(f"({key}.md)", pages["examples/README.md"])
        investigation = pages[f"examples/{key}.md"]
        for page, prefix, keys in [
            ("containers/storage.md", "../", ["named-volume", "restart-preserves-writable-layer",
                                              "replacement-reuses-mounted-data"]),
            ("database.md", "", ["composite-key"]),
        ]:
            self.assertIn(f"(../{page})", investigation)
            target = f"({prefix}examples/{key}.md)"
            self.assertIn(target, pages[page].split("## Worked examples")[1])
            for term in keys:
                self.assertIn(f"(../{page}#{term})", investigation)
                sections = pages[page].split("\n## ")
                section = next(body for previous, body in zip(sections, sections[1:])
                               if previous.rstrip().endswith(f'<a id="{term}"></a>')
                               or build.slug(body.splitlines()[0]) == term)
                self.assertIn(target, section)
        root = self.checkout()
        manifest = root / "wiki.ncl"
        manifest.write_text(manifest.read_text().replace(f'"examples/{key}.ncl",', ''))
        self.assertEqual(build.load(root)["topics"], self.spec["topics"])

    def test_invalid_investigation_references(self):
        root = self.checkout()
        path = root / "examples/data-loss-after-redeployment.ncl"
        source = path.read_text()
        for old, new, error in [
            ("r.topics.database.id", '"TOPIC:missing"', "unknown topic"),
            ("r.topics.database.id", "r.concepts.database.composite-key.id", "unknown topic"),
            ("r.concepts.database.composite-key.id", '"CONCEPT@TOPIC:database//missing"', "concept or principle"),
            ('r.principles."containers/storage".restart-preserves-writable-layer.id',
             '"PRIN@TOPIC:containers/storage//missing"', "concept or principle"),
            ("r.concepts.database.composite-key.id", "r.tools.python.uv.id", "concept or principle"),
        ]:
            with self.subTest(new=new), self.assertRaisesRegex(ValueError, error):
                path.write_text(source.replace(old, new))
                build.load(root)

    def test_unknown_member(self):
        root = self.checkout()
        storage = root / "containers/storage.ncl"
        storage.write_text(storage.read_text().replace(
            "r.concepts.networking.published-port.id", '"CONCEPT@TOPIC:networking//unknown"'))
        with self.assertRaisesRegex(ValueError, "unknown member CONCEPT@TOPIC:networking//unknown"):
            build.load(root)

    def test_course_term_includes_tools(self):
        root = self.checkout()
        article = root / "database.ncl"
        article.write_text(article.read_text().replace(
            'tools = {', 'tools = {client = {id = "TOOL@TOPIC:database//client", key = "client", kind = "tool", '
            'course-term = true, title = "Client", definition = "A database client."},'
        ).replace('sections = [', 'sections = [tools.client,'))
        self.assertEqual(build.load(root)["course-terms"]["TOOL@TOPIC:database//client"]["kind"], "tool")

    def test_named_terms_match_published_sections(self):
        root = self.checkout()
        path = root / "architecture.ncl"
        original = path.read_text()
        for source in (original.replace("concepts.server,", ""),
                       original.replace("server = {", "extra = server, server = {")):
            with self.subTest(source=source), self.assertRaisesRegex(ValueError, r"r\.concepts\.architecture"):
                path.write_text(source)
                build.load(root)

    def test_server_namespaces(self):
        pages, bindings = build.render(self.spec)
        source = f"let r = {bindings} in [r.concepts.architecture.server.id, r.concepts.infrastructure.server.id]"
        refs = build.nickel(source, build.ROOT)
        self.assertEqual(refs, ["CONCEPT@TOPIC:architecture//server", "CONCEPT@TOPIC:infrastructure//server"])
        for domain, other in (("architecture", "infrastructure"), ("infrastructure", "architecture")):
            self.assertIn(f"{domain}.md#server", pages["README.md"])
            self.assertIn(f"{domain}.md#server", pages[other + ".md"])
            self.assertEqual(pages[domain + ".md"].count('id="server"'), 1)
        for bad in ("server", "CONCEPT@TOPIC:shell//server"):
            self.spec["articles"]["architecture"]["sections"][0]["related"] = [bad]
            with self.assertRaisesRegex(ValueError, "unknown term"):
                build.render(self.spec)

    def test_nickel_contracts(self):
        term = '{title="X", id="CONCEPT@TOPIC:article//x", key="x", kind="concept", definition="Example"}'
        for invalid in [
            term.replace('key="x"', 'key="bad/key"'),
            term.replace('"concept"', '"bad"'),
            term.replace('"Example"', '" "'),
            term.replace('"X"', '""'),
            term.replace('id="CONCEPT@TOPIC:article//x", ', ""),
            term.replace('key="x"', 'aliases="bad", key="x"'),
            '{title="X", key="x"}',
            '{title="X", body=42}',
            '{title="X", typo=true}',
            '{title="X", examples=[{context="Lecture Polls"}]}',
            '{title="X", examples=[{body=" "}]}',
            '{title="X", examples=[{body="Text", context=""}]}',
            '{title="X", examples=[{body="Text", id="manual"}]}',
            term + ", " + term,
        ]:
            with self.subTest(invalid=invalid):
                expr = ('{title="Article", sections=[' + invalid +
                        ']} | (import "contracts.ncl").Article')
                with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                    build.nickel(expr, build.ROOT)

    def test_term_id_matches_kind_topic_and_key(self):
        root = self.checkout()
        article = root / "containers/storage.ncl"
        source = article.read_text()
        for invalid in ("PRIN@TOPIC:containers/storage//docker-compose", "TOOL@TOPIC:storage//docker-compose",
                        "TOOL@TOPIC:containers/storage//docker"):
            with self.subTest(invalid=invalid):
                article.write_text(source.replace("TOOL@TOPIC:containers/storage//docker-compose", invalid))
                result = subprocess.run([sys.executable, "build.py"], cwd=root, text=True,
                                        capture_output=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Expected term ID TOOL@TOPIC:containers/storage//docker-compose", result.stderr)

    def test_manifest_contract(self):
        root = self.checkout()
        manifest = root / "wiki.ncl"
        original = manifest.read_text()
        for invalid in ('"../private.ncl"', '"shell.ncl"', '"bad_name.ncl"', '"examples/extra.ncl"', '42'):
            with self.subTest(invalid=invalid):
                manifest.write_text(original.replace('"ssh.ncl"', invalid))
                with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                    build.nickel('import "wiki.ncl"', root)

    def test_topic_documents(self):
        for name, article in self.spec["articles"].items():
            self.assertEqual(self.spec["bindings"].count(f'import "{name}.ncl"'), 1)
            topic = self.spec["registry"]["topics"][name]
            self.assertEqual(topic["article"], article)
            self.assertEqual(topic["id"], f"TOPIC:{name}")

        root = self.checkout()
        path = root / "networking.ncl"
        path.write_text(path.read_text().replace('id = "TOPIC:networking"', 'id = "TOPIC:wrong"'))
        result = subprocess.run([sys.executable, "build.py"], cwd=root, text=True,
                                capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Expected topic ID TOPIC:networking", result.stderr)

    def test_path_and_section_determine_identity(self):
        root = self.checkout()
        manifest = root / "wiki.ncl"
        manifest.write_text(manifest.read_text().replace(
            'articles = [', 'articles = ["networking/http.ncl",'))
        (root / "networking").mkdir()
        (root / "networking/http.ncl").write_text('''
            let r = import "../registry.ncl" in {
              id = "TOPIC:networking/http",
              concepts.server = {title = "Server", id = "CONCEPT@TOPIC:networking/http//server", kind = "concept", key = "server",
                 definition = "An HTTP server responds to HTTP requests.",
                 related = [r.concepts.architecture.server.id]},
              article = {title = "HTTP", sections = [
                concepts.server,
                {title = "Troubleshooting", body = "Check the status code."},
              ]},
            }
        ''')
        with patch.object(build, "ROOT", root):
            pages, bindings = build.render(build.load())
        (root / "registry.ncl").write_text(bindings)
        topics = build.nickel(bindings, root)["topics"]
        self.assertEqual(topics["networking"]["id"], "TOPIC:networking")
        self.assertNotIn("http", topics["networking"])
        self.assertEqual(topics["networking/http"]["id"], "TOPIC:networking/http")
        self.assertEqual(build.nickel(bindings, root)["concepts"]["networking/http"]["server"]["id"],
                         "CONCEPT@TOPIC:networking/http//server")
        self.assertIn("(../architecture.md#server)", pages["networking/http.md"])
        self.assertIn("## Troubleshooting", pages["networking/http.md"])
        self.assertNotIn("Troubleshooting", pages["README.md"])
        build.student_files(self.spec, pages)

    def test_invalid_links(self):
        pages, _ = build.render(self.spec)
        for target in ("../private/example.md", "ssh.md#typo", "assets/missing.png"):
            with self.subTest(target=target), self.assertRaises(ValueError):
                build.student_files(self.spec, {**pages, "extra.md": f"[bad]({target})"})

    def test_compatibility(self):
        pages, _ = build.render(self.spec)
        headings = {
            "README.md": ["SET student reference", "Concepts", "Symptoms"],
            "devshell.md": ["Nix devShell", "Compare command lookup",
                            "Missing command", "Different versions"],
            "shell.md": ["How a shell finds a command", "Shell sessions", "PATH"],
            "ssh.md": ["SSH access to the lab VM", "SSH keys", "Permission denied (publickey)"],
        }
        for name, titles in headings.items():
            for title in titles:
                self.assertIn("# " + title + "\n", pages[name])
        self.assertIn("[Permission denied (publickey)](ssh.md#permission-denied-publickey)",
                      pages["README.md"])
        build.student_files(self.spec, pages)

    def test_missing_field_cannot_resolve_from_stale_registry(self):
        root = self.checkout()
        shutil.copy(build.ROOT / "registry.ncl", root)
        registry = root / "registry.ncl"
        previous = registry.read_bytes()
        article = root / "infrastructure.ncl"
        article.write_text(article.read_text()
                           .replace("server = {", "machine = {")
                           .replace("concepts.server,", "concepts.machine,")
                           .replace("infrastructure//server", "infrastructure//machine")
                           .replace('key = "server"', 'key = "machine"'))
        cmd = [sys.executable, "build.py"]
        result = subprocess.run(cmd, cwd=root, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing field", result.stderr)
        self.assertIn("architecture.ncl", result.stderr)
        self.assertEqual(registry.read_bytes(), previous)
        other = root / "architecture.ncl"
        other.write_text(other.read_text().replace("infrastructure.server", "infrastructure.machine"))
        subprocess.run(cmd, cwd=root, check=True)
        self.assertEqual(build.nickel(registry.read_text(), root)["concepts"]["infrastructure"]["machine"]["id"],
                         "CONCEPT@TOPIC:infrastructure//machine")
        self.assertIn("infrastructure.md#machine", (root / "architecture.md").read_text())

    def test_standalone_build_and_export(self):
        root = self.checkout()
        (root / "private.ncl").write_text("unpublished notes")
        (root / "assets").mkdir()
        (root / "assets/example.png").write_bytes(b"image")
        (root / "assets/private.txt").write_text("private")
        (root / "notes.md").write_text("private")
        manifest = root / "wiki.ncl"
        manifest.write_text(manifest.read_text().replace("assets = []",
                                                         'assets = ["assets/example.png"]'))
        cmd = [sys.executable, "build.py"]
        subprocess.run(cmd, cwd=root, check=True)
        subprocess.run(cmd + ["--check"], cwd=root, check=True)
        output = root / "student"
        subprocess.run(cmd + ["--export", str(output)], cwd=root, check=True)
        expected = {"README.md", "CONTRIBUTING.md", "devshell.md", "shell.md",
                    "ssh.md", "containers/storage.md", "architecture.md",
                    "infrastructure.md", "python.md", "assets/example.png",
                    "networking.md", "access.md", "testing.md", "database.md",
                    "examples/README.md", "examples/data-loss-after-redeployment.md",
                    "integration.md", "examples/unreachable-forecast.md",
                    "browser.md", "backend.md", "observability.md",
                    "examples/wrong-temperature.md", "quality.md", "examples/wrong-file.md",
                    "requirements.md", "investigation.md", "experiments.md",
                    "repairs.md", "evidence.md", "patches.md",
                    "examples/missing-minutes.md", "examples/second-run.md",
                    "examples/shipping-fee.md",
                    "examples/meal-counts.md", "examples/stale-release.md"}
        self.assertEqual({str(p.relative_to(output)) for p in output.rglob("*")
                          if p.is_file()}, expected)
        for name in expected:
            self.assertEqual((output / name).read_bytes(), (root / name).read_bytes())
        (root / "shell.md").write_text("stale")
        result = subprocess.run(cmd + ["--check"], cwd=root, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b"shell.md", result.stderr)
        self.assertEqual((root / "shell.md").read_text(), "stale")
