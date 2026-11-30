"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Create a copy so the caller's original list is not mutated.
    # This matters on the streaming platform: the same content list may
    # be reused by other services (e.g., analytics) after sorting.
    result = list(lst)
    n = len(result)

    # Outer loop: each full pass guarantees the largest remaining element
    # "bubbles" to its final position at the end of the unsorted region.
    for i in range(n):
        # Optimization: track whether any swap occurred on this pass.
        # If a pass completes with zero swaps, the list is already sorted
        # and we can exit early -- this makes already/nearly sorted data
        # (e.g., lists partially ordered by popularity) run in O(n).
        swapped = False

        # Inner loop: compare adjacent pairs. After i passes, the last i
        # elements are already in place, so we can stop at n - i - 1.
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                # Swap out-of-order adjacent elements.
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        # No swaps means the list is sorted; break out early.
        if not swapped:
            break

    # Stability note: Bubble Sort only swaps when result[j] > result[j + 1],
    # so equal elements never leapfrog each other -> this implementation is
    # STABLE, which satisfies the platform's "preserve order of identical
    # ratings" requirement.
    #
    # Complexity: O(n^2) worst/average, O(n) best (already sorted).
    # Space: O(n) here because we copy the input (O(1) auxiliary otherwise).
    return result


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Base case: a list of length 0 or 1 is already sorted.
    # This also handles the empty-list edge case cleanly.
    if len(lst) <= 1:
        return list(lst)

    # Divide: split the list at the midpoint into two halves.
    mid = len(lst) // 2
    left_half = lst[:mid]
    right_half = lst[mid:]

    # Conquer: recursively sort each half.
    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)

    # Combine: merge the two sorted halves into one sorted list.
    return merge(left_sorted, right_sorted)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    result = []
    i = 0  # pointer into left
    j = 0  # pointer into right

    # Walk both lists simultaneously, always taking the smaller front element.
    while i < len(left) and j < len(right):
        # Use <= (not <) so that when values are equal we take from the LEFT
        # half first. This is what makes Merge Sort STABLE -- critical for
        # preserving the original order of items with identical ratings.
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # One list is exhausted; append whatever remains from the other.
    # (Only one of these loops will actually run.)
    result.extend(left[i:])
    result.extend(right[j:])

    # Complexity: O(n) time for the merge, O(n) auxiliary space.
    return result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    # Simulated "content ratings" for a personalized recommendation list.
    dataset1 = [72, 45, 88, 31, 95, 60, 54, 81]
    print(f"Original:    {dataset1}")
    print(f"Bubble Sort: {bubble_sort(dataset1)}")
    print(f"Merge Sort:  {merge_sort(dataset1)}")

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    # A list with duplicate ratings -- good for demonstrating that both
    # algorithms are stable (equal values keep their relative order).
    dataset2 = [55, 12, 55, 99, 12, 43, 7, 43, 88]
    print(f"Original:    {dataset2}")
    print(f"Bubble Sort: {bubble_sort(dataset2)}")
    print(f"Merge Sort:  {merge_sort(dataset2)}")
    # Comparison note: both algorithms produce identical sorted output.
    # The difference is internal: Merge Sort is O(n log n) guaranteed,
    # Bubble Sort is O(n^2) worst case. On large trending lists, Merge Sort
    # is dramatically faster.

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge case 1: Empty list.
    # Both algorithms handle it safely: Bubble Sort's loops don't run
    empty = []
    print(f"Empty list -> Bubble: {bubble_sort(empty)} | Merge: {merge_sort(empty)}")
    print("  Explanation: no comparisons needed; both return an empty list.")

    # Edge case 2: Single-element list.
    # Already sorted by definition and both return a one-element list immediately.
    single = [42]
    print(f"Single element -> Bubble: {bubble_sort(single)} | Merge: {merge_sort(single)}")
    print("  Explanation: base case for Merge Sort; Bubble Sort makes 0 swaps.")

    # Edge case 3: Already sorted list.
    # Bubble Sort benefits most here: the early-exit 'swapped' flag means one
    # pass with zero swaps -> O(n) best case.
    sorted_list = [1, 2, 3, 4, 5, 6, 7]
    print(f"Already sorted -> Bubble: {bubble_sort(sorted_list)} | Merge: {merge_sort(sorted_list)}")
    print("  Explanation: Bubble Sort runs in O(n) via early exit; Merge Sort stays O(n log n).")

    # Edge case 4: Reverse-sorted list.
    # Worst case for Bubble Sort (every pair must swap -> O(n^2)).
    # Merge Sort is unaffected, still O(n log n).
    reverse = [9, 8, 7, 6, 5, 4, 3]
    print(f"Reverse sorted -> Bubble: {bubble_sort(reverse)} | Merge: {merge_sort(reverse)}")
    print("  Explanation: worst case for Bubble Sort; Merge Sort unchanged at O(n log n).")

    # Edge case 5: Duplicate values (stability check).
    # Both implementations are stable: equal elements retain original order.
    dupes = [3, 1, 3, 2, 1]
    print(f"Duplicates -> Bubble: {bubble_sort(dupes)} | Merge: {merge_sort(dupes)}")
    print("  Explanation: '>=' comparison in merge preserves original order of equals.")


if __name__ == "__main__":
    main()