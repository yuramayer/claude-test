# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a minimal Python test repository containing a simple "Hello World" function with unit tests.

## Setup

**Create virtual environment:**
```bash
python3 -m venv .venv
```

**Install dependencies:**
```bash
.venv/bin/pip install pytest
```

## Commands

**Run tests:**
```bash
.venv/bin/pytest test_hello_world.py -v
```

**Run all tests:**
```bash
.venv/bin/pytest -v
```

## Code Structure

- `hello_world.py` - Simple function that returns "Hello World"
- `test_hello_world.py` - Unit tests for hello_world function
- `.venv/` - Virtual environment (excluded from git)
- `.gitignore` - Git ignore rules for Python projects
