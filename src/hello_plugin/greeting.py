"""Harmless example business logic, no Postmaster core imports."""
def greet(name: str = "world") -> dict[str, str]:
    if not isinstance(name, str) or not name.strip():
        raise ValueError("name must be a nonempty string")
    if len(name) > 80:
        raise ValueError("name is too long")
    return {"greeting": f"Hello, {name.strip()}!", "source": "com.example.hello"}
