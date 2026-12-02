# Contract Summarizer

Summarize a contract by its parties, end date, and payment. All three fields are required.

People look this up as `contract summary ai github` when they want source code they can run, read, and change.

## Features

- Required fields are parties, end, payment.
- Each field is a label and a value.
- Missing fields fail the parse.
- Blank values do not count.

## Quick start

```bash
python contract_summarizer.py
python test_contract_summarizer.py
```

## Example

```python
from contract_summarizer import parse
print(parse("""parties: sample-parties
end: sample-end
payment: sample-payment"""))
```

## How it fits together

Pass the text of the document, one labeled line at a time. parse() returns the fields.

## Limits

The labels are the words on the left of the colon. A scan still needs a text layer or OCR before this step.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
