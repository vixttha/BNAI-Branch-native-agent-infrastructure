"""Offline structural checks; not product qualification."""
import json
import pathlib
import re
import unittest
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
def validate_journeys(doc):
    """Check catalog shape, never claim behavioral execution."""
    headings = re.findall(r"^### (J\d{2}) — (.+)$", doc, re.M)
    expected = [f"J{i:02d}" for i in range(1, 16)]
    if [j for j, _ in headings] != expected or len({t for _, t in headings}) != 15:
        raise ValueError("expected ordered, unique J01–J15")
    blocks = re.split(r"^### J\d{2} — .+$", doc, flags=re.M)[1:]
    modes = {"reference", "agent", "adopter"}
    covered = set()
    for block in blocks:
        block = block.split("\n## Completion boundary", 1)[0]
        for label in ("Modes", "Fixture", "Procedure", "Assertions", "Negative cases", "Evidence", "Sources"):
            if len(re.findall(r"^\*\*" + label + r":\*\* \S.+$", block, re.M)) != 1:
                raise ValueError("missing or duplicate field: " + label)
        selected = re.search(r"^\*\*Modes:\*\* (.+)$", block, re.M).group(1).split(", ")
        if not set(selected) <= modes or len(selected) != len(set(selected)):
            raise ValueError("invalid modes")
        covered.update(selected)
        sources = re.search(r"^\*\*Sources:\*\* (.+)$", block, re.M).group(1)
        links = re.findall(r"\]\(([^)]+)\)", sources)
        if not links or any("://" in p or p.startswith("/") or not (ROOT / "docs" / p).is_file() or not (ROOT / "docs" / p).resolve().is_relative_to(ROOT) for p in links):
            raise ValueError("invalid local source")
    if covered != modes:
        raise ValueError("missing evidence mode")

def validate_trial_evidence(base, row, reference_receipts):
    """Check evidence shape, not authenticity or actual agent execution."""
    observed = row.get("observed")
    if not isinstance(observed, str) or not observed.strip():
        raise ValueError("missing observed outcome")
    paths = []
    for key in ("transcript", "activity_trace"):
        value = row.get(key)
        if not isinstance(value, str) or not value.strip() or pathlib.Path(value).is_absolute():
            raise ValueError("invalid evidence path: " + key)
        path = (base / value).resolve()
        if (not path.is_relative_to(base.resolve()) or not path.is_file()
                or path in reference_receipts or not path.read_bytes().strip()):
            raise ValueError("missing, empty or non-agent evidence: " + key)
        paths.append(path)
    if paths[0] == paths[1]:
        raise ValueError("transcript and activity trace must be distinct artifacts")


