def count_in_list(lst: list, item: str) -> int:
    """Return the number of occurrences of an item in a list."""
    return lst.count(item)


def main():
    """Docstring for main."""
    print(count_in_list(["toto", "tata", "toto"], "toto"))
    print(count_in_list(["toto", "tata", "toto"], "tutu"))


if __name__ == "__main__":
    main()
