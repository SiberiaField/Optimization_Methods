from argparse import ArgumentParser

import methods_2d


def parse_args():
    parser = ArgumentParser(description="Programm for testing some 2D optimization methods")
    parser.add_argument("-m", "--method",
                        dest="method",
                        type=str,
                        required=True,
                        choices=methods_2d.__all__,
                        help="Name of method which will be used")
    parser.add_argument("--args", nargs="*", type=float,
                        help="Method arguments")
    return parser.parse_args()


def func(x: float) -> float:
    return x**2 + x - 2


def main():
    args = parse_args()
    method = methods_2d.__dict__[args.method]
    print(method(func, *args.args))


if __name__ == "__main__":
    main()
