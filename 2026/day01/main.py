from pathlib import Path
import math

INPUT_FILE = "input.txt"


class Solution:
    @staticmethod
    def _parse(raw_input: str) -> list[int]:
        return [int(line) for line in raw_input.splitlines()]

    def solve(self, raw_input: list[int]) -> tuple[int, int]:
        ids = self._parse(raw_input)
        num_occurrences = self.count_id_occurrences(ids)
        top_three_ids = self.get_most_common_ids(num_occurrences)
        least_common_ids = self.get_least_common_ids(num_occurrences)
        return self.calculate_product(top_three_ids), self.calculate_product(
            least_common_ids
        )

    def count_id_occurrences(self, ids: list[int]) -> dict[int, int]:
        counts = {}
        for id in ids:
            if id not in counts:
                counts[id] = 0
            counts[id] += 1
        return counts

    def get_common_ids(
        self, occurrences: dict[int, int], descending: bool = True, limit: int = 3
    ) -> list[int]:
        sorted_ids = sorted(
            occurrences.items(), key=lambda item: item[1], reverse=descending
        )
        return [id for id, count in sorted_ids[:limit]]

    def get_most_common_ids(self, num_occurrences: dict[int, int]) -> list[int]:
        return self.get_common_ids(num_occurrences, descending=True, limit=3)

    def get_least_common_ids(self, num_occurrences: dict[int, int]) -> list[int]:
        return self.get_common_ids(num_occurrences, descending=False, limit=3)

    def calculate_product(self, ids: list[int]) -> int:
        return math.prod(ids)


def main() -> None:
    file_path = Path(__file__).with_name(INPUT_FILE)
    raw_input = file_path.read_text()

    solution = Solution()
    result_most_common, result_least_common = solution.solve(raw_input)
    print({"Part1": result_most_common, "Part2": result_least_common})


if __name__ == "__main__":
    main()