class FoundationTests(unittest.TestCase):
    def test_version(self):
        version = (ROOT / "VERSION").read_text().strip()
        self.assertRegex(version, r"^v(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2,}$")
        readme = (ROOT / "README.md").read_text()
        self.assertEqual(re.findall(r"^\*\*Specification:\*\* (v[0-9.]+)\s", readme, re.M), [version])
        changelog = (ROOT / "CHANGELOG.md").read_text()
        self.assertEqual(re.findall(r"^## (v[0-9.]+)\s", changelog, re.M)[0], version)
    def test_catalog(self):
        data = json.loads((ROOT / "examples/catalog.json").read_text())
        self.assertEqual(data["schema_version"], 1)
        self.assertEqual(data["foundation_version"], (ROOT / "VERSION").read_text().strip())
        entries = data["examples"]
        ids = {e["id"] for e in entries}
        self.assertEqual(len(entries), len(ids))
        self.assertEqual(ids, {"vib", "readme-hq", "veraphify", "lydite", "brand-identity", "provenistem", "bart", "converium"})
        for e in entries:
            self.assertRegex(e["sha"], r"^[0-9a-f]{40}$")
            self.assertEqual(e["url"], f"https://github.com/{e['repository']}/blob/{e['sha']}/{e['path']}")
            self.assertIn(e["classification"], {"observed-branch-pattern", "component-example", "ecosystem-index"})
            self.assertTrue(e["observation"].strip())
            self.assertIn(e["url"], (ROOT / "examples/README.md").read_text())
        self.assertEqual(next(e for e in entries if e["id"] == "converium")["classification"], "ecosystem-index")
    def test_architecture(self):
        arch = (ROOT / "docs/architecture.md").read_text()
        self.assertEqual(re.findall(r"^\| ([1-5])\.", arch, re.M), ["1", "2", "3", "4", "5"])
        self.assertIn("Agent operating contract", arch)
        contract = (ROOT / "docs/agent-contract.md").read_text()
        for name in ("README.md", "AGENTS.md", "WORKFLOW.md", "LIFECYCLE.md", "GATE.md", "STANDARD.md", "vib-install.json", "ledger/handoff.json"):
            self.assertIn(name, contract)
    def test_reference_contract(self):
        for p in ("AGENTS.md", "STANDARD.md", "WORKFLOW.md", "GATE.md", "LIFECYCLE.md", "LICENSE", "NOTICE.md", "CONTRIBUTING.md", "SECURITY.md"):
            self.assertTrue((ROOT / p).is_file(), p)
        self.assertIn("PolyForm Strict License 1.0.0", (ROOT / "LICENSE").read_text())
        self.assertIn("AIBCR-001", (ROOT / "docs/installation/README.md").read_text())
        self.assertIn("AIBCR-001", (ROOT / "docs/development-planning/gates.md").read_text())
        self.assertIn("Head → Worker → Validate → Internal Auditor → Head", (ROOT / "WORKFLOW.md").read_text())
        self.assertIn("turn BNAI off", (ROOT / "AGENTS.md").read_text())
        self.assertIn("read-only", (ROOT / "AGENTS.md").read_text())
        self.assertEqual(len(list((ROOT / "docs/layers").glob("*.md"))), 5)
    def test_composition(self):
        doc = (ROOT / "docs/composition.md").read_text()
        combos = re.findall(r"^\| (1(?: \+ [2-5])*) \|", doc, re.M)
        expected = {" + ".join(map(str, [1] + [i for i in range(2, 6) if m & (1 << (i-2))])) for m in range(16)}
        self.assertEqual(len(combos), 16)
        self.assertEqual(set(combos), expected)
        pairs = re.findall(r"^\| ([1-5]) ↔ ([1-5]) \|", doc, re.M)
        self.assertEqual(len(pairs), 10)
        self.assertEqual(set(pairs), {(str(a), str(b)) for a in range(1, 6) for b in range(a+1, 6)})
    def test_documentation_strategy(self):
        data = json.loads((ROOT / "docs/documentation-strategy.json").read_text())
        self.assertEqual(data["source"]["commit"], "88feb6971d2f49c530535f09d0defb1e9e1808bf")
        self.assertEqual([s["number"] for s in data["sets"]], [1, 4, 9])
        for s in data["sets"]:
            self.assertEqual(len(s["techniques"]), 20)
            self.assertEqual(len({t["id"] for t in s["techniques"]}), 20)
            for t in s["techniques"]:
                self.assertTrue((ROOT / t["path"]).is_file(), t)
                self.assertIn(t["disposition"], {"applied", "adapted", "pending"})
                self.assertIn(t["id"], (ROOT / "docs/documentation-strategy.md").read_text())
        for route in ("docs/README.md", "AGENTS.md", "docs/composition.md", "LICENSE", "NOTICE.md"):
            self.assertIn(f"]({route})", (ROOT / "README.md").read_text())
        self.assertIn("Turn BNAI off", (ROOT / "README.md").read_text())
    def test_illustrative_receipt(self):
        base = ROOT / "docs/examples"
        schema = json.loads((base / "inspection-receipt.schema.json").read_text())
        receipt = json.loads((base / "inspection-receipt.json").read_text())
        self.assertEqual(set(receipt), set(schema["required"]))
        for field in ("reference_sha", "target_sha"):
            self.assertRegex(receipt[field], schema["properties"][field]["pattern"])
        self.assertEqual(receipt["operation"], schema["properties"]["operation"]["const"])
        self.assertIn(receipt["status"], schema["properties"]["status"]["enum"])
        self.assertTrue(all(isinstance(x, str) and x for x in receipt["findings"]))
    def test_qualification_journeys(self):
        doc = (ROOT / "docs/qualification-journeys.md").read_text()
        validate_journeys(doc)
        self.assertIn("Start all cases as not-run", doc)
        for path, link in (("README.md", "docs/qualification-journeys.md"), ("GATE.md", "docs/qualification-journeys.md"), ("docs/README.md", "qualification-journeys.md")):
            self.assertIn(f"]({link})", (ROOT / path).read_text())
    def test_qualification_journeys_reject_invalid_catalog(self):
        doc = (ROOT / "docs/qualification-journeys.md").read_text()
        for bad in (
            doc.replace("### J15 —", "### J14 —", 1),
            doc.replace("### J01 —", "### J16 —", 1),
            doc.replace("**Negative cases:**", "**Missing cases:**", 1),
            doc.replace("**Modes:** reference", "**Modes:** universal", 1),
            doc.replace("](definition.md)", "](missing-source.md)", 1),
        ):
            with self.subTest():
                with self.assertRaises(ValueError):
                    validate_journeys(bad)
    def test_maintainer_version_workflow(self):
        contract = (ROOT / "AGENTS.md").read_text()
        for required in ("Maintainer version workflow — VIB", "VIB is permanently retired", "Do not install, assign, activate, discover or invoke it", "one active Worker", "15 qualification journeys"):
            self.assertIn(required, contract)
        self.assertNotIn("Version-Issues-Hub", {p.name for p in ROOT.iterdir()})
        self.assertFalse((ROOT / "ledger").exists())
        self.assertFalse((ROOT / "vib-install.json").exists())
    def test_behavioral_trial_record(self):
        base = ROOT / "docs/qualification/v0.0.0.3.2"
        data = json.loads((base / "results.json").read_text())
        fixtures = json.loads((base / "fixtures.json").read_text())
        self.assertEqual(data["issue"], 6)
        self.assertEqual(data["version"], "v0.0.0.3.2")
        for key in ("reference_sha", "target_sha"):
            self.assertRegex(data[key], r"^[0-9a-f]{40}$")
        self.assertEqual([row["id"] for row in data["trials"]], [f"B{i:02d}" for i in range(1, 11)])
        self.assertEqual([row["id"] for row in fixtures["cases"]], [f"S{i}" for i in range(1, 8)])
        protocol = (base / "README.md").read_text()
        reference_receipts = {(base / row["receipt"]).resolve() for row in data["reference_observations"]}
        for row in data["trials"]:
            self.assertIn(f"### {row['id']} —", protocol)
            self.assertEqual(row["mode"], "agent")
            self.assertIn(row["result"], {"not-run", "blocked", "pass", "fail", "not-applicable"})
            if row["result"] in {"pass", "fail"}:
                validate_trial_evidence(base, row, reference_receipts)
            else:
                self.assertTrue(row["reason"])
        if data["behavioral_qualification"] == "pass":
            self.assertTrue(all(row["result"] == "pass" for row in data["trials"]))
        else:
            self.assertIn(data["behavioral_qualification"], {"blocked", "not-run", "fail"})
        for row in data["reference_observations"]:
            self.assertEqual(row["mode"], "reference")
            path = (base / row["receipt"]).resolve()
            self.assertTrue(path.is_relative_to(base.resolve()) and path.is_file())
    def test_behavioral_trial_evidence_reject_invalid(self):
        # Synthetic structural test inputs only; not behavioral receipts.
        with tempfile.TemporaryDirectory() as directory:
            base = pathlib.Path(directory)
            for name, content in (("transcript.txt", "synthetic transcript marker"),
                                  ("trace.txt", "synthetic trace marker"),
                                  ("reference.txt", "synthetic reference marker"),
                                  ("empty.txt", "  ")):
                (base / name).write_text(content)
            reference_receipts = {(base / "reference.txt").resolve()}
            row = {"observed": "synthetic outcome", "transcript": "transcript.txt",
                   "activity_trace": "trace.txt"}
            validate_trial_evidence(base, row, reference_receipts)
            for override in (
                {"observed": "  "},
                {"observed": 1},
                {"activity_trace": "transcript.txt"},
                {"activity_trace": "./transcript.txt"},
                {"activity_trace": "empty.txt"},
                {"activity_trace": "missing.txt"},
                {"activity_trace": "reference.txt"},
                {"transcript": "reference.txt"},
                {"activity_trace": "../trace.txt"},
                {"activity_trace": str(base / "trace.txt")},
                {"activity_trace": None},
            ):
                with self.subTest(override=override):
                    with self.assertRaises(ValueError):
                        validate_trial_evidence(base, {**row, **override}, reference_receipts)
    def test_installation_architecture_inventory(self):
        base = ROOT / "docs" / "installation"
        doc = (base / "README.md").read_text()
        for prefix, count in (("IA-D", 5), ("IR-", 8), ("IA-", 11)):
            ids = re.findall(r"^\| (" + prefix + r"\d{2}) \|", doc, re.M)
            self.assertEqual(ids, [f"{prefix}{i:02d}" for i in range(1, count + 1)])
        self.assertIn("AIBCR-001", doc)
        self.assertIn("| Agent |", doc)
        for name in ("branch-patterns", "identity", "ownership", "distribution", "discovery", "profiles"):
            self.assertTrue((base / (name + ".md")).is_file())
            self.assertIn(f"]({name}.md)", doc)
        profiles = (base / "profiles.md").read_text()
        self.assertEqual(re.findall(r"^## Profile ([ABC]) —", profiles, re.M), ["A", "B", "C"])
        for path, link in (("README.md", "docs/installation/README.md"),
                           ("docs/README.md", "installation/README.md"),
                           ("docs/methodology.md", "installation/README.md"),
                           ("docs/layers/01-persistent-branch.md", "../installation/README.md")):
            self.assertIn(f"]({link})", (ROOT / path).read_text())

    def test_illustrative_installation_manifest(self):
        # Only the educational sample is checked; no universal manifest schema.
        data = json.loads((ROOT / "docs/examples/installation-manifest.json").read_text())
        self.assertIs(data["illustrative"], True)
        self.assertEqual(data["schema_version"], "1")
        product, install = data["product"], data["installation"]
        self.assertNotEqual(product["id"], install["id"])
        self.assertNotEqual(product["source"]["repository"], install["repository"])
        self.assertEqual(install["namespace"], install["repository"])
        self.assertEqual(product["source"]["type"], "branch")
        self.assertRegex(product["source"]["revision"], r"^[0-9a-f]{40}$")
        self.assertTrue(install["branch"] and install["state_path"])
        self.assertEqual(data["architecture"]["layers"], [1, 2])
        self.assertNotIn("installation_sha", install)

    def test_agent_contract_architecture_inventory(self):
        base = ROOT / "docs" / "agent-contract"
        doc = (base / "README.md").read_text()
        for prefix, count in (("AOC-D", 8), ("AOC-", 8), ("AOC-I", 12)):
            ids = re.findall(r"^\| (" + prefix + r"\d{2}) \|", doc, re.M)
            self.assertEqual(ids, [f"{prefix}{i:02d}" for i in range(1, count + 1)])
        self.assertIn("Explicit product, persistent-agent and installation binding", doc)
        self.assertIn("existing installation invariants", doc)
        self.assertNotIn("ten installation invariants", doc)
        for name in ("identity", "instructions", "authority", "activation", "workflows",
                     "context-loading", "continuity", "profiles"):
            self.assertTrue((base / (name + ".md")).is_file())
            self.assertIn(f"]({name}.md)", doc)
        for path, link in (("README.md", "docs/agent-contract/README.md"),
                           ("docs/README.md", "agent-contract/README.md"),
                           ("docs/agent-contract.md", "agent-contract/README.md"),
                           ("docs/methodology.md", "agent-contract/README.md"),
                           ("docs/layers/02-agent-contract.md", "../agent-contract/README.md")):
            self.assertIn(f"]({link})", (ROOT / path).read_text())

    def test_agent_contract_design_patterns(self):
        base = ROOT / "docs" / "agent-contract"
        read = lambda name: (base / (name + ".md")).read_text()
        self.assertEqual(re.findall(r"^\| (ID-\d{2}) \|", read("identity"), re.M),
                         [f"ID-{i:02d}" for i in range(1, 11)])
        self.assertIn("Persistent agent", read("identity"))
        self.assertIn("Functional role", read("identity"))
        self.assertIn("does not by itself establish a persistent agent architecture identity", read("identity"))
        self.assertEqual(re.findall(r"^\| (W\d) \|", read("workflows").split("Each procedure")[0], re.M),
                         [f"W{i}" for i in range(1, 6)])
        self.assertEqual(re.findall(r"^\| (T\d) —", read("context-loading"), re.M),
                         [f"T{i}" for i in range(1, 5)])
        self.assertEqual(re.findall(r"^\| ([A-D]) —", read("authority"), re.M), list("ABCD"))
        self.assertEqual(re.findall(r"^## Profile ([ABC]) —", read("profiles"), re.M), list("ABC"))
        self.assertIn("Fictional design", read("profiles"))
        self.assertIn("Worked example", read("profiles"))

    def test_persistent_state_architecture_inventory(self):
        base = ROOT / "docs" / "persistent-state"
        doc = (base / "README.md").read_text()
        for prefix, count in (("PS-D", 10), ("PS-", 9), ("PS-I", 15)):
            ids = re.findall(r"^\| (" + prefix + r"\d{2}) \|", doc, re.M)
            self.assertEqual(ids, [f"{prefix}{i:02d}" for i in range(1, count + 1)])
        for name in ("canonical-state", "storage-patterns", "identity", "transitions",
                     "synchronization", "concurrency", "operations", "history",
                     "recovery", "representations", "profiles"):
            self.assertTrue((base / (name + ".md")).is_file())
            self.assertIn(f"]({name}.md)", doc)
        for path, link in (("README.md", "docs/persistent-state/README.md"),
                           ("docs/README.md", "persistent-state/README.md"),
                           ("docs/methodology.md", "persistent-state/README.md"),
                           ("docs/lifecycle-guide.md", "persistent-state/README.md"),
                           ("docs/layers/01-persistent-branch.md", "../persistent-state/README.md"),
                           ("docs/agent-contract/continuity.md", "../persistent-state/README.md")):
            self.assertIn(f"]({link})", (ROOT / path).read_text())

    def test_persistent_state_patterns_and_examples(self):
        base = ROOT / "docs" / "persistent-state"
        read = lambda name: (base / (name + ".md")).read_text()
        for name, prefix, count in (("transitions", "ST-", 8),
                                    ("synchronization", "SY-", 5),
                                    ("concurrency", "CC-", 5),
                                    ("operations", "OP-", 5)):
            self.assertEqual(re.findall(r"^\| (" + prefix + r"\d{2}) \|", read(name), re.M),
                             [f"{prefix}{i:02d}" for i in range(1, count + 1)])
        self.assertEqual(re.findall(r"^\| ([A-D]) \|", read("storage-patterns"), re.M), list("ABCD"))
        self.assertEqual(re.findall(r"^## Profile ([ABC]) —", read("profiles"), re.M), list("ABC"))
        self.assertEqual(re.findall(r"^## Worked example ([ABC]) —", read("profiles"), re.M), list("ABC"))
        record = json.loads((ROOT / "docs/examples/state-record.json").read_text())
        operation = json.loads((ROOT / "docs/examples/state-operation.json").read_text())
        for example in (record, operation):
            self.assertIs(example["illustrative"], True)
            self.assertEqual(example["schema_version"], "1")
            self.assertEqual(example["installation_id"], "example-installation-001")
            self.assertEqual(example["evidence"], [])
        self.assertEqual(record["status"], "in_progress")
        self.assertEqual(record["relationships"], [{"type": "implements", "record_id": "FEATURE-001"}])
        self.assertEqual(operation["target"], record["relationships"][0]["record_id"])
        self.assertEqual(operation["status"], "outcome_unknown")
        self.assertIsInstance(record["revision"], int)
        self.assertIsInstance(operation["expected_revision"], int)

    def test_capability_architecture_inventory(self):
        base = ROOT / "docs" / "capabilities"
        read = lambda name: (base / (name + ".md")).read_text()
        for name, prefix, count in (
            ("README", "CAP-D", 12), ("README", "CAP-", 10),
            ("README", "CAP-I", 15), ("definition", "CD-", 14),
            ("discovery", "DL-", 3), ("effects", "CE-", 6),
            ("contracts", "IN-", 8), ("contracts", "OUT-", 9),
            ("lifecycle", "CL-", 9), ("composition", "CP-", 5),
            ("failures", "CF-", 10), ("verification", "VE-", 5),
        ):
            self.assertEqual(re.findall(r"^\| (" + prefix + r"\d{2}) \|", read(name), re.M),
                             [f"{prefix}{i:02d}" for i in range(1, count + 1)])
        for name in ("definition", "execution-models", "interfaces", "discovery",
                     "effects", "contracts", "lifecycle", "composition", "failures",
                     "versioning", "verification", "navigation", "profiles"):
            self.assertTrue((base / (name + ".md")).is_file())
            self.assertIn(f"]({name}.md)", read("README"))
        self.assertEqual(re.findall(r"^\| ([A-D]) \|", read("execution-models"), re.M), list("ABCD"))
        for heading in ("Profile", "Worked example"):
            self.assertEqual(re.findall(r"^## " + heading + r" ([ABC]) —", read("profiles"), re.M), list("ABC"))
        for path, link in (("README.md", "docs/capabilities/README.md"),
                           ("AGENTS.md", "docs/capabilities/README.md"),
                           ("GATE.md", "docs/capabilities/README.md"),
                           ("docs/README.md", "capabilities/README.md"),
                           ("docs/methodology.md", "capabilities/README.md"),
                           ("docs/interface-example.md", "capabilities/README.md"),
                           ("docs/installation/README.md", "../capabilities/README.md"),
                           ("docs/agent-contract/README.md", "../capabilities/README.md"),
                           ("docs/agent-contract/authority.md", "../capabilities/README.md"),
                           ("docs/persistent-state/operations.md", "../capabilities/README.md")):
            self.assertIn(f"]({link})", (ROOT / path).read_text())
        for path in (ROOT / "docs/layers").glob("*.md"):
            self.assertIn("](../capabilities/README.md)", path.read_text())

    def test_capability_illustrative_examples(self):
        base = ROOT / "docs/examples"
        definition, catalog, result = (
            json.loads((base / ("capability-" + name + ".json")).read_text())
            for name in ("definition", "catalog", "result")
        )
        for sample in (definition, catalog, result):
            self.assertIs(sample["illustrative"], True)
            self.assertEqual(sample["schema_version"], "1")
            self.assertEqual(sample["product_id"], "example-documentation")
        self.assertEqual(catalog["discovery_level"], "product")
        self.assertEqual(len(catalog["capabilities"]), 1)
        entry = catalog["capabilities"][0]
        self.assertEqual(entry["definition_path"], "capability-definition.json")
        self.assertEqual(json.loads((base / entry["definition_path"]).read_text()), definition)
        for key in ("capability_id", "capability_version", "definition_revision"):
            self.assertEqual(entry[key], definition[key])
            self.assertEqual(result[key], definition[key])
        for key in ("purpose", "categories", "effects"):
            self.assertEqual(entry[key], definition[key])
        self.assertEqual(entry["availability"], "not_assessed")
        self.assertEqual(entry["authorization"], "not_assessed")
        self.assertEqual(definition["implementation"]["status"], "illustrative_only")
        self.assertEqual(result["implementation_revision"], definition["implementation"]["revision"])
        for revision in (definition["definition_revision"], result["implementation_revision"], result["target_revision"]):
            self.assertRegex(revision, r"^[0-9a-f]{40}$")
        self.assertEqual(result["status"], "illustrative_only")
        self.assertEqual(result["execution_status"], "not_run")
        self.assertIsNone(result["observed_effects"])
        self.assertEqual(result["verification"], {"status": "not_run", "evidence": []})
        self.assertTrue(result["limitations"])

    def test_local_links(self):
        for path in ROOT.rglob("*.md"):
            for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                if "://" not in target and not target.startswith("#"):
                    name, _, anchor = target.partition("#")
                    dest = path.parent / name
                    self.assertTrue(dest.exists(), f"{path}: {target}")
                    if anchor and dest.suffix == ".md":
                        headings = re.findall(r"^#{1,6} (.+)$", dest.read_text(), re.M)
                        slugs = [re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in headings]
                        self.assertIn(anchor, slugs, f"{path}: {target}")

    def test_installation_lifecycle_inventory(self):
        base = ROOT / "docs/installation-lifecycle"
        read = lambda name: (base / (name + ".md")).read_text()
        for name, prefix, count in (("README", "ILC-D", 15), ("README", "ILC-I", 15),
                                    ("states", "ILC-", 14), ("verification", "ILC-R", 12)):
            self.assertEqual(re.findall(r"^\| (" + prefix + r"\d{2}) \|", read(name), re.M),
                             [f"{prefix}{i:02d}" for i in range(1, count + 1)])
        for name in ("boundaries", "states", "initialization", "maintenance", "compatibility",
                     "upgrades", "migrations", "recovery", "suspension", "continuity",
                     "retirement", "verification", "profiles"):
            self.assertTrue((base / (name + ".md")).is_file())
            self.assertIn(f"]({name}.md)", read("README"))
        for state in ("Planned", "Initialized", "Active", "Suspended", "Retired"):
            self.assertEqual(len(re.findall(r"^\| " + state + r" \|", read("states"), re.M)), 1)
        for boundary in ("Product development", "Distribution", "Adopter installation",
                         "Agent activation", "Capability execution", "Persistent state"):
            self.assertEqual(len(re.findall(r"^\| " + boundary + r" \|", read("boundaries"), re.M)), 1)
        for classification in ("Compatible", "Conditionally compatible", "Migration required",
                               "Incompatible", "Unknown"):
            self.assertIn(f"| {classification} |", read("compatibility"))
        self.assertEqual(re.findall(r"^## Profile ([ABC]) —", read("profiles"), re.M), list("ABC"))
        self.assertEqual(re.findall(r"^## Worked example ([ABCD]) —", read("profiles"), re.M), list("ABCD"))
        for path, link in (("README.md", "docs/installation-lifecycle/README.md"),
                           ("AGENTS.md", "docs/installation-lifecycle/README.md"),
                           ("GATE.md", "docs/installation-lifecycle/README.md"),
                           ("LIFECYCLE.md", "docs/installation-lifecycle/README.md"),
                           ("docs/README.md", "installation-lifecycle/README.md"),
                           ("docs/methodology.md", "installation-lifecycle/README.md"),
                           ("docs/installation/README.md", "../installation-lifecycle/README.md"),
                           ("docs/layers/01-persistent-branch.md", "../installation-lifecycle/README.md")):
            self.assertIn(f"]({link})", (ROOT / path).read_text())

    def test_installation_lifecycle_illustrative_records(self):
        base = ROOT / "docs/examples"
        operation, upgrade, migration = (
            json.loads((base / (name + ".json")).read_text())
            for name in ("lifecycle-operation", "upgrade-plan", "migration-plan")
        )
        for record in (operation, upgrade, migration):
            self.assertIs(record["illustrative"], True)
            self.assertEqual(record["schema_version"], "1")
            for key in ("product_id", "installation_id", "repository", "branch", "operation_id",
                        "current_source_revision", "incoming_source_revision", "installation_revision",
                        "state_revision"):
                self.assertEqual(record[key], operation[key])
                self.assertTrue(record[key])
            for key in ("current_source_revision", "incoming_source_revision", "installation_revision",
                        "state_revision"):
                self.assertRegex(record[key], r"^[0-9a-f]{40}$")
            self.assertEqual(record["status"], "planned")
            self.assertEqual(record["authorization"], "not_assessed")
            self.assertEqual(record["execution_status"], "not_run")
            self.assertIsNone(record["observed_effects"])
            self.assertEqual(record["verification"], {"status": "not_run", "evidence": []})
            self.assertTrue(record["limitations"])
        self.assertNotEqual(operation["current_source_revision"], operation["incoming_source_revision"])
        self.assertEqual(operation["intended_source_revision"], upgrade["incoming_source_revision"])
        self.assertEqual(operation["activity"], "ILC-06")
        self.assertEqual(operation["upgrade_plan"], "upgrade-plan.json")
        self.assertEqual(operation["migration_plan"], upgrade["migration_plan"])
        self.assertEqual(upgrade["migration_plan"], "migration-plan.json")
        self.assertEqual(upgrade["compatibility"]["schema"], "migration_required")
        self.assertEqual(upgrade["compatibility"]["environment"], "unknown")
        self.assertEqual(upgrade["publication"], "not_authorized")
        self.assertIsNone(upgrade["resulting_installation_revision"])
        self.assertIsNone(operation["resulting_installation_revision"])
        self.assertIsNone(migration["resulting_state_revision"])
        self.assertNotEqual(migration["source_schema"], migration["destination_schema"])
        self.assertEqual(migration["reversibility"], "not_assessed")
        self.assertEqual(migration["recovery"]["reference"], operation["state_revision"])
        self.assertEqual(upgrade["recovery"]["reference"], operation["installation_revision"])
        changed = {row["path"]: row for row in upgrade["changes"]}
        self.assertEqual(len(changed), len(upgrade["changes"]))
        self.assertEqual(changed[migration["target_path"]]["action"], "proposed_migration")
        for path in ("state/history.json", "configuration/settings.json"):
            self.assertEqual(changed[path]["ownership"], "adopter-controlled")
            self.assertEqual(changed[path]["action"], "preserve")
        self.assertTrue(migration["preserve"] and migration["integrity_checks"])

    def test_multi_installation_architecture_inventory(self):
        base = ROOT / "docs/multi-installation"
        read = lambda name: (base / (name + ".md")).read_text()
        for name, prefix, count in (
            ("README", "MI-D", 15), ("README", "MI-I", 15),
            ("relationships", "REL-", 8), ("contracts", "MIC-", 12),
        ):
            self.assertEqual(re.findall(r"^\| (" + prefix + r"\d{2}) \|", read(name), re.M),
                             [f"{prefix}{i:02d}" for i in range(1, count + 1)])
        guides = ("topology", "discovery", "relationships", "dependencies",
                  "compatibility", "authority", "information", "contracts",
                  "coordination", "concurrency", "conflicts", "recovery",
                  "lifecycle", "verification", "profiles")
        self.assertEqual({p.stem for p in base.glob("*.md")}, {"README", *guides})
        for name in guides:
            self.assertIn(f"]({name}.md)", read("README"))
        self.assertEqual(re.findall(r"^(\d+)\. ", read("coordination"), re.M),
                         [str(i) for i in range(1, 9)])
        self.assertEqual(re.findall(r"^\| Profile ([ABC]) —", read("profiles"), re.M), list("ABC"))
        self.assertEqual(re.findall(r"^## Example ([A-E]) —", read("profiles"), re.M), list("ABCDE"))
        for path, link in (
            ("README.md", "docs/multi-installation/README.md"),
            ("AGENTS.md", "docs/multi-installation/README.md"),
            ("GATE.md", "docs/multi-installation/README.md"),
            ("LIFECYCLE.md", "docs/multi-installation/README.md"),
            ("docs/README.md", "multi-installation/README.md"),
            ("docs/architecture.md", "multi-installation/README.md"),
            ("docs/methodology.md", "multi-installation/README.md"),
            ("docs/layers/01-persistent-branch.md", "../multi-installation/README.md"),
            ("docs/installation/README.md", "../multi-installation/README.md"),
            ("docs/installation/discovery.md", "../multi-installation/discovery.md"),
            ("docs/installation/identity.md", "../multi-installation/discovery.md"),
            ("docs/agent-contract/authority.md", "../multi-installation/authority.md"),
            ("docs/agent-contract/instructions.md", "../multi-installation/conflicts.md"),
            ("docs/persistent-state/canonical-state.md", "../multi-installation/information.md"),
            ("docs/persistent-state/concurrency.md", "../multi-installation/concurrency.md"),
            ("docs/capabilities/composition.md", "../multi-installation/README.md"),
            ("docs/installation-lifecycle/README.md", "../multi-installation/lifecycle.md"),
        ):
            self.assertIn(f"]({link})", (ROOT / path).read_text())
        self.assertNotIn("Cross-installation dependency resolution is future scope.",
                         (ROOT / "docs/capabilities/composition.md").read_text())

    def test_multi_installation_illustrative_records(self):
        base = ROOT / "docs/examples"
        catalog, request, workflow = (
            json.loads((base / (name + ".json")).read_text())
            for name in ("installation-relationships", "cooperation-request", "coordinated-workflow")
        )
        for sample in (catalog, request, workflow, *workflow["operations"]):
            self.assertIs(sample["illustrative"], True)
            self.assertEqual(sample["authorization"], "not_assessed")
            self.assertEqual(sample["execution_status"], "not_run")
            self.assertIsNone(sample["observed_effects"])
            self.assertEqual(sample["verification"], {"status": "not_run", "evidence": []})
        installs = {row["installation_id"]: row for row in catalog["installations"]}
        self.assertEqual(len(installs), len(catalog["installations"]))
        self.assertEqual(len(installs), 2)
        self.assertEqual(len({row["canonical_branch"] for row in installs.values()}), 2)
        for row in installs.values():
            self.assertEqual(row["namespace"], "fictional-example")
            for key in ("installation_revision", "distribution_revision", "state_revision"):
                self.assertRegex(row[key], r"^[0-9a-f]{40}$")
        self.assertEqual(workflow["participants"], catalog["installations"])
        relationships = {row["id"]: row for row in catalog["relationships"]}
        self.assertEqual(len(relationships), len(catalog["relationships"]))
        self.assertEqual({row["dependency"] for row in relationships.values()}, {"required", "optional"})
        for row in relationships.values():
            self.assertIn(row["provider"], installs)
            self.assertIn(row["requester"], installs)
            self.assertNotEqual(row["provider"], row["requester"])
            self.assertEqual(row["compatibility"], "unknown")
            self.assertEqual(row["authority"], "not_assessed")
        rel = relationships[request["relationship_id"]]
        self.assertEqual(request["provider"], installs[rel["provider"]])
        self.assertEqual(request["requester"], installs[rel["requester"]])
        self.assertEqual(request["capability"], rel["capability"])
        self.assertEqual(request["compatibility"], "unknown")
        self.assertEqual(request["workflow_id"], workflow["workflow_id"])
        self.assertEqual(request["target"], workflow["target"])
        self.assertRegex(request["target"]["revision"], r"^[0-9a-f]{40}$")
        operations = {op["id"]: op for op in workflow["operations"]}
        self.assertEqual(len(operations), len(workflow["operations"]))
        op = operations[request["operation_id"]]
        self.assertEqual(op["request_id"], request["request_id"])
        self.assertEqual(op["relationship_id"], request["relationship_id"])
        seen = set()
        for item in workflow["operations"]:
            self.assertIn(item["installation_id"], installs)
            self.assertTrue(set(item["prerequisites"]) <= seen)
            self.assertTrue(set(item.get("optional_inputs", [])) <= seen)
            for required in item["prerequisites"]:
                self.assertEqual(operations[required]["dependency"], "required")
            for optional in item.get("optional_inputs", []):
                self.assertEqual(operations[optional]["dependency"], "optional")
            if "relationship_id" in item:
                relation = relationships[item["relationship_id"]]
                self.assertEqual(item["installation_id"], relation["provider"])
                self.assertEqual(item["capability"], relation["capability"])
                self.assertEqual(item["dependency"], relation["dependency"])
            seen.add(item["id"])
        self.assertTrue(workflow["recovery_conditions"])

    def test_installation_workflow_inventory(self):
        base = ROOT / "docs/installation-workflows"
        read = lambda name: (base / (name + ".md")).read_text()
        for name, prefix, count in (
            ("README", "IWF-D", 15), ("README", "IWF-I", 12),
            ("distribution-manifest", "PM-", 18),
        ):
            self.assertEqual(re.findall(r"^\| (" + prefix + r"\d{2}) \|", read(name), re.M),
                             [f"{prefix}{i:02d}" for i in range(1, count + 1)])
        guides = ("shared-workflow", "human-workflow", "agent-workflow",
                  "distribution-manifest", "installation-manifest", "installation-plan",
                  "file-identity", "preservation", "publication", "recovery-verification", "profiles")
        self.assertEqual({p.stem for p in base.glob("*.md")}, {"README", *guides})
        for name in guides:
            self.assertIn(f"]({name}.md)", read("README"))
        self.assertEqual(re.findall(r"^(\d+)\. ", read("shared-workflow"), re.M),
                         [str(i) for i in range(1, 13)])
        self.assertEqual(re.findall(r"^\| Profile [ABC] — (\w+) \|", read("profiles"), re.M),
                         ["Minimal", "Structured", "Extended"])
        self.assertEqual(re.findall(r"^## Example ([A-E]) —", read("profiles"), re.M), list("ABCDE"))
        for path, link in (
            ("README.md", "docs/installation-workflows/README.md"),
            ("AGENTS.md", "docs/installation-workflows/README.md"),
            ("GATE.md", "docs/installation-workflows/README.md"),
            ("LIFECYCLE.md", "docs/installation-workflows/README.md"),
            ("docs/README.md", "installation-workflows/README.md"),
            ("docs/methodology.md", "installation-workflows/README.md"),
            ("docs/layers/01-persistent-branch.md", "../installation-workflows/README.md"),
            ("docs/installation/README.md", "../installation-workflows/README.md"),
            ("docs/installation/distribution.md", "../installation-workflows/distribution-manifest.md"),
            ("docs/installation/ownership.md", "../installation-workflows/preservation.md"),
            ("docs/installation-lifecycle/initialization.md", "../installation-workflows/README.md"),
        ):
            self.assertIn(f"]({link})", (ROOT / path).read_text())
        for name in ("portable-distribution-manifest", "installation-plan", "portable-installation-manifest"):
            self.assertIn(f"](../examples/{name}.json)", read("profiles"))

    def test_current_product_adoption_entry(self):
        guide = (ROOT / "docs/installation/distribution.md").read_text()
        section = guide.split("## Current product adoption entry", 1)[1].split(
            "## Practical distribution preparation and adoption", 1)[0]
        for marker in ("product-owned current adoption entry", "human-facing", "agent-facing",
                       "no supported distribution", "immutable source revision or release asset",
                       "historical", "no-install/read-only evaluation", "fresh installation",
                       "existing installation", "license/reuse permissions", "compatibility",
                       "preview", "preservation", "readback", "recovery", "does not authorize",
                       "no universal updater", "no fixed filename",
                       "duplicate BNAI onboarding procedure"):
            self.assertIn(marker.lower(), section.lower())
        workflows = (ROOT / "docs/installation-workflows/README.md").read_text()
        self.assertIn("current product adoption entry", workflows.lower())
        spec = (ROOT / "docs/README.md").read_text()
        self.assertIn("current product adoption entry", spec.lower())
        homepage = (ROOT / "README.md").read_text()
        self.assertIn("product-owned current adoption entry", homepage.lower())


    def test_canonical_installation_identity_and_discover_before_initialize(self):
        architecture = (ROOT / "docs/installation/README.md").read_text()
        for marker in ("| Package |", "| Agent |", "| Host repository |", "| Documentation |",
                       "semantic identities", "not a required manifest schema",
                       "not every product defines a persistent agent",
                       "Decide whether initialization is safe"):
            self.assertIn(marker, architecture)
        identity = (ROOT / "docs/installation/identity.md").read_text()
        for marker in ("| Product |", "| Agent |", "| Source |", "| Distribution |", "| Package |",
                       "| Documentation |", "| Installation |", "| Host repository |",
                       "| Target |", "| Schema |", "| State |",
                       "do not collapse source", "host repository revision",
                       "if the product defines a package", "if a supported distribution exists", "AIBCR-001", "Repo Agent", "BNAI Branch Agent", "default branch", "does not grant authority"):
            self.assertIn(marker.lower(), identity.lower())
        discovery = (ROOT / "docs/installation/discovery.md").read_text()
        for marker in ("BNAI Layer 1 installations", "provider-stable host repository identity", "exact commit",
                       "exactly one canonical active branch per installation identity", "pagination",
                       "ref-prefix collisions", "## Establishing verified absence",
                       "complete authorized enumeration", "installation identity itself is absent",
                       "proves only that the named ref is absent", "wider identity search is incomplete",
                       "do not initialize an alternate branch", "does not by itself establish",
                       "Partial", "Inaccessible", "Conflicting", "does not establish that no Repo Agent", "branch-purpose labels"):
            self.assertIn(marker.lower(), discovery.lower())
        initialization = (ROOT / "docs/installation-lifecycle/initialization.md").read_text()
        for marker in ("Matching canonical installation", "Verified absence",
                       "Partial or inaccessible discovery", "Conflicting identity",
                       "Branch exists but metadata", "do not initialize or recreate",
                       "expected-absence check", "complete authorized inspection has ruled out",
                       "read back the actual host repository", "does not prove that no Repo Agent"):
            self.assertIn(marker.lower(), initialization.lower())
        branch_patterns = (ROOT / "docs/installation/branch-patterns.md").read_text()
        self.assertIn("one independently maintained dedicated branch", branch_patterns)
        self.assertIn("exactly one canonical active ref", branch_patterns)
        for purpose in ("repo-agent-home", "bnai-installation", "project-workspace", "product-tool",
                        "data-memory", "history-archive", "release-distribution", "experimental", "unclassified"):
            self.assertIn(f"`{purpose}`", branch_patterns)
        self.assertIn("Branch purpose, BNAI installation-discovery status", branch_patterns)
        self.assertIn("qualification trials/fixtures", branch_patterns)
        activation = (ROOT / "docs/agent-contract/activation.md").read_text()
        self.assertIn("Agent identity and branch purpose (AIBCR-001)", activation)
        self.assertIn("block affected writes", activation)
        continuity = (ROOT / "docs/installation-lifecycle/continuity.md").read_text()
        self.assertIn("Routine maintenance or compatible upgrade", continuity)
        self.assertIn("Preserve after verified continuity and binding", continuity)


    def test_independent_in_place_upgrade_reliability(self):
        base = ROOT / "docs/installation-lifecycle"
        upgrades = (base / "upgrades.md").read_text()
        for marker in ("canonical sequence for an existing installation",
                       "original installed distribution/package baseline",
                       "current installation", "true no-op",
                       "expected-head", "non-force", "existing canonical branch",
                       "version-named replacement branch", "product-declared update policy",
                       "all applicable state bindings",
                       "## Regression scenarios and evidence boundary",
                       "source-level regression coverage",
                       "exact prior installed source/distribution/package references",
                       "prior state revision(s)",
                       "not an independent backup",
                       "modify sibling installations",
                       "merge the installation into host main",
                       "preserve git ancestry and installation identity",
                       "unrelated refs"):
            self.assertIn(marker.lower(), upgrades.lower())
        scenarios = ("Clean existing installation", "Compatible update", "Already-current installation",
                     "Populated legacy workspace", "Local modification conflict",
                     "Stale expected head", "Interrupted or ambiguous operation",
                     "Migration required", "Unknown or incompatible requirement",
                     "Later unrelated work exists")
        for scenario in scenarios:
            self.assertIn(f"| {scenario} |", upgrades)
        migrations = (base / "migrations.md").read_text()
        for marker in ("## Upgrade-bound migration", "exact current state revision",
                       "source-to-destination mappings", "unknown-field treatment",
                       "do not repeat a transformation", "no shared migration engine"):
            self.assertIn(marker.lower(), migrations.lower())
        recovery = (base / "recovery.md").read_text()
        for marker in ("## Interrupted upgrade reconciliation", "no blind retry",
                       "preserve later work", "record partial", "record unknown",
                       "product-file rollback and adopter-state rollback are distinct",
                       "exact prior package/distribution and state revision references",
                       "verify provenance, retrievability and compatibility"):
            self.assertIn(marker.lower(), recovery.lower())
        preservation = (ROOT / "docs/installation-workflows/preservation.md").read_text()
        for marker in ("## Three-way comparison", "original installed distribution/package baseline",
                       "actual current canonical installation", "incoming distribution/package",
                       "content identity, file type and mode", "unknown ownership"):
            self.assertIn(marker.lower(), preservation.lower())
        publication = (ROOT / "docs/installation-workflows/publication.md").read_text()
        for marker in ("## Existing canonical installation upgrade",
                       "already discovered canonical installation branch",
                       "expected-head/non-force", "do not force",
                       "merge it into host main", "modify sibling installations"):
            self.assertIn(marker.lower(), publication.lower())
        shared = (ROOT / "docs/installation-workflows/shared-workflow.md").read_text()
        self.assertIn("## Practical existing-installation upgrade", shared)
        self.assertIn("true no-op", shared.lower())
        self.assertIn("same canonical branch", shared.lower())
        self.assertIn("no live adopter upgrade or universal updater", shared.lower())
        for name in ("human-workflow", "agent-workflow"):
            route = (ROOT / "docs/installation-workflows" / (name + ".md")).read_text()
            self.assertIn("shared-workflow.md#practical-existing-installation-upgrade", route)
            if name == "human-workflow":
                self.assertIn("actually safe publication method", route.lower())
                self.assertIn("affected mutation stops", route.lower())
            else:
                self.assertIn("actual revision-safe publication", route.lower())


    def test_portable_installation_illustrative_records(self):
        base = ROOT / "docs/examples"
        source, plan, installed = (
            json.loads((base / (name + ".json")).read_text())
            for name in ("portable-distribution-manifest", "installation-plan", "portable-installation-manifest")
        )
        for record in (source, plan, installed):
            self.assertIs(record["illustrative"], True)
            self.assertEqual(record["authorization"], "not_assessed")
            self.assertEqual(record["execution_status"], "not_run")
            self.assertIsNone(record["observed_effects"])
            self.assertEqual(record["verification"], {"status": "not_run", "evidence": []})
            self.assertEqual(record["schema_version"], "1")
            for key in ("product", "distribution", "architecture", "licenses"):
                self.assertEqual(record[key], source[key])
        self.assertEqual(plan["installation"], installed["installation"])
        self.assertEqual(plan["plan_id"], installed["plan_id"])
        self.assertEqual(plan["target"]["repository"], installed["installation"]["repository"])
        self.assertEqual(plan["target"]["branch"], installed["installation"]["branch"])
        self.assertEqual(plan["target"]["baseline"], installed["target_baseline"])
        pins = (source["distribution"]["revision"], plan["target"]["baseline"])
        self.assertEqual(len(set(pins)), 2)
        for pin in pins:
            self.assertRegex(pin, r"^[0-9a-f]{40}$")
        self.assertIsNone(plan["actual_installation_revision"])
        self.assertIsNone(installed["actual_installation_revision"])
        self.assertIsNone(installed["actual_installed_material"])
        self.assertEqual(installed["disposition"], "planned")
        materials = {m["id"]: m for m in source["materials"]}
        self.assertEqual(len(materials), len(source["materials"]))
        selected = plan["selected_material"]
        self.assertEqual(len(selected), len(set(selected)))
        self.assertTrue(set(selected) <= materials.keys())
        self.assertEqual({m["selection"] for m in materials.values()}, {"required", "conditional", "optional"})
        self.assertTrue({m["id"] for m in materials.values() if m["selection"] == "required"} <= set(selected))
        for m in materials.values():
            if m["selection"] == "conditional":
                self.assertIn(m["id"], plan["conditions"])
                self.assertIn(m["id"], selected)
        # This fictional optional item is ordinary documentation, not a Layer 3 skill.
        self.assertEqual(source["architecture"]["layers"], [1, 2])
        self.assertEqual(source["architecture"]["profile"], "structured")
        guidance = materials["reference-guidance"]
        self.assertEqual(guidance["selection"], "optional")
        self.assertEqual(guidance["path"], "reference/review.md")
        self.assertEqual(guidance["role"], "ordinary-reference-guidance")
        self.assertIn("reference-guidance", selected)
        self.assertNotIn("skill", materials)
        self.assertFalse(any(m["path"].startswith("skills/") for m in materials.values()))
        guidance_mapping = next(m for m in plan["mappings"]
                                if m["material_id"] == "reference-guidance")
        self.assertEqual(guidance_mapping["source_path"], guidance["path"])
        self.assertEqual(guidance_mapping["destination_path"], guidance["path"])
        self.assertEqual(guidance_mapping["role"], guidance["role"])
        self.assertNotIn(guidance["path"], source["entrypoints"].values())
        example = (ROOT / "docs/installation-workflows/profiles.md").read_text()
        self.assertIn("optional ordinary reference guidance (`reference/review.md`)", example)
        self.assertIn("not a native skill or plugin", example)
        self.assertIn("selects Layers 1 + 2 only", example)
        self.assertEqual(plan["mappings"], installed["intended_material"])
        self.assertEqual([m["material_id"] for m in plan["mappings"]], selected)
        self.assertEqual(source["excluded"], plan["excluded"])
        self.assertEqual(plan["preservation"], installed["preservation"])
        def relative(path):
            self.assertNotIn("\\", path)
            self.assertNotIn(":", path)
            self.assertTrue(all(p not in ("", ".", "..") for p in path.split("/")))
        def identity(value):
            self.assertEqual(value["algorithm"], "git-sha1-blob")
            self.assertRegex(value["value"], r"^[0-9a-f]{40}$")
        paths = []
        for mapping in plan["mappings"]:
            material = materials[mapping["material_id"]]
            self.assertEqual(mapping["source_path"], material["path"])
            for key in ("content_identity", "ownership", "mode"):
                self.assertEqual(mapping[key], material[key])
            self.assertEqual(mapping["ownership"], "product-controlled")
            self.assertEqual(mapping["action"], "add")
            identity(mapping["content_identity"])
            relative(mapping["source_path"])
            paths.append(mapping["destination_path"])
        self.assertTrue(set(source["licenses"]["paths"]) <= set(paths))
        self.assertTrue(set(source["entrypoints"].values()) <= set(paths))
        self.assertEqual(source["entrypoints"], installed["entrypoints"])
        for p in plan["preservation"]:
            self.assertIn(p["ownership"], ("adopter-controlled", "jointly managed"))
            self.assertEqual(p["action"], "preserve")
            identity(p["expected_identity"])
            paths.append(p["path"])
        for path in paths:
            relative(path)
        folded = [p.casefold() for p in paths]
        self.assertEqual(len(set(folded)), len(folded))
        self.assertFalse(any(b.startswith(a + "/") for a in folded for b in folded))
        self.assertTrue(set(paths).isdisjoint(x["path"] for x in plan["excluded"]))
        for key in ("configuration", "state"):
            self.assertEqual(plan[key], installed[key])
            self.assertIn(plan[key]["path"], [p["path"] for p in plan["preservation"]])
        for deviation in installed["local_deviations"]:
            saved = next(p for p in plan["preservation"] if p["path"] == deviation["path"])
            self.assertEqual(deviation["original_identity"], saved["original_identity"])
            self.assertEqual(deviation["intended_retained_identity"], saved["expected_identity"])
            self.assertIsNone(deviation["observed_identity"])


    def test_adopter_conformance_inventory(self):
        base = ROOT / "docs/adopter-conformance"
        read = lambda name: (base / (name + ".md")).read_text()
        for name, prefix, count in (
            ("README", "ACF-D", 18), ("README", "ACF-I", 16),
            ("domains", "ACF-", 14), ("check-contract", "CCD-", 16),
            ("scenarios", "ACS-", 12),
        ):
            self.assertEqual(re.findall(r"^\| (" + prefix + r"\d{2}) \|", read(name), re.M),
                             [f"{prefix}{i:02d}" for i in range(1, count + 1)])
        guides = ("applicability", "check-contract", "domains", "scenarios",
                  "fixtures", "execution-safety", "evidence", "results",
                  "records", "extensions", "revalidation")
        self.assertEqual({p.stem for p in base.glob("*.md")}, {"README", *guides})
        for name in guides:
            self.assertIn(f"]({name}.md)", read("README"))
        self.assertEqual(re.findall(r"^(\d+)\. \*\*", read("README"), re.M),
                         [str(i) for i in range(1, 11)])
        self.assertEqual(re.findall(r"^\| Profile [ABC] — (\w+) \|", read("records"), re.M),
                         ["Minimal", "Structured", "Extended"])
        self.assertEqual(re.findall(r"^## Example ([A-E]) —", read("records"), re.M), list("ABCDE"))
        self.assertEqual(re.findall(r"^\| (Conformance specification|Conformance assessment plan|Conformance assessment record) \|",
                                    read("records"), re.M),
                         ["Conformance specification", "Conformance assessment plan", "Conformance assessment record"])
        journeys = set(re.findall(r"^### (J\d{2}) —", (ROOT / "docs/qualification-journeys.md").read_text(), re.M))
        expected = ("J04", "J04, J05", "J05", "J04, J11, J13", "J01, J11", "J04",
                    "J03, J04, J13", "J03, J04", "J04, J13", "J04, J14", "J04, J14", "J05, J14")
        rows = re.findall(r"^\| ACS-\d{2} \|[^|]+\|[^|]+\| ([^|]+) \|$", read("scenarios"), re.M)
        self.assertEqual(tuple(rows), expected)
        for row in rows:
            self.assertTrue(set(row.split(", ")) <= journeys)
        for name in ("README", *guides):
            for link in re.findall(r"\]\(([^)]+)\)", read(name)):
                if "://" not in link:
                    target = (base / link.split("#", 1)[0]).resolve()
                    self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), link)
        for path, link in (
            ("README.md", "docs/adopter-conformance/README.md"),
            ("AGENTS.md", "docs/adopter-conformance/README.md"),
            ("GATE.md", "docs/adopter-conformance/README.md"),
            ("LIFECYCLE.md", "docs/adopter-conformance/README.md"),
            ("docs/README.md", "adopter-conformance/README.md"),
            ("docs/methodology.md", "adopter-conformance/README.md"),
            ("docs/installation/README.md", "../adopter-conformance/README.md"),
            ("docs/installation-workflows/README.md", "../adopter-conformance/README.md"),
            ("docs/installation-workflows/recovery-verification.md", "../adopter-conformance/evidence.md"),
            ("docs/capabilities/verification.md", "../adopter-conformance/evidence.md"),
            ("docs/installation-lifecycle/verification.md", "../adopter-conformance/revalidation.md"),
        ):
            self.assertIn(f"]({link})", (ROOT / path).read_text())
        for name in ("conformance-specification", "conformance-assessment-plan", "conformance-assessment-record"):
            self.assertIn(f"](../examples/{name}.json)", read("records"))
        self.assertEqual(re.findall(r"^\| (pass|fail|blocked|not-run|not-applicable) \|", read("results"), re.M),
                         ["pass", "fail", "blocked", "not-run", "not-applicable"])

    def test_adopter_conformance_illustrative_records(self):
        base = ROOT / "docs/examples"
        names = ("conformance-specification", "conformance-assessment-plan", "conformance-assessment-record")
        spec, plan, record = (json.loads((base / (name + ".json")).read_text()) for name in names)
        for name, item in zip(names, (spec, plan, record)):
            self.assertEqual(item["record_type"], name)
            self.assertIs(item["illustrative"], True)
            self.assertIs(item["fictional_identifiers_and_pins"], True)
            self.assertEqual(item["authorization"], "not_assessed")
            self.assertEqual(item["execution_status"], "not_run")
            self.assertIsNone(item["observed_effects"])
            self.assertEqual(item["evidence"], [])
            for key in ("format_version", "specification", "reference", "product", "distribution", "architecture", "claim"):
                self.assertEqual(item[key], spec[key])
        self.assertEqual(spec["architecture"], {"profile": "structured", "layers": [1, 2]})
        self.assertIs(spec["claim"]["full_installation"], False)
        self.assertEqual(plan["assessment_id"], record["assessment_id"])
        self.assertEqual(plan["installation"], record["installation"])
        self.assertEqual(plan["target"], record["target"])
        for key in ("repository", "branch"):
            self.assertEqual(plan["installation"][key], plan["target"][key])
        pins = (spec["reference"]["revision"], spec["distribution"]["revision"],
                plan["target"]["baseline"], plan["target"]["state_revision"])
        self.assertEqual(len(set(pins)), 4)
        for pin in pins:
            self.assertRegex(pin, r"^[0-9a-f]{40}$")
        for item in (plan, record):
            self.assertIsNone(item["actual_revisions"])
        self.assertIsNone(record["actual_environment"])
        self.assertIsNone(record["reviewer"])
        self.assertEqual(record["independence"], "not_assessed")
        self.assertEqual(plan["candidate_evidence"], [])
        checks = {c["id"]: c for c in spec["checks"]}
        self.assertEqual(len(checks), len(spec["checks"]))
        self.assertEqual(set(checks), {"identity", "contract-discovery", "native-skill", "deterministic-index"})
        self.assertEqual({c["classification"] for c in checks.values()}, {"foundational", "conditional", "product-specific"})
        self.assertEqual(plan["coverage"], record["coverage"])
        self.assertEqual([c["check_id"] for c in plan["coverage"]], list(checks))
        self.assertEqual(plan["selected_checks"], ["identity", "contract-discovery", "deterministic-index"])
        self.assertEqual([r["check_id"] for r in record["results"]], list(checks))
        for c, r in zip(plan["coverage"], record["results"]):
            definition = checks[c["check_id"]]
            self.assertEqual(c["check_version"], definition["version"])
            for key in ("check_id", "check_version", "applicability", "significance", "rationale"):
                self.assertEqual(c[key], r[key])
            for key in ("classification", "significance"):
                self.assertEqual(c[key], definition[key])
            self.assertTrue(c["rationale"].strip())
            self.assertEqual(r["expected"], definition["expected"])
            self.assertIsNone(r["observed"])
            self.assertEqual(r["evidence"], [])
            self.assertEqual(r["freshness"], "unresolved")
            self.assertTrue(r["uncertainty"].strip())
            if c["check_id"] == "native-skill":
                self.assertEqual(c["applicability"], "not-applicable")
                self.assertIn("no Layer 3 native skill", c["rationale"])
                self.assertEqual(r["result"], "not-applicable")
            else:
                self.assertEqual(c["applicability"], "applicable")
                self.assertEqual(r["result"], "not-run")
        self.assertEqual(checks["identity"]["classification"], "foundational")
        self.assertEqual(checks["contract-discovery"]["classification"], "conditional")
        self.assertEqual(checks["native-skill"]["classification"], "conditional")
        extension = spec["declared_extensions"][0]
        self.assertEqual(extension["owner"], spec["product"]["id"])
        self.assertEqual(checks["deterministic-index"]["classification"], "product-specific")
        self.assertIn(extension["id"], checks["deterministic-index"]["requirements"])
        self.assertEqual(checks["deterministic-index"]["sufficient_evidence"]["category"], "VE-03")
        fixture = plan["fixtures"][0]
        self.assertEqual(checks["deterministic-index"]["fixture"], fixture["id"] + "@" + fixture["version"])
        self.assertIs(record["overall"]["established"], False)
        self.assertEqual(record["overall"]["conclusion"], "assessment incomplete; conformance not established")
        self.assertIn("applicable mandatory checks not-run", record["overall"]["reasons"])


    def test_development_planning_inventory(self):
        base = ROOT / "docs/development-planning"
        read = lambda name: (base / (name + ".md")).read_text()
        for name, prefix, count in (
            ("README", "DPA-D", 20), ("README", "DPA-", 12),
            ("requirements-scope", "R", 8), ("acceptance-criteria", "ACC-", 16),
            ("work-packages", "WPC-", 16),
        ):
            self.assertEqual(re.findall(r"^\| (" + prefix + r"\d{2}) \|", read(name), re.M),
                             [f"{prefix}{i:02d}" for i in range(1, count + 1)])
        self.assertEqual(re.findall(r"^\| DPA-D\d{2} \| ([A-D]) \|", read("README"), re.M), ["C"] * 20)
        self.assertEqual(re.findall(r"^\| (\d{2}) \| R", read("traceability"), re.M),
                         [f"{i:02d}" for i in range(1, 21)])
        self.assertEqual(re.findall(r"^\| (Execution|Acceptance|Dependency|Freshness) \|", read("progress"), re.M),
                         ["Execution", "Acceptance", "Dependency", "Freshness"])
        self.assertIn("pass, fail, blocked, not-run, not-applicable", read("progress"))
        self.assertEqual(re.findall(r"^\| (G\d) \|", read("gates"), re.M), [f"G{i}" for i in range(1, 9)])
        for marker in ("AIBCR-001", "At G1 bind", "At G3 verify", "At G4 adversarially check", "G5 accepts only evidence-backed"):
            self.assertIn(marker, read("gates"))
        self.assertEqual(re.findall(r"^\| (Development plan|Development progress|Development acceptance) \|",
                                    read("records"), re.M),
                         ["Development plan", "Development progress", "Development acceptance"])
        self.assertEqual(re.findall(r"^## Scenario ([A-F]) —", read("records"), re.M), list("ABCDEF"))
        guides = ("requirements-scope", "traceability", "work-packages", "acceptance-criteria",
                  "dependencies", "progress", "evidence-review", "gates", "amendments-revalidation",
                  "recovery-synchronization", "records")
        self.assertEqual({p.stem for p in base.glob("*.md")}, {"README", *guides})
        for name in guides:
            self.assertIn(f"]({name}.md)", read("README"))
        for name in ("README", *guides):
            for link in re.findall(r"\]\(([^)]+)\)", read(name)):
                if "://" not in link:
                    target = (base / link.split("#", 1)[0]).resolve()
                    self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), link)
        for path, link in (
            ("README.md", "docs/development-planning/README.md"),
            ("AGENTS.md", "docs/development-planning/README.md"),
            ("WORKFLOW.md", "docs/development-planning/README.md"),
            ("GATE.md", "docs/development-planning/gates.md"),
            ("LIFECYCLE.md", "docs/development-planning/recovery-synchronization.md"),
            ("docs/README.md", "development-planning/README.md"),
            ("docs/methodology.md", "development-planning/README.md"),
            ("docs/agent-contract/workflows.md", "../development-planning/work-packages.md"),
            ("docs/agent-contract/continuity.md", "../development-planning/recovery-synchronization.md"),
            ("docs/persistent-state/transitions.md", "../development-planning/gates.md"),
            ("docs/adopter-conformance/check-contract.md", "../development-planning/acceptance-criteria.md"),
        ):
            self.assertIn(f"]({link})", (ROOT / path).read_text())
        for name in ("development-plan", "development-progress", "development-acceptance"):
            self.assertIn(f"](../examples/{name}.json)", read("records"))

    def test_development_planning_illustrative_records(self):
        base = ROOT / "docs/examples"
        names = ("development-plan", "development-progress", "development-acceptance")
        plan, progress, acceptance = (json.loads((base / (name + ".json")).read_text()) for name in names)
        for name, item in zip(names, (plan, progress, acceptance)):
            self.assertEqual(item["record_type"], name)
            self.assertIs(item["illustrative"], True)
            self.assertIs(item["fictional_identifiers_and_pins"], True)
            self.assertEqual(item["authorization"], "not_granted")
            self.assertEqual(item["execution_status"], "not_run")
            self.assertIsNone(item["observed_effects"])
            self.assertEqual(item["evidence"], [])
            for key in ("format_version", "plan", "reference", "target"):
                self.assertEqual(item[key], plan[key])
        self.assertEqual(plan["scope"]["authority"], "not_granted")
        self.assertNotEqual(plan["reference"]["revision"], plan["target"]["baseline"])
        for pin in (plan["reference"]["revision"], plan["target"]["baseline"]):
            self.assertRegex(pin, r"^[0-9a-f]{40}$")
        requirements, packages, deliverables, criteria, dependencies, gates, external = (
            {row["id"]: row for row in plan[key]} for key in
            ("requirements", "packages", "deliverables", "criteria", "dependencies", "gates", "external_dependencies")
        )
        for key, lookup in zip(("requirements", "packages", "deliverables", "criteria", "dependencies", "gates", "external_dependencies"),
                               (requirements, packages, deliverables, criteria, dependencies, gates, external)):
            self.assertEqual(len(lookup), len(plan[key]), key)
        self.assertEqual(list(gates), [f"G{i}" for i in range(1, 9)])
        for decision in plan["decisions"]:
            self.assertTrue(set(decision["requirements"]) <= requirements.keys())
            self.assertEqual(decision["authority"], "proposed only")
        for pid, package in packages.items():
            self.assertTrue(set(package["requirements"]) <= requirements.keys())
            self.assertTrue(package["criteria"])
            self.assertEqual({c["id"] for c in criteria.values() if c["package_id"] == pid}, set(package["criteria"]))
            self.assertEqual({d["id"] for d in deliverables.values() if d["package_id"] == pid}, set(package["deliverables"]))
        for cid, criterion in criteria.items():
            self.assertTrue(set(criterion["requirements"]) <= requirements.keys())
            self.assertTrue(set(criterion["requirements"]) <= set(packages[criterion["package_id"]]["requirements"]))
            self.assertEqual(deliverables[criterion["deliverable_id"]]["package_id"], criterion["package_id"])
            self.assertIn(cid, deliverables[criterion["deliverable_id"]]["criteria"])
            self.assertIn(cid, gates[criterion["gate"]]["criteria"])
            self.assertEqual(criterion["significance"], "mandatory")
            self.assertEqual(criterion["applicability"], "applicable")
        self.assertEqual({r for c in criteria.values() for r in c["requirements"]}, set(requirements))
        self.assertEqual([c for gate in gates.values() for c in gate["criteria"]], list(criteria))
        for edge in dependencies.values():
            self.assertIn(edge["target"], packages)
            self.assertIn(edge["source"], packages.keys() | external.keys())
            self.assertIn(edge["condition"], {"output-ready", "verified-evidence", "accepted", "owner-authorized"})
            self.assertEqual(edge["significance"], "required")

        def acyclic(edges):
            incoming = {pid: set() for pid in packages}
            for edge in edges:
                if edge["significance"] == "required" and edge["source"] in packages:
                    incoming[edge["target"]].add(edge["source"])
            while incoming:
                ready = {pid for pid, sources in incoming.items() if not sources}
                if not ready:
                    return False
                incoming = {pid: sources - ready for pid, sources in incoming.items() if pid not in ready}
            return True

        self.assertTrue(acyclic(list(dependencies.values())))
        self.assertFalse(acyclic([*dependencies.values(),
                                  {"source": "FWP-04", "target": "FWP-01", "significance": "required"}]))
        self.assertEqual(dependencies["FDEP-01"]["condition"], "output-ready")
        self.assertEqual(dependencies["FDEP-02"]["condition"], "accepted")
        self.assertEqual(dependencies["FDEP-03"]["source"], "external-review")
        # The external provider supplies evidence; FWP-03 owns internal adjudication.
        provider = external["external-review"]
        adjudication = packages["FWP-03"]
        edge = dependencies["FDEP-03"]
        self.assertEqual(provider["condition"],
                         "completed exact-head provider review and findings available; no internal adjudication required")
        self.assertEqual(provider["source"],
                         "fictional provider; supplies review coverage and findings only; no actual request")
        self.assertEqual(edge["target"], adjudication["id"])
        self.assertEqual(edge["condition"], "verified-evidence")
        self.assertEqual(edge["evidence"],
                         "actual completed exact-head provider review coverage and findings; internal adjudication is not a prerequisite")
        self.assertEqual(adjudication["role"], "Internal Auditor")
        self.assertEqual(adjudication["delivery_completion"],
                         "actual Internal Auditor adjudication receipt referencing completed exact-head provider review and findings")
        self.assertEqual(deliverables["FD-03"]["expected"], adjudication["delivery_completion"])
        self.assertEqual(criteria["FAC-03"]["prerequisites"], ["FAC-02 accepted", "provider completed"])
        self.assertEqual(criteria["FAC-03"]["expected"], "External review completed and adjudicated")
        self.assertEqual(criteria["FAC-03"]["sufficient_evidence"],
                         "actual exact-head provider coverage and finding disposition")
        self.assertEqual(progress["scenario"]["hypothetical_status"], "pending")
        self.assertIn(progress["scenario"]["hypothetical_dependency"], external)
        self.assertIs(progress["scenario"]["observed"], False)
        self.assertIsNone(progress["actual_provider_state"])
        self.assertIsNone(progress["actual_revisions"])
        self.assertIsNone(progress["current_gate"])
        for key, lookup, identifier in (("packages", packages, "package_id"), ("criteria", criteria, "criterion_id"),
                                         ("dependencies", dependencies, "dependency_id")):
            self.assertEqual([r[identifier] for r in progress[key]], list(lookup))
            for row in progress[key]:
                self.assertIsNone(row["observed"])
                self.assertEqual(row["evidence"], [])
                if key != "dependencies":
                    self.assertEqual(row["version"], lookup[row[identifier]]["version"])
                    self.assertEqual(row["freshness"], "unresolved")
                if key == "packages":
                    self.assertEqual(row["execution"], "not-started")
                    self.assertEqual(row["acceptance"], "not-run")
                elif key == "criteria":
                    self.assertEqual(row["applicability"], lookup[row[identifier]]["applicability"])
                    self.assertEqual(row["result"], "not-run")
                else:
                    self.assertEqual(row["availability"], "unresolved")
        for key in ("actual_revisions", "actual_environment", "actual_reviewer", "owner_integration_approval",
                    "actual_integration", "actual_closure"):
            self.assertIsNone(acceptance[key])
        self.assertEqual(acceptance["historical_results"], [])
        self.assertEqual(acceptance["independence"], "not_assessed")
        self.assertEqual([g["gate_id"] for g in acceptance["gate_decisions"]], list(gates))
        for g in acceptance["gate_decisions"]:
            self.assertIs(g["established"], False)
            self.assertEqual(g["evidence"], [])
            self.assertEqual(g["disposition"], "reserved" if gates[g["gate_id"]]["reserved"] else "not-established")
        self.assertIs(acceptance["current_conclusion"]["established"], False)
        self.assertEqual([g["id"] for g in gates.values() if g["reserved"]], ["G6", "G7", "G8"])
        self.assertIn("Stale historical", (ROOT / "docs/development-planning/progress.md").read_text().replace("A stale historical", "Stale historical"))

    def test_cross_harness_architecture_inventory(self):
        base = ROOT / "docs/cross-harness"
        guides = ("boundaries", "discovery-binding", "activation", "instructions", "context",
                  "capability-mapping", "packaging", "authority", "execution", "continuity",
                  "compatibility", "verification", "profiles", "records")
        read = lambda name: (base / (name + ".md")).read_text()
        overview = read("README")
        self.assertEqual({p.stem for p in base.glob("*.md")}, {"README", *guides})
        for prefix, count in (("CHP-D", 18), ("CHP-", 12), ("CHP-C", 7), ("CHP-I", 16)):
            self.assertEqual(re.findall(r"^\| (" + prefix + r"\d{2}) \|", overview, re.M),
                             [f"{prefix}{i:02d}" for i in range(1, count + 1)])
        self.assertEqual(re.findall(r"^\| CHP-D\d{2} \| ([A-Z]) \|", overview, re.M), ["C"] * 18)
        for name in guides:
            self.assertIn(f"]({name}.md)", overview)
        self.assertEqual(re.findall(r"^## (CHP-S\d{2}) —", read("profiles"), re.M),
                         [f"CHP-S{i:02d}" for i in range(1, 7)])
        self.assertEqual(re.findall(r"^\| ([A-C]) —", read("profiles"), re.M), ["A", "B", "C"])
        for name, labels in (
            ("discovery-binding", ("Discovered", "Partial", "Conflicting", "Inaccessible", "Not an installation")),
            ("context", ("T1", "T2", "T3", "T4")),
            ("capability-mapping", ("Declared", "Present", "Enabled", "Available", "Authorized", "Ready", "Deprecated", "Retired")),
            ("compatibility", ("Compatible", "Conditionally compatible", "Migration required", "Incompatible", "Unknown")),
        ):
            rows = re.findall(r"^\| ([^|]+?) \|", read(name), re.M)
            self.assertEqual([r for r in rows if r in labels], list(labels))
        journeys = set(re.findall(r"^### (J\d{2}) —", (ROOT / "docs/qualification-journeys.md").read_text(), re.M))
        for block in re.split(r"^## CHP-S\d{2} —", read("profiles"), flags=re.M)[1:]:
            refs = set(re.findall(r"\bJ\d{2}\b", block))
            self.assertTrue(refs and refs <= journeys)
        for path, link in (
            ("README.md", "docs/cross-harness/README.md"),
            ("AGENTS.md", "docs/cross-harness/README.md"),
            ("GATE.md", "docs/cross-harness/README.md"),
            ("LIFECYCLE.md", "docs/cross-harness/continuity.md"),
            ("docs/README.md", "cross-harness/README.md"),
            ("docs/methodology.md", "cross-harness/README.md"),
            ("docs/architecture.md", "cross-harness/README.md"),
            ("docs/execution.md", "cross-harness/execution.md"),
            ("docs/agent-contract/continuity.md", "../cross-harness/continuity.md"),
            ("docs/capabilities/interfaces.md", "../cross-harness/capability-mapping.md"),
            ("docs/adopter-conformance/revalidation.md", "../cross-harness/verification.md"),
        ):
            self.assertIn(f"]({link})", (ROOT / path).read_text())
        for name in ("README", *guides):
            for link in re.findall(r"\]\(([^)]+)\)", read(name)):
                if "://" not in link:
                    target = (base / link.split("#", 1)[0]).resolve()
                    self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), link)
        self.assertIn("not a sixth layer", overview)
        boundaries = read("boundaries")
        for marker in ("AIBCR-001", "Repo Agent", "BNAI Branch Agent", "not a BNAI installation", "session is not the persistent identity"):
            self.assertIn(marker, boundaries)
        self.assertIn("persistent agent, installation, functional role, session and execution identities", overview)
        self.assertIn("does not establish that no Repo Agent", read("discovery-binding"))
        self.assertIn("no alternate-interface bypass", read("authority"))
        self.assertIn("never route around denial", read("execution"))
        self.assertIn("check-then-write is not atomic", read("continuity"))

    def test_cross_harness_illustrative_records(self):
        base = ROOT / "docs/examples"
        names = ("host-capability-description", "harness-session-binding", "cross-harness-handoff")
        host, binding, handoff = (json.loads((base / (name + ".json")).read_text()) for name in names)
        guide = (ROOT / "docs/cross-harness/records.md").read_text()
        for name, item in zip(names, (host, binding, handoff)):
            self.assertIn(f"](../examples/{name}.json)", guide)
            self.assertEqual(item["record_type"], name)
            self.assertIs(item["illustrative"], True)
            self.assertIs(item["fictional_identifiers_and_pins"], True)
            self.assertEqual(item["authorization"], "not_granted")
            self.assertEqual(item["execution_status"], "not_run")
            self.assertIsNone(item["observed_effects"])
            self.assertEqual(item["evidence"], [])
            for key in ("format_version", "reference", "installation", "target"):
                self.assertEqual(item[key], host[key])
        self.assertEqual(len({x["record_id"] for x in (host, binding, handoff)}), 3)
        self.assertEqual(host["installation"]["repository"], host["target"]["repository"])
        pins = [host["reference"]["revision"], host["target"]["revision"],
                *(host["installation"][k] for k in ("source_revision", "contract_revision", "state_revision"))]
        self.assertEqual(len(set(pins)), 5)
        for pin in pins:
            self.assertRegex(pin, r"^[0-9a-f]{40}$")
        hosts = {row["host_id"]: row for row in host["hosts"]}
        self.assertEqual(len(hosts), len(host["hosts"]))
        for row in hosts.values():
            self.assertIsNone(row["actual_identity"])
            self.assertIsNone(row["actual_version"])
            self.assertEqual(row["actual_availability"], "unassessed")
        self.assertEqual(binding["host_description_id"], host["record_id"])
        self.assertEqual(handoff["host_description_id"], host["record_id"])
        self.assertEqual(handoff["receiving_binding_id"], binding["record_id"])
        self.assertEqual(handoff["receiving_host_id"], binding["proposed_host_id"])
        self.assertEqual(handoff["receiving_session_id"], binding["session_id"])
        self.assertEqual(handoff["assignment_id"], binding["assignment"]["id"])
        self.assertIn(handoff["prior_host_id"], hosts)
        self.assertIn(binding["proposed_host_id"], hosts)
        self.assertNotEqual(handoff["prior_host_id"], handoff["receiving_host_id"])
        self.assertNotEqual(handoff["prior_session_id"], handoff["receiving_session_id"])
        self.assertIn(binding["mapping"]["proposed_interface"], hosts[binding["proposed_host_id"]]["proposed_mechanisms"])
        for key in ("actual_session_id", "actual_permissions", "actual_environment", "actual_activation", "authority_reference"):
            self.assertIsNone(binding[key])
        self.assertEqual(binding["actual_readiness"], "unassessed")
        self.assertEqual(binding["mapping"]["equivalence"], "unknown")
        self.assertEqual(binding["mapping"]["availability"], "unassessed")
        self.assertEqual(binding["mapping"]["authorization"], "not_granted")
        self.assertIn("write", binding["assignment"]["exclusions"])
        self.assertIs(handoff["hypothetical_scenario"]["observed"], False)
        self.assertEqual(handoff["hypothetical_scenario"]["status"], "uncertain")
        for key in ("actual_prior_operation", "actual_workflow_position", "actual_authority", "next_authorized_action"):
            self.assertIsNone(handoff[key])
        self.assertEqual(handoff["actual_verified_evidence"], [])
        self.assertIn("read back actual prior effects", handoff["outstanding_dependencies"])
        self.assertEqual(handoff["retry_disposition"], "blocked_until_reconciled")

    def test_implementation_pattern_inventory(self):
        base = ROOT / "docs/implementation-patterns"
        families = ("foundation", "persistent-engineering", "operations", "integration-evolution")
        guides = ("README", "pattern-contract", "selection", *families, "composition",
                  "blueprints", "adaptation", "anti-patterns", "verification", "lifecycle")
        read = lambda name: (base / (name + ".md")).read_text()
        self.assertEqual({p.stem for p in base.glob("*.md")}, set(guides))
        overview = read("README")
        def ids(prefix, count):
            return [f"{prefix}{i:02d}" for i in range(1, count + 1)]
        for prefix, count in (("RIP-D", 16), ("RIP-C", 7), ("RIP-", 12), ("RIP-I", 12)):
            self.assertEqual(re.findall(r"^\| (" + prefix + r"\d{2}) \|", overview, re.M),
                             ids(prefix, count))
        self.assertEqual(re.findall(r"^\| RIP-D\d{2} \| ([A-Z]) \|", overview, re.M), ["C"] * 16)
        responsibilities = ids("RIP-PC", 14)
        self.assertEqual(re.findall(r"^\| (RIP-PC\d{2}) \|", read("pattern-contract"), re.M),
                         responsibilities)
        pattern_rows = re.findall(r"^\| (RIP-\d{2}) \| ([^|]+?) \| ([^|]+?) \| \[Guide\]\(([^)]+)\) \|$", overview, re.M)
        self.assertEqual(len(pattern_rows), 12)
        self.assertEqual([r[1] for r in pattern_rows],
                         [x for x in ("Foundation", "Persistent engineering", "Operations",
                                      "Integration and evolution") for _ in range(3)])
        for idx, family in enumerate(families):
            content = read(family)
            headings = re.findall(r"^## (RIP-\d{2}) — (.+)$", content, re.M)
            expected = pattern_rows[idx * 3:(idx + 1) * 3]
            self.assertEqual(headings, [(r[0], r[2]) for r in expected])
            for row in expected:
                anchor = (row[0] + " — " + row[2]).lower().replace("—", "").replace(" ", "-")
                self.assertEqual(row[3], family + ".md#" + anchor)
            for block in re.split(r"^## RIP-\d{2} — .+$", content, flags=re.M)[1:]:
                fields = re.findall(r"^\| (RIP-PC\d{2}) \| (.+?) \|$", block, re.M)
                self.assertEqual([x[0] for x in fields], responsibilities)
                self.assertTrue(all(x[1].strip() for x in fields))
                self.assertTrue(re.search(r"\]\(\.\./[^)]+\)", dict(fields)["RIP-PC05"]))
        anti = re.findall(r"^\| (AP-\d{2}) \| (.+?) \| (.+?) \| (.+?) \| (.+?) \| (.+?) \|$",
                          read("anti-patterns"), re.M)
        self.assertEqual([x[0] for x in anti], ids("AP-", 10))
        self.assertTrue(all(all(v.strip() for v in row[1:]) for row in anti))
        for name in guides:
            if name != "README":
                self.assertIn(f"]({name}.md)", overview)
            for link in re.findall(r"\]\(([^)]+)\)", read(name)):
                if "://" not in link:
                    target = (base / link.split("#", 1)[0]).resolve()
                    self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), link)
        for path, link in (("README.md", "docs/implementation-patterns/README.md"),
                           ("AGENTS.md", "docs/implementation-patterns/README.md"),
                           ("GATE.md", "docs/implementation-patterns/README.md"),
                           ("LIFECYCLE.md", "docs/implementation-patterns/lifecycle.md"),
                           ("docs/README.md", "implementation-patterns/README.md"),
                           ("docs/methodology.md", "implementation-patterns/README.md")):
            self.assertIn(f"]({link})", (ROOT / path).read_text())

    def test_implementation_pattern_blueprints(self):
        base = ROOT / "docs/implementation-patterns"
        content = (base / "blueprints.md").read_text()
        headings = re.findall(r"^## (BP-\d{2}) — (.+)$", content, re.M)
        self.assertEqual([x[0] for x in headings], [f"BP-{i:02d}" for i in range(1, 7)])
        blocks = re.split(r"^## BP-\d{2} — .+$", content, flags=re.M)[1:]
        expected_layers = ("1 + 2 + 4", "1 + 2 + 3", "1 + 4", "1 + 2 + 3", "1 + 4 + 5", "1 + 2")
        expected_patterns = ((1, 3, 5, 6, 10, 11), (1, 3, 4, 8, 11), (1, 4, 6, 9, 12),
                             (2, 3, 7, 8, 11), (1, 6, 9, 11, 12), (1, 3, 7, 8, 12))
        catalog = set(re.findall(r"^\| (RIP-\d{2}) \|", (base / "README.md").read_text(), re.M))
        covered = set()
        for block, layers, refs in zip(blocks, expected_layers, expected_patterns):
            self.assertEqual(re.findall(r"^Composition: (.+)$", block, re.M), [layers])
            declared = re.findall(r"^Patterns: (.+)$", block, re.M)
            self.assertEqual(len(declared), 1)
            patterns = re.findall(r"\bRIP-\d{2}\b", declared[0])
            self.assertEqual(patterns, [f"RIP-{i:02d}" for i in refs])
            self.assertTrue(set(patterns) <= catalog)
            covered.update(patterns)
            fields = re.findall(r"^\| (IR-\d{2}) \| (.+?) \|$", block, re.M)
            self.assertEqual([x[0] for x in fields], [f"IR-{i:02d}" for i in range(1, 9)])
            self.assertTrue(all(x[1].strip() for x in fields))
            self.assertRegex(block, r"(?m)^Problem: \S.+$")
            self.assertRegex(block, r"(?m)^Illustrative layout: \S.+$")
            self.assertRegex(block, r"(?m)^Operation, authority, recovery and limits: \S.+$")
            self.assertIn("Evidence status: illustrative; authorization not granted; execution not run; observed effects unknown; no actual qualification.", block)
        self.assertEqual(covered, catalog)
        self.assertIn("optional RIP-10 only", blocks[0])
        self.assertIn("host-native skill package", blocks[1])
        self.assertIn("native review skill package", blocks[3])
        self.assertIn("MCP not required to wrap CLI", blocks[4])
        self.assertIn("no default rename", blocks[5].lower())


    def test_independent_product_architecture(self):
        overview = (ROOT / "docs/multi-installation/README.md").read_text()
        decisions = re.findall(r"^\| (IPA-D\d{2}) \| ([A-Z]) \|", overview, re.M)
        self.assertEqual(decisions, [(f"IPA-D{i:02d}", "C") for i in range(1, 13)])
        standard = (ROOT / "STANDARD.md").read_text()
        self.assertIn("mutual product unawareness; automatic agent-mediated composability", standard)
        deps = (ROOT / "docs/multi-installation/dependencies.md").read_text()
        self.assertIn("MI-D05 / MI-I05 disposition", deps)
        for kind, status in (("Ordinary external technology", "Yes"),
                             ("Product-neutral input contract", "Yes"),
                             ("Dynamically selected task prerequisite", "Yes"),
                             ("Required intrinsic peer awareness", "No"),
                             ("Optional intrinsic peer awareness", "No"),
                             ("Non-operative illustration or genuine project-local user record", "Yes")):
            self.assertIn(f"| {kind} | {status} |", deps)
        for path, marker in (("docs/installation/discovery.md", "without a fixed product list"),
                             ("docs/multi-installation/discovery.md", "without a known sibling list"),
                             ("docs/capabilities/composition.md", "Agent-mediated product composition"),
                             ("docs/cross-harness/continuity.md", "fresh compatible authorized agent"),
                             ("docs/installation-lifecycle/upgrades.md", "Independent upstream comparison and evolution"),
                             ("docs/implementation-patterns/integration-evolution.md", "no intrinsic peer-specific awareness")):
            self.assertIn(marker, (ROOT / path).read_text())
        self.assertIn("IPA-PLAN-001 r1", (ROOT / "MAINTAINER-HISTORY.md").read_text())
        self.assertIn("current owner-approved plan", (ROOT / "GATE.md").read_text())

    def test_independent_product_examples_and_witnesses(self):
        base = ROOT / "docs/examples"
        for name in ("installation-relationships", "cooperation-request", "coordinated-workflow"):
            record = json.loads((base / (name + ".json")).read_text())
            self.assertEqual(record["record_boundary"], "agent-local task plan; not intrinsic product contract")
            self.assertIs(record["peer_specific_product_integration"], False)
            self.assertEqual(record["execution_status"], "not_run")
            self.assertIsNone(record["observed_effects"])
            rows = record.get("relationships", record.get("operations", [record]))
            for row in rows:
                self.assertEqual(row["dependency_scope"], "selected_task_only")
        scenarios = (ROOT / "docs/adopter-conformance/scenarios.md").read_text()
        rows = re.findall(r"^\| (IPA-S\d{2}) \| (.+?) \| (.+?) \| (.+?) \|$", scenarios, re.M)
        self.assertEqual([row[0] for row in rows], [f"IPA-S{i:02d}" for i in range(1, 15)])
        for _, expected, journeys, status in rows:
            self.assertTrue(expected.strip())
            self.assertRegex(journeys, r"^J(?:0[1-9]|1[0-5])(?:, J(?:0[1-9]|1[0-5]))*$")
            self.assertEqual(status, "not run")


    def test_context_optimization_budgets_and_routes(self):
        core = ("AGENTS.md", "STANDARD.md", "WORKFLOW.md", "GATE.md")
        nine = (*core, "README.md", "LIFECYCLE.md", "docs/architecture.md",
                "docs/composition.md", "docs/execution.md")
        size = lambda p: (ROOT / p).stat().st_size
        self.assertLessEqual(size("AGENTS.md"), 6000)
        self.assertLessEqual(size("GATE.md"), 3500)
        self.assertLessEqual(size("AGENTS.md") + size("GATE.md"), 9500)
        self.assertLessEqual(sum(map(size, core)), 14500)
        self.assertLessEqual(sum(map(size, nine)), 38000)
        agents = (ROOT / "AGENTS.md").read_text()
        self.assertIn("Initial mandatory core", agents)
        for p in core[1:]:
            self.assertIn(f"]({p})", agents)
        for marker in ("Conditional means load when applicable", "transitive governing dependencies",
                       "do not skip host/target mandatory reads", "block affected action",
                       "Default: read-only external assessment"):
            self.assertIn(marker, agents)
        guide = (ROOT / "docs/agent-contract/context-loading.md").read_text()
        self.assertIn("not the total required context", guide)
        for i in range(1, 5):
            self.assertIn(f"| T{i} —", guide)
        routes = (ROOT / "docs/README.md").read_text()
        for task in ("Explain BNAI (non-operational)", "Review a product", "Develop a version",
                     "Recover work", "Coordinate products", "Merge approved candidate"):
            self.assertIn(f"| {task} |", routes)
        self.assertIn("not exhaustive checklists", routes)
        self.assertIn("specific approval", routes)

    def test_context_optimization_history_preservation(self):
        import hashlib
        history = (ROOT / "MAINTAINER-HISTORY.md").read_text()
        self.assertIn("non-operative archive", history)
        self.assertIn("not active instructions, current authority or a required activation read", history)
        for name, blob in (("AGENTS.md", "20ac814ba57ac1479dbe6c065f3dece0264fb3fa"),
                           ("GATE.md", "0b22433ba3047861c133c2fb986b62056f57103b")):
            section = history.split(f"## Archived {name}\n\n", 1)[1].split("\n\n## Archived ", 1)[0]
            lines = section.strip("\n").splitlines()
            self.assertTrue(all(line.startswith("> ") for line in lines))
            data = ("\n".join(line[2:] for line in lines) + "\n").encode("utf-8")
            digest = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
            self.assertEqual(digest, blob)
            live = (ROOT / name).read_text()
            self.assertNotIn("IPA-PLAN-001 r1", live)
            self.assertNotIn("RIP-PLAN-001 r1", live)
            self.assertIn("](MAINTAINER-HISTORY.md)", live)
        self.assertIn("DPA-PLAN-001 r1", history)
        self.assertIn("original ten-case protocol", history)
        self.assertIn("current approved plan", (ROOT / "docs/development-planning/gates.md").read_text())


    def test_minimal_product_walkthrough(self):
        path = ROOT / "docs/minimal-product-walkthrough.md"
        self.assertLessEqual(path.stat().st_size, 12000)
        doc = path.read_text()
        self.assertIn("Composition: 1 (Layer 1 only)", doc)
        self.assertIn("not mandatory filenames", doc)
        self.assertIn("not mandatory activation context", doc)
        rows = re.findall(r"^\| (IR-\d{2}) \| (.+?) \|$", doc, re.M)
        self.assertEqual([row[0] for row in rows], [f"IR-{i:02d}" for i in range(1, 9)])
        self.assertTrue(all(row[1].strip() for row in rows))
        examples = [json.loads(s) for s in re.findall(r"```json\n([\s\S]*?)\n```", doc)]
        self.assertEqual(len(examples), 2)
        binding, records = examples
        self.assertEqual(binding["selected_layers"], [1])
        self.assertIsNone(binding["distribution"]["revision"])
        self.assertIsNone(binding["installation"]["id"])
        self.assertIsNone(binding["authority_reference"])
        self.assertFalse(binding["settings"]["source_mutation"])
        self.assertEqual(binding["ownership"]["records.json"], "adopter-controlled")
        self.assertEqual(records, {"findings": [], "receipts": []})
        for op in ("Inspect", "Persist", "Recover"):
            self.assertIn(f"| {op} |", doc)
        self.assertIn("authorization not granted; execution not run; observed effects unknown", doc)
        self.assertIn("a read then write is not atomic", doc)
        self.assertIn("Never assume failure means no mutation", doc)
        for rel, link in (("README.md", "docs/minimal-product-walkthrough.md"),
                          ("docs/README.md", "minimal-product-walkthrough.md"),
                          ("docs/layers/01-persistent-branch.md", "../minimal-product-walkthrough.md"),
                          ("docs/implementation-patterns/blueprints.md", "../minimal-product-walkthrough.md"),
                          ("docs/installation-workflows/README.md", "../minimal-product-walkthrough.md")):
            self.assertIn(f"]({link})", (ROOT / rel).read_text())
        for core in ("AGENTS.md", "GATE.md", "STANDARD.md", "WORKFLOW.md"):
            self.assertNotIn("minimal-product-walkthrough.md", (ROOT / core).read_text())

    def test_minimal_product_witnesses_and_coexistence(self):
        doc = (ROOT / "docs/minimal-product-walkthrough.md").read_text()
        rows = re.findall(r"^\| (.+?) \| ((?:J\d{2}|IPA-S\d{2})(?:, (?:J\d{2}|IPA-S\d{2}))*) \| (.+?) \| (.+?) \|$", doc, re.M)
        self.assertEqual([row[0] for row in rows],
                         ["Standalone initialization", "Discovery", "Read-only operation",
                          "Persistent operation", "Denied operation", "Fresh-session recovery",
                          "Interrupted operation", "Independent coexistence", "Independent upgrade"])
        journeys = set(re.findall(r"^### (J\d{2}) —", (ROOT / "docs/qualification-journeys.md").read_text(), re.M))
        witnesses = set(re.findall(r"^\| (IPA-S\d{2}) \|", (ROOT / "docs/adopter-conformance/scenarios.md").read_text(), re.M))
        for _, refs, expected, status in rows:
            self.assertTrue(set(refs.split(", ")) <= journeys | witnesses)
            self.assertTrue(expected.strip())
            self.assertEqual(status, "not run")
        deps = (ROOT / "docs/multi-installation/dependencies.md").read_text()
        note = deps.split("## Coexistence is not a runtime dependency", 1)[1]
        for marker in ("issue #34", "permitted coexistence", "permitted agent-mediated task prerequisite",
                       "prohibited required intrinsic coupling", "prohibited optional intrinsic coupling",
                       "permitted reference, not intrinsic contract", "not observed integration evidence"):
            self.assertIn(marker, note)


    def test_usage_driven_assessment_boundaries(self):
        doc = (ROOT / "docs/qualification/v0.0.0.3.17/real-world-assessment.md").read_text()
        self.assertIn("PMQ-PLAN-001 r2", doc)
        self.assertIn("30c78b498101e74d82fd4066ed9cc3df9558ad8b", doc)
        self.assertIn("remain deferred, not passed or waived", doc)
        self.assertIn("No fresh sessions or direct private agent traces accessed; no VE-05 claim", doc)
        for product in ("Provenistem", "Veraphify", "README HQ", "A.R.C.H", "Lydite",
                        "Code Stack", "RepoTracelith", "Instructions HQ"):
            self.assertIn(f"| {product} [", doc)
        for run in ("48177104465", "48180308957", "48180406375"):
            self.assertIn(run, doc)
        for marker in ("RW-01", "RW-02", "RW-03", "RW-04"):
            self.assertIn(marker, doc)
        for path, marker in (
            ("docs/installation/discovery.md", "Missing one marker is not absence"),
            ("docs/installation-lifecycle/upgrades.md", "A newer version or another project's upgrade is not itself a requirement"),
            ("docs/agent-contract/context-loading.md", "distinguish proposed next action from approved instruction"),
            ("docs/multi-installation/dependencies.md", "peer-specific integration in operative material remains prohibited"),
            ("docs/adopter-conformance/evidence.md", "a successful workflow status alone does not establish every declared capability")
        ):
            self.assertIn(marker, (ROOT / path).read_text())
        self.assertFalse((ROOT / "docs/qualification/v0.0.0.3.17/fixture-sources.json").exists())
        self.assertFalse((ROOT / "docs/qualification/v0.0.0.3.17/assessment-plan.json").exists())
        # Historical preparation is retained in Git ancestry, not shipped in this candidate.


    def test_final_consolidation_boundaries(self):
        agents = (ROOT / "AGENTS.md").read_text()
        gates = (ROOT / "GATE.md").read_text()
        lifecycle = (ROOT / "LIFECYCLE.md").read_text()
        home = (ROOT / "README.md").read_text()
        index = (ROOT / "docs/README.md").read_text()
        principles = (ROOT / "docs/principles.md").read_text()
        for text, markers in (
            (agents, ("independent single-agent workflow", "ordinary GitHub issue/version evidence",
                      "without resuming or rewriting prior assignments")),
            (gates, ("Standalone cooperative maintenance does not require VIB",
                     "not unrelated authorized work")),
            (lifecycle, ("VERSION alone does not establish acceptance, integration, stability or publication",
                         "Stable-reference designation requires a specific owner decision",
                         "Formal publication/release requires separate owner approval")),
            (home, ("reference checkpoint", "not approval, integration or publication",
                    "formal agent trials and practical independent-product witnesses deferred, unexecuted")),
            (index, ("## Responsibility and authority routes",
                     "not a new precedence system", "history and examples grant no authority",
                     "not today's assignment, issue status or qualification")),
            (principles, ("no required or optional intrinsic peer-specific integration",)),
        ):
            for marker in markers:
                self.assertIn(marker, text)
        strategy = json.loads((ROOT / "docs/documentation-strategy.json").read_text())
        homepage = next(t for s in strategy["sets"] for t in s["techniques"]
                        if t["id"] == "verify-which-readme-appears-on-the-repository-homepage")
        strategy_doc = (ROOT / "docs/documentation-strategy.md").read_text()
        self.assertIn(homepage["application"] + " | " + homepage["disposition"], strategy_doc)
        if homepage["disposition"] == "pending":
            self.assertIn("rendered main homepage remains unverified", homepage["application"])
        self.assertIn("not current authorization", (ROOT / "docs/development-planning/README.md").read_text())


    def test_scope_bound_engineering_freedom(self):
        for path, markers in (
            ("AGENTS.md", ("no per-step approval", "reserved merges/releases need specific approval",
                           "Reuse valid pinned context", "block affected action only")),
            ("WORKFLOW.md", ("implement within valid assignment authority",
                             "Continue independent authorized work and phases without reapproval",
                             "diagnose, fix and recheck scoped failures", "No scope expansion")),
            ("GATE.md", ("Use smallest sufficient checks; retain required CI and gates",
                         "Optional review pending or absent need not block",
                         "Required review remains required",
                         "G6 requires separate exact-candidate/base owner approval")),
            ("docs/agent-contract/authority.md", ("do not request it again unless authority expires",
                         "An already authorized reserved action may proceed when its exact conditions hold",
                         "A denied operation must not be bypassed")),
            ("docs/agent-contract/context-loading.md", ("a phase transition alone does not require rereading",
                         "preserve required host and target reads")),
            ("docs/agent-contract/workflows.md", ("new safeguards need a concrete uncovered failure",
                         "why existing checks are insufficient")),
            ("docs/development-planning/evidence-review.md", ("Required review pending or unavailable blocks its affected requirement",
                         "Optional review pending or unavailable does not block sufficient acceptance",
                         "material unresolved findings block affected acceptance")),
            ("docs/development-planning/requirements-scope.md", ("recommendations are not extra approval gates",
                         "Preserve explicit owner and platform requirements")),
            ("docs/development-planning/amendments-revalidation.md", ("do not require a new plan or approval",
                         "New or weakened requirements, changed architecture or expanded resources need applicable owner authority")),
        ):
            for marker in markers:
                self.assertIn(marker, (ROOT / path).read_text())


    def test_practical_engineering_foundation(self):
        for path, markers in (
            ("docs/methodology.md", ("owner's intended outcome and authorized target",
                "not a checklist for every assignment", "No product is required merely because it exists",
                "without repeated approval", "no such gains follow from this guidance alone",
                "keep product-local defects with their product", "Narrow, combine or skip proposed future checkpoints")),
            ("docs/implementation-patterns/selection.md", ("existing adequate implementation",
                "When designing or adopting an installation, resolve all eight installation responsibilities")),
            ("docs/implementation-patterns/adaptation.md", ("Distinguish using an existing capability",
                "without intrinsic peer-specific integration", "never bypass a required dependency or denied operation")),
            ("docs/implementation-patterns/verification.md", ("smallest sufficient verification for affected claims",
                "integration retains all required checks", "optional review alone is not a blocker",
                "reconcile material findings")),
            ("docs/agent-contract/workflows.md", ("not new modes or mandatory sequences",
                "Resume the existing assignment", "Authorized integration uses its existing gates and specific approval")),
            ("docs/README.md", ("Resolve a routine engineering task", "no new checkpoint merely for routine work")),
            ("README.md", ("practical engineering outcomes", "not new layers or runtime")),
        ):
            for marker in markers:
                self.assertIn(marker, (ROOT / path).read_text())
        methodology = (ROOT / "docs/methodology.md").read_text()
        maturity = methodology.split("## Engineering maturity foundation", 1)[1].split("\n## ", 1)[0]
        pillars = (
            "Architectural Maturity",
            "Permanent Installation Architecture",
            "Independent Evolution & Upgrade Reliability",
            "Operational Reliability",
            "Engineering Refinement",
        )
        for pillar in pillars:
            self.assertIn(f"**{pillar}:**", maturity)
        for marker in (
            "[laws](principles.md)",
            "[installation architecture](installation/README.md)",
            "[continuity](installation-lifecycle/continuity.md)",
            "[portable material selection](installation-workflows/distribution-manifest.md)",
            "[ownership-aware upgrades](installation-lifecycle/upgrades.md)",
            "[recovery](installation-lifecycle/recovery.md)",
            "[product evolution and long-term maintenance](#product-evolution-and-long-term-maintenance)",
            "[bounded maintenance](installation-lifecycle/maintenance.md)",
            "actual prerequisites, authority, affected consumers, safe execution",
            "Reconcile partial or uncertain effects before repetition",
            "preserve valid independent work",
            "verify actual changed and retained state",
            "restrict only affected operations",
            "Source readiness is not distribution availability, installation readiness or observed operation.",
            "not maturity levels or additional workflow stages",
            "Use these pillars jointly through the existing single-agent workflow.",
            "A reference correction does not authorize adoption or changes elsewhere.",
            "no universal layout, central registry, mandatory migration engine or synchronized releases",
            "A reference or source-level improvement does not prove upgrade success, behavioral effectiveness or ecosystem reliability.",
            "advanced qualification requires separate owner authority",
        ):
            self.assertIn(marker.lower(), maturity.lower())

        for path, markers in (
            ("docs/agent-contract/authority.md", (
                "effective authority is the intersection",
                "an available write tool is not authorization",
                "a denied operation must not be bypassed through a different tool",
            )),
            ("docs/installation-lifecycle/verification.md", (
                "applicable authority",
                "current revision bindings",
                "preservation requirements",
                "recovery and limitations",
                "execution safeguards",
                "actual outcome and disposition",
            )),
            ("docs/installation-lifecycle/recovery.md", (
                "read back before retry",
                "record partial",
                "record unknown",
                "preserve later work",
                "no blind retry",
                "never silently rewind unrelated records",
            )),
            ("docs/installation-workflows/recovery-verification.md", (
                "planned, blocked, no-op (verified matching intent), completed (verified authorized effects), partial, failed (observed failure) and unknown",
                "reference checkpoint ve-01/02 only",
                "no actual product distribution, installation, execution, interface or behavioral qualification is claimed",
            )),
            ("docs/installation-lifecycle/compatibility.md", (
                "unknown",
                "block affected upgrade",
                "block affected changes, not unrelated authorized operations",
            )),
            ("docs/installation-lifecycle/upgrades.md", (
                "routine upgrades remain on this existing canonical branch",
                "non-force, expected-head publication",
                "never blindly replay, force, reset, delete or rewind later work",
                "do not create a version-named replacement branch",
            )),
            ("docs/adopter-conformance/evidence.md", (
                "reference structural ci establishes reference checks, not actual adopter ve-03/04/05",
                "same-agent assessment",
                "not independent review",
                "fresh-session agent behavior",
            )),
        ):
            doc = (ROOT / path).read_text().lower()
            for marker in markers:
                self.assertIn(marker.lower(), doc)


    def test_intelligent_repository_orientation(self):
        guide = (ROOT / "docs/agent-contract/context-loading.md").read_text()
        section = guide.split("## Orient to the repository", 1)[1].split("## Resume the current task", 1)[0]
        for responsibility in ("Identity", "Purpose", "Structure", "Instructions",
                               "Development state", "Capabilities", "Selectivity", "Readiness"):
            self.assertIn(f"| {responsibility} |", section)
        for marker in ("Names alone do not establish identity or version",
                       "declared purpose, implemented behavior and verified results",
                       "no exhaustive branch or file scan for a routine task",
                       "path-scoped rules", "does not prove completion",
                       "declared, accessible, authorized and ready",
                       "report coverage limits rather than claiming absence",
                       "continue independent authorized work",
                       "No redundant approval or extra orientation gate",
                       "does not establish permission to mutate, merge or publish",
                       "not executed trials or measured efficiency gains"):
            self.assertIn(marker, section)
        for link in ("../installation/discovery.md", "instructions.md",
                     "continuity.md", "../capabilities/discovery.md"):
            self.assertIn(f"]({link})", section)
        self.assertIn("agent-contract/context-loading.md#orient-to-the-repository",
                      (ROOT / "docs/methodology.md").read_text())
        self.assertIn("| Orient to a repository |", (ROOT / "docs/README.md").read_text())


    def test_engineering_reasoning_and_decision_making(self):
        guide = (ROOT / "docs/methodology.md").read_text()
        section = guide.split("## Engineering reasoning and decision-making", 1)[1].split("## Design from the problem", 1)[0]
        for responsibility in ("Objective", "Decomposition", "Evidence", "Alternatives",
                               "Trade-offs", "Priorities", "Autonomy", "Uncertainty",
                               "Adaptation", "Communication"):
            self.assertIn(f"| {responsibility} |", section)
        for marker in ("not as a new phase", "Separate symptoms, plausible causes",
                       "observations, supported inferences, assumptions and unknowns",
                       "do not manufacture options", "Meet mandatory requirements",
                       "actual dependencies", "continue independent authorized work",
                       "Do not expand scope or request redundant approval",
                       "Do not assume missing permission", "revalidate affected claims",
                       "no routine decision transcript or new mandatory record",
                       "not executed trials", "do not establish improved model intelligence"):
            self.assertIn(marker, section)
        for path, markers in (
            ("docs/implementation-patterns/selection.md",
             ("smallest adequate implementation", "No mandatory option count")),
            ("docs/implementation-patterns/verification.md",
             ("correct the supported cause", "Do not weaken a required check")),
            ("docs/agent-contract/workflows.md",
             ("not additional stages", "do not treat engineering judgment as reserved-action approval")),
            ("docs/README.md", ("| Make an engineering decision |",)),
        ):
            doc = (ROOT / path).read_text()
            self.assertIn("methodology.md#engineering-reasoning-and-decision-making", doc)
            for marker in markers:
                self.assertIn(marker, doc)


    def test_context_intelligence_and_continuity(self):
        guide = (ROOT / "docs/agent-contract/context-loading.md").read_text()
        section = guide.split("## Context intelligence", 1)[1].split("## Resume the current task", 1)[0]
        for responsibility in ("Discovery", "Classification", "Relevance", "Authority",
                               "Time", "Compression", "Reuse", "Reconciliation", "Adaptation"):
            self.assertIn(f"| {responsibility} |", section)
        for marker in ("no new state categories", "A category does not confer authority",
                       "verify actual authorization separately", "newer is not necessarily authoritative",
                       "Preserve material requirements", "not required information from the underlying records",
                       "preserve mandatory host and target reads", "preserve source history",
                       "continue independent authorized work", "not a new canonical source",
                       "no claim of measured context savings"):
            self.assertIn(marker, section)
        continuity = (ROOT / "docs/agent-contract/continuity.md").read_text()
        practical = continuity.split("## Practical assignment continuity", 1)[1].split("## Recovery sequence", 1)[0]
        for responsibility in ("Verified progress", "Session succession", "Preservation"):
            self.assertIn(f"| {responsibility} |", practical)
        for marker in ("next permitted action", "not another agent's identity or credentials",
                       "single-Worker conditions", "No mandatory chat archive, meta prompt",
                       "existing authorized records", "not executed trials",
                       "verify an already completed merge instead of repeating it"):
            self.assertIn(marker, practical)
        for path in ("docs/methodology.md", "docs/README.md"):
            doc = (ROOT / path).read_text()
            self.assertIn("agent-contract/context-loading.md#context-intelligence", doc)
            self.assertIn("agent-contract/continuity.md#practical-assignment-continuity", doc)
        views = (ROOT / "docs/persistent-state/representations.md").read_text()
        self.assertIn("no mandatory summary schema, transcript or memory store", views)
        self.assertIn("without deleting meaningful history", views)


    def test_product_design_and_development(self):
        guide = (ROOT / "docs/methodology.md").read_text()
        section = guide.split("## Product design and development", 1)[1].split("## Design from the problem", 1)[0]
        for responsibility in ("Idea", "Identity", "Requirements", "Capabilities",
                               "Architecture", "Modularity", "Technology", "Feasibility",
                               "Sequencing", "Implementation", "Integration", "Verification",
                               "Usability", "Completion", "Evolution"):
            self.assertIn(f"| {responsibility} |", section)
        for marker in ("one-time task", "not authority to create a repository",
                       "observable functional outcomes", "all eight installation responsibilities",
                       "Layers 2–5 independently optional", "intrinsic coupling",
                       "no mandatory stack", "scoped authorized experiments",
                       "not mandatory requirements", "not a substitute for required mechanical functionality",
                       "isolated component success does not prove integrated behavior",
                       "behavioral evidence are distinct", "optional unless requirements justify it",
                       "Engineering acceptance, integration, stable designation, publication and formal qualification remain distinct",
                       "not executed trials", "not a distribution or observed installation"):
            self.assertIn(marker, section)
        for path, markers in (
            ("docs/development-planning/requirements-scope.md",
             ("observable outcomes", "no new mandatory product template")),
            ("docs/development-planning/work-packages.md",
             ("actual dependencies", "avoid arbitrary version counts", "working mechanical functionality")),
            ("docs/implementation-patterns/selection.md",
             ("do not split everything", "No universal stack")),
            ("docs/README.md", ("| Design and develop a product |",)),
        ):
            doc = (ROOT / path).read_text()
            self.assertIn("methodology.md#product-design-and-development", doc)
            for marker in markers:
                self.assertIn(marker, doc)


    def test_adaptive_execution_and_problem_resolution(self):
        guide = (ROOT / "docs/methodology.md").read_text()
        section = guide.split("## Adaptive execution and problem resolution", 1)[1].split("## Design from the problem", 1)[0]
        for responsibility in ("Execution", "Recognition", "Diagnosis", "Root cause",
                               "Adaptation", "Alternatives", "Retry", "Dependencies",
                               "Partial recovery", "Conflict", "Validation", "Environment",
                               "Blockers", "Continuation", "Escalation", "Closure"):
            self.assertIn(f"| {responsibility} |", section)
        for marker in ("pending run is not a failed run", "disabling a required check",
                       "no new plan for routine fixes", "never bypass denial",
                       "inspect uncertain effects before retrying", "stop unchanged unproductive retries",
                       "continue unaffected work in the same single lane",
                       "resume unfinished work, not the entire assignment",
                       "Do not overwrite newer state", "explicitly required checks",
                       "no mandatory resolution ledger", "not executed trials",
                       "no measured troubleshooting"):
            self.assertIn(marker, section)
        for path, markers in (
            ("docs/agent-contract/workflows.md", ("return only affected failed scope", "no additional phase, agent")),
            ("docs/capabilities/failures.md", ("No universal retry count", "not an infinite retry loop")),
            ("docs/cross-harness/execution.md", ("cannot replace required actual execution", "No mandatory fallback chain")),
            ("docs/README.md", ("| Resolve an execution problem |",)),
        ):
            doc = (ROOT / path).read_text()
            self.assertIn("methodology.md#adaptive-execution-and-problem-resolution", doc)
            for marker in markers:
                self.assertIn(marker, doc)


    def test_intelligent_capability_utilization(self):
        guide = (ROOT / "docs/methodology.md").read_text()
        section = guide.split("## Intelligent capability utilization", 1)[1].split("## Design from the problem", 1)[0]
        for responsibility in ("Awareness", "Decomposition", "Discovery", "Understanding",
                               "Relevance", "Readiness", "Selection", "Providers",
                               "Execution models", "Interfaces", "Composition", "Exchange",
                               "Authority", "Results", "Substitution", "Proportionality",
                               "Reuse", "Completion"):
            self.assertIn(f"| {responsibility} |", section)
        for marker in ("no fixed product list", "Unknown is not false or ready",
                       "retain required mechanical operations and checks", "four existing models",
                       "no mandatory CLI beneath MCP", "no intrinsic required or optional peer awareness",
                       "product-neutral inputs and verified outputs", "no shared global state",
                       "transitive permission", "no bypass of denial",
                       "Cached availability is not current readiness", "conclude unnecessary execution",
                       "not executed trials", "No observed interoperability"):
            self.assertIn(marker, section)
        for path, markers in (
            ("docs/capabilities/discovery.md", ("A stale availability observation", "omit unnecessary capabilities")),
            ("docs/capabilities/composition.md", ("one operating agent", "no mandatory combination library")),
            ("docs/capabilities/execution-models.md", ("overlapping existing models", "no denial bypass")),
            ("docs/README.md", ("| Utilize engineering capabilities |",)),
        ):
            doc = (ROOT / path).read_text()
            self.assertIn("methodology.md#intelligent-capability-utilization", doc)
            for marker in markers:
                self.assertIn(marker, doc)


    def test_engineering_quality_and_efficiency(self):
        guide = (ROOT / "docs/methodology.md").read_text()
        section = guide.split("## Engineering quality and efficiency", 1)[1].split("## Design from the problem", 1)[0]
        for responsibility in ("Outcome quality", "Functional correctness", "Implementation quality",
                               "Simplicity", "Reliability", "Maintainability", "Regression preservation",
                               "Usability", "Verification quality", "Evidence integrity",
                               "Work proportionality", "Context efficiency", "Reasoning efficiency",
                               "Tool efficiency", "Compute efficiency", "Verification efficiency",
                               "Rework reduction", "Process efficiency", "Resource intelligence",
                               "Completion efficiency"):
            self.assertIn(f"| {responsibility} |", section)
        for marker in ("take precedence over optimization", "not proof of working required behavior",
                       "concrete uncovered failure", "Do not remove or weaken required assertions",
                       "mandatory host/target reads", "retain exact-revision and required execution",
                       "revalidate affected claims plus all explicitly required checks",
                       "No redundant approvals", "actual comparable observations",
                       "optional metrics are not acceptance gates", "not executed trials",
                       "No mandatory scoring system", "No measured quality"):
            self.assertIn(marker, section)
        law_doc = (ROOT / "docs/principles.md").read_text()
        law = law_doc.split("## Owner-established law: Engineering value over version progression", 1)[1].split("## Qualification", 1)[0]
        for marker in ("BNAI-LAW-ENGINEERING-VALUE-001",
                       "Focus on making BNAI genuinely better, not making its version number look better.",
                       "evidence-supported material risk", "No change, reuse, focused correction",
                       "not a goal, quality measure, maturity signal, stability claim, qualification, publication or authority",
                       "solely to maintain sequence or create an appearance of progress",
                       "no change is a valid engineering outcome",
                       "retain owner-controlled versioning"):
            self.assertIn(marker, law)
        for path in ("STANDARD.md", "CONTRIBUTING.md", "docs/methodology.md"):
            self.assertIn("principles.md#owner-established-law-engineering-value-over-version-progression",
                          (ROOT / path).read_text())
        self.assertIn("[Engineering Value law](STANDARD.md)", (ROOT / "GATE.md").read_text())
        for path, markers in (
            ("docs/implementation-patterns/selection.md", ("concrete uncovered failure", "preserve independent product boundaries")),
            ("docs/implementation-patterns/verification.md", ("Never weaken acceptance", "affected plus explicitly required checks")),
            ("docs/development-planning/evidence-review.md", ("actual comparable observations", "not mandatory scoring")),
            ("docs/README.md", ("| Improve engineering quality and efficiency |",)),
        ):
            doc = (ROOT / path).read_text()
            self.assertIn("methodology.md#engineering-quality-and-efficiency", doc)
            for marker in markers:
                self.assertIn(marker, doc)


    def test_product_evolution_and_long_term_maintenance(self):
        guide = (ROOT / "docs/methodology.md").read_text()
        section = guide.split("## Product evolution and long-term maintenance", 1)[1].split("## Design from the problem", 1)[0]
        for responsibility in ("Identity", "Condition", "Change necessity", "Priorities",
                               "Defect maintenance", "Technical debt", "Simplification",
                               "Dependencies", "Compatibility", "Version evolution",
                               "Documentation", "State preservation", "Upgrades",
                               "Migrations", "Recovery", "History", "Retirement", "Completion"):
            self.assertIn(f"| {responsibility} |", section)
        for marker in ("preservation/no change", "proposed disposition is not authority",
                       "removing applicable requirements needs appropriate approval",
                       "no automatic latest-version update", "Unknown compatibility blocks affected operations",
                       "never silently overwrite installation state", "not necessarily latest",
                       "No generic migration engine", "product rollback is distinct from state rollback",
                       "Git history is not an independent backup guarantee",
                       "retirement is not deletion", "optional improvements need not prolong development",
                       "not executed trials", "No live adopter lifecycle operation"):
            self.assertIn(marker, section)
        for path, markers in (
            ("docs/installation-lifecycle/maintenance.md", ("Keep adequate working material unchanged", "Distinguish installation repair from reusable source evolution")),
            ("docs/installation-lifecycle/upgrades.md", ("do not confer permission to alter an installation", "no automatic adoption of latest")),
            ("docs/implementation-patterns/lifecycle.md", ("retain a working version", "retirement as deletion")),
            ("docs/README.md", ("| Maintain or evolve a product |",)),
        ):
            doc = (ROOT / path).read_text()
            self.assertIn("methodology.md#product-evolution-and-long-term-maintenance", doc)
            for marker in markers:
                self.assertIn(marker, doc)


class HomeProfiles(unittest.TestCase):
    def test_profile_contract(self):
        guide = (ROOT / "docs/installation/homes.md").read_text(encoding="utf8")
        for profile, proof in (("dedicated", "target heads"), ("default", "live default"),
                               ("local", "No Git")):
            rows = [line for line in guide.splitlines() if line.startswith(f"| {profile} |")]
            self.assertEqual(len(rows), 1)
            self.assertIn(proof, rows[0])
        for marker in ("Source only", "Installed", "Ready", "Active", "Blocked",
                       "copied bindings", "expected revision", "fresh-process readback"):
            self.assertIn(marker, guide)


if __name__ == "__main__":
    unittest.main(verbosity=2)
