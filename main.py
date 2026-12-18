import argparse
import random
import sys


def shuffle(data, fixed=None, seed=None, record_log=False):
    if fixed is None:
        fixed = []

    n = len(data)
    for idx in fixed:
        if idx < 0 or idx >= n:
            raise ValueError(f"{idx} вне допустимого диапазона 0..{n - 1}")

    fixed_set = set(fixed)
    free_indices = [idx for idx in range(n) if idx not in fixed_set]

    result = list(data)
    log = []
    rng = random.Random(seed)

    m = len(free_indices)
    for i in range(m - 1, 0, -1):
        j = rng.randint(0, i)
        p = free_indices[i]
        q = free_indices[j]
        result[p], result[q] = result[q], result[p]
        if record_log:
            log.append([p, q])

    return result, log


def undo(numbers, log):
    for p, q in log:
        numbers[p], numbers[q] = numbers[q], numbers[p]


def build_parser():
    parser = argparse.ArgumentParser(
        description="Перемешивание списка с закреплёнными позициями",
        allow_abbrev=False,
    )
    parser.add_argument(
        "--values",
        type=int,
        nargs="+",
        required=True,
        help="Список целых чисел для перемешивания",
    )
    parser.add_argument(
        "--fixed",
        type=int,
        nargs="*",
        default=[],
        help="Индексы закреплённых позиций (от 0 до N-1)",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Начальное значение генератора случайных чисел",
    )
    parser.add_argument(
        "--undo",
        action="store_true",
        help="Вывести журнал обменов и восстановить исходный список",
    )
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        shuffled, log = shuffle(
            args.values,
            fixed=args.fixed,
            seed=args.seed,
            record_log=args.undo,
        )
    except ValueError as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1

    print(" ".join(str(x) for x in shuffled))

    if args.undo:
        if log:
            print(" ".join(f"{p}:{q}" for p, q in log))
        else:
            print("EMPTY")
        undo(shuffled, log)
        print(" ".join(str(x) for x in shuffled))

    return 0


if __name__ == "__main__":
    sys.exit(main())
