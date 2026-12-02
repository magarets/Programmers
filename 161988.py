def solution(sequence):
    sequence_length = len(sequence)
    # 1, -1을 번갈아 가면서 곱해주기 위해서 1, -1을 번갈아 가면서 곱해주는 리스트를 만들어줍니다.
    sign_list_A = [1, -1] * (sequence_length // 2 + 1)
    sign_list_B = [-1, 1] * (sequence_length // 2 + 1)
    # 1, -1을 번갈아 가면서 곱해주기 위해서 sequence와 sign_list를 곱해줍니다.
    pulse_sequence = [sequence[i] * sign_list_A[i] for i in range(sequence_length)]
    default_pulse_sequence = [sequence[i] * sign_list_B[i] for i in range(sequence_length)]

    # 카데인 알고리즘을 통하여 최대 부분합을 구합니다.
    max_sum_A = max_subarray_sum(pulse_sequence)
    max_sum_B = max_subarray_sum(default_pulse_sequence)

    return max(max_sum_A, max_sum_B)

def max_subarray_sum(arr: list[int]) -> int:
    curr = best = arr[0]
    for x in arr[1:]:
        curr = max(x, curr + x)
        best = max(best, curr)

    return best

# 연속 펄스 수열
# [2, 3, -6, 1, 3, -1, 2, 4]
if __name__ == "__main__":
    sequence = [2, 3, -6, 1, 3, -1, 2, 4]
    result = solution(sequence)
    print(result)