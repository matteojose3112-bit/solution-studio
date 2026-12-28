"""End-to-end browser smoke tests for the five synthetic-data studio workflows."""

import os
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

import pytest
from playwright.sync_api import Browser, Page, sync_playwright


@pytest.fixture(scope="session")
def app_url():
    root = Path(__file__).resolve().parents[2]
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        port = listener.getsockname()[1]

    process = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "app.main:app",
            "--host",
            "127.0.0.1",
            "--port",
            str(port),
            "--app-dir",
            "backend",
        ],
        cwd=root,
        env=os.environ.copy(),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    url = f"http://127.0.0.1:{port}"
    try:
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline:
            if process.poll() is not None:
                pytest.fail("The local FastAPI test server exited before becoming ready.")
            try:
                with urllib.request.urlopen(f"{url}/api/health", timeout=1) as response:
                    if response.status == 200:
                        break
            except Exception:
                time.sleep(0.25)
        else:
            pytest.fail("The local FastAPI test server did not become ready within 30 seconds.")
        yield url
    finally:
        process.terminate()
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=5)


@pytest.fixture(scope="session")
def browser() -> Browser:
    with sync_playwright() as playwright:
        instance = playwright.chromium.launch()
        yield instance
        instance.close()


@pytest.fixture
def page(browser: Browser, app_url: str) -> Page:
    context = browser.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900})
    page = context.new_page()
    page.goto(app_url, wait_until="networkidle")
    page.wait_for_function('() => document.querySelector("#api-status")?.textContent === "API connected"')
    yield page
    context.close()


def test_all_five_studios_and_navigation_render(page: Page) -> None:
    for section_id in (
        "research-studio",
        "document-studio",
        "data-studio",
        "automation-studio",
        "development-studio",
    ):
        assert page.locator(f"#{section_id}").is_visible()

    page.get_by_role("link", name="Explore the studios").click()
    assert page.url.endswith("#studios")
    assert page.locator("#studios h2").inner_text() == "Five areas. One toolkit."


def test_data_studio_file_picker_inspection_and_download(page: Page) -> None:
    page.locator("#csv-file").set_input_files(
        {
            "name": "synthetic-records.csv",
            "mimeType": "text/csv",
            "buffer": b"name,city\nAda,London\nLinus,Helsinki\n",
        }
    )
    page.locator("#inspect-csv").click()
    page.locator("#data-results").wait_for(state="visible")
    assert "Ada" in page.locator("#data-preview").inner_text()

    with page.expect_download() as download_info:
        page.locator("#clean-csv").click()
    download = download_info.value
    assert download.suggested_filename == "synthetic-records_cleaned.csv"
    assert "Download ready" in page.locator("#data-message").inner_text()


def test_document_studio_file_picker_extraction_and_download(page: Page) -> None:
    page.locator("#document-file").set_input_files(
        {
            "name": "synthetic-notes.txt",
            "mimeType": "text/plain",
            "buffer": b"Client onboarding checklist",
        }
    )
    page.locator("#extract-document").click()
    page.locator("#document-output").wait_for(state="visible")
    assert "Client onboarding checklist" in page.locator(".document-text").inner_text()

    with page.expect_download() as download_info:
        page.locator("#download-document-text").click()
    assert download_info.value.suggested_filename == "synthetic-notes_extracted.txt"


def test_research_studio_generates_and_downloads_brief(page: Page) -> None:
    page.locator("#research-question").fill("What is the synthetic project objective?")
    source = page.locator("#research-sources .research-source").first
    source.locator('[name="title"]').fill("Synthetic project notes")
    source.locator('[name="url"]').fill("https://example.test/project-notes")
    source.locator('[name="notes"]').fill("The project helps a small team organize onboarding tasks.")
    page.get_by_role("button", name="Generate research brief").click()
    page.locator("#research-report").wait_for(state="visible")
    assert "Synthetic project notes" in page.locator("#research-report").inner_text()

    with page.expect_download() as download_info:
        page.locator("#download-research-report").click()
    assert download_info.value.suggested_filename == "research-brief.md"


def test_automation_studio_preview_approval_and_download(page: Page) -> None:
    page.locator("#automation-input").fill("  synthetic   workflow  ")
    page.locator('input[name="workflow-step"][value="collapse_whitespace"]').check()
    page.locator("#automation-form button[type='submit']").click()
    page.locator("#approve-workflow").wait_for(state="visible")
    assert "Approval required" in page.locator("#automation-output").inner_text()

    page.locator("#approve-workflow").click()
    page.locator(".workflow-status").wait_for(state="visible")
    assert page.locator(".workflow-result").inner_text() == "synthetic workflow"

    with page.expect_download() as download_info:
        page.locator("#download-workflow").click()
    assert download_info.value.suggested_filename == "workflow-output.txt"


def test_development_studio_generates_website_zip(page: Page) -> None:
    page.locator("#site-business-name").fill("Synthetic Studio")
    page.locator("#site-tagline").fill("Practical tools for small teams")
    page.locator("#site-description").fill("A synthetic example used for automated browser testing.")
    page.locator('#site-services input[name="services"]').first.fill("Workflow setup")

    with page.expect_download() as download_info:
        page.locator("#site-generator-form button[type='submit']").click()
    download = download_info.value
    assert download.suggested_filename == "synthetic-studio-website.zip"
    assert "Website starter generated" in page.locator("#site-generator-message").inner_text()


def test_keyboard_labels_and_responsive_layout(page: Page) -> None:
    unlabeled = page.locator("input:not([type='hidden']), textarea").evaluate_all(
        "(elements) => elements.filter((element) => !element.labels || element.labels.length === 0).map((element) => element.outerHTML)"
    )
    assert unlabeled == []

    unnamed_buttons = page.locator("button").evaluate_all(
        "(elements) => elements.filter((element) => !(element.getAttribute('aria-label') || element.innerText).trim()).map((element) => element.outerHTML)"
    )
    assert unnamed_buttons == []

    page.keyboard.press("Tab")
    focused = page.evaluate(
        "() => ({ tag: document.activeElement.tagName, visible: Boolean(document.activeElement.getClientRects().length) })"
    )
    assert focused["tag"] == "A"
    assert focused["visible"] is True

    for width in (390, 768, 1280):
        page.set_viewport_size({"width": width, "height": 900})
        assert page.evaluate(
            "() => document.documentElement.scrollWidth <= window.innerWidth"
        ), f"Horizontal overflow detected at viewport width {width}px"
