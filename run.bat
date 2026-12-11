@echo off
python -m unittest discover -s tests
python -m src.assembler tests/spec_test.csv output.bin --test
pause