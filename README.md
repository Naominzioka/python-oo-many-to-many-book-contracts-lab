# Many‑to‑Many Book‑Author Contracts

A simple Python model showing how to link **authors** and **books** with an
intermediate **contract** object.  
Each `Author` can sign many `Contract`s for different `Book`s, and each `Book`
can have multiple `Author`s – this establishes a many‑to‑many relationship.

## What it does

- `Author`, `Book`, and `Contract` classes live in `lib/many_to_many.py`.
- Objects track all instances via class-level lists (`.all`).
- Authors can:
  - sign new contracts with a book (date & royalties),
  - list their books,
  - calculate total royalties.
- Books can list their authors.
- Contracts validate inputs and can be queried by date.

## Running the project

1. Install dependencies (only `pytest` is needed):
   ```bash
   pipenv install --dev    # or pip install pytest
   pipenv shell            # activate the venv
   ```

2. To try it interactively, import the classes:
   ```python
   from lib.many_to_many import Author, Book
   a = Author('Alice'); b = Book('Great Novel')
   a.sign_contract(b, '2026-02-23', 1000)
   ```

3. Run the test suite:
   ```bash
   pytest
   ```

## File layout

```
lib/many_to_many.py      # core classes
lib/testing/test_many_to_many.py  # unit tests
main.py                  # optional demo
```

That's it – the project is a minimal exercise on object relationships and
easy to extend. Feel free to add features or swap out storage!