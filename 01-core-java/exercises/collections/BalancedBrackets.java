import java.util.ArrayDeque;
import java.util.Deque;

public class BalancedBrackets {

    public static boolean isBalanced(String input) {
        if (input == null) {
            return false;
        }

        Deque<Character> stack = new ArrayDeque<>();

        for (int i = 0; i < input.length(); i++) {
            char current = input.charAt(i);
            if (current == '(' || current == '[' || current == '{') {
                stack.push(current);
            }
            else if (current == ')' || current == ']' || current == '}') {
                if (stack.isEmpty()) {
                    return false;
                }

                char opening = stack.pop();

                if (!isMatchingPair(opening, current)) {
                    return false;
                }
            }
            else {
                return false;
            }
        }
        return stack.isEmpty();
    }

    private static boolean isMatchingPair(char opening, char closing) {
        return (opening == '(' && closing == ')')
                || (opening == '[' && closing == ']')
                || (opening == '{' && closing == '}');
    }

    public static void main(String[] args) {
        String[] testCases = {
                "{[()]}",
                "{[(])}",
                "(((",
                "([]{})",
                ")(",
                ""
        };

        for (String testCase : testCases) {
            System.out.println(
                    "\"" + testCase + "\" -> " + isBalanced(testCase)
            );
        }
    }
}
