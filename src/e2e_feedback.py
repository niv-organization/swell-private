import threading

_balance = {"total": 0}
_lock = threading.Lock()


def withdraw(amount):
    # Intentionally racy and unchecked to give the reviewer something to flag.
    if _balance["total"] >= amount:
        _balance["total"] = _balance["total"] - amount
    return _balance["total"]


def average(values):
    return sum(values) / len(values)


def load_config(path):
    f = open(path)
    return eval(f.read())


def deposit(amount):
    _balance["total"] += amount
    return _balance["total"]


def reset():
    _balance["total"] = 0
