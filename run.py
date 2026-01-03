"""
Main Entry Point
Run all data processing scripts in order, then start the dashboard.

Usage:
    python run.py --process    # Run data processing only
    python run.py --dashboard  # Run dashboard only
    python run.py              # Run both (full pipeline)
"""

import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SCRIPTS_DIR = BASE_DIR / "scripts"


def run_processing():
    """Run all data processing scripts in order"""
    scripts = [
        "01_remove_2023.py",
        "02_merge_data.py",
        "03_add_ratio.py",
        "04_preprocess_data.py"
    ]
    
    print("\n" + "=" * 60)
    print("DATA PROCESSING PIPELINE")
    print("=" * 60)
    
    for script in scripts:
        script_path = SCRIPTS_DIR / script
        print(f"\n>> Running {script}...")
        print("-" * 40)
        
        result = subprocess.run(
            [sys.executable, str(script_path)],
            cwd=str(BASE_DIR)
        )
        
        if result.returncode != 0:
            print(f"\n[ERROR] Error running {script}")
            return False
    
    print("\n" + "=" * 60)
    print("[OK] ALL PROCESSING COMPLETE!")
    print("=" * 60)
    return True


def run_dashboard():
    """Start the dashboard"""
    from app.dashboard import run
    run()


def main():
    args = sys.argv[1:] if len(sys.argv) > 1 else []
    
    if "--process" in args:
        run_processing()
    elif "--dashboard" in args:
        run_dashboard()
    else:
        # Full pipeline: process then dashboard
        if run_processing():
            print("\nStarting dashboard in 2 seconds...")
            import time
            time.sleep(2)
            run_dashboard()


if __name__ == "__main__":
    main()

