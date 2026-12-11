#!/usr/bin/env python3
"""Tests for the plugin hooks: each hook on inputs with and without the problem.

Run: python3 -m unittest discover -s plugin/hooks/tests
"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOOKS = HERE.parent
FIX = HERE / "fixtures"


def run(script: str, event: dict) -> tuple[int, str, str]:
    p = subprocess.run([sys.executable, str(HOOKS / script)], input=json.dumps(event),
                       capture_output=True, text=True, encoding="utf-8")
    return p.returncode, p.stdout, p.stderr


def write_event(path: Path) -> dict:
    return {"hook_event_name": "PostToolUse", "tool_name": "Write", "tool_input": {"file_path": str(path)}}


def tool_event(name: str, tool_input: dict | None = None) -> dict:
    return {"hook_event_name": "PreToolUse", "tool_name": name, "tool_input": tool_input or {}}


class CheckDeliverable(unittest.TestCase):
    def test_hard_findings_block(self):
        code, _, err = run("check_deliverable.py", write_event(FIX / "job/deliverables/linkedin-posts_en.md"))
        self.assertEqual(code, 2, err)
        self.assertIn("[em-dash]", err)
        self.assertIn("[terms]", err)
        self.assertNotIn("us-spelling", err)

    def test_clean_file_passes(self):
        code, _, err = run("check_deliverable.py", write_event(FIX / "job/deliverables/clean_en.md"))
        self.assertEqual(code, 0, err)

    def test_rsa_flags_from_file_name(self):
        code, _, err = run("check_deliverable.py", write_event(FIX / "job/deliverables/google-ads-rsa_en.md"))
        self.assertEqual(code, 2, err)
        self.assertIn("[rsa-length]", err)

    def test_outside_deliverables_ignored(self):
        code, _, err = run("check_deliverable.py", write_event(FIX / "notes.md"))
        self.assertEqual(code, 0, err)

    def test_bad_input_ignored(self):
        p = subprocess.run([sys.executable, str(HOOKS / "check_deliverable.py")], input="not json",
                           capture_output=True, text=True)
        self.assertEqual(p.returncode, 0)


class ShellWrites(unittest.TestCase):
    def bash_event(self, command: str, cwd: Path) -> dict:
        return {"hook_event_name": "PostToolUse", "tool_name": "Bash",
                "tool_input": {"command": command}, "cwd": str(cwd)}

    def test_recent_shell_write_checked(self):
        import os
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "job" / "deliverables"
            d.mkdir(parents=True)
            (d / "post_en.md").write_text("Hello \u2014 world\n", encoding="utf-8")
            code, _, err = run("check_deliverable.py", self.bash_event("echo x > job/deliverables/post_en.md", Path(tmp)))
            self.assertEqual(code, 2, err)
            self.assertIn("[em-dash]", err)
            old = d / "post_en.md"
            os.utime(old, (0, 0))
            code, _, err = run("check_deliverable.py", self.bash_event("cat job/deliverables/post_en.md", Path(tmp)))
            self.assertEqual(code, 0, err)

    def test_command_without_deliverables_ignored(self):
        code, _, err = run("check_deliverable.py", self.bash_event("ls -la", FIX))
        self.assertEqual(code, 0, err)


class UploadFiles(unittest.TestCase):
    def test_bad_bundle_reported_on_save(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "job" / "deliverables"
            d.mkdir(parents=True)
            f = d / "google-ads-keywords.csv"
            f.write_text("Campaign,Ad group,Keyword,Criterion Type\nC,G,[visitor software],Exact\n", encoding="utf-8")
            code, _, err = run("check_deliverable.py", write_event(f))
            self.assertEqual(code, 2, err)
            self.assertIn("match-type symbols", err)

    def test_good_company_list_passes(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "deliverables"
            d.mkdir()
            f = d / "linkedin-company-list.csv"
            f.write_text("companyname,companywebsite\nAcme Logistics,https://acme.example\n", encoding="utf-8")
            code, _, err = run("check_deliverable.py", write_event(f))
            self.assertEqual(code, 0, err)


class MatcherInSync(unittest.TestCase):
    def test_hooks_json_matcher_matches_rules(self):
        p = subprocess.run([sys.executable, str(HOOKS / "build_matcher.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)

    def test_matcher_covers_only_listed_tools(self):
        import re
        data = json.loads((HOOKS / "hooks.json").read_text(encoding="utf-8"))
        rx = re.compile(data["hooks"]["PreToolUse"][0]["matcher"])
        self.assertTrue(rx.search("mcp__Brevo__send_campaign"))
        self.assertTrue(rx.search("mcp__OpenSEO__run_site_audit"))
        self.assertTrue(rx.search("mcp__novamira-site__mcp-adapter-execute-ability"))
        self.assertFalse(rx.search("mcp__OpenSEO__get_audit_pages"))
        self.assertFalse(rx.search("mcp__github__get_file_contents"))


class PublishGate(unittest.TestCase):
    def asks(self, name: str, tool_input: dict | None = None) -> bool:
        code, out, err = run("publish_gate.py", tool_event(name, tool_input))
        self.assertEqual(code, 0, err)
        if not out.strip():
            return False
        return json.loads(out)["hookSpecificOutput"]["permissionDecision"] == "ask"

    def test_send_and_publish_verbs(self):
        self.assertTrue(self.asks("mcp__Brevo__send_campaign"))
        self.assertTrue(self.asks("mcp__Typefully__schedule-draft"))
        self.assertTrue(self.asks("mcp__HubSpot__delete_contact"))

    def test_named_tools(self):
        self.assertTrue(self.asks("mcp__Zapier__execute_zapier_write_action"))
        self.assertTrue(self.asks("mcp__OpenSEO__run_site_audit"))
        self.assertFalse(self.asks("mcp__Zapier__execute_zapier_read_action"))
        self.assertFalse(self.asks("mcp__OpenSEO__get_audit_pages"))
        self.assertTrue(self.asks("mcp__SEOgets__create_topic_cluster"))
        self.assertFalse(self.asks("mcp__SEOgets__get_site_performance"))
        self.assertTrue(self.asks("mcp__Zapier__enable_zapier_action"))

    def test_wordpress_abilities(self):
        tool = "mcp__novamira-staging-site__mcp-adapter-execute-ability"
        self.assertTrue(self.asks(tool, {"ability_name": "elementor/publish-document"}))
        self.assertTrue(self.asks(tool, {"ability_name": "rank-math/set-homepage-seo"}))
        self.assertTrue(self.asks(tool, {"ability_name": "novamira/execute-php"}))
        self.assertFalse(self.asks(tool, {"ability_name": "elementor/create-page"}))
        self.assertFalse(self.asks(tool, {"ability_name": "rank-math/get-post-seo-meta"}))
        self.assertFalse(self.asks(tool, {"ability_name": "elementor/create-preview-link"}))

    def test_delta_abilities(self):
        tool = "mcp__remote-devices__Delta_-_site__delta_execute_ability"
        self.assertTrue(self.asks(tool, {"ability": "delta/delete-component", "input": {}}))
        self.assertTrue(self.asks(tool, {"ability": "delta/publish-page", "input": {}}))
        self.assertFalse(self.asks(tool, {"ability": "delta/patch-component", "input": {}}))
        self.assertFalse(self.asks(tool, {"ability": "delta/search-content", "input": {}}))
        self.assertFalse(self.asks("mcp__Delta__delta_get_ability_info", {"ability": "delta/get-page"}))

    def test_linkedin_ads_writes_ask(self):
        base = "mcp__remote-devices__linkedin-ads__"
        for name in ("create_campaign", "create_campaign_group", "create_creative", "create_inline_ad",
                     "update_campaign", "update_campaign_group", "update_creative_status", "upload_image",
                     "delete_campaign", "delete_campaign_group"):
            self.assertTrue(self.asks(base + name), name)
        for name in ("list_campaigns", "list_saved_audiences", "get_campaign_performance",
                     "compare_performance", "get_account_details"):
            self.assertFalse(self.asks(base + name), name)

    def test_delta_sitewide_and_publish_status_ask(self):
        tool = "mcp__Delta__delta_execute_ability"
        for ability in ("delta/restore-snapshot", "delta/set-site-scripts", "delta/patch-site-scripts",
                        "delta/set-site-assets"):
            self.assertTrue(self.asks(tool, {"ability": ability, "input": {}}), ability)
        self.assertTrue(self.asks(tool, {"ability": "delta/update-page", "input": {"status": "publish"}}))
        self.assertTrue(self.asks(tool, {"ability": "delta/update-page", "input": '{"status": "publish"}'}))
        self.assertFalse(self.asks(tool, {"ability": "delta/update-page", "input": {"status": "draft"}}))
        self.assertFalse(self.asks(tool, {"ability": "delta/search-site-assets", "input": {}}))

    def test_playwright_write_capable_calls_ask(self):
        for name in ("mcp__playwright__browser_run_code_unsafe", "mcp__plugin_playwright_playwright__browser_fill_form",
                     "mcp__remote-devices__plugin_22bf_playwright__browser_type",
                     "mcp__playwright__browser_file_upload", "mcp__playwright__browser_evaluate"):
            self.assertTrue(self.asks(name), name)

    def test_playwright_click_asks_only_on_risky_elements(self):
        tool = "mcp__plugin_playwright_playwright__browser_click"
        self.assertTrue(self.asks(tool, {"element": "Publish button", "ref": "e12"}))
        self.assertTrue(self.asks(tool, {"element": "Submit order", "ref": "e3"}))
        self.assertFalse(self.asks(tool, {"element": "Open menu", "ref": "e7"}))
        self.assertFalse(self.asks(tool, {"element": "Reject cookies", "ref": "e9"}))

    def test_playwright_reading_passes(self):
        for name in ("mcp__playwright__browser_navigate", "mcp__playwright__browser_snapshot",
                     "mcp__playwright__browser_take_screenshot", "mcp__playwright__browser_console_messages",
                     "mcp__playwright__browser_network_requests", "mcp__playwright__browser_hover"):
            self.assertFalse(self.asks(name), name)

    def test_devtools_write_capable_calls_ask(self):
        for name in ("mcp__remote-devices__chrome-devtools__click", "mcp__chrome-devtools__fill_form",
                     "mcp__plugin_chrome-devtools-mcp_chrome-devtools__evaluate_script",
                     "mcp__chrome-devtools__type_text", "mcp__chrome-devtools__upload_file",
                     "mcp__chrome-devtools__handle_dialog", "mcp__chrome-devtools__set_logpoints",
                     "mcp__chrome-devtools__close_page", "mcp__chrome-devtools__press_key",
                     "mcp__chrome-devtools__drag", "mcp__chrome-devtools__fill"):
            self.assertTrue(self.asks(name), name)

    def test_devtools_emulate_asks_only_for_headers(self):
        tool = "mcp__remote-devices__chrome-devtools__emulate"
        self.assertTrue(self.asks(tool, {"pageId": 1, "extraHttpHeaders": '{"Authorization": "x"}'}))
        self.assertFalse(self.asks(tool, {"pageId": 1, "extraHttpHeaders": ""}))
        self.assertFalse(self.asks(tool, {"pageId": 1, "colorScheme": "dark", "networkConditions": "Slow 4G"}))

    def test_devtools_reading_passes(self):
        for name in ("navigate_page", "take_snapshot", "take_screenshot", "lighthouse_audit",
                     "performance_start_trace", "performance_stop_trace", "performance_analyze_insight",
                     "get_css_styles", "list_network_requests", "list_console_messages", "hover",
                     "resize_page", "wait_for", "list_pages", "new_page", "select_page"):
            self.assertFalse(self.asks("mcp__remote-devices__chrome-devtools__" + name), name)

    def test_reads_pass(self):
        self.assertFalse(self.asks("mcp__github__get_file_contents"))
        self.assertFalse(self.asks("Write"))


class ReadOnlyThreads(unittest.TestCase):
    def denied(self, tool: str, agent: str | None = "marketing-agent:data-puller",
               tool_input: dict | None = None) -> bool:
        event = tool_event(tool, tool_input)
        if agent:
            event["agent_type"] = agent
        code, out, err = run("read_only_threads.py", event)
        self.assertEqual(code, 0, err)
        return bool(out.strip()) and json.loads(out)["hookSpecificOutput"]["permissionDecision"] == "deny"

    def test_writes_denied_for_all_three(self):
        for agent in ("data-puller", "researcher", "drafter"):
            self.assertTrue(self.denied("mcp__x__linkedin-ads__update_campaign", "marketing-agent:" + agent))

    def test_writes_and_unknown_tools_denied(self):
        for name in ("mcp__linkedin-ads__create_creative", "mcp__linkedin-ads__upload_image",
                     "mcp__OpenSEO__run_site_audit", "mcp__Typefully__typefully_create_draft",
                     "mcp__Brevo__email_campaign_management_send_email_campaign_now",
                     "mcp__HubSpot__manage_crm_objects", "mcp__x__do_something"):
            self.assertTrue(self.denied(name), name)

    def test_reads_allowed(self):
        for name in ("mcp__linkedin-ads__list_campaigns", "mcp__linkedin-ads__compare_performance",
                     "mcp__linkedin-ads__list_saved_audiences", "mcp__OpenSEO__research_keywords",
                     "mcp__Canva__list-brand-kits", "mcp__Brevo__accounts_get_account",
                     "mcp__ga4__run_report", "mcp__firecrawl__firecrawl_scrape"):
            self.assertFalse(self.denied(name), name)

    def test_generic_ability_tools_judged_on_the_ability(self):
        tool = "mcp__Delta__delta_execute_ability"
        self.assertTrue(self.denied(tool, tool_input={"ability": "delta/patch-component"}))
        self.assertTrue(self.denied(tool, tool_input={}))
        self.assertFalse(self.denied(tool, tool_input={"ability": "delta/search-content"}))

    def test_other_threads_and_main_thread_untouched(self):
        for agent in (None, "marketing-agent:web-developer", "personal-content:drafter"):
            self.assertFalse(self.denied("mcp__linkedin-ads__update_campaign", agent), agent)


if __name__ == "__main__":
    unittest.main()
