import dataclasses

from tqdm import tqdm

from practices import Practice, PRACTICES

MAX_DEPTH = 100


def search(previous_practices: list[Practice], depth: int) -> list[Practice]:
    results: list[Practice] = []
    seen: set[int] = set()

    for previous_practice in tqdm(previous_practices, desc=f"Depth {depth}"):
        for practice in PRACTICES.values():
            if practice & previous_practice:
                continue

            combined = previous_practice | practice
            if combined.flag in seen:
                continue
            seen.add(combined.flag)
            results.append(combined)

    return results


def main() -> None:
    min_status = -99
    results: list[Practice] = list(PRACTICES.values())
    for depth in range(2, MAX_DEPTH + 1):
        results = search(results, depth)
        if not len(results):
            break

        # new_results: list[Practice] = []
        # next_min_status = min_status
        # for result in tqdm(results, desc=f"Sanitizing depth {depth} reuslts"):
        #     if min_status <= min(dataclasses.asdict(result.status).values()):
        #         new_results.append(result)
        #     if next_min_status < min(dataclasses.asdict(result.status).values()):
        #         next_min_status = min(dataclasses.asdict(result.status).values())

        # results = new_results
        # min_status = next_min_status

        print(f"=== Depth {depth} ({len(results)} results) ===")
        for result in sorted(results)[-10:]:
            print(result)
            print("-" * 100)


if __name__ == "__main__":
    main()
