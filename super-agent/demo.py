from pathlib import Path
import subprocess
import sys

ANSWERS = "起草周末读书会通知\n批准\n打回\n补上周六下午三点\n可以\n"
if __name__ == "__main__":
    subprocess.run([sys.executable, str(Path(__file__).with_name("run.py"))],
                   text=True, input=ANSWERS, check=True)
