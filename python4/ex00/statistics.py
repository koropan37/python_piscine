from typing import Any


def validate_args(args: Any) -> None:
    """Validate args data"""
    for x in args:
        if type(x) not in (int, float):
            raise TypeError("Args accepts only numbers")


def calc_mean(data: list) -> float:
    """Calculate the mean of a list of numbers."""
    return sum(data) / len(data)


def calc_median(data: list) -> float | int:
    """Calculate the median of a list of numbers."""
    mid = len(data) // 2
    if len(data) % 2 != 0:
        return data[mid]
    return (data[mid - 1] + data[mid]) / 2


def calc_quartile(data: list) -> list:
    """Calculate the quartile(25% and 75%) of a list of numbers."""
    mid = len(data) // 2
    if len(data) % 2 == 0:
        lower, upper = data[:mid], data[mid:]
    else:
        lower, upper = data[:mid + 1], data[mid:]
    return [float(calc_median(lower)), float(calc_median(upper))]


def calc_var(data: list) -> float:
    """Calculate the variance of a list of numbers."""
    mean = calc_mean(data)
    return sum((x - mean) ** 2 for x in data) / len(data)


def calc_std(data: list) -> float:
    """Calculate the standard deviation of a list of numbers."""
    return calc_var(data) ** 0.5


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Calculate and display statistics based on kwargs."""
    if not args:
        for _ in kwargs:
            print("ERROR")
        return

    try:
        validate_args(args)
        data = sorted(args)

        for word in kwargs.values():
            if word == "mean":
                print(f"mean : {calc_mean(data)}")
            elif word == "median":
                print(f"median : {calc_median(data)}")
            elif word == "quartile":
                print(f"quartile : {calc_quartile(data)}")
            elif word == "std":
                print(f"std : {calc_std(data)}")
            elif word == "var":
                print(f"var : {calc_var(data)}")

    except Exception:
        print("ERROR")


def main():
    ft_statistics(1, 42, 360, 11, 64,
                  toto="mean", tutu="median", tata="quartile")
    print("-----")
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575, hello="std", world="var")
    print("-----")
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575,
                  ejfhhe="heheh", ejdjdejn="kdekem")
    print("-----")
    ft_statistics(toto="mean", tutu="median", tata="quartile")


if __name__ == "__main__":
    main()
