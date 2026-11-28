import java.util.HashSet;
import java.util.Objects;
import java.util.Set;

public class StringAndEqualityDemo {

    static class BadEmployee {
        private final int id;

        BadEmployee(int id) {
            this.id = id;
        }

        @Override
        public boolean equals(Object obj) {
            if (this == obj) return true;

            if (!(obj instanceof BadEmployee)) {
                return false;
            }

            BadEmployee other = (BadEmployee) obj;
            return this.id == other.id;
        }

        // Intentionally missing hashCode()
    }

    static class GoodEmployee {
        private final int id;

        GoodEmployee(int id) {
            this.id = id;
        }

        @Override
        public boolean equals(Object obj) {
            if (this == obj) return true;

            if (!(obj instanceof GoodEmployee)) {
                return false;
            }

            GoodEmployee other = (GoodEmployee) obj;
            return this.id == other.id;
        }

        @Override
        public int hashCode() {
            return Objects.hash(id);
        }
    }

    public static void main(String[] args) {

        System.out.println("STRING COMPARISON");

        String s1 = "Java";
        String s2 = "Java";
        String s3 = new String("Java");

        System.out.println(s1 == s2);
        System.out.println(s1 == s3);
        System.out.println(s1.equals(s3));

        System.out.println("\nSTRING BUILDER");

        StringBuilder sb = new StringBuilder("Hello");
        sb.append(" Java");

        System.out.println(sb);

        System.out.println("\nHASHSET WITHOUT HASHCODE");

        Set<BadEmployee> badSet = new HashSet<>();

        badSet.add(new BadEmployee(101));

        System.out.println(
            "Contains equal object: " +
            badSet.contains(new BadEmployee(101))
        );

        System.out.println("\nHASHSET WITH HASHCODE");

        Set<GoodEmployee> goodSet = new HashSet<>();

        goodSet.add(new GoodEmployee(101));

        System.out.println(
            "Contains equal object: " +
            goodSet.contains(new GoodEmployee(101))
        );
    }
}
