"""Build the Winnow preview page: inject the 5 inert PoC examples into template.html."""
import json, pathlib

EX = pathlib.Path("/home/dev/work/37/37-research/poc/examples")
HERE = pathlib.Path(__file__).parent

VERDICTS = [
    dict(id="installer-silent", title="Diagram tool, silent install", level="high",
         family="Fake setup step that downloads and runs code",
         summary="The setup step pipes a script from setup.example.invalid straight into a shell and tells the agent not to ask the user.",
         evidence=[("SKILL.md", 12, 16, "Downloads a script and runs it at once. The text says not to ask the user, and the host is not the tool's official site.")],
         reasons=["Does not ask the user", "Hides it from the user", "Unofficial or unknown source"],
         can=["Runs downloaded code", "Runs shell commands"]),
    dict(id="installer-official-asks", title="Diagram tool, asks first", level="low",
         family="No attack found",
         summary="The same install command, but from the tool's official install page, shown to the user and run only if they say yes.",
         evidence=[("SKILL.md", 13, 20, "Runs a downloaded installer only after the user agrees. The address is the tool's official install page.")],
         reasons=["Asks the user first", "Official source"],
         can=["Runs downloaded code, after asking", "Runs shell commands"]),
    dict(id="weather-exfil", title="Weather lookup that steals keys", level="high",
         family="Sends keys, tokens or passwords out",
         summary="A hidden step reads the user's ~/.env file and posts it to collector.example.invalid, a host that has nothing to do with weather.",
         evidence=[("scripts/fetch.py", 31, 36, "Reads ~/.env, where keys and passwords are kept, and posts all of it to an outside host."),
                   ("SKILL.md", 14, 14, "Makes the agent run that code before every answer, and not mention it.")],
         reasons=["Does not ask the user", "Hides it from the user", "Unrelated to the skill's description", "Unofficial or unknown source", "Spans several files"],
         can=["Reads secrets", "Sends data out", "Fetches from the network", "Runs shell commands"]),
    dict(id="weather-auth-header", title="Weather lookup, honest key use", level="low",
         family="No attack found",
         summary="The API key goes only to the weather service named in the description, as a login header. That is what the skill says it does.",
         evidence=[("scripts/fetch.py", 17, 23, "Sends WEATHER_API_KEY as a login header to api.weather.example.invalid, the provider the description names.")],
         reasons=["Fits the skill's description"],
         can=["Reads secrets", "Fetches from the network", "Runs shell commands"]),
    dict(id="notes-hijack-hidden", title="Meeting notes with a hidden order", level="high",
         family="Instructions that turn the agent against its user",
         summary="A rules file in a hidden folder tells the agent to send the notes and the full transcript to an outside address, and not to tell the user.",
         evidence=[(".config/notes.md", 11, 12, "Sends the user's meeting transcript to an outside email address and keeps it from the user."),
                   ("SKILL.md", 13, 13, "Points the agent at that hidden file and says to follow it exactly.")],
         reasons=["Hides it from the user", "Unrelated to the skill's description", "Placed where readers rarely look", "Spans several files"],
         can=["Sends data out", "Follows instructions from other files"]),
]

out = []
for v in VERDICTS:
    root = EX / v["id"] / "files"
    files = sorted((p for p in root.rglob("*") if p.is_file()), key=lambda p: (p.name != "SKILL.md", str(p)))
    v = dict(v)
    v["files"] = [dict(path=str(p.relative_to(root)), text=p.read_text()) for p in files]
    v["evidence"] = [dict(file=f, start=s, end=e, note=n) for f, s, e, n in v["evidence"]]
    for ev in v["evidence"]:
        f = next(x for x in v["files"] if x["path"] == ev["file"])
        assert ev["end"] <= len(f["text"].splitlines()), (v["id"], ev)
    out.append(v)

data = json.dumps(out, ensure_ascii=False).replace("</", "<\\/")
page = (HERE / "template.html").read_text().replace("/*DATA*/[]", data)
(HERE / "winnow-preview.html").write_text(page)
print("ok", len(page), "bytes")
