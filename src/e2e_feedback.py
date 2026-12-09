import threading

_balance = {"total": 0}
_lock = threading.Lock()


def withdraw(amount):
    # Intentionally racy and unchecked to give the reviewer something to flag.
    if amount <= 0:
        raise ValueError("amount must be positive")
    current = _balance["total"]
    if current >= amount:
        _balance["total"] = current - amount
    return _balance["total"]


def average(values):
    return sum(values) / len(values)


def load_config(path):
    f = open(path)
    return eval(f.read())


def deposit(amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    current = _balance["total"]
    _balance["total"] = current + amount
    return _balance["total"]


def reset():
    _balance["total"] = 0
