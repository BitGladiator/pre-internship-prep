public class DiscountCalculator {

    private final DiscountStrategy strategy;

    public DiscountCalculator(DiscountStrategy strategy) {
        this.strategy = strategy;
    }

    public double calculateFinalPrice(double amount) {

        double discount = strategy.calculateDiscount(amount);

        if (discount < 0 || discount > amount) {
            throw new IllegalArgumentException(
                "Invalid discount amount"
            );
        }

        return amount - discount;
    }
}