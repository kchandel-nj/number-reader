# String to Number Converter

A lightweight Python utility that converts written English number expressions (such as `"Two hundred thousand"`) into comma-formatted numeric strings (`"200,000"`).

## Features

* **Case & Whitespace Insensitive:** Automatically strips leading/trailing spaces and handles mixed-case inputs.
* **Magnitude Chaining:** Supports single digits (`zero` through `ten`) combined with sequential multipliers (`hundred`, `thousand`, `million`, `billion`).
* **Automatic Formatting:** Inserts commas every three digits for readability.

## Requirements

* **Python 3.10 or higher** (required for `match`/`case` structural pattern matching).
* No external dependencies required.

## Usage

Import the `string_to_num` function into your script and pass a written number string:

```python
from your_script_name import string_to_num

print(string_to_num("Two hundred thousand"))  # Output: 200,000
print(string_to_num("Two million billion"))   # Output: 2,000,000,000,000,000
print(string_to_num("Ten "))                  # Output: 10
```

## Supported Inputs & Limitations

* **Base Numbers:** `zero` through `ten`.
* **Multipliers:** `hundred`, `thousand`, `million`, `billion`.
* **Compound Numbers:** Does not currently support compound phrases like `"twenty-five"` or `"one hundred and five"`—passing unsupported words will raise a `ValueError`.
