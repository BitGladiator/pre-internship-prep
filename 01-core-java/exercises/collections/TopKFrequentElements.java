import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.PriorityQueue;

public class TopKFrequentElements {

    public static int[] findTopK(int[] numbers, int k) {
        if (numbers == null || numbers.length == 0 || k <= 0) {
            return new int[0];
        }

        Map<Integer, Integer> frequencyMap = new HashMap<>();

        for (int number : numbers) {
            frequencyMap.put(
                    number,
                    frequencyMap.getOrDefault(number, 0) + 1
            );
        }
        Comparator<Integer> byFrequency =
                (a, b) -> {
                    int frequencyComparison = Integer.compare(
                            frequencyMap.get(a), frequencyMap.get(b)
                    );

                    if (frequencyComparison != 0) {
                        return frequencyComparison;
                    }

                    return Integer.compare(b, a);
                };

        PriorityQueue<Integer> minHeap =
                new PriorityQueue<>(byFrequency);

        for (int number : frequencyMap.keySet()) {
            minHeap.offer(number);

            if (minHeap.size() > k) {
                minHeap.poll();
            }
        }

        List<Integer> result = new ArrayList<>();

        while (!minHeap.isEmpty()) {
            result.add(minHeap.poll());
        }

        Collections.reverse(result);

        int[] answer = new int[result.size()];

        for (int i = 0; i < result.size(); i++) {
            answer[i] = result.get(i);
        }

        return answer;
    }

    public static void main(String[] args) {
        int[] numbers = {1, 1, 1, 2, 2, 3};
        int k = 2;

        int[] result = findTopK(numbers, k);

        System.out.print("Top " + k + " frequent elements: ");
        System.out.println(java.util.Arrays.toString(result));

        int[] another = {4, 4, 1, 1, 3, 3, 2};
        System.out.println(
                "Top 2 with ties: "
                        + java.util.Arrays.toString(findTopK(another, 2))
        );
    }
}
