"""
Quick verification script to test package imports
Run this to verify all circular import fixes are working
"""

import sys
import importlib


def verify_imports():
    """Test that all main modules can be imported"""

    modules_to_test = [
        "timsy_utils",
        "timsy_utils.timsy_appdata",
        "timsy_utils.timsy_logger",
        "timsy_utils.timsy_config",
        "timsy_utils.timsy_csv",
        "timsy_utils.timsy_http",
        "timsy_utils.timsy_json",
        "timsy_utils.timsy_markdown_generator",
        "timsy_utils.timsy_misc",
        "timsy_utils.timsy_sql",
        "timsy_utils.timsy_mvc",
        "timsy_utils.timsy_services",
        "timsy_utils.timsy_service_locator",
        "timsy_utils.timsy_tk",
        "timsy_utils.timsy_tcl",
    ]

    print("Testing package imports...")
    print("=" * 60)

    passed = 0
    failed = 0

    for module_name in modules_to_test:
        try:
            importlib.import_module(module_name)
            print(f"✅ {module_name}")
            passed += 1
        except Exception as e:
            print(f"❌ {module_name}: {type(e).__name__}: {e}")
            failed += 1

    print("=" * 60)
    print(f"Results: {passed} passed, {failed} failed")

    if failed == 0:
        print("\n🎉 SUCCESS! All imports working correctly!")
        return 0
    else:
        print(f"\n⚠️  {failed} import(s) failed")
        return 1


if __name__ == "__main__":
    sys.exit(verify_imports())

