from tqdm import tqdm

from practices import Practice, PRACTICES


def main() -> None:
    practices_list = list(PRACTICES.values())

    best_for_flag: dict[int, Practice] = {}

    def dfs(current: Practice, start_idx: int) -> None:
        # Memoization pruning
        if current.flag in best_for_flag and not (
            best_for_flag[current.flag] < current
        ):
            return

        best_for_flag[current.flag] = current

        for i in tqdm(range(start_idx, len(practices_list)), leave=False):
            practice = practices_list[i]

            if current.flag & practice.flag:
                continue

            combined = current | practice
            dfs(combined, i + 1)

    for i, practice in enumerate(tqdm(practices_list, desc="DFS Search")):
        dfs(practice, i + 1)

    print(f"\nFinal unique valid combinations explored: {len(best_for_flag)}")
    print(max(best_for_flag.values()))


if __name__ == "__main__":
    main()
