"""Repository-local Tasks JSON editor and semantic review console."""

from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import os
import tempfile
from dataclasses import dataclass
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path, PurePosixPath
from typing import cast
from urllib.parse import parse_qs, urlparse

import jsonschema  # type: ignore[import-untyped]
from projectkoios.docs.configuration import (
    DocumentFamily,
    DocumentFamilyConfiguration,
    DocumentFamilyName,
)
from projectkoios.docs.semantic.transcript import SemanticTranscript
from projectkoios.docs.validator import MAX_INPUT_BYTES, JsonDocumentValidator
from projectkoios.repository.console.projection import (
    compose_repository_task_transcript,
)
from projectkoios.tasks.docs.index import TasksDocumentIndex
from projectkoios.tasks.docs.renderer import TasksDocumentRenderer
from projectkoios.tasks.docs.validator import TasksDocumentValidator

_CONFIGURATION_PATH = PurePosixPath(
    "specs/json/document-families/configuration.json"
)
_CONFIGURATION_SCHEMA_PATH = PurePosixPath(
    "specs/json/document-families/schema/v0/schema.json"
)
_TASK_SOURCE_ROOT = PurePosixPath("specs/json/tasks")
_CONSOLE_HTML = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Project Koios Repository Console</title>
  <link rel="stylesheet" href="/console.css">
</head>
<body>
  <div id="repository-console"></div>
  <script type="module" src="/console.js"></script>
