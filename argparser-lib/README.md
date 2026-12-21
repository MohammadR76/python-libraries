# Command-Line Argument Parsing in Python

A comprehensive guide to building command-line interfaces (CLI) using Python's `argparse` module with practical examples.

---

## Table of Contents

1. [Introduction](#introduction)
2. [What is argparse?](#what-is-argparse)
3. [Basic Concepts](#basic-concepts)
4. [Positional Arguments](#positional-arguments)
5. [Optional Arguments](#optional-arguments)
6. [Data Types](#data-types)
7. [Choices and Defaults](#choices-and-defaults)
8. [Help Text](#help-text)
9. [Practical Examples](#practical-examples)
10. [Advanced Features](#advanced-features)
11. [Best Practices](#best-practices)
12. [Reference](#reference)

---

# Introduction

## What is a CLI?

A Command-Line Interface (CLI) allows users to interact with your program by passing arguments through the terminal.

**Example:**
```bash
$ python calculator.py 10 5 --operation add
Result: 15
```

**Benefits:**
- Automation and scripting
- Batch processing
- Server-side operations
- Integration with other tools
- No GUI overhead

## Why Use argparse?

Python's `argparse` module provides:
- Automatic help generation
- Type checking and conversion
- Argument validation
- Clear, readable code
- Professional CLI applications

---

# What is argparse?

## Overview

`argparse` is Python's standard library for building command-line interfaces. It automatically generates help messages and handles argument parsing.

```python
import argparse

# Create parser
parser = argparse.ArgumentParser(description="My CLI application")

# Add arguments
parser.add_argument("name", help="Your name")
parser.add_argument("--age", type=int, help="Your age")

# Parse arguments
args = parser.parse_args()

# Use arguments
print(f"Hello {args.name}, age {args.age}")
```

**Run:**
```bash
$ python script.py John --age 25
Hello John, age 25

$ python script.py --help
usage: script.py [-h] [--age AGE] name

My CLI application

positional arguments:
  name        Your name

optional arguments:
  -h, --help  show this help message and exit
  --age AGE   Your age
```

---

# Basic Concepts

## Three Main Components

### 1. ArgumentParser
Creates the parser object that manages all arguments.

```python
import argparse

parser = argparse.ArgumentParser(
    description="Simple calculator",
    epilog="Example: python calc.py 10 5 --operation add"
)
```

### 2. add_argument()
Defines what arguments your program accepts.

```python
parser.add_argument("num1", type=float, help="First number")
parser.add_argument("--operation", "-o", default="add")
```

### 3. parse_args()
Parses command-line arguments and returns a namespace object.

```python
args = parser.parse_args()
print(args.num1)        # Access as attribute
print(args.operation)
```

---

## Argument Types

| Type | Purpose | Example |
|------|---------|---------|
| **Positional** | Required, order matters | `script.py file.txt` |
| **Optional** | Flags, starts with `-` or `--` | `script.py --verbose` |
| **Flags** | Boolean arguments | `script.py --debug` |

---

# Positional Arguments

## Basic Positional Arguments

Positional arguments are **required** and their order matters.

```python
import argparse

parser = argparse.ArgumentParser(description="Greeting program")

# Positional argument
parser.add_argument("name", help="Your name")

args = parser.parse_args()
print(f"Hello, {args.name}!")
```

**Usage:**
```bash
$ python script.py Alice
Hello, Alice!

$ python script.py
error: the following arguments are required: name
```

---

## Multiple Positional Arguments

```python
import argparse

parser = argparse.ArgumentParser(description="Simple calculator")

parser.add_argument("num1", type=float, help="First number")
parser.add_argument("num2", type=float, help="Second number")

args = parser.parse_args()

result = args.num1 + args.num2
print(f"{args.num1} + {args.num2} = {result}")
```

**Usage:**
```bash
$ python calc.py 10 5
10.0 + 5.0 = 15.0

$ python calc.py 10
error: the following arguments are required: num2
```

---

## Positional Arguments with Choices

```python
import argparse

parser = argparse.ArgumentParser()

parser.add_argument(
    "action",
    choices=["start", "stop", "restart"],
    help="Action to perform"
)

args = parser.parse_args()
print(f"Action: {args.action}")
```

**Usage:**
```bash
$ python service.py start
Action: start

$ python service.py invalid
error: argument action: invalid choice: 'invalid'
(choose from 'start', 'stop', 'restart')
```

---

# Optional Arguments

## Basic Optional Arguments

Optional arguments use `--name` or `-n` prefix.

```python
import argparse

parser = argparse.ArgumentParser(description="CLI Command")

parser.add_argument(
    "--name", "-n",
    help="Your name"
)

args = parser.parse_args()

if args.name:
    print(f"Hello, {args.name}")
else:
    print("Hello, stranger!")
```

**Usage:**
```bash
$ python script.py --name Alice
Hello, Alice

$ python script.py -n Alice
Hello, Alice

$ python script.py
Hello, stranger!
```

---

## Short and Long Flags

You can provide both short (`-n`) and long (`--name`) versions.

```python
parser.add_argument(
    "--operation", "-o",
    default="add",
    help="Operation type"
)
```

**Usage:**
```bash
$ python script.py --operation multiply
$ python script.py -o multiply
```

---

## Boolean Flags

Use `action` to create true/false flags.

```python
import argparse

parser = argparse.ArgumentParser()

parser.add_argument(
    "--verbose", "-v",
    action="store_true",
    help="Enable verbose output"
)

parser.add_argument(
    "--quiet", "-q",
    action="store_true",
    help="Suppress output"
)

args = parser.parse_args()

if args.verbose:
    print("Verbose mode enabled")

if args.quiet:
    print("Quiet mode enabled")
```

**Usage:**
```bash
$ python script.py --verbose
Verbose mode enabled

$ python script.py -q
Quiet mode enabled

$ python script.py --verbose --quiet
Verbose mode enabled
Quiet mode enabled
```

---

# Data Types

## Type Conversion

```python
import argparse

parser = argparse.ArgumentParser()

parser.add_argument("count", type=int, help="Number of items")
parser.add_argument("--price", type=float, help="Price")
parser.add_argument("--debug", type=bool, help="Debug mode")

args = parser.parse_args()
```

## Common Data Types

| Type | Python Type | Example |
|------|-------------|---------|
| `str` | String (default) | `"hello"` |
| `int` | Integer | `42` |
| `float` | Float | `3.14` |
| `bool` | Boolean | `True/False` |

---

## Integer Type

```python
import argparse

parser = argparse.ArgumentParser()

parser.add_argument("--count", type=int, default=1)
parser.add_argument("--port", type=int, help="Port number")

args = parser.parse_args()

# args.count is an integer
print(type(args.count))  # <class 'int'>
print(args.count * 2)    # Can do math
```

**Usage:**
```bash
$ python script.py --count 5
$ python script.py --port 8080
```

---

## Float Type

```python
import argparse

parser = argparse.ArgumentParser(description="Simple calculator")

parser.add_argument("num1", type=float, help="First number")
parser.add_argument("num2", type=float, help="Second number")

args = parser.parse_args()

# Both are floats
print(type(args.num1))  # <class 'float'>
result = args.num1 + args.num2
```

**Usage:**
```bash
$ python calc.py 10.5 20.3
30.8
```

---

## Custom Type Functions

```python
import argparse

def positive_int(value):
    """Ensure value is a positive integer"""
    ivalue = int(value)
    if ivalue <= 0:
        raise argparse.ArgumentTypeError(f"{value} must be positive")
    return ivalue

parser = argparse.ArgumentParser()

parser.add_argument(
    "--threads",
    type=positive_int,
    help="Number of threads (must be positive)"
)

args = parser.parse_args()
```

**Usage:**
```bash
$ python script.py --threads 4
✓ Success

$ python script.py --threads -1
error: argument --threads: -1 must be positive
```

---

# Choices and Defaults

## Choices (Valid Options)

Restrict argument values to specific options.

```python
import argparse

parser = argparse.ArgumentParser(description="Simple calculator")

parser.add_argument("num1", type=float, help="First number")
parser.add_argument("num2", type=float, help="Second number")

parser.add_argument(
    "--operation", "-o",
    choices=["add", "sub", "mul", "div"],
    default="add",
    help="Operation type"
)

args = parser.parse_args()

if args.operation == "add":
    result = args.num1 + args.num2
elif args.operation == "sub":
    result = args.num1 - args.num2
elif args.operation == "mul":
    result = args.num1 * args.num2
elif args.operation == "div":
    if args.num2 == 0:
        result = "Cannot divide by zero"
    else:
        result = args.num1 / args.num2

print("Result:", result)
```

**Usage:**
```bash
$ python calc.py 10 5 --operation add
Result: 15.0

$ python calc.py 10 5 -o mul
Result: 50.0

$ python calc.py 10 5 --operation invalid
error: argument --operation/-o: invalid choice: 'invalid'
(choose from 'add', 'sub', 'mul', 'div')
```

---

## Default Values

```python
import argparse

parser = argparse.ArgumentParser()

parser.add_argument(
    "--output", "-o",
    default="output.txt",
    help="Output filename (default: output.txt)"
)

parser.add_argument(
    "--threads",
    type=int,
    default=4,
    help="Number of threads (default: 4)"
)

args = parser.parse_args()

print(f"Output: {args.output}")
print(f"Threads: {args.threads}")
```

**Usage:**
```bash
$ python script.py
Output: output.txt
Threads: 4

$ python script.py --output result.txt --threads 8
Output: result.txt
Threads: 8
```

---

# Help Text

## Automatic Help Generation

```python
import argparse

parser = argparse.ArgumentParser(
    description="Simple calculator",
    epilog="Example: python calc.py 10 5 --operation add"
)

parser.add_argument("num1", type=float, help="First number")
parser.add_argument("num2", type=float, help="Second number")
parser.add_argument(
    "--operation", "-o",
    choices=["add", "sub", "mul", "div"],
    default="add",
    help="Operation type"
)

args = parser.parse_args()
```

**Usage:**
```bash
$ python calc.py --help
usage: calc.py [-h] [--operation {add,sub,mul,div}] num1 num2

Simple calculator

positional arguments:
  num1                  First number
  num2                  Second number

optional arguments:
  -h, --help            show this help message and exit
  --operation {add,sub,mul,div}, -o {add,sub,mul,div}
                        Operation type (default: add)

Example: python calc.py 10 5 --operation add
```

---

## Help Parameters

```python
parser = argparse.ArgumentParser(
    prog="myapp",                    # Program name
    description="What it does",      # Description
    epilog="Usage examples here",    # Epilog
    usage="custom usage text"        # Custom usage
)

parser.add_argument(
    "--verbose",
    action="store_true",
    help="Enable verbose output",
    metavar="BOOL"
)
```

---

# Practical Examples

## Example 1: Simple Greeting (args.py)

```python
import argparse

parse = argparse.ArgumentParser(description="CLI Command")

parse.add_argument("--name", "-n", help="Your name")

args = parse.parse_args()

print("hello", args.name)
```

**Usage:**
```bash
$ python greeting.py --name Alice
hello Alice

$ python greeting.py -n Bob
hello Bob

$ python greeting.py
hello None
```

**Improved Version:**
```python
import argparse

parser = argparse.ArgumentParser(description="Greeting CLI")

parser.add_argument(
    "--name", "-n",
    required=True,
    help="Your name"
)

args = parser.parse_args()

print(f"Hello, {args.name}!")
```

---

## Example 2: Calculator (arg_parser.py)

```python
import argparse

parser = argparse.ArgumentParser(description="Simple calculator")

parser.add_argument("num1", type=float, help="First number")
parser.add_argument("num2", type=float, help="Second number")

parser.add_argument(
    "--operation", "-o",
    choices=["add", "sub", "mul", "div"],
    default="add",
    help="Operation type"
)

args = parser.parse_args()

if args.operation == "add":
    result = args.num1 + args.num2

elif args.operation == "sub":
    result = args.num1 - args.num2

elif args.operation == "mul":
    result = args.num1 * args.num2

elif args.operation == "div":
    if args.num2 == 0:
        result = "Cannot divide by zero"
    else:
        result = args.num1 / args.num2

print("Result:", result)
```

**Usage:**
```bash
$ python calc.py 10 5 --operation add
Result: 15.0

$ python calc.py 10 5 -o mul
Result: 50.0

$ python calc.py 10 0 --operation div
Result: Cannot divide by zero

$ python calc.py --help
usage: calc.py [-h] [--operation {add,sub,mul,div}] num1 num2

Simple calculator

positional arguments:
  num1                  First number
  num2                  Second number

optional arguments:
  -h, --help            show this help message and exit
  --operation {add,sub,mul,div}, -o {add,sub,mul,div}
                        Operation type (default: add)
```

---

## Example 3: File Processor

```python
import argparse
import os

parser = argparse.ArgumentParser(
    description="Process files from input directory to output directory"
)

parser.add_argument(
    "input_dir",
    help="Input directory path"
)

parser.add_argument(
    "output_dir",
    help="Output directory path"
)

parser.add_argument(
    "--format", "-f",
    choices=["json", "csv", "xml"],
    default="json",
    help="Output format (default: json)"
)

parser.add_argument(
    "--verbose", "-v",
    action="store_true",
    help="Enable verbose output"
)

parser.add_argument(
    "--threads",
    type=int,
    default=1,
    help="Number of processing threads"
)

args = parser.parse_args()

# Validate directories
if not os.path.isdir(args.input_dir):
    print(f"Error: Input directory '{args.input_dir}' not found")
    exit(1)

if not os.path.exists(args.output_dir):
    os.makedirs(args.output_dir)

if args.verbose:
    print(f"Input: {args.input_dir}")
    print(f"Output: {args.output_dir}")
    print(f"Format: {args.format}")
    print(f"Threads: {args.threads}")

print("Processing files...")
```

**Usage:**
```bash
$ python processor.py /input /output --format csv --verbose --threads 4
Input: /input
Output: /output
Format: csv
Threads: 4
Processing files...
```

---

## Example 4: Git-like Commands

```python
import argparse

parser = argparse.ArgumentParser(description="Simple Git-like CLI")

subparsers = parser.add_subparsers(dest="command", help="Available commands")

# Add subcommand
add_parser = subparsers.add_parser("add", help="Add files")
add_parser.add_argument("files", nargs="+", help="Files to add")

# Commit subcommand
commit_parser = subparsers.add_parser("commit", help="Commit changes")
commit_parser.add_argument("-m", "--message", required=True, help="Commit message")

# Push subcommand
push_parser = subparsers.add_parser("push", help="Push changes")
push_parser.add_argument("--remote", default="origin", help="Remote name")

args = parser.parse_args()

if args.command == "add":
    print(f"Adding files: {', '.join(args.files)}")

elif args.command == "commit":
    print(f"Committing: {args.message}")

elif args.command == "push":
    print(f"Pushing to {args.remote}")
```

**Usage:**
```bash
$ python git_cli.py add file1.txt file2.txt
Adding files: file1.txt, file2.txt

$ python git_cli.py commit -m "Initial commit"
Committing: Initial commit

$ python git_cli.py push --remote upstream
Pushing to upstream
```

---

## Example 5: Configuration Tool

```python
import argparse

parser = argparse.ArgumentParser(
    description="Configuration management tool",
    formatter_class=argparse.RawDescriptionHelpFormatter,
    epilog="""
Examples:
  python config.py show --key api.url
  python config.py set --key api.timeout --value 30
  python config.py list
    """
)

parser.add_argument(
    "--config",
    default="config.json",
    help="Config file path (default: config.json)"
)

subparsers = parser.add_subparsers(dest="action", required=True)

# Show command
show_cmd = subparsers.add_parser("show", help="Show configuration value")
show_cmd.add_argument("--key", required=True, help="Configuration key")

# Set command
set_cmd = subparsers.add_parser("set", help="Set configuration value")
set_cmd.add_argument("--key", required=True, help="Configuration key")
set_cmd.add_argument("--value", required=True, help="Configuration value")

# List command
list_cmd = subparsers.add_parser("list", help="List all configurations")

args = parser.parse_args()

if args.action == "show":
    print(f"Getting: {args.key}")

elif args.action == "set":
    print(f"Setting: {args.key} = {args.value}")

elif args.action == "list":
    print("Listing all configurations")
```

---

# Advanced Features

## Multiple Values (nargs)

```python
import argparse

parser = argparse.ArgumentParser()

# Accept multiple values
parser.add_argument(
    "--files",
    nargs="+",  # One or more
    help="Multiple files"
)

parser.add_argument(
    "--tags",
    nargs="*",  # Zero or more
    help="Multiple tags"
)

args = parser.parse_args()
```

**Usage:**
```bash
$ python script.py --files file1.txt file2.txt file3.txt
args.files = ['file1.txt', 'file2.txt', 'file3.txt']

$ python script.py --tags python java
args.tags = ['python', 'java']

$ python script.py --tags
args.tags = []
```

---

## Subcommands

```python
import argparse

parser = argparse.ArgumentParser(description="Package manager")

subparsers = parser.add_subparsers(dest="command")

# Install subcommand
install = subparsers.add_parser("install")
install.add_argument("package", help="Package name")
install.add_argument("--version", help="Version to install")

# Uninstall subcommand
uninstall = subparsers.add_parser("uninstall")
uninstall.add_argument("package", help="Package name")

# List subcommand
list_cmd = subparsers.add_parser("list")

args = parser.parse_args()

if args.command == "install":
    print(f"Installing {args.package}")
    if args.version:
        print(f"Version: {args.version}")

elif args.command == "uninstall":
    print(f"Uninstalling {args.package}")

elif args.command == "list":
    print("Listing installed packages")
```

---

## Argument Groups

```python
import argparse

parser = argparse.ArgumentParser()

# Input group
input_group = parser.add_argument_group("input", "Input options")
input_group.add_argument("--input", required=True)
input_group.add_argument("--encoding", default="utf-8")

# Output group
output_group = parser.add_argument_group("output", "Output options")
output_group.add_argument("--output", required=True)
output_group.add_argument("--format", choices=["json", "csv"])

# Processing group
process_group = parser.add_argument_group("processing", "Processing options")
process_group.add_argument("--threads", type=int, default=4)
process_group.add_argument("--verbose", action="store_true")

args = parser.parse_args()
```

**Usage:**
```bash
$ python script.py --help
usage: script.py [-h] --input INPUT [--encoding ENCODING] --output OUTPUT
                 [--format {json,csv}] [--threads THREADS] [--verbose]

optional arguments:
  -h, --help            show this help message and exit

input:
  Input options

  --input INPUT
  --encoding ENCODING

output:
  Output options

  --output OUTPUT
  --format {json,csv}

processing:
  Processing options

  --threads THREADS
  --verbose
```

---

## Mutual Exclusion

```python
import argparse

parser = argparse.ArgumentParser()

# Only one of these can be used
group = parser.add_mutually_exclusive_group()

group.add_argument(
    "--input",
    help="Read from input file"
)

group.add_argument(
    "--stdin",
    action="store_true",
    help="Read from stdin"
)

args = parser.parse_args()
```

**Usage:**
```bash
$ python script.py --input file.txt
✓ OK

$ python script.py --stdin
✓ OK

$ python script.py --input file.txt --stdin
error: argument --stdin: not allowed with argument --input
```

---

# Best Practices

## 1. Use Descriptive Names

```python
# ✅ Good
parser.add_argument("--output-file", help="Output file path")
parser.add_argument("--max-threads", type=int)

# ❌ Bad
parser.add_argument("--o")
parser.add_argument("-mt", type=int)
```

---

## 2. Always Provide Help Text

```python
# ✅ Good
parser.add_argument(
    "--threads",
    type=int,
    default=4,
    help="Number of processing threads (default: 4)"
)

# ❌ Bad
parser.add_argument("--threads", type=int)
```

---

## 3. Use Type Checking

```python
# ✅ Good - Automatic type conversion and validation
parser.add_argument("--port", type=int)
parser.add_argument("--timeout", type=float)

# ❌ Bad - Manual conversion needed
parser.add_argument("--port")
```

---

## 4. Use Defaults

```python
# ✅ Good
parser.add_argument(
    "--output",
    default="output.txt",
    help="Output file (default: output.txt)"
)

# ❌ Bad - Requires manual checking
parser.add_argument("--output")
```

---

## 5. Validate Arguments

```python
import argparse
import os

parser = argparse.ArgumentParser()
parser.add_argument("input_file")
parser.add_argument("--threads", type=int, default=4)

args = parser.parse_args()

# Validate input file exists
if not os.path.isfile(args.input_file):
    parser.error(f"File '{args.input_file}' not found")

# Validate threads
if args.threads < 1:
    parser.error("Threads must be at least 1")
```

---

## 6. Use Choices for Restricted Values

```python
# ✅ Good - Restricted choices
parser.add_argument(
    "--log-level",
    choices=["debug", "info", "warning", "error"],
    default="info"
)

# ❌ Bad - Any value accepted
parser.add_argument("--log-level", default="info")
```

---

# Reference

## ArgumentParser Parameters

| Parameter | Purpose | Example |
|-----------|---------|---------|
| `description` | Help text header | `description="My app"` |
| `epilog` | Help text footer | `epilog="Examples: ..."` |
| `prog` | Program name | `prog="myapp"` |
| `usage` | Custom usage text | `usage="app [options]"` |

---

## add_argument() Parameters

| Parameter | Purpose | Example |
|-----------|---------|---------|
| `type` | Data type | `type=int`, `type=float` |
| `default` | Default value | `default="value"` |
| `choices` | Allowed values | `choices=["a", "b", "c"]` |
| `help` | Help text | `help="Description"` |
| `required` | Make required | `required=True` |
| `action` | Store true/false | `action="store_true"` |
| `nargs` | Multiple values | `nargs="+"`, `nargs="*"` |
| `metavar` | Placeholder text | `metavar="FILE"` |

---

## Action Types

| Action | Purpose | Example |
|--------|---------|---------|
| `store` | Store value (default) | `parser.add_argument("--name")` |
| `store_true` | Store True if flag present | `action="store_true"` |
| `store_false` | Store False if flag present | `action="store_false"` |
| `append` | Append to list | `action="append"` |
| `count` | Count occurrences | `action="count"` |

---

## nargs Values

| Value | Meaning |
|-------|---------|
| `1` | Exactly 1 argument |
| `2` | Exactly 2 arguments |
| `"+"` | 1 or more arguments |
| `"*"` | 0 or more arguments |
| `"?"` | 0 or 1 argument |

---

## Common Error Handling

```python
import argparse
import sys

try:
    args = parser.parse_args()
except SystemExit:
    # Argparse exits on error or --help
    sys.exit(1)
```

---

## Useful Resources

- [Python argparse Documentation](https://docs.python.org/3/library/argparse.html)
- [argparse Tutorial](https://docs.python.org/3/howto/argparse.html)
- [Click Framework](https://click.palletsprojects.com/) - Alternative CLI framework
- [Typer](https://typer.tiangolo.com/) - Modern CLI building
- [Fire](https://github.com/google/python-fire) - Automatic CLI from functions

---

## Quick Reference

### Create Parser
```python
import argparse
parser = argparse.ArgumentParser(description="My app")
```

### Add Positional Argument
```python
parser.add_argument("name", help="Your name")
```

### Add Optional Argument
```python
parser.add_argument("--age", type=int, help="Your age")
```

### Add Flag
```python
parser.add_argument("--verbose", "-v", action="store_true")
```

### Add Choices
```python
parser.add_argument("--format", choices=["json", "csv"])
```

### Parse Arguments
```python
args = parser.parse_args()
print(args.name)
print(args.age)
```

---

## Example: Complete CLI Application

```python
import argparse
import os

def main():
    parser = argparse.ArgumentParser(
        description="File processing tool",
        epilog="Example: python tool.py process input.txt --format json"
    )
    
    # Positional arguments
    parser.add_argument(
        "action",
        choices=["process", "analyze", "export"],
        help="Action to perform"
    )
    
    parser.add_argument(
        "input_file",
        help="Input file path"
    )
    
    # Optional arguments
    parser.add_argument(
        "--output", "-o",
        default="output.txt",
        help="Output file (default: output.txt)"
    )
    
    parser.add_argument(
        "--format", "-f",
        choices=["json", "csv", "xml"],
        default="json",
        help="Output format (default: json)"
    )
    
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose output"
    )
    
    parser.add_argument(
        "--threads",
        type=int,
        default=1,
        help="Number of threads (default: 1)"
    )
    
    args = parser.parse_args()
    
    # Validate input file
    if not os.path.isfile(args.input_file):
        parser.error(f"File '{args.input_file}' not found")
    
    # Validate threads
    if args.threads < 1:
        parser.error("Threads must be positive")
    
    if args.verbose:
        print(f"Action: {args.action}")
        print(f"Input: {args.input_file}")
        print(f"Output: {args.output}")
        print(f"Format: {args.format}")
        print(f"Threads: {args.threads}")
    
    print(f"Processing '{args.input_file}'...")

if __name__ == "__main__":
    main()
```

**Usage:**
```bash
$ python tool.py process data.txt --format csv --verbose --threads 4
Action: process
Input: data.txt
Output: output.txt
Format: csv
Threads: 4
Processing 'data.txt'...
```
