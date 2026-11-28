public class StringMemoryDemo {
    public static void main(String[] args) {
        String s1 = "hello";
        String s2 = "hello";
        String s3 = new String("hello");

        System.out.println("s1 == s2 (literals): " + (s1 == s2));
        System.out.println("s1 == s3 (new String): " + (s1 == s3));
        System.out.println("s1 == s3.intern(): " + (s1 == s3.intern()));

        int iterations = 50_000;

        long startPlus = System.nanoTime();
        String plusResult = "";
        for (int i = 0; i < iterations; i++) {
            plusResult += "a";
        }
        long plusTimeMs = (System.nanoTime() - startPlus) / 1_000_000;

        long startSb = System.nanoTime();
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < iterations; i++) {
            sb.append("a");
        }
        String sbResult = sb.toString();
        long sbTimeMs = (System.nanoTime() - startSb) / 1_000_000;

        System.out.println("String (+) loop (50k): " + plusTimeMs + " ms");
        System.out.println("StringBuilder loop (50k): " + sbTimeMs + " ms");
    }
}