</body>
</html>
"""
_CONSOLE_BOOTSTRAP = """import {
  mountRepositoryTaskConsole
} from "/modules/repository/console/editor.js";
await mountRepositoryTaskConsole(
  document.querySelector("#repository-console")
);
"""
_CONSOLE_CSS = """:root {
  color-scheme: light dark;
  font-family: Inter, system-ui, sans-serif;
}
body { margin: 0; }
.pk-console {
  display: grid;
  grid-template-rows: auto 1fr;
  height: 100vh;
}
.pk-toolbar {
  align-items: center;
  border-bottom: 1px solid #7775;
  display: flex;
  gap: .75rem;
  padding: .75rem;
}
.pk-toolbar select { flex: 1; max-width: 42rem; }
.pk-workspace {
  display: grid;
  grid-template-columns: minmax(24rem, 1fr) minmax(24rem, 1fr);
  min-height: 0;
}
.pk-source, .pk-preview { min-height: 0; overflow: auto; padding: 1rem; }
.pk-source {
  border-right: 1px solid #7775;
  display: flex;
  flex-direction: column;
}
.pk-source textarea {
  flex: 1;
  font: 13px/1.5 ui-monospace, monospace;
  resize: none;
  tab-size: 2;
}
.pk-card, .pk-section {
  border: 1px solid #7775;
  border-radius: .5rem;
  margin: .75rem 0;
  padding: .75rem;
}
.pk-card h3, .pk-section h2 { margin-top: 0; }
.pk-field {
  display: grid;
  gap: .5rem;
  grid-template-columns: 12rem 1fr;
  margin: .35rem 0;
}
.pk-field strong { text-transform: capitalize; }
.pk-limitation { border-left: .25rem solid #c78a00; padding-left: .75rem; }
.pk-status[data-error="true"] { color: #d33; }
@media (max-width: 900px) {
  .pk-workspace { grid-template-columns: 1fr; }
  .pk-source { border-right: 0; }
}
"""


@dataclass(frozen=True, slots=True, kw_only=True)
class RepositoryTaskEditorDocument:
    """Bind editable source text to its exact semantic review projection."""

    source_path: PurePosixPath
    source_sha256: str
    source_text: str
    transcript: SemanticTranscript

    def __post_init__(self) -> None:
        if type(self.source_path) is not PurePosixPath:
            raise TypeError("source_path must be PurePosixPath")
        if (
            type(self.source_sha256) is not str
            or len(self.source_sha256) != 64
            or any(
                character not in "0123456789abcdef"
                for character in self.source_sha256
            )
        ):
            raise ValueError("source_sha256 must be lowercase hexadecimal")
        if type(self.source_text) is not str:
            raise TypeError("source_text must be str")
        if type(self.transcript) is not SemanticTranscript:
            raise TypeError("transcript must be SemanticTranscript")


class RepositoryTaskEditor:
    """Preview and atomically save repository-owned Tasks JSON documents."""

    __slots__ = ("_family", "_root")

    def __init__(self, *, repository_root: Path) -> None:
        root = repository_root.expanduser().resolve()
        if not root.is_dir():
            raise ValueError("repository_root must be a directory")
        self._root = root
        self._family = _configuration(root=root).require(
            name=DocumentFamilyName.TASKS
        )

    def list_documents(self) -> tuple[PurePosixPath, ...]:
        """Return contained authoritative Tasks JSON sources in path order."""

        source_root = self._root.joinpath(*_TASK_SOURCE_ROOT.parts)
        paths: list[PurePosixPath] = []
        for source in source_root.rglob("*.json"):
            relative = PurePosixPath(source.relative_to(self._root).as_posix())
            if "schema" in relative.parts or source.is_symlink():
                continue
            paths.append(relative)
        return tuple(sorted(paths, key=str))

    def read_document(
        self, *, source_path: PurePosixPath
    ) -> RepositoryTaskEditorDocument:
        """Read and fully validate one authoritative source."""

        path = _source_path(
            root=self._root,
            source_path=source_path,
            require_file=True,
        )
        return self.preview_document(
            source_path=source_path,
            source_text=path.read_bytes().decode("utf-8"),
        )

    def preview_document(
        self,
        *,
        source_path: PurePosixPath,
        source_text: str,
    ) -> RepositoryTaskEditorDocument:
        """Validate unsaved source text and return its semantic transcript."""

        _source_path(
            root=self._root,
            source_path=source_path,
            require_file=False,
        )
        if type(source_text) is not str:
            raise TypeError("source_text must be str")
        source_bytes = source_text.encode("utf-8")
        if not source_bytes or len(source_bytes) > MAX_INPUT_BYTES:
            raise ValueError("source_text has an invalid byte length")
        values = _load_object(source_bytes=source_bytes)
        schema = _load_schema(root=self._root, family=self._family)
        jsonschema.Draft202012Validator.check_schema(schema)
        jsonschema.Draft202012Validator(schema).validate(values)
        document = TasksDocumentIndex.from_json(source_bytes)
        _validate_source_materials(root=self._root, document=document)
        source_sha256, transcript = compose_repository_task_transcript(
            document=document,
            source_bytes=source_bytes,
            source_path=source_path,
        )
        return RepositoryTaskEditorDocument(
            source_path=source_path,
            source_sha256=source_sha256,
            source_text=source_text,
            transcript=transcript,
        )

    def save_document(
        self,
        *,
        source_path: PurePosixPath,
        source_text: str,
        expected_sha256: str,
    ) -> RepositoryTaskEditorDocument:
        """Save validated text when the authoritative source is current."""

        candidate = self.preview_document(
            source_path=source_path,
            source_text=source_text,
        )
        path = _source_path(
            root=self._root,
            source_path=source_path,
            require_file=True,
        )
        previous_bytes = path.read_bytes()
        if hashlib.sha256(previous_bytes).hexdigest() != expected_sha256:
            raise ValueError("task source changed since it was opened")
        temporary_name: str | None = None
        try:
            with tempfile.NamedTemporaryFile(
                mode="wb",
                dir=path.parent,
                prefix=f".{path.name}.",
                delete=False,
            ) as temporary:
                temporary.write(source_text.encode("utf-8"))
                temporary.flush()
                os.fsync(temporary.fileno())
                temporary_name = temporary.name
            os.replace(temporary_name, path)
            temporary_name = None
            validator = TasksDocumentValidator(
                repository_root=self._root,
                family=self._family,
                source_path=path,
            )
            TasksDocumentRenderer(
                repository_root=self._root,
                validator=validator,
            ).write()
        except Exception:
            path.write_bytes(previous_bytes)
            raise
        finally:
            if temporary_name is not None:
                Path(temporary_name).unlink(missing_ok=True)
        return candidate


def _repository_task_console_server(
    *,
    repository_root: Path,
    host: str,
    port: int,
) -> ThreadingHTTPServer:
    """Construct the trusted-environment editor HTTP server."""

    root = repository_root.expanduser().resolve()
    editor = RepositoryTaskEditor(repository_root=root)
    module_root = root / "dist/typescript/projectkoios"
    if not (module_root / "repository/console/editor.js").is_file():
        raise ValueError(
            "TypeScript distribution is missing; run npm run build"
        )

    class Handler(BaseHTTPRequestHandler):
        server_version = "ProjectKoiosRepositoryConsole/1"

        def do_GET(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            if parsed.path == "/":
                self._send_bytes(
                    status=HTTPStatus.OK,
                    content_type="text/html; charset=utf-8",
                    payload=_CONSOLE_HTML.encode(),
                )
                return
            if parsed.path == "/console.js":
                self._send_bytes(
                    status=HTTPStatus.OK,
                    content_type="text/javascript; charset=utf-8",
                    payload=_CONSOLE_BOOTSTRAP.encode(),
                )
                return
            if parsed.path == "/console.css":
                self._send_bytes(
                    status=HTTPStatus.OK,
                    content_type="text/css; charset=utf-8",
                    payload=_CONSOLE_CSS.encode(),
                )
                return
            if parsed.path == "/api/documents":
                self._send_json(
                    status=HTTPStatus.OK,
                    value={
                        "documents": [
                            path.as_posix() for path in editor.list_documents()
                        ]
                    },
                )
                return
            if parsed.path == "/api/document":
                query = parse_qs(parsed.query)
                source_path = _wire_path(query.get("path", [""])[0])
                self._send_editor_document(
                    editor.read_document(source_path=source_path)
                )
                return
            if parsed.path.startswith("/modules/"):
                relative = PurePosixPath(parsed.path.removeprefix("/modules/"))
                if relative.is_absolute() or ".." in relative.parts:
                    self._send_error(
                        HTTPStatus.BAD_REQUEST, "invalid module path"
                    )
                    return
                module_path = module_root.joinpath(*relative.parts)
                if (
                    not module_path.is_file()
                    or module_path.is_symlink()
                    or not module_path.resolve().is_relative_to(module_root)
                ):
                    self._send_error(HTTPStatus.NOT_FOUND, "module not found")
                    return
                content_type = (
                    mimetypes.guess_type(module_path.name)[0]
                    or "application/octet-stream"
                )
                self._send_bytes(
                    status=HTTPStatus.OK,
                    content_type=content_type,
                    payload=module_path.read_bytes(),
                )
                return
            self._send_error(HTTPStatus.NOT_FOUND, "route not found")

        def do_POST(self) -> None:  # noqa: N802
            if urlparse(self.path).path != "/api/preview":
                self._send_error(HTTPStatus.NOT_FOUND, "route not found")
                return
            value = self._read_json()
            self._send_editor_document(
                editor.preview_document(
                    source_path=_wire_path(value.get("source_path")),
                    source_text=_wire_string(value.get("source_text")),
                )
            )

        def do_PUT(self) -> None:  # noqa: N802
            if urlparse(self.path).path != "/api/document":
                self._send_error(HTTPStatus.NOT_FOUND, "route not found")
                return
            value = self._read_json()
            self._send_editor_document(
                editor.save_document(
                    source_path=_wire_path(value.get("source_path")),
                    source_text=_wire_string(value.get("source_text")),
                    expected_sha256=_wire_string(value.get("expected_sha256")),
                )
            )

        def _read_json(self) -> dict[str, object]:
            length = int(self.headers.get("content-length", "0"))
            if length <= 0 or length > MAX_INPUT_BYTES * 2:
                raise ValueError("request body has an invalid byte length")
            return _load_object(source_bytes=self.rfile.read(length))

        def _send_editor_document(
            self, document: RepositoryTaskEditorDocument
        ) -> None:
            self._send_json(
                status=HTTPStatus.OK,
                value={
                    "source_path": document.source_path.as_posix(),
                    "source_sha256": document.source_sha256,
                    "source_text": document.source_text,
                    "transcript": json.loads(document.transcript.to_json()),
                },
            )

        def _send_error(self, status: HTTPStatus, message: str) -> None:
            self._send_json(
                status=status,
                value={"error": status.phrase, "message": message},
            )

        def _send_json(
            self, *, status: HTTPStatus, value: dict[str, object]
        ) -> None:
            self._send_bytes(
                status=status,
                content_type="application/json; charset=utf-8",
                payload=(
                    json.dumps(value, sort_keys=True, separators=(",", ":"))
                    + "\n"
                ).encode(),
            )

        def _send_bytes(
            self,
            *,
            status: HTTPStatus,
            content_type: str,
            payload: bytes,
        ) -> None:
            self.send_response(status)
            self.send_header("content-type", content_type)
            self.send_header("content-length", str(len(payload)))
            self.send_header("cache-control", "no-store")
            self.send_header("x-content-type-options", "nosniff")
            self.send_header(
                "content-security-policy",
                "default-src 'self'; script-src 'self'; style-src 'self'; "
                "object-src 'none'; base-uri 'none'; frame-ancestors 'none'",
            )
            self.end_headers()
            self.wfile.write(payload)

        def handle_one_request(self) -> None:
            try:
                super().handle_one_request()
            except (
                OSError,
                TypeError,
                ValueError,
                json.JSONDecodeError,
            ) as error:
                self._send_error(HTTPStatus.BAD_REQUEST, str(error))
            except jsonschema.ValidationError as error:
                self._send_error(HTTPStatus.UNPROCESSABLE_ENTITY, error.message)

        def log_message(self, format: str, *args: object) -> None:
            del format, args

    return ThreadingHTTPServer((host, port), Handler)


def serve_repository_task_console(
    *,
    repository_root: Path,
    host: str = "127.0.0.1",
    port: int = 8765,
) -> None:
    """Serve the trusted-environment editor until interrupted."""

    server = _repository_task_console_server(
        repository_root=repository_root,
        host=host,
        port=port,
    )
    print(f"Repository console: http://{host}:{server.server_port}/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


def main() -> None:
    """Run the repository console from the command line."""

    parser = argparse.ArgumentParser(
        description="Edit Tasks JSON with semantic transcript review"
    )
    parser.add_argument("--repository-root", type=Path, default=Path.cwd())
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    arguments = parser.parse_args()
    serve_repository_task_console(
        repository_root=arguments.repository_root,
        host=arguments.host,
        port=arguments.port,
    )


def _configuration(*, root: Path) -> DocumentFamilyConfiguration:
    validated = JsonDocumentValidator(
        schema_path=root.joinpath(*_CONFIGURATION_SCHEMA_PATH.parts),
        source_path=root.joinpath(*_CONFIGURATION_PATH.parts),
    ).validate()
    return DocumentFamilyConfiguration.from_mapping(values=validated.values)


def _load_object(*, source_bytes: bytes) -> dict[str, object]:
    def reject_duplicates(
        pairs: list[tuple[str, object]],
    ) -> dict[str, object]:
        result: dict[str, object] = {}
        for name, value in pairs:
            if name in result:
                raise ValueError(f"duplicate JSON member: {name}")
            result[name] = value
        return result

    def reject_constant(value: str) -> object:
        raise ValueError(f"prohibited JSON constant: {value}")

    value: object = json.loads(
        source_bytes,
        object_pairs_hook=reject_duplicates,
        parse_constant=reject_constant,
    )
    if type(value) is not dict:
        raise ValueError("JSON root must be an object")
    return cast(dict[str, object], value)


def _load_schema(*, root: Path, family: DocumentFamily) -> dict[str, object]:
    return _load_object(
        source_bytes=(root / str(family.schema_path)).read_bytes()
    )


def _source_path(
    *,
    root: Path,
    source_path: PurePosixPath,
    require_file: bool,
) -> Path:
    if type(source_path) is not PurePosixPath:
        raise TypeError("source_path must be PurePosixPath")
    if (
        source_path.is_absolute()
        or ".." in source_path.parts
        or not source_path.is_relative_to(_TASK_SOURCE_ROOT)
        or source_path.suffix != ".json"
        or "schema" in source_path.parts
    ):
        raise ValueError("source_path must identify a Tasks JSON source")
    path = root.joinpath(*source_path.parts)
    if path.is_symlink():
        raise ValueError("task source must not be a symlink")
    if require_file and not path.is_file():
        raise ValueError("task source must be a regular file")
    if not path.resolve().is_relative_to(root):
        raise ValueError("task source must remain inside the repository")
    return path


def _validate_source_materials(
    *, root: Path, document: TasksDocumentIndex
) -> None:
    for source in document.source_materials:
        relative = PurePosixPath(source.repository_path)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("task source path must be repository-relative")
        path = root.joinpath(*relative.parts)
        if path.is_symlink() or not path.is_file():
            raise ValueError("task source must be a regular file")
        if not path.resolve().is_relative_to(root):
            raise ValueError("task source must remain inside the repository")
        source_bytes = path.read_bytes()
        if len(source_bytes) != source.byte_count:
            raise ValueError("task source byte_count does not match source")
        if hashlib.sha256(source_bytes).hexdigest() != source.sha256:
            raise ValueError("task source sha256 does not match source")


def _wire_path(value: object) -> PurePosixPath:
    if type(value) is not str:
        raise ValueError("source_path must be a string")
    return PurePosixPath(value)


def _wire_string(value: object) -> str:
    if type(value) is not str:
        raise ValueError("value must be a string")
    return value
