# run_pipeline.py
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from core.pipeline import MBGNasionalETL

if __name__ == "__main__":
    orchestrator = MBGNasionalETL()
    orchestrator.extract()
    df = orchestrator.transform()
    orchestrator.load(df)