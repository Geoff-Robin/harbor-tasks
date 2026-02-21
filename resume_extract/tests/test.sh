#!/bin/bash

# 1. Create the log directory (Harbor needs this to store the result)
mkdir -p /logs/verifier

# 2. Check if the agent's output exists
# Make sure this matches the path in your instruction.md!
if [ ! -f "/app/summary.json" ]; then
    echo "0.0" > /logs/verifier/reward.txt
    exit 0
fi

# 3. Run the python verifier and save the result to reward.txt
# This is the most important step for the Oracle to return 1.0
python3 /tests/test_outputs.py > /logs/verifier/reward.txt