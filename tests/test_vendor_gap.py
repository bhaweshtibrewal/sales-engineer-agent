import contextlib
import importlib.util
import io
import pathlib
import tempfile

S = pathlib.Path(__file__).resolve().parents[1] / "skills/sales-engineer-agent/scripts"
spec = importlib.util.spec_from_file_location("vendor_gap", S / "vendor_gap.py")
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
PAGE = "This is the privacy page of an invented company. We use Stripe to take payments. "


def run(files, page=PAGE):
    out, err = io.StringIO(), io.StringIO()
    with tempfile.TemporaryDirectory() as tmp:
        repo = pathlib.Path(tmp, "repo")
        repo.mkdir()
        for name, text in files.items():
            p = repo / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(text if isinstance(text, bytes) else text.encode())
        pg = pathlib.Path(tmp, "page.txt")
        pg.write_text(page, encoding="utf-8")
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = v.main(["--repo", str(repo), "--page", str(pg)])
    return rc, out.getvalue(), err.getvalue()


def test_sample_app():
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = v.main(["--sample"])
    gap = out.getvalue().split("ON BOTH")[0]
    assert rc == 1
    assert [l.split("  ")[1] for l in gap.splitlines()[1:] if l.strip()] == ["Google Analytics", "OpenAI", "PostHog", "Resend", "Sentry"]
    assert "Mailchimp" in out.getvalue().split("NOT SEEN IN THE CODE")[1]
    assert "Seen in .env.example" in gap  # the name with the dot is back


def test_empty_page_and_empty_folder_compare_nothing():
    for files, page in (({"package.json": '{"dependencies":{"openai":"1"}}'}, ""), ({}, PAGE), ({"notes.md": "openai"}, PAGE)):
        rc, out, err = run(files, page)
        assert rc == 2 and out == "" and err


def test_one_package_that_is_listed():
    rc, out, _ = run({"package.json": '{"dependencies":{"stripe":"14.0.0"}}'})
    assert rc == 0 and "none of the" in out and "cannot see tools you use by" in out


def test_broken_and_unreadable_files_are_named():
    rc, out, _ = run({"package.json": '{"dependencies": {"openai": "1",}}', "src/a.js": b"\xff\xfe\x00bad"})
    assert rc == 1 and "package.json" in out and "src/a.js" in out and "COULD NOT READ" in out


def test_quotes_commas_versions_and_comments():
    rc, out, _ = run({"requirements.txt": '# posthog is gone\nopenai==1,234.50  # "sentry-sdk"\nboto3>=2026.12.31\n'})
    gap = out.split("ON YOUR PAGE, NOT")[0]
    assert rc == 1 and "OpenAI" in gap and "Amazon Web Services" in gap and "PostHog" not in gap and "Sentry" not in gap


def test_values_are_never_printed_and_a_real_env_is_never_opened():
    rc, out, _ = run({".env": "OPENAI_API_KEY=realvalue\n", ".env.example": "RESEND_API_KEY=placeholdervalue\n"})
    assert rc == 1 and "Resend" in out and "OpenAI" not in out and "value" not in out.replace("placeholder", "")


def test_only_visible_text_counts_as_named():
    rc, out, _ = run({"package.json": '{"dependencies":{"posthog-js":"1"}}'}, PAGE + '<script src="https://posthog.com/x.js">PostHog</script><p>More text</p>')
    assert rc == 1 and "PostHog" in out.split("ON YOUR PAGE, NOT SEEN")[0]


def test_developer_tools_and_installed_packages_do_not_count():
    rc, out, _ = run({"package.json": '{"dependencies":{"stripe":"1"},"devDependencies":{"openai":"1"}}', "node_modules/x/package.json": '{"dependencies":{"twilio":"1"}}'})
    assert rc == 0 and "OpenAI" not in out and "Twilio" not in out
