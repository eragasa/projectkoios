from __future__ import annotations

import hashlib
import json
import shutil
import threading
import urllib.request
from pathlib import Path, PurePosixPath

import pytest
from projectkoios.repository.console import RepositoryTaskEditor
from projectkoios.repository.console.editor import (
    _repository_task_console_server,
)

_SOURCE_PATH = PurePosixPath("specs/json/tasks/semantic-documents.json")


def _repository(tmp_path: Path) -> Path:
    repository_root = Path(__file__).parents[5]
    destination = tmp_path / "repository"
    required = (
        PurePosixPath("specs/json/document-families/configuration.json"),
        PurePosixPath("specs/json/document-families/schema/v0/schema.json"),
        PurePosixPath("specs/json/tasks/schema/v0/schema.json"),
        _SOURCE_PATH,
    )
    for relative in required:
        target = destination.joinpath(*relative.parts)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(repository_root.joinpath(*relative.parts), target)
    source = json.loads(destination.joinpath(*_SOURCE_PATH.parts).read_bytes())
    for material in source["source_materials"]:
        relative = PurePosixPath(material["repository_path"])
        target = destination.joinpath(*relative.parts)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(repository_root.joinpath(*relative.parts), target)
    shutil.copytree(
        repository_root / "dist/typescript/projectkoios",
        destination / "dist/typescript/projectkoios",
    )
    return destination


def test__editor__lists_and_reads_repository_task_documents(
    tmp_path: Path,
) -> None:
    root = _repository(tmp_path)
    editor = RepositoryTaskEditor(repository_root=root)

    assert _SOURCE_PATH in editor.list_documents()
    document = editor.read_document(source_path=_SOURCE_PATH)

    assert document.source_path == _SOURCE_PATH
    assert (
        document.source_sha256
        == hashlib.sha256(document.source_text.encode()).hexdigest()
    )
    assert document.transcript.title.startswith(
        "Establish the presentation-neutral semantic document algebra"
    )


def test__editor__previews_unsaved_source_without_mutating_authority(
    tmp_path: Path,
) -> None:
    root = _repository(tmp_path)
    editor = RepositoryTaskEditor(repository_root=root)
    source_path = root.joinpath(*_SOURCE_PATH.parts)
    authoritative = source_path.read_text()
    values = json.loads(authoritative)
    values["title"] = "Preview-only title"
    candidate = json.dumps(values, indent=2) + "\n"

    preview = editor.preview_document(
        source_path=_SOURCE_PATH,
        source_text=candidate,
    )

    assert preview.transcript.title == "Preview-only title"
    assert source_path.read_text() == authoritative


def test__editor__rejects_invalid_unsaved_source(tmp_path: Path) -> None:
    root = _repository(tmp_path)
    editor = RepositoryTaskEditor(repository_root=root)

    with pytest.raises(Exception, match="title"):
        editor.preview_document(
            source_path=_SOURCE_PATH,
            source_text='{"title": "incomplete"}\n',
        )


def test__editor__saves_json_and_generated_markdown(tmp_path: Path) -> None:
    root = _repository(tmp_path)
    editor = RepositoryTaskEditor(repository_root=root)
    opened = editor.read_document(source_path=_SOURCE_PATH)
    values = json.loads(opened.source_text)
    values["title"] = "Edited semantic document task plan"
    candidate = json.dumps(values, indent=2) + "\n"

    saved = editor.save_document(
        source_path=_SOURCE_PATH,
        source_text=candidate,
        expected_sha256=opened.source_sha256,
    )

    assert saved.transcript.title == "Edited semantic document task plan"
    assert root.joinpath(*_SOURCE_PATH.parts).read_text() == candidate
    rendered = root.joinpath("docs/tasks/semantic-documents.md").read_text()
    assert "# Edited semantic document task plan\n" in rendered


def test__editor__serves_safe_unsaved_semantic_review(tmp_path: Path) -> None:
    root = _repository(tmp_path)
    server = _repository_task_console_server(
        repository_root=root,
        host="127.0.0.1",
        port=0,
    )
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, port = server.server_address
    base_url = f"http://{host}:{port}"
    try:
        with urllib.request.urlopen(base_url + "/") as response:
            assert response.status == 200
            assert response.headers["x-content-type-options"] == "nosniff"
            assert response.headers["content-security-policy"] == (
                "default-src 'self'; script-src 'self'; style-src 'self'; "
                "object-src 'none'; base-uri 'none'; frame-ancestors 'none'"
            )
        source = json.loads(root.joinpath(*_SOURCE_PATH.parts).read_bytes())
        source["title"] = "Unsaved HTTP preview"
        request = urllib.request.Request(
            base_url + "/api/preview",
            data=json.dumps(
                {
                    "source_path": _SOURCE_PATH.as_posix(),
                    "source_text": json.dumps(source, indent=2) + "\n",
                }
            ).encode(),
            method="POST",
            headers={"content-type": "application/json"},
        )
        with urllib.request.urlopen(request) as response:
            preview = json.load(response)
        assert preview["transcript"]["title"] == "Unsaved HTTP preview"
        source_path = root.joinpath(*_SOURCE_PATH.parts)
        authoritative_bytes = source_path.read_bytes()
        authoritative = json.loads(authoritative_bytes)
        assert authoritative["title"] != "Unsaved HTTP preview"

        save_request = urllib.request.Request(
            base_url + "/api/document",
            data=json.dumps(
                {
                    "source_path": _SOURCE_PATH.as_posix(),
                    "source_text": json.dumps(source, indent=2) + "\n",
                    "expected_sha256": hashlib.sha256(
                        authoritative_bytes
                    ).hexdigest(),
                }
            ).encode(),
            method="PUT",
            headers={"content-type": "application/json"},
        )
        with urllib.request.urlopen(save_request) as response:
            saved = json.load(response)
        assert saved["transcript"]["title"] == "Unsaved HTTP preview"
        assert json.loads(source_path.read_bytes())["title"] == (
            "Unsaved HTTP preview"
        )
        assert (
            "# Unsaved HTTP preview"
            in root.joinpath("docs/tasks/semantic-documents.md").read_text()
        )
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def test__editor__rejects_stale_save(tmp_path: Path) -> None:
    root = _repository(tmp_path)
    editor = RepositoryTaskEditor(repository_root=root)
    opened = editor.read_document(source_path=_SOURCE_PATH)

    with pytest.raises(ValueError, match="changed since it was opened"):
        editor.save_document(
            source_path=_SOURCE_PATH,
            source_text=opened.source_text,
            expected_sha256="0" * 64,
        )
