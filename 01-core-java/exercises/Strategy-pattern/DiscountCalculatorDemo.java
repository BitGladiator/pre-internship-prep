public class DiscountCalculatorDemo {

    public static void main(String[] args) {

        double amount = 5000;

        DiscountCalculator regular =
            new DiscountCalculator(new NoDiscount());

        DiscountCalculator premium =
            new DiscountCalculator(new PremiumDiscount());

        DiscountCalculator festival =
            new DiscountCalculator(new FestivalDiscount());

        System.out.println("Original Price: " + amount);

        System.out.println(
            "Regular Price: " +
            regular.calculateFinalPrice(amount)
        );

        System.out.println(
            "Premium Price: " +
            premium.calculateFinalPrice(amount)
        );

        System.out.println(
            "Festival Price: " +
            festival.calculateFinalPrice(amount)
        );
    }
}