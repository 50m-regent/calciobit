from tqdm import tqdm

from practices import Practice, PRACTICES, PracticeStatus

MAX_DP_SIZE = 1000000


def main() -> None:
    practices = sorted(
        list(PRACTICES.values()), key=lambda x: -x.status.jump - x.status.technique
    )

    dp: dict[int, Practice] = {0: Practice(names=[], flag=0, status=PracticeStatus())}

    for i, practice in enumerate(tqdm(practices, desc="Building DP")):
        for p in tqdm(list(dp.values()), leave=False, desc="Adding practice"):
            if practice & p:
                continue

            combined = p | practice
            if combined.flag in dp and combined < dp[combined.flag]:
                continue

            dp[combined.flag] = combined

        if len(dp) > MAX_DP_SIZE:
            sorted_entries = sorted(dp.items(), key=lambda x: x[1], reverse=True)
            dp = dict(sorted_entries[:MAX_DP_SIZE])

        tqdm.write(f"  [{i + 1}/{len(practices)}] dp size: {len(dp)}")

    print(f"\nFinal dp size: {len(dp)}")
    print(max(dp.values()))


if __name__ == "__main__":
    main()
