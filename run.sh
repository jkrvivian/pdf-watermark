#!/bin/bash

# This script sets up a Python virtual environment and runs a Python script with the necessary dependencies.
# Usage: ./run.sh <input.pdf> <output.pdf> [additional options]

source ./python_venv_wrapper.sh

# Add Footer watermark text
$PYTHON_CMD pdf_watermark.py "$@"