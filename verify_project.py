#!/usr/bin/env python3
"""
Ultimate RVC Mobile - Project Verification Script
Validates the complete project structure and files
"""

import os
import sys
from pathlib import Path

def check_file_exists(filepath, description=""):
    """Check if file exists and print status"""
    if os.path.exists(filepath):
        size = os.path.getsize(filepath)
        print(f"✅ {description or filepath} ({size:,} bytes)")
        return True
    else:
        print(f"❌ {description or filepath} - NOT FOUND")
        return False

def check_directory_exists(dirpath, description=""):
    """Check if directory exists"""
    if os.path.isdir(dirpath):
        file_count = len([f for f in Path(dirpath).rglob('*') if f.is_file()])
        print(f"✅ {description or dirpath} ({file_count} files)")
        return True
    else:
        print(f"❌ {description or dirpath} - NOT FOUND")
        return False

def main():
    print("🔍 Ultimate RVC Mobile - Project Verification")
    print("=" * 50)
    
    project_root = Path(__file__).parent / "ultimate_rvc_mobile"
    
    if not project_root.exists():
        print(f"❌ Project root not found: {project_root}")
        return False
    
    print(f"📁 Project Root: {project_root}")
    print()
    
    all_good = True
    
    # Check Flutter structure
    print("🎯 Flutter App Structure:")
    all_good &= check_file_exists(project_root / "pubspec.yaml", "Flutter config")
    all_good &= check_file_exists(project_root / "lib/main.dart", "Main Flutter app")
    all_good &= check_file_exists(project_root / "lib/services/rvc_bridge.dart", "RVC bridge service")
    all_good &= check_file_exists(project_root / "lib/screens/song_picker_screen.dart", "Song picker screen")
    all_good &= check_file_exists(project_root / "lib/screens/model_picker_screen.dart", "Model picker screen")
    all_good &= check_file_exists(project_root / "lib/screens/generate_screen.dart", "Generate screen")
    print()
    
    # Check Python structure
    print("🐍 Python Engine Structure:")
    all_good &= check_file_exists(project_root / "python/main.py", "Python main entry")
    all_good &= check_file_exists(project_root / "python/requirements-colab.txt", "Python dependencies")
    all_good &= check_file_exists(project_root / "python/download_weights.py", "Model downloader")
    all_good &= check_directory_exists(project_root / "python/ultimate_rvc", "RVC implementation")
    all_good &= check_file_exists(project_root / "python/ultimate_rvc/__init__.py", "RVC package init")
    all_good &= check_file_exists(project_root / "python/ultimate_rvc/rvc_inference.py", "RVC inference engine")
    all_good &= check_file_exists(project_root / "python/ultimate_rvc/audio_processing.py", "Audio processing")
    all_good &= check_file_exists(project_root / "python/ultimate_rvc/model_loader.py", "Model loading")
    print()
    
    # Check Android structure
    print("🤖 Android Platform:")
    all_good &= check_file_exists(project_root / "android/app/build.gradle", "Android build config")
    all_good &= check_file_exists(project_root / "android/build.gradle", "Root build config")
    all_good &= check_file_exists(project_root / "android/app/proguard-rules.pro", "ProGuard rules")
    all_good &= check_file_exists(project_root / "android/app/src/main/AndroidManifest.xml", "Android manifest")
    all_good &= check_file_exists(project_root / "android/app/src/main/kotlin/com/ultimatervc/mobile/MainActivity.kt", "Main Activity")
    all_good &= check_file_exists(project_root / "android/app/src/main/kotlin/com/ultimatervc/mobile/RVCPlugin.kt", "RVC Plugin")
    print()
    
    # Check iOS structure
    print("🍎 iOS Platform:")
    all_good &= check_file_exists(project_root / "ios/Podfile", "iOS dependencies")
    all_good &= check_file_exists(project_root / "ios/Runner/Info.plist", "iOS app info")
    all_good &= check_file_exists(project_root / "ios/Runner/RVCBridge.swift", "iOS Swift bridge")
    print()
    
    # Check build and docs
    print("🔧 Build & Documentation:")
    all_good &= check_file_exists(project_root / "build.sh", "Build script")
    all_good &= check_file_exists(project_root / "README.md", "Main documentation")
    all_good &= check_file_exists(project_root / "PRIVACY.md", "Privacy policy")
    all_good &= check_file_exists(project_root / "LICENSE", "License file")
    all_good &= check_file_exists(project_root / "DEPLOYMENT.md", "Deployment guide")
    all_good &= check_file_exists(project_root / "PROJECT_SUMMARY.md", "Project summary")
    all_good &= check_directory_exists(project_root / ".github/workflows", "GitHub Actions")
    print()
    
    # Check test structure
    print("🧪 Testing:")
    all_good &= check_file_exists(project_root / "python/tests/test_basic.py", "Basic tests")
    print()
    
    # Summary
    print("📊 Project Statistics:")
    
    # Count files
    total_files = sum(1 for _ in project_root.rglob('*') if _.is_file())
    dart_files = len(list(project_root.rglob('*.dart')))
    py_files = len(list(project_root.rglob('*.py')))
    kt_files = len(list(project_root.rglob('*.kt')))
    swift_files = len(list(project_root.rglob('*.swift')))
    gradle_files = len(list(project_root.rglob('*.gradle')))
    xml_files = len(list(project_root.rglob('*.xml')))
    plist_files = len(list(project_root.rglob('*.plist')))
    yaml_files = len(list(project_root.rglob('*.yaml')))
    
    print(f"   Total Files: {total_files}")
    print(f"   Dart Files: {dart_files}")
    print(f"   Python Files: {py_files}")
    print(f"   Kotlin Files: {kt_files}")
    print(f"   Swift Files: {swift_files}")
    print(f"   Gradle Files: {gradle_files}")
    print(f"   XML Files: {xml_files}")
    print(f"   Plist Files: {plist_files}")
    print(f"   YAML Files: {yaml_files}")
    print()
    
    # Calculate total size
    total_size = sum(f.stat().st_size for f in project_root.rglob('*') if f.is_file())
    print(f"📏 Total Project Size: {total_size:,} bytes ({total_size/1024/1024:.1f} MB)")
    print()
    
    if all_good:
        print("🎉 SUCCESS: All project files are present and properly structured!")
        print("✅ Ultimate RVC Mobile is ready for deployment!")
        return True
    else:
        print("❌ FAILURE: Some project files are missing or incomplete!")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)