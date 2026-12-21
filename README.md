# Python Data Science & Development Library

A collection of Python notebooks and scripts covering NumPy, Pandas, CSV files, command-line arguments, HTTP requests, datetime handling, and JSON processing.

Every link in this README points to a file that actually exists in this repository.

---

## 📋 Table of Contents

- [Directory Structure](#-directory-structure)
- [NumPy](#-numpy)
- [Pandas](#-pandas)
- [CSV](#-csv)
- [Command-Line Arguments](#-command-line-arguments)
- [HTTP Requests](#-http-requests)
- [DateTime](#-datetime)
- [JSON](#-json)
- [Getting Started](#-getting-started)
- [Requirements](#-requirements)
- [License](#-license)

---

## 📂 Directory Structure

```
python-libraries/
├── numpy-lib/
│   ├── 1. Start.ipynb
│   ├── 2. Array.ipynb
│   ├── 3. Random.ipynb
│   ├── 4. Compare Numpy and Python list .ipynb
│   └── 5. Statistics.ipynb
├── pandas-lib/
│   └── Pandas.ipynb
├── csv-lib/
│   ├── Read_File.py
│   └── Write_File.py
├── sys-lib/
│   └── Sys.py
├── requests-lib/
│   ├── Get.py
│   ├── Post.py
│   └── Download.py
├── datetime-lib/
│   ├── Birthday.py
│   ├── Deadline.py
│   ├── Log_format.py
│   ├── Reminder.py
│   ├── Token_expire.py
│   └── main.py
├── json-lib/
│   ├── config.py
│   ├── sort_key.py
│   └── user.py
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🔢 NumPy

Numerical computing with multidimensional arrays: creation, indexing, random numbers, vectorization, statistics.

| Notebook | Topics |
|----------|--------|
| [1. Start.ipynb](./numpy-lib/1.%20Start.ipynb) | Installation, importing NumPy, version check, first array |
| [2. Array.ipynb](./numpy-lib/2.%20Array.ipynb) | Array creation, dimensions, indexing, slicing, shape, dtype, reshaping |
| [3. Random.ipynb](./numpy-lib/3.%20Random.ipynb) | Random numbers, distributions, choice, shuffle, seeding |
| [4. Compare Numpy and Python list .ipynb](./numpy-lib/4.%20Compare%20Numpy%20and%20Python%20list%20.ipynb) | NumPy arrays vs Python lists: speed, memory, operations |
| [5. Statistics.ipynb](./numpy-lib/5.%20Statistics.ipynb) | min, max, mean, median, std, var, percentile |

📂 Folder: [`numpy-lib/`](./numpy-lib/)

---

## 🐼 Pandas

DataFrames and Series: loading data, cleaning, filtering, grouping, sorting, and basic statistics.

| Notebook | Topics |
|----------|--------|
| [Pandas.ipynb](./pandas-lib/Pandas.ipynb) | Series, DataFrame, reading CSV/JSON, selection, groupby, sorting, aggregation |

📂 Folder: [`pandas-lib/`](./pandas-lib/)

---

## 📄 CSV

Reading and writing CSV files with Python's built-in `csv` module.

| Script | Topics |
|--------|--------|
| [Read_File.py](./csv-lib/Read_File.py) | Reading CSV files, headers, delimiters, row iteration |
| [Write_File.py](./csv-lib/Write_File.py) | Writing rows, `csv.writer`, `DictWriter`, file handling |

📂 Folder: [`csv-lib/`](./csv-lib/)

---

## ⌨️ Command-Line Arguments

Working with `sys.argv` to read and validate user input passed to a script.

| Script | Topics |
|--------|--------|
| [Sys.py](./sys-lib/Sys.py) | `sys.argv`, argument count validation, basic calculator |

📂 Folder: [`sys-lib/`](./sys-lib/)

---

## 🌐 HTTP Requests

Interacting with web APIs and downloading files using `requests`.

| Script | Topics |
|--------|--------|
| [Get.py](./requests-lib/Get.py) | GET requests, query parameters, status codes, JSON responses |
| [Post.py](./requests-lib/Post.py) | POST requests, sending data and JSON payloads, headers |
| [Download.py](./requests-lib/Download.py) | Downloading files, streaming, saving to disk |

📂 Folder: [`requests-lib/`](./requests-lib/)

---

## 🕒 DateTime

Working with dates, times, durations, and formatting.

| Script | Topics |
|--------|--------|
| [Birthday.py](./datetime-lib/Birthday.py) | Age calculation from a birth date |
| [Deadline.py](./datetime-lib/Deadline.py) | Deadlines, `timedelta` arithmetic, remaining time |
| [Log_format.py](./datetime-lib/Log_format.py) | Formatting timestamps for logs |
| [Reminder.py](./datetime-lib/Reminder.py) | Simple date-based reminders |
| [Token_expire.py](./datetime-lib/Token_expire.py) | Token expiry and expiration checks |
| [main.py](./datetime-lib/main.py) | Working-day calculations |

📂 Folder: [`datetime-lib/`](./datetime-lib/)

---

## 🧩 JSON

Reading, writing, and organizing JSON data.

| Script | Topics |
|--------|--------|
| [config.py](./json-lib/config.py) | Loading configuration from JSON |
| [sort_key.py](./json-lib/sort_key.py) | Sorting JSON data by key, `sort_keys`, `json.dumps` |
| [user.py](./json-lib/user.py) | A user data model stored as JSON, CRUD operations |

📂 Folder: [`json-lib/`](./json-lib/)

---

## 🚀 Getting Started

```bash
git clone https://github.com/MohammadR76/python-libraries.git
cd python-libraries
```

Notebooks (`.ipynb`) open in Jupyter:

```bash
jupyter notebook numpy-lib/
```

Scripts (`.py`) run directly:

```bash
python csv-lib/Read_File.py
```

---

## ⚙️ Requirements

- Python 3.9+
- `numpy`
- `pandas`
- `requests`
- `jupyter` (for the notebooks)

```bash
pip install numpy pandas requests jupyter
```

The CSV, datetime, JSON, and `sys.argv` examples use only the standard library.

---

## 📝 Notes

- Each folder represents one library or topic; each script and notebook is a small, focused example.
- The examples use relative paths and sample inputs — review the file paths inside each script before running it on your own data.

---

## 📄 License

See the [LICENSE](./LICENSE) file for details.
