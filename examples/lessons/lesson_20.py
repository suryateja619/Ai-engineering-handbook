def get_ticket(ticket_id: str) -> str:
    """Read status of the fictional public test ticket."""
    if ticket_id != "T1":
        raise ValueError("unknown ticket")
    return "T1: open"

if __name__ == "__main__":
    assert get_ticket("T1") == "T1: open"
    try:
        get_ticket("T2")
    except ValueError:
        print("Unknown ticket rejected")
    else:
        raise AssertionError("invalid ticket accepted")
    print(get_ticket("T1"))
