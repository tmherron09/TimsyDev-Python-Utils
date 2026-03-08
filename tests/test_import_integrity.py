import ast
import importlib
import pkgutil
from pathlib import Path

import pytest

ROOT_PACKAGE = "timsy_utils"
SRC_ROOT = Path(__file__).resolve().parents[1] / "src" / ROOT_PACKAGE

# Example/demo areas can intentionally be incomplete.
EXCLUDED_PREFIXES = (
    "timsy_utils.timsy_mvc.timsy_mvc_template",
    "timsy_utils.timsy_tk.unorganized",
)


def _is_excluded(module_name: str) -> bool:
    return module_name.startswith(EXCLUDED_PREFIXES)


def _walk_modules():
    root = importlib.import_module(ROOT_PACKAGE)
    return sorted(m.name for m in pkgutil.walk_packages(root.__path__, root.__name__ + "."))


def _walk_packages():
    root = importlib.import_module(ROOT_PACKAGE)
    return sorted(
        m.name
        for m in pkgutil.walk_packages(root.__path__, root.__name__ + ".")
        if m.ispkg
    )


def _assert_importable(modules: list[str], context: str):
    failures = []
    for module_name in modules:
        if _is_excluded(module_name):
            continue
        try:
            importlib.import_module(module_name)
        except Exception as exc:  # pragma: no cover - assertion path only
            failures.append(f"{module_name}: {type(exc).__name__}: {exc}")

    assert not failures, (
        f"{context} import failures ({len(failures)}):\n" + "\n".join(failures)
    )


def _module_name_for_path(path: Path) -> str:
    rel = path.relative_to(SRC_ROOT.parent)
    return ".".join(rel.with_suffix("").parts)


def _internal_import_targets(module_name: str, file_path: Path) -> set[str]:
    source = file_path.read_text(encoding="utf-8")
    tree = ast.parse(source)
    targets: set[str] = set()

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.startswith(ROOT_PACKAGE):
                    targets.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.level == 0 and node.module and node.module.startswith(ROOT_PACKAGE):
                targets.add(node.module)
                continue

            if node.level > 0:
                module_parts = module_name.split(".")
                base_parts = module_parts[:-node.level]
                if node.module:
                    target = ".".join(base_parts + node.module.split("."))
                else:
                    target = ".".join(base_parts)
                if target.startswith(ROOT_PACKAGE):
                    targets.add(target)

    return targets


def _find_cycles(graph: dict[str, set[str]]) -> list[list[str]]:
    visited: set[str] = set()
    stack: list[str] = []
    on_stack: set[str] = set()
    cycles: list[list[str]] = []

    def dfs(node: str):
        visited.add(node)
        stack.append(node)
        on_stack.add(node)

        for nxt in graph.get(node, set()):
            if nxt not in graph:
                continue
            if nxt not in visited:
                dfs(nxt)
            elif nxt in on_stack:
                start = stack.index(nxt)
                cycle = stack[start:] + [nxt]
                if cycle not in cycles:
                    cycles.append(cycle)

        stack.pop()
        on_stack.remove(node)

    for node in sorted(graph):
        if node not in visited:
            dfs(node)

    return cycles


def test_package_root_imports():
    pkg = importlib.import_module(ROOT_PACKAGE)
    assert pkg is not None


def test_top_level_all_entries_import():
    pkg = importlib.import_module(ROOT_PACKAGE)
    assert hasattr(pkg, "__all__")

    failures = []
    for entry in pkg.__all__:
        mod_name = f"{ROOT_PACKAGE}.{entry}"
        try:
            importlib.import_module(mod_name)
        except Exception as exc:  # pragma: no cover - assertion path only
            failures.append(f"{mod_name}: {type(exc).__name__}: {exc}")

    assert not failures, "Top-level __all__ entries failed to import:\n" + "\n".join(failures)


def test_all_packages_init_importable():
    packages = _walk_packages()
    _assert_importable(packages, context="Package __init__")


def test_all_modules_importable_smoke():
    modules = _walk_modules()
    _assert_importable(modules, context="Module")


@pytest.mark.parametrize("package_name", [ROOT_PACKAGE])
def test_dunder_all_exports_resolve(package_name: str):
    packages = [package_name] + _walk_packages()
    failures = []

    for pkg_name in packages:
        if _is_excluded(pkg_name):
            continue
        try:
            pkg = importlib.import_module(pkg_name)
        except Exception as exc:
            failures.append(f"{pkg_name}: import failed ({type(exc).__name__}: {exc})")
            continue

        exports = getattr(pkg, "__all__", None)
        if not exports:
            continue

        for symbol in exports:
            if not hasattr(pkg, symbol):
                failures.append(f"{pkg_name}: __all__ symbol missing -> {symbol}")

    assert not failures, "__all__ export issues found:\n" + "\n".join(failures)


def test_core_internal_import_graph_has_no_cycles():
    py_files = sorted(SRC_ROOT.rglob("*.py"))
    graph: dict[str, set[str]] = {}

    for py_file in py_files:
        module_name = _module_name_for_path(py_file)
        if _is_excluded(module_name):
            continue
        graph[module_name] = _internal_import_targets(module_name, py_file)

    cycles = _find_cycles(graph)

    formatted = []
    for cycle in cycles:
        if any(_is_excluded(name) for name in cycle):
            continue
        formatted.append(" -> ".join(cycle))

    assert not formatted, "Potential circular import chains found:\n" + "\n".join(formatted)

