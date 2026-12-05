import { spawnSync } from "node:child_process";
import { readdirSync, readFileSync } from "node:fs";
import path from "node:path";
import process from "node:process";
import ts from "typescript";

const COMPLETE_MIRROR_ROOTS = Object.freeze([
  "serialization",
  "repository",
]);

const PYTHON_INVENTORY_SCRIPT = String.raw`
import ast
import json
import sys
from pathlib import Path

result = {}
for raw_path in sys.argv[1:]:
    path = Path(raw_path)
    tree = ast.parse(path.read_text(), filename=str(path))
    classes = {}
    for node in tree.body:
        if not isinstance(node, ast.ClassDef) or node.name.startswith("_"):
            continue
        methods = []
        for member in node.body:
            if not isinstance(member, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            if member.name.startswith("__") and member.name.endswith("__"):
                continue
            methods.append(member.name)
        classes[node.name] = sorted(methods)
    result[raw_path] = classes
print(json.dumps(result, sort_keys=True))
`;

function camelCase(name) {
  const unprefixed = name.replace(/^_+/, "");
  return unprefixed.replace(/_([a-z0-9])/g, (_match, letter) =>
    letter.toUpperCase(),
  );
}

function modulesBelow(root, extension) {
  const modules = [];
  const visit = (directory) => {
    for (const entry of readdirSync(directory, { withFileTypes: true })) {
      const entryPath = path.join(directory, entry.name);
      if (entry.isDirectory()) {
        visit(entryPath);
      } else if (
        entry.isFile()
        && entry.name.endsWith(extension)
        && entry.name !== `__init__${extension}`
      ) {
        modules.push(
          path.relative(root, entryPath).slice(0, -extension.length),
        );
      }
    }
  };
  visit(root);
  return modules.sort();
}

function typescriptInventory(sourcePath) {
  const source = ts.createSourceFile(
    sourcePath,
    readFileSync(sourcePath, "utf8"),
    ts.ScriptTarget.Latest,
    true,
    ts.ScriptKind.TS,
  );
  const declarations = new Map();
  for (const statement of source.statements) {
    if (
      !ts.isClassDeclaration(statement)
      && !ts.isInterfaceDeclaration(statement)
    ) {
      continue;
    }
    const name = statement.name?.text;
    if (name === undefined) continue;
    const methods = new Set();
    for (const member of statement.members) {
      if (
        !ts.isMethodDeclaration(member)
        && !ts.isMethodSignature(member)
        && !ts.isGetAccessorDeclaration(member)
        && !ts.isSetAccessorDeclaration(member)
      ) {
        continue;
      }
      if (ts.isIdentifier(member.name)) methods.add(member.name.text);
    }
    declarations.set(name, methods);
  }
  return declarations;
}

export function validateSourceMirrors(repositoryRoot = process.cwd()) {
  const issues = [];
  const moduleNames = [];
  for (const mirrorRoot of COMPLETE_MIRROR_ROOTS) {
    const pythonRoot = path.join(
      repositoryRoot,
      "src/python/projectkoios",
      mirrorRoot,
    );
    const typescriptRoot = path.join(
      repositoryRoot,
      "src/typescript/projectkoios",
      mirrorRoot,
    );
    let pythonModules;
    let typescriptModules;
    try {
      pythonModules = modulesBelow(pythonRoot, ".py");
      typescriptModules = modulesBelow(typescriptRoot, ".ts");
    } catch (error) {
      issues.push(`${mirrorRoot}: ${String(error)}`);
      continue;
    }
    const pythonSet = new Set(pythonModules);
    const typescriptSet = new Set(typescriptModules);
    for (const moduleName of pythonModules) {
      if (!typescriptSet.has(moduleName)) {
        issues.push(`${mirrorRoot}/${moduleName}: missing TypeScript module`);
      } else {
        moduleNames.push(`${mirrorRoot}/${moduleName}`);
      }
    }
    for (const moduleName of typescriptModules) {
      if (!pythonSet.has(moduleName)) {
        issues.push(`${mirrorRoot}/${moduleName}: no Python source module`);
      }
    }
  }

  const pythonPaths = moduleNames.map((moduleName) =>
    path.join(
      repositoryRoot,
      "src/python/projectkoios",
      `${moduleName}.py`,
    ),
  );
  const python = spawnSync(
    process.env.PYTHON ?? "python3.14",
    ["-c", PYTHON_INVENTORY_SCRIPT, ...pythonPaths],
    { encoding: "utf8" },
  );
  if (python.status !== 0) {
    issues.push(
      `Python inventory failed: ${(python.stderr || python.stdout).trim()}`,
    );
    return issues.sort();
  }
  const pythonInventory = JSON.parse(python.stdout);
  for (const [index, moduleName] of moduleNames.entries()) {
    const pythonPath = pythonPaths[index];
    const typescriptPath = path.join(
      repositoryRoot,
      "src/typescript/projectkoios",
      `${moduleName}.ts`,
    );
    const typescript = typescriptInventory(typescriptPath);
    const pythonClasses = pythonInventory[pythonPath] ?? {};
    for (const [className, pythonMethods] of Object.entries(pythonClasses)) {
      const typescriptMethods = typescript.get(className);
      if (typescriptMethods === undefined) {
        issues.push(`${moduleName}: missing TypeScript class ${className}`);
        continue;
      }
      for (const pythonMethod of pythonMethods) {
        const expected = camelCase(pythonMethod);
        if (!typescriptMethods.has(expected)) {
          issues.push(
            `${moduleName}.${className}: ${pythonMethod} must map to ${expected}`,
          );
        }
      }
    }
  }
  return issues.sort();
}

if (import.meta.url === new URL(process.argv[1], "file:").href) {
  const issues = validateSourceMirrors();
  if (issues.length > 0) {
    console.error(issues.join("\n"));
    process.exitCode = 1;
  } else {
    console.log("TypeScript source-mirror names are valid");
  }
}
