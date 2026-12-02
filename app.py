import argparse


def main():
    parser = argparse.ArgumentParser(description='Box volume')
    parser.add_argument("width", type=float)
    parser.add_argument("height", type=float)
    parser.add_argument("depth", type=float)
    args = parser.parse_args()
    width = args.width
    height = args.height
    depth = args.depth
    try:
        result = width * height * depth
    except (ArithmeticError, ValueError) as error:
        parser.error(str(error))
    print(result)


if __name__ == "__main__":
    main()
