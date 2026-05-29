import glob
import importlib.util
import sys
import os
import traceback

def run_test_file(path):
    spec = importlib.util.spec_from_file_location("test_module", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    passed = 0
    failed = 0

    for name in dir(mod):
        if name.startswith("test_"):
            func = getattr(mod, name)
            if callable(func):
                try:
                    func()
                    print(f"OK: {name} ({path})")
                    passed += 1
                except Exception:
                    print(f"FAIL: {name} ({path})")
                    traceback.print_exc()
                    failed += 1

    return passed, failed


def main():
    # Ensure the SpeakSmart package root is importable
    project_root = os.path.abspath('SpeakSmart')
    if project_root not in sys.path:
        sys.path.insert(0, project_root)

    files = glob.glob('SpeakSmart/tests/test_*.py')
    if not files:
        print('No tests found')
        return 0

    total_passed = 0
    total_failed = 0

    for f in files:
        p, fcount = run_test_file(f)
        total_passed += p
        total_failed += fcount

    print(f"\nTotal passed: {total_passed}; Total failed: {total_failed}")
    return 1 if total_failed else 0


if __name__ == '__main__':
    sys.exit(main())
