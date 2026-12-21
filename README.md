# Python Data Science & Development Guide Library

A comprehensive collection of professional documentation for Python developers and data scientists. This repository contains 14 in-depth guides with practical examples, best practices, and working code samples.

---

## 📋 Table of Contents

- [NumPy - Numerical Computing](#numpy---numerical-computing)
- [Pandas - Data Manipulation](#pandas---data-manipulation)
- [CSV Operations](#csv-operations)
- [CLI Argument Parsing](#cli-argument-parsing)
- [HTTP Requests & Web](#http-requests--web)
- [DateTime & Time Handling](#datetime--time-handling)
- [JSON Processing](#json-processing)
- [Quick Links](#quick-links)

---

## NumPy - Numerical Computing

NumPy is the fundamental package for numerical computing in Python. These guides cover everything from installation to advanced statistical operations.

| Guide | Topics |
|-------|--------|
| **[1. START](./NumPy_File/1_START.md)** | Installation, importing, version checking, basic setup |
| **[2. ARRAYS](./NumPy_File/2_ARRAYS.md)** | Array creation, dimensions (0-D to N-D), indexing, slicing, data types |
| **[3. RANDOM](./NumPy_File/3_RANDOM.md)** | Random number generation, distributions, permutations, seeding |
| **[4. PERFORMANCE COMPARISON](./NumPy_File/4_PERFORMANCE_COMPARISON.md)** | NumPy vs Python lists, benchmarks, optimization tips |
| **[5. STATISTICS](./NumPy_File/5_STATISTICS.md)** | max, min, mean, median, std, variance, percentiles |

**Key Features:**
- 50+ practical code examples
- Performance benchmarks with actual timings
- Complete reference tables
- Beginner to intermediate level

---

## Pandas - Data Manipulation

Pandas provides high-performance, easy-to-use data structures and analysis tools.

| Guide | Topics |
|-------|--------|
| **[6. PANDAS](./Pandas_File/6_PANDAS.md)** | Series, DataFrames, file I/O, data cleaning, groupby, sorting, correlations |

**Key Features:**
- 40+ working examples
- Reading CSV, JSON, Excel files
- Data transformation and cleaning
- Statistical analysis and grouping
- Practical workflows

---

## CSV Operations

Complete guides for reading and writing CSV files with Python.

| Guide | Topics |
|-------|--------|
| **[7. READING FILES](./Project_18_CSV_lib/7_READING_FILES.md)** | CSV reading methods, delimiters, headers, error handling, 1500+ words |
| **[8. WRITING FILES](./Project_18_CSV_lib/8_WRITING_FILES.md)** | CSV writing, DictWriter, appending, formatting |
| **[9. CSV COMPLETE GUIDE](./Project_18_CSV_lib/9_CSV_COMPLETE_GUIDE.md)** | Unified read/write workflows, advanced patterns |
| **Utility Module** | [`CSV_Operations.py`](./Project_18_CSV_lib/CSV_Operations.py) - Production-ready module with 6 functions |

**Python Module - CSV_Operations.py:**
```python
read_csv(filename)           # Read and parse CSV file
write_csv(filename, data)    # Write data to CSV
append_csv(filename, row)    # Append row to CSV
filter_csv(filename, field, value)  # Filter by condition
merge_csv(file1, file2, output)     # Merge multiple files
```

---

## CLI Argument Parsing

Learn how to build command-line interfaces and parse user arguments professionally.

| Guide | Topics |
|-------|--------|
| **[10. ARGUMENT PARSING](./Project_19_argparser/10_ARGUMENT_PARSING.md)** | argparse fundamentals, 2500+ words, 5 practical examples |
| **[11. SYS.ARGV VS ARGPARSE](./Project_20_Sys_lib/11_SYS_ARGV_VS_ARGPARSE.md)** | Comparison, migration guide, decision trees |

**Utility Modules:**
- [`arg_parser.py`](./Project_19_argparser/arg_parser.py) - Calculator with argparse
- [`args.py`](./Project_19_argparser/args.py) - Simple greeting program
- [`Sys.py`](./Project_20_Sys_lib/Sys.py) - Calculator with sys.argv

---

## HTTP Requests & Web

Master the Python requests library for API interactions, file downloads, and web development.

| Guide | Topics |
|-------|--------|
| **[12. HTTP REQUESTS](./Project_21_Requests_lib/12_HTTP_REQUESTS.md)** | GET/POST, file downloads, status codes, headers, authentication, 28KB guide |

**Included Examples:**
- GitHub API queries
- Login and authentication
- File downloads with streaming
- Pagination handling
- Weather API integration

**Utility Modules:**
- [`Get.py`](./Project_21_Requests_lib/Get.py) - GET request examples
- [`Post.py`](./Project_21_Requests_lib/Post.py) - POST request examples
- [`Download.py`](./Project_21_Requests_lib/Download.py) - File download patterns

---

## DateTime & Time Handling

Comprehensive guide to Python's datetime module for time operations and calculations.

| Guide | Topics |
|-------|--------|
| **[13. DATETIME & TIME HANDLING](./Project_27_datetime_lib/13_DATETIME_AND_TIME_HANDLING.md)** | Creation, formatting, parsing, timedelta, timezones, timestamps, 23KB guide |

**Integrated Examples:**
- Age calculation (Birthday.py)
- Deadline tracking (Deadline.py)
- Token expiration (Token_expire.py)
- Logging with timestamps (Log_format.py)
- Reminder systems (Reminder.py)
- Business day calculations (main.py)

**Utility Modules:**
- [`Birthday.py`](./Project_27_datetime_lib/Birthday.py)
- [`Deadline.py`](./Project_27_datetime_lib/Deadline.py)
- [`Token_expire.py`](./Project_27_datetime_lib/Token_expire.py)
- [`Log_format.py`](./Project_27_datetime_lib/Log_format.py)
- [`Reminder.py`](./Project_27_datetime_lib/Reminder.py)
- [`main.py`](./Project_27_datetime_lib/main.py)

---

## JSON Processing

Learn JSON handling in Python for data serialization, configuration management, and API work.

| Guide | Topics |
|-------|--------|
| **[14. JSON HANDLING](./Project_28_JSON_lib/14_JSON_HANDLING.md)** | Parsing, creating, files, encoding, sorting, configuration, 2500+ words |

**Utility Modules:**
- [`user.py`](./Project_28_JSON_lib/user.py) - User management with JSON
- [`sort_key.py`](./Project_28_JSON_lib/sort_key.py) - Sorted JSON output
- [`config.py`](./Project_28_JSON_lib/config.py) - Configuration loading

---

## 📊 Repository Statistics

| Metric | Count |
|--------|-------|
| **Total Guides** | 14 |
| **Total Documentation** | 150KB+ |
| **Code Examples** | 200+ |
| **Python Modules** | 10+ |
| **Topics Covered** | 8 |

---

## Quick Links

### By Topic
- **Data Science**: NumPy (5 guides) + Pandas (1 guide)
- **Data Processing**: CSV Operations (3 guides) + JSON Processing (1 guide)
- **Development**: CLI Parsing (2 guides) + HTTP Requests (1 guide) + DateTime (1 guide)

### By Difficulty
- **Beginner**: 1_START, 7_READING_FILES, 10_ARGUMENT_PARSING
- **Intermediate**: 2_ARRAYS, 3_RANDOM, 6_PANDAS, 12_HTTP_REQUESTS
- **Advanced**: 4_PERFORMANCE_COMPARISON, 5_STATISTICS, 11_SYS_ARGV_VS_ARGPARSE, 13_DATETIME

### Python Version
All guides tested with Python 3.7+

### Dependencies
- **NumPy**: numpy
- **Pandas**: pandas
- **HTTP**: requests
- **Standard Library**: csv, json, datetime, argparse, sys

---

## 🚀 Getting Started

### 1. Start with NumPy
```bash
# Read the NumPy setup guide
1_START.md

# Then explore arrays
2_ARRAYS.md
```

### 2. Learn Data Manipulation
```bash
# Master CSV operations
7_READING_FILES.md
8_WRITING_FILES.md

# Then Pandas
6_PANDAS.md
```

### 3. Build CLI Tools
```bash
# Learn argument parsing
10_ARGUMENT_PARSING.md

# Or use sys.argv
11_SYS_ARGV_VS_ARGPARSE.md
```

### 4. Work with APIs
```bash
# HTTP requests guide
12_HTTP_REQUESTS.md
```

### 5. Handle Dates & Configuration
```bash
# DateTime operations
13_DATETIME_AND_TIME_HANDLING.md

# JSON processing
14_JSON_HANDLING.md
```

---

## 📂 Directory Structure

```
repository/
├── NumPy_File/
│   ├── 1_START.md
│   ├── 2_ARRAYS.md
│   ├── 3_RANDOM.md
│   ├── 4_PERFORMANCE_COMPARISON.md
│   └── 5_STATISTICS.md
│
├── Pandas_File/
│   └── 6_PANDAS.md
│
├── Project_18_CSV_lib/
│   ├── 7_READING_FILES.md
│   ├── 8_WRITING_FILES.md
│   ├── 9_CSV_COMPLETE_GUIDE.md
│   ├── CSV_Operations.py
│   ├── Read_File.py
│   └── Write_File.py
│
├── Project_19_argparser/
│   ├── 10_ARGUMENT_PARSING.md
│   ├── arg_parser.py
│   └── args.py
│
├── Project_20_Sys_lib/
│   ├── 11_SYS_ARGV_VS_ARGPARSE.md
│   └── Sys.py
│
├── Project_21_Requests_lib/
│   ├── 12_HTTP_REQUESTS.md
│   ├── Get.py
│   ├── Post.py
│   └── Download.py
│
├── Project_27_datetime_lib/
│   ├── 13_DATETIME_AND_TIME_HANDLING.md
│   ├── Birthday.py
│   ├── Deadline.py
│   ├── Token_expire.py
│   ├── Log_format.py
│   ├── Reminder.py
│   └── main.py
│
├── Project_28_JSON_lib/
│   ├── 14_JSON_HANDLING.md
│   ├── user.py
│   ├── sort_key.py
│   └── config.py
│
└── README.md (this file)
```

---

## 💡 Use Cases

This repository is perfect for:

✅ **Learning Python fundamentals** - Start with NumPy and work your way up  
✅ **Data science projects** - NumPy + Pandas guides for data manipulation  
✅ **Building CLI tools** - Complete argument parsing guides  
✅ **Web scraping & APIs** - HTTP requests guide with real examples  
✅ **Configuration management** - JSON handling for app configs  
✅ **Time-based applications** - DateTime guide for scheduling, logging, reminders  
✅ **Reference material** - Quick lookup tables and practical patterns  

---

## 🔗 External Resources

- [Python Official Documentation](https://docs.python.org/)
- [NumPy Documentation](https://numpy.org/doc/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Requests Library](https://requests.readthedocs.io/)
- [JSON.org](https://www.json.org/)

---

## 📝 Guide Features

Each guide includes:

✨ **Comprehensive Coverage** - 1500-2500+ words per topic  
✨ **Practical Examples** - 15-50+ working code samples  
✨ **Reference Tables** - Quick lookup for parameters and mappings  
✨ **Best Practices** - Professional patterns and tips  
✨ **Error Handling** - Common pitfalls and solutions  
✨ **Real-world Use Cases** - Practical projects from provided files  

---

## 📄 License

This documentation collection is provided as-is for educational and professional use.

---

## 🤝 Contributing

Found an issue or want to improve a guide? Contributions are welcome!

---

## 📞 Support

For questions about specific topics:
- Check the relevant guide's table of contents
- Review the practical examples section
- Consult the reference tables at the end of each guide

---

**Last Updated:** December 2026  
**Total Documentation Pages:** 14  
**Code Examples:** 200+  
**Ready for Production:** ✅
